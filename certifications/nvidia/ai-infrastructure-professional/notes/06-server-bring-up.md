# Server Bring-Up, Firmware, Cables and BlueField

**Last reviewed:** 2026-12-26

This page follows a GPU server from the loading dock to a machine that is ready for cluster software. The commands come from NVIDIA's DGX H100, DGX SuperPOD, MFT and DOCA documentation. I have not run them, because they need the hardware. Always use the guide for your exact model and firmware release.

## The deployment sequence

The exam asks for the order of events. The logic is simple: nothing can be tested before the layer below it works.

| Step | What happens | Check before moving on |
|---|---|---|
| 1. Site survey | Floor load, power, cooling and network are confirmed against the design | Power and cooling meet the design, with headroom |
| 2. Rack, power, cable | Servers and switches go in, and every cable is labelled at both ends | Cable map matches reality |
| 3. BMC and out-of-band network | Each machine gets a management address | You can reach every BMC |
| 4. Firmware | All machines of one type get the same versions | Version report shows no outliers |
| 5. Head node | Base Command Manager (BCM) is installed, licensed and made highly available | `cmha status` is clean |
| 6. Compute nodes | BCM installs their operating system over the network | Nodes report as up |
| 7. Scheduler | Slurm, or Kubernetes with Run:ai | A test job runs |
| 8. Tests | One node, then a pair, then the whole cluster, then a long burn-in | Results are close across nodes |
| 9. Handover | Results are saved as the baseline | The operations team can repeat the tests |

Test small first. If a full-cluster run is slow, you will not know which of a thousand cables is to blame. If each node passed alone, the search is much smaller.

- **Bring-up** - the ordered work that takes a server from delivery to a tested member of a cluster.
- **Baseline** - test results saved at handover, so later runs can show whether a node or link has become slower.

**[📖 DGX SuperPOD deployment guide](https://docs.nvidia.com/dgx-superpod/deployment-guide-dgx-superpod/latest/)** - the full sequence for a large cluster

## BMC and the out-of-band network

The **BMC** (baseboard management controller) is a small computer on the server board. It runs even when the server is off, so you can power-cycle, watch sensors, open a console and update firmware from far away. It belongs on a separate **out-of-band** network. If the main network fails, you can still get in.

To set a fixed address from the operating system on a DGX H100:

```bash
sudo ipmitool lan print 1                          # current settings
sudo ipmitool lan set 1 ipsrc static
sudo ipmitool lan set 1 ipaddr 10.0.0.21
sudo ipmitool lan set 1 netmask 255.255.255.0
sudo ipmitool lan set 1 defgw ipaddr 10.0.0.1
```

You can set the same values in the BIOS setup screen, which you open with Del or F2 at the splash screen.

| Port | Used for |
|---|---|
| 443 | Web interface and Redfish API |
| 623 | IPMI over the network |
| 161 | SNMP |

A BMC gives full control of the machine. Replace the default password, keep the port off any public or user network, and allow access only from management hosts.

- **BMC** - baseboard management controller, a separate processor that manages the server even when the main system is off.
- **Out-of-band network** - a separate network for management traffic, which still works when the main network does not.
- **Redfish** - an HTTPS and JSON standard for managing servers, the modern replacement for much of IPMI.

**[📖 DGX H100 BMC guide](https://docs.nvidia.com/dgx/dgxh100-user-guide/bmc.html)** - connecting, configuring and securing the BMC

## TPM and drive encryption

The **TPM** (Trusted Platform Module) is a chip that stores keys and measurements of the boot process. On a DGX it can hold the keys for self-encrypting drives.

1. Open BIOS setup, then Advanced, then Trusted Computing.
2. Set Security Device Support to Enabled, save and exit.
3. If a prompt asks you to confirm the change on the next boot, accept it.
4. Install `nv-disk-encrypt` and `tpm2-tools`, reboot, and initialise encryption with the keys stored in the TPM.

Some drives need one more setting. By default the BIOS sends a Block SID request, which stops software from taking ownership of the drive. The "Disable Block Sid" option turns this off, for one reboot only.

Keep the vault password somewhere safe. If the TPM is cleared or replaced, its keys are gone. NVIDIA's replacement procedure therefore disables encryption first and initialises it again afterwards.

- **TPM** - Trusted Platform Module, a chip that protects keys and records what was loaded at boot.
- **Self-encrypting drive** - a drive that encrypts its own contents in hardware and unlocks with an authentication key.

**[📖 Managing self-encrypting drives](https://docs.nvidia.com/dgx/dgx-os-7-user-guide/managing-seds.html)** - TPM, Block SID and `nv-disk-encrypt`

## Installing the operating system

New DGX systems arrive with DGX OS installed. The first boot runs a wizard for language, the administrator account and the network. DGX OS 7 is based on Ubuntu 24.04.

Reimage only when there is a reason: a corrupted system, replaced OS drives, an encrypted root filesystem, or a need for an exact version. **Reimaging erases the OS drives, including `/home`.** The data array in `/raid` can be preserved if you choose that option. Check the ISO's checksum before you use it, then install through the BMC's virtual media or from a USB drive.

There are two other routes. You can install plain Ubuntu and add NVIDIA's DGX software packages. In a cluster you usually do neither by hand: BCM puts an image on every node, as described in [Base Command Manager](../../ai-operations-professional/notes/06-base-command-manager.md).

**[📖 Reimaging a DGX system](https://docs.nvidia.com/dgx/dgx-os-7-user-guide/)** - DGX OS 7 user guide

## Updating firmware

A server has many firmware images: BMC, BIOS, GPUs, NVSwitch, PCIe switches, power supplies and network cards. Mixed versions cause faults that come and go, so aim for one version set across all machines of a type.

For a DGX H100, NVIDIA's order is:

1. Stop all GPU work, including monitoring tools such as `nvidia-smi` and DCGM.
2. Record what is installed.
3. Update the BMC first and reset it.
4. Update the motherboard tray, then the GPU tray.
5. Power-cycle the system. A warm reboot does not load all of the new firmware.
6. Record versions again and compare.

```bash
nvfwupd --target ip=<bmc-ip> user=<user> password=<password> \
        show_version -p <firmware-package>       # installed versions against the package
sudo ipmitool mc reset cold                      # restart the BMC after its update
sudo ipmitool chassis power cycle                # load the new tray firmware
```

HGX boards, the GPU baseboards inside other vendors' servers, follow the same idea. The server maker supplies the package and the supported order, so use theirs.

Then look for faults before you hand the machine on: `nvidia-smi` should list every GPU, `sudo nvsm show health` should report no failures, and `dcgmi diag -r 2` should pass.

- **nvfwupd** - NVIDIA's command-line tool that compares and updates server firmware through the BMC.
- **HGX** - NVIDIA's GPU baseboard with NVLink and NVSwitch, which server makers build into their own systems.
- **Cold reset** - a full restart of a controller or power cycle of a server, needed before some new firmware takes effect.

**[📖 DGX H100 firmware update guide](https://docs.nvidia.com/dgx/dgxh100-fw-update-guide/sequence.html)** - the update order and commands

## Installing servers and GPUs, and checking the result

Hardware work has a few rules that apply everywhere:

- Lift with the right equipment. A DGX H100 weighs well over 100 kg, so plan for a server lift.
- Power off and unplug before opening a machine, unless the part is designed for hot swap. Wear an antistatic strap.
- Spread power supplies over separate feeds, so losing one feed does not stop the server.
- For a PCIe GPU, use a full x16 slot, connect the power cable the vendor lists, and check that airflow suits a passively cooled card.
- GPUs on an SXM or HGX board are not user-replaceable on a DGX. NVIDIA or the server maker does that work.

Then compare the machine with its order:

```bash
nvidia-smi -L                                   # every GPU, by model and UUID
nvidia-smi --query-gpu=index,pcie.link.gen.current,pcie.link.width.current --format=csv
nvidia-smi topo -m                              # NVLink and PCIe paths
nvidia-smi nvlink --status                      # state of each NVLink
lspci | grep -i nvidia
sudo nvsm show health
```

The PCIe generation can drop while a GPU is idle, so read it under load. A narrower width than expected, such as x8 instead of x16, usually means a badly seated card or a bad riser.

**Power and cooling.** Watch the machine under load, not at idle. `nvidia-smi -q -d POWER,TEMPERATURE,PERFORMANCE` shows draw, temperature and the reason clocks were lowered. `sudo ipmitool sdr` shows fans, inlet temperature and power supplies. Compare inlet temperatures across the rack. One hot server suggests blocked airflow, and a whole hot row suggests a room problem.

## Cables and transceivers

| Type | What it is | Reach | Notes |
|---|---|---|---|
| DAC | Passive copper | Very short, up to 2 m at HDR | No power, lowest cost and latency |
| ACC | Copper with a signal booster in the plug | Up to 4 m at HDR | Uses a few watts |
| AOC | Fibre with optics fixed to both ends | Up to 150 m at HDR | One sealed part, so a fault means replacing all of it |
| Transceivers and fibre | Separate optical modules and a fibre cable | 50 m multi-mode, 100 m or more single-mode at NDR | Each part can be replaced alone |

Reach shrinks as speed grows, so check the table for your generation.

At NDR (400 Gb/s) the details matter more:

- A Quantum-2 QM9700 switch has 32 OSFP cages and 64 ports. Each twin-port cage carries two 400 Gb/s ports.
- Switch modules have a finned top. Adapter modules are flat. They do not fit in each other's place.
- Single-mode and multi-mode parts cannot be mixed on one link.
- Newer angled fibre connectors (APC) do not work with older flat ones (UPC).
- Clean the fibre end every time you plug it in. A single-mode core is 9 micrometres wide, so a speck of dust can block it.
- Respect the minimum bend radius. A sharp bend raises errors without breaking the link.

- **DAC** - direct attach copper, a passive cable for very short links that needs no power.
- **AOC** - active optical cable, fibre with the optics permanently fixed at both ends.
- **Transceiver** - a pluggable module that turns electrical signals into light and back.

**[📖 Cabling data centers design guide](https://docs.nvidia.com/dgx-superpod/design-guide-cabling-data-centers/latest/)** - cable types, NDR parts, cleaning and labelling

## Configuring BlueField

A BlueField-3 card is a network adapter with its own Arm processor and operating system. Its mode decides who is in charge.

| Mode | Arm cores | Who controls the network | Default on |
|---|---|---|---|
| DPU mode | Active | The card's own system | BlueField DPUs |
| Zero-trust mode | Active | The card, and the host is restricted | Nothing |
| NIC mode | Inactive on BlueField-3 | The host, as with a normal ConnectX card | BlueField SuperNICs |

```bash
# Which mode is it in?
sudo mlxconfig -d /dev/mst/<device> q INTERNAL_CPU_OFFLOAD_ENGINE
# 0 (enabled) is DPU mode, 1 (disabled) is NIC mode
sudo mlxconfig -d /dev/mst/<device> s INTERNAL_CPU_OFFLOAD_ENGINE=1
```

The change needs a reset, and NVIDIA recommends a power cycle. In DPU mode with InfiniBand, subnet tools run on the card's Arm side, not on the host.

To install or upgrade the card, update DOCA on the host first, then send the **BF-Bundle** to the card. The bundle replaces the card's whole boot partition and updates its firmware, so save any configuration you need.

```bash
ls /dev | grep rshim                                     # the host's channel to each card
sudo doca-installer -b <bf-bundle.bfb> -r rshim0         # install on one card
sudo doca-installer --show-doca-info -r rshim0           # read back installed versions
```

If you only need package updates and want to keep the card's files, use `apt` on the card instead.

- **DPU mode** - the BlueField mode in which the card's Arm system owns the network path and the host goes through it.
- **NIC mode** - the BlueField mode in which the card acts as an ordinary network adapter and its Arm cores are not used.
- **BFB** - BlueField bootstream, the image file that installs an operating system and firmware on a BlueField card.
- **RShim** - the management channel a host uses to reach a BlueField card, shown as `/dev/rshim0` and so on.

**[📖 BlueField modes of operation](https://networking-docs.nvidia.com/doca/archive/3-6-1/bluefield-modes-of-operation)** and **[📖 BF-Bundle installation](https://networking-docs.nvidia.com/doca/archive/3-6-1/bf-bundle-installation-and-upgrade)** - DOCA 3.6.1

## Setting up third-party storage

The storage vendor brings up its own system. You connect the cluster to it:

1. Confirm that the vendor and version are on NVIDIA's certified list for your platform.
2. Put storage traffic on its own network, and use the same MTU on servers, switches and storage. A mismatch often shows up as small files working and large ones hanging.
3. Install the client, and match its version to the kernel in the node image.
4. Mount it the same way on every node, from the image or category rather than by hand.
5. Give the scheduler and users the right permissions, and set quotas.
6. Measure one node, then many, as in [Cluster Testing](07-cluster-testing.md#testing-storage).

If you plan to use GPUDirect Storage, check that both the filesystem and the network path support it. Otherwise data still passes through CPU memory and nothing warns you.

## Installing the NGC CLI

The **NGC CLI** downloads models, resources and container details from NVIDIA's catalog.

1. Get the installer for your platform from NVIDIA's NGC setup page, and check the published checksum.
2. Put `ngc` on the path for all users, ideally in the node image.
3. Run `ngc config set` and give it your API key and organization.
4. Test it with `ngc registry image list`.

```bash
ngc config set                                   # asks for key, org, team and format
ngc registry resource download-version "nvidia/doca/doca_firefly:1.7.7"
docker login nvcr.io                             # the user name is the literal text $oauthtoken
```

Do not save a personal key into a shared image. Everyone who boots the image could read it.

- **NGC CLI** - the `ngc` command, which manages and downloads content from NVIDIA's catalog using an API key.

**[📖 Getting started with the NGC CLI](https://docs.ngc.nvidia.com/cli/cmd.html)** - configuration and commands

## Check yourself against the objectives

You should be able to put the nine deployment steps in order and say what is checked after each; set a static BMC address; enable the TPM and explain what is lost if it is cleared; give the firmware order and say why a power cycle is needed; choose between DAC, ACC, AOC and transceivers for a distance; switch a BlueField-3 between DPU and NIC mode; and configure the NGC CLI without leaking a key.
