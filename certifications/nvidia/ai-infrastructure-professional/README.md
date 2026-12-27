# NVIDIA Certified Professional - AI Infrastructure (NCP-AII)

## Exam Overview

The NVIDIA Certified Professional - AI Infrastructure certification validates the ability to deploy, configure and validate NVIDIA AI infrastructure: bringing up servers, managing the physical layer, installing the control plane, testing the cluster, and troubleshooting it.

- **Exam Code:** NCP-AII
- **Exam Duration:** 120 minutes
- **Number of Questions:** 70-75 questions
- **Exam Format:** Multiple choice
- **Cost:** $400 USD
- **Validity:** 2 years
- **Prerequisites:** 2-3 years of hands-on experience deploying, configuring, and validating GPU-based servers and AI clusters (recommended)

## Exam Blueprint

From NVIDIA's [official exam page](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-professional/) (read 2026-12-26). Five areas, in NVIDIA's order. The page does not show a passing score.

| # | Area | Weight |
|---|------|-------:|
| 1 | System and Server Bring-Up | 31% |
| 2 | Physical Layer Management | 5% |
| 3 | Control Plane Installation and Configuration | 19% |
| 4 | Cluster Test and Verification | 33% |
| 5 | Troubleshooting and Optimization | 12% |

The exam is about bringing up, installing, testing and fixing physical NVIDIA systems. Start with [06-server-bring-up.md](notes/06-server-bring-up.md) and [07-cluster-testing.md](notes/07-cluster-testing.md): they cover the two largest areas, 64% of the exam between them. Base Command Manager (BCM) is in [NCP-AIO Base Command Manager](../ai-operations-professional/notes/06-base-command-manager.md). The first five notes cover DGX hardware, cluster design, Kubernetes, Slurm and tuning, which are useful background. The new pages come from NVIDIA's documentation and were not tested on hardware, so get hands-on time if you can.

### 1. System and Server Bring-Up (31%)

| Objective | Where to study it |
|-----------|-------------------|
| Describe the sequence of events for deployment and validation. | "The deployment sequence" in [06-server-bring-up.md](notes/06-server-bring-up.md) |
| Describe network topologies for AI factories. | "Network Topologies" in [02-gpu-clusters.md](notes/02-gpu-clusters.md); "Rail-optimized topologies" in [NCP-AIN data center design](../ai-networking-professional/notes/01-ai-data-center-design.md) |
| Perform initial configuration of BMC, OOB, and TPM. | "BMC and the out-of-band network" and "TPM and drive encryption" in [06-server-bring-up.md](notes/06-server-bring-up.md) |
| Perform firmware upgrades (including on NVIDIA HGX systems) and fault detection. | "Updating firmware" in [06-server-bring-up.md](notes/06-server-bring-up.md); planning updates across many nodes in "Firmware Updates" in [NCP-AIO fleet management](../ai-operations-professional/notes/04-fleet-management.md) |
| Validate power and cooling parameters. | "Installing servers and GPUs, and checking the result" in [06-server-bring-up.md](notes/06-server-bring-up.md); concepts under "Power" and "Cooling" in [02-gpu-clusters.md](notes/02-gpu-clusters.md) |
| Install GPU-based servers (SMI). | "Installing servers and GPUs, and checking the result" in [06-server-bring-up.md](notes/06-server-bring-up.md); `nvidia-smi` in [05-performance-tuning.md](notes/05-performance-tuning.md) |
| Validate installed hardware. | "Installing servers and GPUs, and checking the result" in [06-server-bring-up.md](notes/06-server-bring-up.md); "Stress testing one node" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Describe and validate cable types and transceivers. | "Cables and transceivers" in [06-server-bring-up.md](notes/06-server-bring-up.md); "Checking cables and signal quality" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Install physical GPUs. | "Installing servers and GPUs, and checking the result" in [06-server-bring-up.md](notes/06-server-bring-up.md) |
| Validate hardware operation for workloads. | "Which test answers which question" in [07-cluster-testing.md](notes/07-cluster-testing.md); "Benchmarking" in [05-performance-tuning.md](notes/05-performance-tuning.md) |
| Configure initial parameters for third-party storage. | "Setting up third-party storage" in [06-server-bring-up.md](notes/06-server-bring-up.md); choosing storage in "Storage Architecture" in [02-gpu-clusters.md](notes/02-gpu-clusters.md) |

### 2. Physical Layer Management (5%)

| Objective | Where to study it |
|-----------|-------------------|
| Configure and manage a BlueField network platform. | "Configuring BlueField" in [06-server-bring-up.md](notes/06-server-bring-up.md); running services on it in "Deploying DOCA services on a DPU" in [NCP-AIO cluster services](../ai-operations-professional/notes/07-cluster-services.md) |
| Configure MIG (AI and HPC). | "Multi-Instance GPU (MIG)" in [01-dgx-systems.md](notes/01-dgx-systems.md); "MIG-Backed Scheduling" in [03-kubernetes-gpu-operator.md](notes/03-kubernetes-gpu-operator.md) |

### 3. Control Plane Installation and Configuration (19%)

| Objective | Where to study it |
|-----------|-------------------|
| Install BCM, configure, and verify HA. | "Installing the head node" and "Head node high availability" in [NCP-AIO Base Command Manager](../ai-operations-professional/notes/06-base-command-manager.md) |
| Install the OS. | "Installing the operating system" in [06-server-bring-up.md](notes/06-server-bring-up.md); installing nodes over the network in "Adding compute nodes" in [NCP-AIO Base Command Manager](../ai-operations-professional/notes/06-base-command-manager.md) |
| Install the cluster (configure category, configure interfaces, install Slurm/Enroot/Pyxis). | "Categories and images" and "Slurm with Enroot and Pyxis" in [NCP-AIO Base Command Manager](../ai-operations-professional/notes/06-base-command-manager.md); using Slurm in [04-job-scheduling.md](notes/04-job-scheduling.md) |
| Install/update/remove NVIDIA GPU and DOCA drivers. | "Driver Management" in [03-kubernetes-gpu-operator.md](notes/03-kubernetes-gpu-operator.md); "NVIDIA Driver Management" in [NCP-AIO fleet management](../ai-operations-professional/notes/04-fleet-management.md); "Install NVIDIA DOCA" in [NCP-AIN Spectrum networking](../ai-networking-professional/notes/02-spectrum-networking.md) |
| Install the NVIDIA Container Toolkit. | "NVIDIA Container Toolkit" in [NCA-AIIO container management](../ai-infrastructure-operations-associate/notes/02-container-management.md) |
| Demonstrate how to use NVIDIA GPUs with Docker. | "Docker with GPU" in [NCA-AIIO container management](../ai-infrastructure-operations-associate/notes/02-container-management.md) |
| Install the NGC CLI on hosts. | "Installing the NGC CLI" in [06-server-bring-up.md](notes/06-server-bring-up.md) |

### 4. Cluster Test and Verification (33%)

| Objective | Where to study it |
|-----------|-------------------|
| Perform a single-node stress test. | "Stress testing one node" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Execute HPL (High-Performance Linpack). | "HPL" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Perform single-node NCCL (including verifying NVLink Switch). | "NCCL inside one node" in [07-cluster-testing.md](notes/07-cluster-testing.md); tuning in [05-performance-tuning.md](notes/05-performance-tuning.md) |
| Validate cables by verifying signal quality. | "Checking cables and signal quality" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Confirm cabling is correct. | "Checking cables and signal quality" in [07-cluster-testing.md](notes/07-cluster-testing.md); `ibnodes` and `iblinkinfo` in [NCP-AIN troubleshooting tools](../ai-networking-professional/notes/05-troubleshooting-tools.md) |
| Confirm FW/SW on switches. | "Confirming firmware everywhere" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Confirm FW/SW on BlueField-3. | "Confirming firmware everywhere" in [07-cluster-testing.md](notes/07-cluster-testing.md); "Configuring BlueField" in [06-server-bring-up.md](notes/06-server-bring-up.md) |
| Confirm FW on transceivers. | "Confirming firmware everywhere" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Run ClusterKit to perform a multifaceted node assessment. | Not yet covered in this guide: we found no public NVIDIA documentation for ClusterKit. See "ClusterKit" in [07-cluster-testing.md](notes/07-cluster-testing.md) for what to practise instead |
| Run NCCL to verify E/W fabric bandwidth. | "NCCL between nodes" in [07-cluster-testing.md](notes/07-cluster-testing.md); "Network Diagnostics" in [05-performance-tuning.md](notes/05-performance-tuning.md) |
| Perform NCCL burn-in. | "Burn-in" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Perform HPL burn-in. | "Burn-in" and "HPL" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Perform NeMo burn-in. | "Burn-in" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Test storage. | "Testing storage" in [07-cluster-testing.md](notes/07-cluster-testing.md) |

### 5. Troubleshooting and Optimization (12%)

| Objective | Where to study it |
|-----------|-------------------|
| Identify and troubleshoot hardware faults (e.g., GPU/fan/network card). | "Finding and replacing a faulty part" in [07-cluster-testing.md](notes/07-cluster-testing.md); "GPU Failure Modes" in [NCP-AIO incident response](../ai-operations-professional/notes/05-incident-response.md) |
| Identify faulty cards/GPUs/power supplies. | "Finding and replacing a faulty part" in [07-cluster-testing.md](notes/07-cluster-testing.md); "Key Xid Error Codes" in [NCP-AIO incident response](../ai-operations-professional/notes/05-incident-response.md) |
| Replace faulty cards/GPUs/power supplies. | "Finding and replacing a faulty part" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Execute performance optimization for AMD and Intel servers. | "Tuning AMD and Intel servers" in [07-cluster-testing.md](notes/07-cluster-testing.md) |
| Storage optimization. | "Storage I/O Tuning" in [05-performance-tuning.md](notes/05-performance-tuning.md) |

## Key Study Areas

### NVIDIA DGX Platform
- **DGX H100** - 8x H100 GPUs with NVSwitch interconnect
- **DGX SuperPOD** - Large-scale GPU cluster reference architecture
- **DGX Cloud** - Cloud-hosted DGX infrastructure
- **Base Command Manager** - Cluster provisioning, software images, monitoring and high availability
- **DGX OS** - Optimized Ubuntu-based operating system

### GPU Technologies
- **NVLink** - High-bandwidth GPU-to-GPU interconnect
- **NVSwitch** - Full-bandwidth GPU switching fabric
- **MIG** - Multi-Instance GPU for workload partitioning
- **CUDA** - GPU programming model and runtime
- **TensorRT** - Inference optimization engine

### Infrastructure Software
- **NVIDIA GPU Operator** - Kubernetes GPU management
- **NVIDIA Container Toolkit** - GPU-accelerated containers
- **DCGM** - Data Center GPU Manager for monitoring
- **Nsight Systems** - Performance profiling tool
- **NCCL** - NVIDIA Collective Communications Library

## Hands-On Skills Required

### Cluster Management
- **Deploying** DGX systems and GPU nodes
- **Configuring** InfiniBand networking for GPU clusters
- **Managing** GPU resources with Kubernetes and Slurm
- **Monitoring** GPU health and utilization with DCGM

### Performance Optimization
- **Profiling** GPU workloads with Nsight Systems
- **Tuning** multi-GPU training configurations
- **Optimizing** network and storage for AI pipelines
- **Benchmarking** cluster performance

### Operations
- **Automating** GPU node provisioning
- **Implementing** multi-tenant resource policies
- **Troubleshooting** GPU hardware and software issues
- **Planning** capacity for growing AI workloads

## Study Tips

1. **Hands-On Practice:** Work with GPU Operator, DCGM, and MIG if possible
2. **DGX Architecture:** Understand the full DGX hardware stack deeply
3. **Testing:** Practise NCCL, HPL and burn-in tests; Cluster Test and Verification is the largest area (33%)
4. **Bring-Up:** Learn the server install and validation sequence; System and Server Bring-Up is 31% of the exam
5. **Performance Profiling:** Know DCGM metrics and Nsight tools
6. **Scale Thinking:** Always consider multi-node, multi-GPU scenarios
7. **Documentation:** Study NVIDIA docs thoroughly
8. **Stay Current:** Follow NVIDIA data center product updates

## Quick Links
- **[NVIDIA Certification Program](https://www.nvidia.com/en-us/learn/certification/)** - Registration and exam details
- **[NVIDIA Deep Learning Institute](https://www.nvidia.com/en-us/training/)** - Official training courses
- **[DGX Documentation](https://docs.nvidia.com/dgx/)** - DGX system guides
- **[GPU Operator Documentation](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html)** - Kubernetes GPU management
- **[DCGM Documentation](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)** - GPU monitoring and management
- **[NCCL Documentation](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/index.html)** - Collective communications

## Exam Registration

Register through:
- **The exam page linked under [Exam Blueprint](#exam-blueprint).** The exam is taken online with a remote proctor, and you need a Certiverse account to access it

## Career Benefits

### Job Opportunities
- AI Infrastructure Engineer
- GPU Cluster Administrator
- AI Platform Engineer
- Data Center Architect
- HPC Systems Engineer

### Professional Development
- Validates expertise in enterprise AI infrastructure
- Demonstrates proficiency with NVIDIA data center technologies
- Foundation for advanced AI systems management roles
- Industry recognition in GPU-accelerated computing
