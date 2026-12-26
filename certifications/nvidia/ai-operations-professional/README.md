# NVIDIA Certified Professional - AI Operations (NCP-AIO)

## Exam Overview

The NVIDIA Certified Professional - AI Operations certification validates the ability to monitor, troubleshoot and optimize NVIDIA AI infrastructure: installing and administering clusters with Base Command Manager, Slurm and Kubernetes, managing workloads, and fixing problems. Half the score is a hands-on lab.

- **Exam Code:** NCP-AIO
- **Exam Duration:** 120 minutes
- **Number of Questions:** 30 multiple-choice questions plus 3 hands-on lab problems
- **Exam Format:** Multiple choice and a hands-on lab on live clusters
- **Cost:** $500 USD
- **Validity:** 2 years
- **Prerequisites:** Two to three years of operational experience in a data center with NVIDIA hardware solutions

## Exam Blueprint

From NVIDIA's [official exam page](https://www.nvidia.com/en-us/learn/certification/ai-operations-professional/) (read 2026-12-26). Four areas, in NVIDIA's order. The page does not show a passing score.

| # | Area | Weight |
|---|------|-------:|
| 1 | Install and Deploy | 31% |
| 2 | Administration | 23% |
| 3 | Workload Management | 23% |
| 4 | Troubleshooting and Optimization | 23% |

**The hands-on lab is half the score.** NVIDIA's page says each section (multiple choice and lab) is worth 50% of the overall score, and both fit inside the 120 minutes. You should be comfortable at a Linux command line on live clusters running Slurm, Kubernetes and Base Command Manager (BCM).

This guide's five notes cover model operations: MLOps, model serving, DCGM monitoring, fleet management and incident response. The current exam is mostly about running the cluster itself, so much of these notes is background rather than exam content. MLOps pipelines, Triton, NIM and canary releases do not appear in NVIDIA's objective list. Objectives with no page here are marked; for those, work from NVIDIA's BCM, Run:ai, Fleet Command and DOCA documentation.

### 1. Install and Deploy (31%)

| Objective | Where to study it |
|-----------|-------------------|
| Install and configure BCM. | Not yet covered in this guide |
| Install and initialize Kubernetes on NVIDIA hosts using BCM. | The GPU Operator, once Kubernetes is running, in [NCP-AII Kubernetes and GPU Operator](../ai-infrastructure-professional/notes/03-kubernetes-gpu-operator.md). Installing Kubernetes with BCM is not yet covered in this guide |
| Deploy containers from NGC. | "NGC Container Registry" in [NCA-AIIO container management](../ai-infrastructure-operations-associate/notes/02-container-management.md) |
| Deploy cloud VMI containers. | Not yet covered in this guide |
| Understand storage requirements for AI data centers. | "Storage Architecture" in [NCP-AII GPU clusters](../ai-infrastructure-professional/notes/02-gpu-clusters.md) |
| Deploy DOCA services on DPU-Arm. | "Install NVIDIA DOCA" in [NCP-AIN Spectrum networking](../ai-networking-professional/notes/02-spectrum-networking.md) (background). Deploying services on the DPU is not yet covered in this guide |

### 2. Administration (23%)

| Objective | Where to study it |
|-----------|-------------------|
| Administer Fleet Command. | Not yet covered in this guide |
| Administer Slurm clusters. | "Slurm for GPU Clusters" and "Multi-Tenant GPU Management" in [NCP-AII job scheduling](../ai-infrastructure-professional/notes/04-job-scheduling.md) |
| Design data center architecture for AI workloads. | [NCP-AII GPU clusters](../ai-infrastructure-professional/notes/02-gpu-clusters.md); [NCP-AIN data center design](../ai-networking-professional/notes/01-ai-data-center-design.md) |
| Administer Run:ai. | Not yet covered in this guide |
| Configure MIG for AI and HPC. | "Multi-Instance GPU (MIG)" in [NCP-AII DGX systems](../ai-infrastructure-professional/notes/01-dgx-systems.md); "MIG Operations" in [NCA-AIIO Kubernetes operations](../ai-infrastructure-operations-associate/notes/03-kubernetes-ops.md) |

### 3. Workload Management (23%)

| Objective | Where to study it |
|-----------|-------------------|
| Administer Kubernetes clusters. | "Node Management" and "GPU Scheduling in Kubernetes" in [NCP-AII Kubernetes and GPU Operator](../ai-infrastructure-professional/notes/03-kubernetes-gpu-operator.md) |
| Use system management tools such as DCGM, NVSM, and nvidia-smi to troubleshoot issues. | DCGM in [03-gpu-monitoring-dcgm.md](notes/03-gpu-monitoring-dcgm.md); `nvidia-smi` and Xid codes in [05-incident-response.md](notes/05-incident-response.md). NVSM is not yet covered in this guide |
| Administer BCM and cluster provisioning. | Not yet covered in this guide |

### 4. Troubleshooting and Optimization (23%)

| Objective | Where to study it |
|-----------|-------------------|
| Troubleshoot Docker. | "Container GPU Access Failure" in [NCA-AIIO troubleshooting](../ai-infrastructure-operations-associate/notes/04-troubleshooting.md) |
| Troubleshoot the fabric manager service for NVLink and NVSwitch systems. | "NVLink Errors" under "GPU Failure Modes" in [05-incident-response.md](notes/05-incident-response.md). The fabric manager service is not yet covered in this guide |
| Troubleshoot Base Command Manager. | Not yet covered in this guide |
| Troubleshoot Magnum IO components. | GPUDirect and NCCL, which are Magnum IO parts, in [NCP-AII GPU clusters](../ai-infrastructure-professional/notes/02-gpu-clusters.md) and [NCP-AII performance tuning](../ai-infrastructure-professional/notes/05-performance-tuning.md) |
| Troubleshoot storage performance. | "I/O Bottleneck Detection" in [NCP-AII performance tuning](../ai-infrastructure-professional/notes/05-performance-tuning.md) |

## Key Study Areas

### NVIDIA Operations Stack
- **DCGM** - Data Center GPU Manager for monitoring
- **Triton Inference Server** - Model serving platform
- **NIM** - Optimized inference microservices
- **Base Command Manager** - Enterprise cluster management
- **GPU Operator** - Kubernetes GPU lifecycle management

### MLOps Practices
- **Experiment tracking** - MLflow, Weights & Biases integration
- **Model registry** - Versioned model artifact management
- **Pipeline orchestration** - Automated training and deployment
- **Feature stores** - Consistent feature serving
- **Monitoring** - Model performance and data drift detection

## Quick Links
- **[NVIDIA Certification Program](https://www.nvidia.com/en-us/learn/certification/)** - Registration
- **[DCGM Documentation](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)** - GPU monitoring
- **[Triton Inference Server](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/index.html)** - Model serving
- **[NIM Documentation](https://docs.nvidia.com/nim/large-language-models/latest/getting-started.html)** - Inference microservices
- **[GPU Operator](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html)** - Kubernetes GPU management

## Career Benefits

### Job Opportunities
- MLOps Engineer
- AI Platform Operations Engineer
- GPU Fleet Manager
- AI Reliability Engineer
- ML Infrastructure Engineer
