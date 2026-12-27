# Why AI Grew, On-Prem or Cloud, DPUs and Virtual GPUs

**Last reviewed:** 2026-12-26

Four objectives of this exam are about explaining choices rather than running commands. This page takes them one at a time.

## Why AI improved and spread so quickly

Four things came together. None would have been enough alone.

| Factor | What changed |
|---|---|
| Data | The web, phones and sensors produced huge amounts of text, images and logs, and storage became cheap |
| Compute | GPUs run the matrix arithmetic of neural networks in parallel. Clusters now link thousands of them |
| Algorithms | Deep networks from 2012, and the transformer from 2017, kept improving as data and compute grew |
| Software and access | Open frameworks, pretrained models, and cloud services removed the need to start from zero |

Adoption followed for its own reasons. A chat window needs no training to use. An API lets a small team add AI in days. Pretrained models can be adapted with little data. The benefits are also easy to see in tasks like search, support and coding.

What slows adoption is mostly not the model: poor data, privacy and legal rules, cost, missing skills, and results that are hard to check.

If a question describes a cause, match it to a row. "The same method started working when trained on far more images" is data. "Training that took months now takes days" is compute.

- **Transformer** - the neural network design from 2017 that processes a whole sequence in parallel; most large language models use it.
- **Pretrained model** - a model already trained on broad data, which others can use as it is or adapt with a small dataset.

## On-prem or cloud

| | On-prem | Cloud |
|---|---|---|
| Cost | High at the start, lower per hour if kept busy | Little at the start, pay per hour |
| Time to start | Weeks or months for hardware, power and cooling | Minutes, if there is capacity |
| Scaling | Limited by what you bought | Up and down on demand, within quotas |
| Data | Stays in your building | Stays in the regions you choose, under a shared-responsibility model |
| Skills | You run facilities, hardware and software | The provider runs the facility and hardware |
| Newest GPUs | Needs a new purchase | Rent them, though popular types can be scarce |
| Hidden costs | Power, cooling, staff, spares, idle time | Data transfer out, storage, forgotten instances |

**Use decides the cost.** Suppose a server costs $300,000 and runs for four years, with $60,000 a year for power, space and staff. That is $540,000, or about $15.40 for each hour of the four years. If the same capacity rents for $40 an hour, the server is cheaper once it is busy more than about 39% of the time. These are invented prices, so use real quotes for a real choice.

```
$540,000 / (4 years x 8,760 hours) = $15.41 per hour
$15.41 / $40 = 39%
```

- Choose on-prem for steady, heavy use, strict data rules, or data that is too large to move.
- Choose cloud for experiments, short peaks, or a quick start.
- Choose **hybrid** for a steady base on your own systems and peaks in the cloud. It adds work: two environments, two security models, and data to keep in step.

- **Hybrid cloud** - running some workloads on your own systems and some in the cloud, often a steady base on-prem and peaks in the cloud.
- **Egress cost** - what a cloud provider charges to move data out of its network; it can be large for datasets and checkpoints.
- **Utilization** - the share of time that hardware does useful work; it largely decides whether owning is cheaper than renting.

## What a DPU is for

A **DPU** (data processing unit) is a network card with its own processors, memory and operating system. NVIDIA's is BlueField. The usual summary is: the CPU runs applications, the GPU runs parallel arithmetic, and the DPU runs the data center's own work.

| Benefit | Example |
|---|---|
| Offload | Virtual networking, encryption and storage protocols run on the card, so CPU cores go back to applications |
| Acceleration | Dedicated hardware handles packets and encryption at line speed |
| Isolation | Security and network rules run outside the host. An attacker who takes over the host's system does not automatically control them |
| Bare-metal cloud | A provider can give a customer a whole server and still control its network from the card |

A DPU does not make a model's arithmetic faster. It helps when infrastructure work takes CPU time, or when tenants must be kept apart. NVIDIA also sells BlueField as a **SuperNIC**, which is tuned for fast GPU-to-GPU networking rather than for running infrastructure services.

- **DPU** - data processing unit, a programmable network card that runs networking, storage and security work away from the host's CPU.
- **SuperNIC** - a network adapter tuned for traffic between GPUs in an AI cluster.

**[📖 BlueField modes of operation](https://networking-docs.nvidia.com/doca/archive/3-6-1/bluefield-modes-of-operation)** - how the card and the host share control

## Virtual machines and GPUs

A virtual machine (VM) can use a GPU in several ways:

| Method | How it works | Good for |
|---|---|---|
| Pass-through | One VM gets a whole physical GPU | Training, highest performance |
| Time-sliced vGPU | Several VMs share a GPU. Each has its own fixed memory and takes turns on the compute | Virtual desktops, light inference, development |
| MIG-backed vGPU | Each VM gets a hardware slice of the GPU | Steady performance and stronger isolation |
| Multi-vGPU | One VM gets several vGPUs | Larger jobs that still need a VM |

**NVIDIA vGPU** needs a supported GPU, a supported hypervisor, the vGPU manager on the host, a driver in each VM, and a licence.

With time slicing, a scheduler divides the compute:

| Scheduler | Behaviour | Trade-off |
|---|---|---|
| Best effort (default) | Whoever has work gets time | Best use of the GPU, but neighbours affect each other |
| Equal share | Each running vGPU gets 1/N of the time | Fair, but the share changes when a VM starts or stops |
| Fixed share | Each vGPU gets the same share always | Predictable, but unused shares are wasted |

Before you virtualize, ask:

1. **Performance.** Is a small overhead acceptable? Large multi-node training often runs on bare metal or in containers.
2. **Isolation.** Do tenants trust each other? If not, prefer MIG or whole GPUs over time slicing.
3. **Memory.** GPU memory is not shared out on demand. A VM that needs more than its profile will fail.
4. **Operations.** Do you need live migration or snapshots? Hosts must have matching GPUs and compatible versions.
5. **Cost.** Licences, against the GPUs you save by sharing.
6. **Do you need a VM at all?** Containers share one kernel, start faster and are often enough inside one organization.

- **vGPU** - NVIDIA software that lets several virtual machines share one physical GPU, each with its own fixed part of the memory.
- **GPU pass-through** - giving a virtual machine direct use of a whole physical GPU.
- **MIG-backed vGPU** - a virtual GPU that runs on a hardware-separated slice, so other tenants cannot take its compute.

**[📖 NVIDIA vGPU features](https://docs.nvidia.com/vgpu/support/knowledge-base/vgpu-features)** - schedulers, live migration and multi-vGPU

## Check yourself against the objectives

You should be able to name four causes of AI's recent progress; work out when owning beats renting from a few prices; give three benefits of a DPU and one thing it does not do; and choose between pass-through, time-sliced vGPU, MIG-backed vGPU and containers for a given case.
