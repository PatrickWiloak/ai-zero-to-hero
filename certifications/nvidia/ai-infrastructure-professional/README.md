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

The exam is about bringing up, installing, testing and fixing physical NVIDIA systems. This guide's five notes cover DGX hardware, cluster design, Kubernetes, Slurm and tuning, which is useful background but not the bulk of the blueprint. Many hands-on objectives have no page here yet and are marked so; for those, work from NVIDIA's DGX, Base Command Manager (BCM) and HGX documentation.

### 1. System and Server Bring-Up (31%)

| Objective | Where to study it |
|-----------|-------------------|
| Describe the sequence of events for deployment and validation. | Not yet covered in this guide |
| Describe network topologies for AI factories. | "Network Topologies" in [02-gpu-clusters.md](notes/02-gpu-clusters.md); "Rail-optimized topologies" in [NCP-AIN data center design](../ai-networking-professional/notes/01-ai-data-center-design.md) |
| Perform initial configuration of BMC, OOB, and TPM. | What the out-of-band network is for, in [NCP-AIN data center design](../ai-networking-professional/notes/01-ai-data-center-design.md). The configuration steps are not yet covered in this guide |
| Perform firmware upgrades (including on NVIDIA HGX systems) and fault detection. | "Firmware Updates" in [NCP-AIO fleet management](../ai-operations-professional/notes/04-fleet-management.md) (planning, not HGX steps); fault detection with DCGM in [05-performance-tuning.md](notes/05-performance-tuning.md) |
| Validate power and cooling parameters. | "Power" and "Cooling" in [02-gpu-clusters.md](notes/02-gpu-clusters.md) (concepts only) |
| Install GPU-based servers (SMI). | `nvidia-smi` in [05-performance-tuning.md](notes/05-performance-tuning.md). Server installation is not yet covered in this guide |
| Validate installed hardware. | DCGM and `nvidia-smi` in [05-performance-tuning.md](notes/05-performance-tuning.md); "Diagnostic Levels" in [NCA-AIIO GPU fundamentals](../ai-infrastructure-operations-associate/notes/01-gpu-fundamentals.md) |
| Describe and validate cable types and transceivers. | Not yet covered in this guide |
| Install physical GPUs. | Not yet covered in this guide |
| Validate hardware operation for workloads. | "Benchmarking" in [05-performance-tuning.md](notes/05-performance-tuning.md) |
| Configure initial parameters for third-party storage. | "Storage Architecture" in [02-gpu-clusters.md](notes/02-gpu-clusters.md) (choosing storage, not configuring it) |

### 2. Physical Layer Management (5%)

| Objective | Where to study it |
|-----------|-------------------|
| Configure and manage a BlueField network platform. | What the BlueField-3 DPU does, in [NCP-AIN data center design](../ai-networking-professional/notes/01-ai-data-center-design.md); installing DOCA in [NCP-AIN Spectrum networking](../ai-networking-professional/notes/02-spectrum-networking.md). Managing BlueField is not yet covered in this guide |
| Configure MIG (AI and HPC). | "Multi-Instance GPU (MIG)" in [01-dgx-systems.md](notes/01-dgx-systems.md); "MIG-Backed Scheduling" in [03-kubernetes-gpu-operator.md](notes/03-kubernetes-gpu-operator.md) |

### 3. Control Plane Installation and Configuration (19%)

| Objective | Where to study it |
|-----------|-------------------|
| Install BCM, configure, and verify HA. | "Base Command Manager" in [01-dgx-systems.md](notes/01-dgx-systems.md) lists features only. Installation and high availability are not yet covered in this guide |
| Install the OS. | "DGX OS" in [01-dgx-systems.md](notes/01-dgx-systems.md) says what it contains. Installation is not yet covered in this guide |
| Install the cluster (configure category, configure interfaces, install Slurm/Enroot/Pyxis). | Using and configuring Slurm in [04-job-scheduling.md](notes/04-job-scheduling.md). BCM categories, Enroot and Pyxis are not yet covered in this guide |
| Install/update/remove NVIDIA GPU and DOCA drivers. | "Driver Management" in [03-kubernetes-gpu-operator.md](notes/03-kubernetes-gpu-operator.md); "NVIDIA Driver Management" in [NCP-AIO fleet management](../ai-operations-professional/notes/04-fleet-management.md); "Install NVIDIA DOCA" in [NCP-AIN Spectrum networking](../ai-networking-professional/notes/02-spectrum-networking.md) |
| Install the NVIDIA Container Toolkit. | "NVIDIA Container Toolkit" in [NCA-AIIO container management](../ai-infrastructure-operations-associate/notes/02-container-management.md) |
| Demonstrate how to use NVIDIA GPUs with Docker. | "Docker with GPU" in [NCA-AIIO container management](../ai-infrastructure-operations-associate/notes/02-container-management.md) |
| Install the NGC CLI on hosts. | What NGC is, in [NCA-AIIO container management](../ai-infrastructure-operations-associate/notes/02-container-management.md). Installing the CLI is not yet covered in this guide |

### 4. Cluster Test and Verification (33%)

| Objective | Where to study it |
|-----------|-------------------|
| Perform a single-node stress test. | DCGM diagnostic levels in [NCA-AIIO GPU fundamentals](../ai-infrastructure-operations-associate/notes/01-gpu-fundamentals.md) |
| Execute HPL (High-Performance Linpack). | Not yet covered in this guide |
| Perform single-node NCCL (including verifying NVLink Switch). | "NCCL Tuning" and `nccl-tests` in [05-performance-tuning.md](notes/05-performance-tuning.md); NVLink and NVSwitch in [01-dgx-systems.md](notes/01-dgx-systems.md). Verifying NVLink Switch is not yet covered in this guide |
| Validate cables by verifying signal quality. | Per-port link information with `iblinkinfo` in [NCP-AIN troubleshooting tools](../ai-networking-professional/notes/05-troubleshooting-tools.md). Signal quality itself is not yet covered in this guide |
| Confirm cabling is correct. | Fabric discovery with `ibnodes` and `iblinkinfo` in [NCP-AIN troubleshooting tools](../ai-networking-professional/notes/05-troubleshooting-tools.md) |
| Confirm FW/SW on switches. | Not yet covered in this guide |
| Confirm FW/SW on BlueField-3. | Not yet covered in this guide |
| Confirm FW on transceivers. | Not yet covered in this guide |
| Run ClusterKit to perform a multifaceted node assessment. | Not yet covered in this guide |
| Run NCCL to verify E/W fabric bandwidth. | `nccl-tests` and "Network Diagnostics" in [05-performance-tuning.md](notes/05-performance-tuning.md) |
| Perform NCCL burn-in. | Not yet covered in this guide |
| Perform HPL burn-in. | Not yet covered in this guide |
| Perform NeMo burn-in. | Not yet covered in this guide |
| Test storage. | FIO and IOR are named under "Benchmarking" in [05-performance-tuning.md](notes/05-performance-tuning.md). Running them is not yet covered in this guide |

### 5. Troubleshooting and Optimization (12%)

| Objective | Where to study it |
|-----------|-------------------|
| Identify and troubleshoot hardware faults (e.g., GPU/fan/network card). | "GPU Failure Modes" in [NCP-AIO incident response](../ai-operations-professional/notes/05-incident-response.md); [NCA-AIIO troubleshooting](../ai-infrastructure-operations-associate/notes/04-troubleshooting.md) |
| Identify faulty cards/GPUs/power supplies. | "Key Xid Error Codes" in [NCP-AIO incident response](../ai-operations-professional/notes/05-incident-response.md). Cards and power supplies are not yet covered in this guide |
| Replace faulty cards/GPUs/power supplies. | Not yet covered in this guide |
| Execute performance optimization for AMD and Intel servers. | Not yet covered in this guide |
| Storage optimization. | "Storage I/O Tuning" in [05-performance-tuning.md](notes/05-performance-tuning.md) |

## Key Study Areas

### NVIDIA DGX Platform
- **DGX H100** - 8x H100 GPUs with NVSwitch interconnect
- **DGX SuperPOD** - Large-scale GPU cluster reference architecture
- **DGX Cloud** - Cloud-hosted DGX infrastructure
- **Base Command** - Job management and orchestration platform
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
