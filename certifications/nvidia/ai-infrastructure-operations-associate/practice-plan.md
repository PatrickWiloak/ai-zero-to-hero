# NCA-AIIO AI Infrastructure Operations Associate Study Plan

> **Exam blueprint:** NVIDIA weights the exam across three areas: Essential AI Knowledge (38%), AI Infrastructure (40%) and AI Operations (22%). The [README](README.md) maps each objective to study material. The weekly schedule below is organised by topic, not by these areas. Give most of your time to Essential AI Knowledge and AI Infrastructure, which are 78% of the exam, using the links in that map.

## 6-Week Study Schedule

### Week 1: GPU Fundamentals and Monitoring
- [ ] Study GPU architecture basics (SMs, Tensor Cores, HBM)
- [ ] Learn nvidia-smi commands and output interpretation
- [ ] Practice DCGM commands (diag, dmon, health)
- [ ] Understand ECC errors (SBE vs DBE)
- [ ] **Reference:** [DCGM Docs](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)

### Week 2: Container and Runtime Management
- [ ] Install and configure NVIDIA Container Toolkit
- [ ] Practice Docker --gpus flags
- [ ] Learn NGC container registry usage
- [ ] Study container best practices for GPU
- [ ] **Reference:** [Container Toolkit Docs](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html)

### Week 3: Kubernetes GPU Operations
- [ ] Study GPU Operator components
- [ ] Practice GPU scheduling in pod specs
- [ ] Learn MIG basics and resource types
- [ ] Understand GPU Feature Discovery labels
- [ ] **Reference:** [GPU Operator Docs](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html)

### Week 4: Infrastructure and Troubleshooting
- [ ] Study [05-ai-essentials-and-infrastructure-choices.md](notes/05-ai-essentials-and-infrastructure-choices.md)
- [ ] Study GPU driver management
- [ ] Learn common GPU issues and resolution
- [ ] Practice log analysis (dmesg, Xid errors)
- [ ] Understand maintenance procedures
- [ ] **Lab:** Practice troubleshooting scenarios

### Week 5: Review and Practice
- [ ] Work through scenario-based questions
- [ ] Review all domains
- [ ] Create flashcards for commands and error codes
- [ ] Focus on weak areas

### Week 6: Final Preparation
- [ ] Timed practice session
- [ ] Review fact sheet
- [ ] Exam logistics preparation

## Self-Assessment
- Can I interpret nvidia-smi output?
- Do I know DCGM diagnostic levels and commands?
- Can I run Docker containers with GPU access?
- Do I know GPU Operator components?
- Can I troubleshoot common GPU issues?
