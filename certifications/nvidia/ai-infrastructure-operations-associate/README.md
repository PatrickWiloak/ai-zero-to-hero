# NVIDIA Certified Associate - AI Infrastructure Operations (NCA-AIIO)

## Exam Overview

The NVIDIA Certified Associate - AI Infrastructure Operations certification validates foundational knowledge of managing and operating GPU-accelerated infrastructure for AI workloads, including GPU monitoring, container management, basic Kubernetes GPU operations, and troubleshooting.

- **Exam Code:** NCA-AIIO
- **Exam Duration:** 60 minutes
- **Number of Questions:** 50 questions
- **Exam Format:** Multiple choice
- **Cost:** $125 USD
- **Validity:** 2 years
- **Prerequisites:** A basic understanding of data center infrastructure

## Exam Blueprint

From NVIDIA's [official exam page](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/) (read 2026-12-26). Three areas, in NVIDIA's order. The page does not show a passing score.

| # | Area | Weight |
|---|------|-------:|
| 1 | Essential AI Knowledge | 38% |
| 2 | AI Infrastructure | 40% |
| 3 | AI Operations | 22% |

This guide's four notes cover GPU operations (monitoring, containers, Kubernetes, troubleshooting). They do not cover the whole blueprint: most of Essential AI Knowledge and AI Infrastructure is in other pages of this collection, linked below, and some objectives have no page yet.

### 1. Essential AI Knowledge (38%)

| Objective | Where to study it |
|-----------|-------------------|
| Describe the NVIDIA software stack used in an AI environment. | Container Toolkit, NGC and GPU Operator in [02-container-management.md](notes/02-container-management.md) and [03-kubernetes-ops.md](notes/03-kubernetes-ops.md); DCGM in [01-gpu-fundamentals.md](notes/01-gpu-fundamentals.md); "DGX Software Stack" in [NCP-AII DGX systems](../ai-infrastructure-professional/notes/01-dgx-systems.md) |
| Compare and contrast training and inference architecture requirements and considerations. | "Training versus inference" in [GPUs for AI](../../../learn/concepts/gpus-for-ai.md) |
| Differentiate the concepts of AI, machine learning, and deep learning. | [What Is Machine Learning?](../../../learn/concepts/what-is-machine-learning.md); "Deep learning" and "Generative AI" are defined in its short version |
| Explain the factors contributing to recent rapid improvements and adoption of AI. | The growth in compute, in "The trend: 2020 to 2026" in [The Cost of Training](../../../explainers/compute/cost-of-training.md). Data, algorithms and adoption are not yet covered as one topic in this guide |
| Explain the key AI use cases and industries. | Examples by job and industry in the [Work pillar](../../../work/README.md) (healthcare, education, support, documents). Not written for this exam |
| Explain the purpose and use case of various NVIDIA solutions. | "NVIDIA: the reference platform" in [The AI Hardware Landscape](../../../explainers/compute/ai-hardware-landscape.md); [NCP-AII DGX systems](../ai-infrastructure-professional/notes/01-dgx-systems.md); Triton and NIM in [NCP-AIO model deployment](../ai-operations-professional/notes/02-model-deployment.md) |
| Describe the software components related to the life cycle of AI development and deployment. | [NCP-AIO MLOps lifecycle](../ai-operations-professional/notes/01-mlops-lifecycle.md); [AI/ML Pipeline](../../../build/patterns/ai-ml-pipeline.md) |
| Compare and contrast GPU and CPU architectures. | "Why not a CPU" in [GPUs for AI](../../../learn/concepts/gpus-for-ai.md); "GPU Architecture Basics" in [01-gpu-fundamentals.md](notes/01-gpu-fundamentals.md) |

### 2. AI Infrastructure (40%)

| Objective | Where to study it |
|-----------|-------------------|
| Identify hardware requirements for specific AI training task use cases. | "How much memory a model needs" in [GPUs for AI](../../../learn/concepts/gpus-for-ai.md); "Cluster Sizing" in [NCP-AII GPU clusters](../ai-infrastructure-professional/notes/02-gpu-clusters.md) |
| Scale a GPU infrastructure for different use cases. | "Multi-GPU" in [GPUs for AI](../../../learn/concepts/gpus-for-ai.md); "Cluster Building Blocks" and "Cluster Sizing" in [NCP-AII GPU clusters](../ai-infrastructure-professional/notes/02-gpu-clusters.md) |
| Identify key concepts and high-level specifications related to power and cooling requirements within a data center. | "Power" and "Cooling" in [NCP-AII GPU clusters](../ai-infrastructure-professional/notes/02-gpu-clusters.md) |
| Articulate the key advantages, challenges, and considerations related to on-prem vs cloud infrastructures. | The buy, rent or API question in "Do you need one at all" in [GPUs for AI](../../../learn/concepts/gpus-for-ai.md); "DGX Cloud" in [NCP-AII DGX systems](../ai-infrastructure-professional/notes/01-dgx-systems.md). A direct on-prem versus cloud comparison is not yet covered in this guide |
| Identify key components and considerations of a cluster of an accelerated infrastructure. | "Cluster Building Blocks" in [NCP-AII GPU clusters](../ai-infrastructure-professional/notes/02-gpu-clusters.md); "DGX SuperPOD" in [NCP-AII DGX systems](../ai-infrastructure-professional/notes/01-dgx-systems.md) |
| Identify facility requirements. | "Data Center Considerations" in [NCP-AII GPU clusters](../ai-infrastructure-professional/notes/02-gpu-clusters.md) (power, cooling, layout and rack weight, in short) |
| Determine networking requirements for AI workloads. | [NCP-AIN data center design](../ai-networking-professional/notes/01-ai-data-center-design.md) (the separate networks of an AI cluster and what each carries) |
| Identify and describe data center networking protocols and key concepts. | RDMA over Converged Ethernet (RoCE) in [NCP-AIN Spectrum networking](../ai-networking-professional/notes/02-spectrum-networking.md); InfiniBand in [NCP-AIN InfiniBand networking](../ai-networking-professional/notes/03-infiniband-networking.md). Both go deeper than this exam needs |
| Identify high-speed data center network options and their use cases. | "InfiniBand Networking" and "Network Topologies" in [NCP-AII GPU clusters](../ai-infrastructure-professional/notes/02-gpu-clusters.md); Spectrum-X Ethernet in [NCP-AIN Spectrum networking](../ai-networking-professional/notes/02-spectrum-networking.md) |
| Explain the purpose and benefits of a DPU in a data center. | A definition of the BlueField-3 DPU under "The components" in [NCP-AIN data center design](../ai-networking-professional/notes/01-ai-data-center-design.md). The benefits (offloading and isolating infrastructure work) are not yet covered in this guide |

### 3. AI Operations (22%)

| Objective | Where to study it |
|-----------|-------------------|
| Describe AI data center management and monitoring essentials. | DCGM in [01-gpu-fundamentals.md](notes/01-gpu-fundamentals.md); "Monitoring in Kubernetes" in [03-kubernetes-ops.md](notes/03-kubernetes-ops.md); the out-of-band management network in [NCP-AIN data center design](../ai-networking-professional/notes/01-ai-data-center-design.md) |
| Describe AI cluster orchestration and job scheduling essentials. | "GPU Scheduling" in [03-kubernetes-ops.md](notes/03-kubernetes-ops.md); Slurm in [NCP-AII job scheduling](../ai-infrastructure-professional/notes/04-job-scheduling.md) |
| Articulate the key measures and criteria related to monitoring GPUs. | "GPU Health Indicators" and "ECC Error Types" in [01-gpu-fundamentals.md](notes/01-gpu-fundamentals.md); "Performance Monitoring" in [04-troubleshooting.md](notes/04-troubleshooting.md) |
| Identify the key considerations for virtualizing accelerated infrastructure. | Sharing one GPU with MIG or time-slicing in [03-kubernetes-ops.md](notes/03-kubernetes-ops.md). Virtual machines and NVIDIA vGPU are not yet covered in this guide |

## Quick Links
- **[NVIDIA Certification Program](https://www.nvidia.com/en-us/learn/certification/)** - Registration
- **[DCGM Documentation](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)** - GPU monitoring
- **[Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html)** - GPU containers
- **[GPU Operator](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html)** - Kubernetes GPU management
- **[NGC Catalog](https://catalog.ngc.nvidia.com/)** - Container and model registry

## Career Benefits

### Job Opportunities
- GPU Infrastructure Operator
- AI Systems Administrator
- Junior GPU Cluster Administrator
- DevOps Engineer (GPU/AI)
- Data Center Technician (AI)
