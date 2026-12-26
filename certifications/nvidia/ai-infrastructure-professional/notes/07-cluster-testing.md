# Cluster Testing, Burn-In and Hardware Replacement

**Last reviewed:** 2026-12-26

Cluster Test and Verification is the largest area of the exam (33%). This page covers which test answers which question, how to run it, and what to do when a part fails. The commands come from the documentation linked in each section. I have not run them, because they need GPUs and a cluster. The arithmetic is worked out here.

## Which test answers which question

| Question | Test |
|---|---|
| Is this node healthy? | `dcgmi diag`, `nvsm show health` |
| Does it hold up under full load? | `nvsm stress-test`, `dcgmi diag -r 4` |
| Do its GPUs compute at the expected rate? | HPL on one node |
| Do its GPUs talk to each other fast enough? | NCCL on one node |
| Is the network between nodes fast enough? | NCCL across nodes |
| Are cables and switches clean? | Link error counters, firmware report |
| Is storage fast enough? | fio on one node, IOR on many |
| Does real training work for hours? | NeMo burn-in |

Work from one node to a pair, then a rack, then everything. Always compare nodes with each other as well as with a target. One node that is 10% slower than its neighbours is a finding even if it passes.

## Stress testing one node

```bash
sudo nvsm show health          # state of all components
dcgmi diag -r 3                # active hardware tests
sudo nvsm stress-test --force  # about 20 minutes on a DGX, loads CPU, GPU, memory, network and storage
```

DCGM's levels add tests as they rise. NVIDIA's figures for Hopper systems are:

| Level | Time, 4 GPUs | Time, 8 GPUs | Adds | Typical use |
|---|---|---|---|---|
| `-r 1` | Under 2.5 s | Under 2.5 s | Software checks only | Is the node ready? |
| `-r 2` | Under 2.5 min | Under 10.5 min | PCIe, GPU memory, memory bandwidth | After a failed job |
| `-r 3` | Under 10 min | Under 35 min | Diagnostic, targeted stress and power, nvbandwidth, NCCL tests | Administrator, before returning a node |
| `-r 4` | Under 45 min | Under 2.25 h | Long memory test and power pulse | Acceptance, or a fault that is hard to find |

Level 1 never touches the hardware under load, so a pass says little about a suspect GPU. Drain the node before levels 2 to 4, because they need the GPUs to themselves.

- **dcgmi diag -r 1** - the quick DCGM check of software and configuration; it takes seconds and does not stress the hardware.
- **dcgmi diag -r 4** - the longest DCGM level, which adds an extended memory test and power pulses; it can take over two hours on eight GPUs.

**[📖 DCGM diagnostics](https://docs.nvidia.com/datacenter/dcgm/latest/user-guide/dcgm-diagnostics.html)** - levels, tests and run times

## HPL

**HPL** (High-Performance Linpack) solves one very large system of linear equations and reports the rate in floating-point operations per second. It uses 64-bit arithmetic and draws heavy, steady power. That makes it good at exposing weak GPUs, power supplies and cooling. It says little about AI speed, which depends on lower precision and on the network.

NVIDIA ships it in the HPC Benchmarks container, with one MPI rank per GPU:

```bash
srun -N 1 --ntasks-per-node=8 --cpu-bind=none --mpi=pmix \
     ./hpl.sh --dat ./HPL-8GPUs.dat
```

| Setting | Meaning | How to choose |
|---|---|---|
| N | Size of the matrix | Large enough to fill most GPU memory |
| NB | Block size | Start with NVIDIA's default, 1024 |
| P x Q | Grid of processes | Must equal the number of GPUs, and be as square as possible |

**Sizing N.** The matrix holds N x N values of 8 bytes. For eight GPUs with 80 GB each, using 90% of memory:

```
N = sqrt(8 x 80e9 x 0.9 / 8) = 268,328
rounded down to a multiple of 1024 = 268,288
P x Q = 2 x 4 = 8
```

A valid run needs two things: the residual check says PASSED, and the rate is close to what similar nodes reach. A fast result that fails the residual check means wrong answers, so treat it as a hardware fault. If the rate is low, check for power or thermal limits, a too-small N, and wrong CPU or memory affinity.

- **HPL** - High-Performance Linpack, a 64-bit linear algebra benchmark that loads GPUs heavily and checks its own answer.
- **Residual check** - the HPL step that tests whether the computed answer is correct; a failure points to faulty hardware or settings.

**[📖 NVIDIA HPC Benchmarks](https://docs.nvidia.com/nvidia-hpc-benchmarks/)** - running HPL and its options

## NCCL inside one node

```bash
git clone https://github.com/NVIDIA/nccl-tests && cd nccl-tests && make
./build/all_reduce_perf -b 8 -e 8G -f 2 -g 8
```

`-b` and `-e` set the smallest and largest message, `-f 2` doubles it each step, and `-g` is the number of GPUs. Judge bandwidth on the large messages, because small ones mostly measure latency.

The output shows two rates. **algbw** is data size divided by time. **busbw** adjusts that for the operation, so it can be compared with link speed whatever the number of GPUs.

```
all-reduce:  busbw = algbw x 2(n - 1) / n
8 GPUs:      busbw = algbw x 1.75
```

**Verifying NVLink Switch.** First check that links are up, then that traffic really uses them:

```bash
nvidia-smi nvlink --status       # every link active, at the expected speed
nvidia-smi topo -p2p n           # can each pair use NVLink?
nvbandwidth                      # copy bandwidth between every pair
```

One pair far below the rest points to a link. All pairs far below suggest that traffic is going over PCIe, often because the fabric manager is not running. Rack-scale systems such as GB200 NVL72 also join NVLink across servers. There, `nvidia-imex-ctl -N` shows whether every node in the domain is ready.

- **busbw** - bus bandwidth, the NCCL test result adjusted for the operation so it can be compared with hardware link speed.
- **IMEX** - NVIDIA's service that lets GPUs on different servers in one NVLink domain share memory safely.

**[📖 nccl-tests](https://github.com/NVIDIA/nccl-tests)** - building, running and reading the results

## NCCL between nodes

This test measures **east-west** traffic, the traffic between compute nodes.

```bash
make MPI=1
mpirun -np 16 -N 8 ./build/all_reduce_perf -b 8 -e 8G -f 2 -g 1     # 2 nodes, 8 ranks each
```

Before blaming NCCL, test the network without it:

```bash
ibstat                                     # Active, LinkUp, expected rate
ib_write_bw -d mlx5_0 -a                   # on the first node
ib_write_bw -d mlx5_0 <first-node> -a      # on the second node
```

| What you see | Look at |
|---|---|
| One adapter is slow | That cable, port or firmware |
| `ib_write_bw` is good, NCCL is slow | GPUDirect RDMA, affinity, or NCCL using the wrong interface |
| Fine on one leaf switch, slow across leaves | Spine links, routing, or oversubscription |
| Start-up hangs | A wrong interface picked by NCCL (`NCCL_SOCKET_IFNAME`) or a firewall |

`NCCL_DEBUG=INFO` prints which network and which path each GPU chose.

- **East-west traffic** - traffic between compute nodes, such as gradient exchange, as opposed to north-south traffic to storage and users.

**[📖 NCCL networking troubleshooting](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/networking_troubleshooting.html)** - the low-level checks in order

## Burn-in

A **validation** run asks whether the cluster reaches its target once. A **burn-in** repeats the same test back to back for many hours. It finds parts that fail only when hot, links that drop now and then, and weak power supplies.

| Burn-in | What it stresses | Watch for |
|---|---|---|
| HPL | GPU compute, memory, power, cooling | Falling rate, failed residuals, Xid errors |
| NCCL | NVLink, adapters, cables, switches | Rising link errors, slow iterations |
| NeMo | Everything together, plus storage and software | Changes in step time, NaN losses, crashes |

How to run any of them:

1. Record error counters and firmware versions first.
2. Start the same job on groups of equal size, because results from different node counts are not comparable.
3. Log GPU temperature, power, clocks, Xid errors and link counters throughout.
4. Compare each iteration with the first, and each node with the median.
5. When a group fails, split it in half and repeat until one node is left.
6. After a repair, restart the full burn-in for that node.

```bash
# A simple repeated NCCL test, stopped after 12 hours
timeout 12h bash -c 'while mpirun -np 64 -N 8 ./build/all_reduce_perf -b 1G -e 8G -f 2 -g 1; do :; done'
```

The loop also stops at the first run that fails, so check the exit time.

For **NeMo**, run a real training recipe with synthetic data first, so storage is not part of the test, then with real data. Healthy step times are flat.

NVIDIA's Cluster Readiness Engine automates this on Kubernetes. Its catalog includes NCCL tests, DCGM level 4 and NeMo training, and it isolates a bad node by repeated halving. BCM has its own burn framework for new nodes. **Its `default-destructive` setup wipes the disks**, so never point it at a node that holds data.

- **Burn-in** - repeating a heavy test for hours to find faults that a single short run would miss.
- **Bisection** - splitting a failing group of nodes in half and retesting until the bad node is found.

**[📖 Cluster Readiness Engine](https://docs.nvidia.com/cluster-readiness-engine/)** - certification runs and fault isolation

## ClusterKit

The exam lists running **ClusterKit** for a "multifaceted node assessment". I found no public NVIDIA documentation for it on 2026-12-26, so this page does not describe its commands. If you have access to NVIDIA's course or to a partner portal, look for it there. The idea is the same as the table at the top of this page: check compute, memory, GPU links, network and storage on one node, then compare the result with a reference.

## Checking cables and signal quality

A link can be up and still be poor. Signal quality is measured by the **bit error rate** (BER), the share of bits that arrive wrong. The InfiniBand specification asks for better than 1 in 10^12. NVIDIA tests its cables to 1 in 10^15.

At 400 Gb/s that difference is large:

```
1 in 10^12:  one error every 2.5 seconds
1 in 10^15:  one error every 42 minutes
```

```bash
sudo mlxlink -d <device> -p <port> -c      # error counters and BER
sudo mlxlink -d <device> -p <port> -m      # module: type, part number, firmware, temperature, power
sudo ibdiagnet                             # scan the whole InfiniBand fabric
```

**Raw BER** is before forward error correction and **effective BER** is after it. Modern links always correct some raw errors. An effective BER that is not close to zero, or a counter that keeps rising, means trouble. Read counters twice with load in between, because an old total tells you nothing.

In the module output, compare receive power on each lane. One low lane suggests dirt or a damaged fibre. Fix it in this order: clean and reseat, swap the cable, swap the module, then try another port. Change one thing at a time.

**Is the cabling correct?** Export the discovered topology and compare it with the cable plan. `iblinkinfo` lists what each port is connected to, and `ibdiagnet` can check a fabric against a topology file. Look for swapped ports, missing links, and adapters plugged into the wrong rail. A swapped cable still shows a healthy link, so only this comparison finds it.

- **Bit error rate** - the share of bits received incorrectly; lower is better, and a rising rate points to a dirty, bent or failing link.
- **Forward error correction** - extra data sent with the signal so the receiver can repair some errors without a resend.

**[📖 mlxlink](https://networking-docs.nvidia.com/mftswum/4300/mlxlink-utility)** - link state, counters and module information

## Confirming firmware everywhere

Mixed firmware leads to slow link-up, errors and faults that are hard to repeat. Check four groups.

| Part | How to read the version | How to update |
|---|---|---|
| InfiniBand switches | UFM web interface, Devices, filtered to switches | UFM software upgrade, in the supported steps, with a reboot after each |
| Network adapters | `sudo mlxfwmanager --query`, or `cat /sys/class/infiniband/mlx5_*/fw_ver` | `mlxfwmanager -u` with the image for that exact card, then a power cycle |
| BlueField-3 | `sudo doca-installer --show-doca-info` | BF-Bundle, or the firmware-only bundle |
| Transceivers | `mlxlink -d <device> -p <port> -m`, FW Version line | UFM or NVIDIA's firmware tools (MFT) |

Match the **PSID**, not just the model name. It identifies the exact board, and the image must be built for it. Switch operating system and switch firmware versions come in tested pairs, listed in the release notes. For a pair of UFM appliances, update the standby, swap roles, then update the other.

- **PSID** - the identifier of an exact adapter board and configuration; firmware must match it.
- **UFM** - Unified Fabric Manager, NVIDIA's tool for monitoring, managing and updating an InfiniBand fabric.

**[📖 Updating InfiniBand components](https://docs.nvidia.com/dgx-superpod/update-guide/latest/infiniband.html)** - UFM and switches

## Testing storage

Start with one node, so the network and other users are out of the picture:

```bash
fio --name=seqread --directory=/mnt/data --rw=read --bs=256K --direct=1 \
    --ioengine=libaio --iodepth=16 --numjobs=8 --size=10G \
    --time_based --runtime=300 --group_reporting
```

`--direct=1` matters most. Without it, Linux serves repeated reads from memory and the numbers look far too good.

| Pattern | What it stands for |
|---|---|
| Large sequential reads | Loading training data, restoring a checkpoint |
| Large sequential writes | Saving a checkpoint |
| Small random reads | Many small files or shuffled records |
| Create, stat and delete | Metadata load, tested with `mdtest` |

Then run **IOR** from many nodes together, because shared storage often looks fine until every node writes a checkpoint at once. Compare the total with the design target, and check whether it grows as you add nodes.

- **fio** - a flexible storage load generator, used for testing one node with a chosen pattern, block size and queue depth.
- **IOR** - a parallel benchmark that measures shared storage bandwidth from many nodes at once.

**[📖 fio documentation](https://github.com/axboe/fio/blob/master/HOWTO.rst)** and **[📖 IOR](https://github.com/hpc/ior)** - options and examples

## Finding and replacing a faulty part

| Part | Evidence |
|---|---|
| GPU | Xid errors in `dmesg`, missing from `nvidia-smi`, uncorrectable ECC errors, `dcgmi diag` failure |
| Power supply | `sudo nvsm show psus`, an LED that is not solid green, BMC sensors |
| Fan | `sudo nvsm show fans`, high temperatures, BMC alerts |
| Network card | Missing in `lspci`, link down with a known good cable, rising errors |
| Drive | `sudo nvsm show volumes`, a degraded RAID array |

Prove which part is bad before you order one. Move the cable or the card and see whether the fault follows it. A fault that stays with the slot is not the card.

A replacement goes like this:

1. Drain the node and tell the users.
2. Save logs with `sudo nvsm dump health`, and open a support case to get the part.
3. Confirm the exact location, and label cables before you remove them.
4. Power off if the part is not hot-swappable.
5. Replace it, reconnect, and power on.
6. Update the new part's firmware to match the other nodes.
7. Run diagnostics and a short burn-in before the node takes jobs again.

On a DGX H100, customers can replace power supplies, fans, drives, memory and some network cards. GPUs are not on that list, so NVIDIA handles them. Power supplies must all come from the same manufacturer. The system has six and needs four working, so you can swap one while it runs, and NVIDIA asks you to have the new one in within 30 seconds, because the open slot disturbs airflow.

- **RMA** - return merchandise authorization, the vendor process for getting a replacement and sending back a failed part.

**[📖 DGX H100 service manual](https://docs.nvidia.com/dgx/dgxh100-service-manual/)** - replaceable parts and procedures

## Tuning AMD and Intel servers

The aim is the same on both: keep GPU, network card, memory and CPU core close together, and let devices talk directly.

| Setting | What to do | Why |
|---|---|---|
| NUMA affinity | Bind each process to the cores and memory nearest its GPU | Crossing sockets costs bandwidth |
| IOMMU | On bare metal, turn off translation or use pass-through | Translation slows or breaks direct GPU traffic |
| PCIe ACS | Turn off on bare metal | It sends direct device traffic up through the CPU |
| CPU governor | Performance | Avoids slow clock ramps |
| GPUDirect RDMA | Load `nvidia-peermem` or use DMA-BUF | Lets the network card read GPU memory |

```bash
nvidia-smi topo -m                          # which cores and adapters are near each GPU
numactl --hardware
grep -o 'iommu[^ ]*' /proc/cmdline
sudo lspci -vvv | grep ACSCtl               # "SrcValid-" means it is off
```

The two vendors differ in detail. On AMD EPYC, the BIOS option **NPS** (nodes per socket) decides how many NUMA nodes each socket shows, so binding depends on it. On Intel Xeon, sub-NUMA clustering plays the same role. IOMMU has different names too: AMD-Vi on AMD and VT-d on Intel.

Do not copy these settings into virtual machines. There, ACS and the IOMMU keep tenants apart. On a DGX, leave the BIOS settings as NVIDIA shipped them unless its documentation says otherwise. Measure before and after each change.

- **NUMA** - non-uniform memory access, where each CPU socket reaches its own memory faster than the other socket's.
- **ACS** - Access Control Services, a PCIe feature that routes device-to-device traffic through the CPU; useful in virtual machines and slow on bare metal.
- **NPS** - nodes per socket, the AMD EPYC BIOS setting for how many NUMA nodes one socket presents.

**[📖 NCCL GPU troubleshooting](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/troubleshooting/gpu_troubleshooting.html)** - ACS, IOMMU and direct GPU traffic

## Check yourself against the objectives

You should be able to choose a DCGM level and give a rough run time; size N and pick P x Q for HPL; explain algbw and busbw; tell a slow cable from a wrong NCCL setting; say how burn-in differs from validation; read a BER and list the steps to fix a poor link; name where to read firmware for switches, adapters, BlueField-3 and transceivers; explain why `--direct=1` matters in fio; and list the steps for replacing a power supply.
