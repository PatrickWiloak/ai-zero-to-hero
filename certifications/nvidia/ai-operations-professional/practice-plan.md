# NCP-AIO AI Operations Professional Study Plan

> **Exam blueprint:** NVIDIA weights the exam across four areas: Install and Deploy (31%), Administration (23%), Workload Management (23%) and Troubleshooting and Optimization (23%). The [README](README.md) maps each objective to study material. The weekly schedule below is organised by topic, not by these areas. Practise on a real or cloud cluster: Slurm, Kubernetes and BCM tasks make up the lab, which is half the score. Weeks 1 and 2 cover BCM and the other cluster tools.

## 8-Week Intensive Study Schedule

### Phase 1: Foundation Building (Weeks 1-2)

#### Week 1: Base Command Manager
- [ ] Read [06-base-command-manager.md](notes/06-base-command-manager.md)
- [ ] Write out how a bare node becomes a working one
- [ ] Clone a category and an image, change the image, and roll it out to one node
- [ ] Explain quorum and STONITH, and practise a manual failover
- [ ] Install Slurm with Pyxis and run a container with `srun`
- [ ] Install Kubernetes with `cm-kubernetes-setup`
- [ ] **Lab:** Break a node on purpose (wrong boot order, full disk) and find the cause from the logs

If you cannot reach a BCM cluster, work through each command with the administrator manual open, and say what output you expect.

#### Week 2: Cluster Services
- [ ] Read [07-cluster-services.md](notes/07-cluster-services.md)
- [ ] Work through the Run:ai quota example, then change the numbers and try again
- [ ] Learn which of `nvidia-smi`, DCGM and NVSM answers which question
- [ ] Learn the fabric manager checks in order
- [ ] List the steps to deploy and remove a DOCA service
- [ ] **Lab:** Start a GPU container on a cloud VM from an NVIDIA image

### Phase 2: Advanced Topics (Weeks 3-5)

#### Week 3: GPU Monitoring with DCGM

#### Day 1-2: DCGM Architecture
- [ ] Study DCGM components (engine, CLI, exporter)
- [ ] Learn health watch categories
- [ ] Understand diagnostic levels (1 to 4)
- [ ] **Reference:** [DCGM Documentation](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)

#### Day 3-4: Key Metrics
- [ ] Memorize important DCGM metrics and field IDs
- [ ] Learn ECC error types and their significance
- [ ] Study thermal and power monitoring
- [ ] Practice dcgmi commands

#### Day 5-7: Monitoring Stack
- [ ] Set up DCGM Exporter with Prometheus
- [ ] Create Grafana dashboards for GPU monitoring
- [ ] Configure alerting rules
- [ ] **Lab:** Build a complete GPU monitoring stack

### Week 4: Fleet Management

#### Day 1-2: Multi-Cluster Operations
- [ ] Study fleet architecture patterns
- [ ] Learn centralized management approaches
- [ ] Understand inventory and capacity management

#### Day 3-4: Driver and Firmware Lifecycle
- [ ] Study driver update strategies
- [ ] Learn compatibility matrix management
- [ ] Understand firmware update procedures
- [ ] **Reference:** [NVIDIA Driver Docs](https://docs.nvidia.com/datacenter/tesla/index.html)

#### Day 5-7: Configuration and Security
- [ ] Study Infrastructure as Code for GPU environments
- [ ] Learn security patching procedures
- [ ] Understand compliance requirements
- [ ] **Lab:** Automate GPU node configuration with Ansible

### Week 5: Incident Response and Reliability

#### Day 1-2: GPU Failure Modes
- [ ] Study hardware failure types (ECC, NVLink, thermal)
- [ ] Memorize key Xid error codes
- [ ] Learn software failure patterns
- [ ] Practice diagnostic procedures

#### Day 3-4: Incident Response
- [ ] Study the 7-step incident response framework
- [ ] Practice troubleshooting scenarios
- [ ] Learn isolation and recovery procedures
- [ ] **Lab:** Simulate and respond to GPU incidents

#### Day 5-7: Disaster Recovery
- [ ] Study checkpointing strategies for training
- [ ] Learn HA patterns for inference services
- [ ] Understand RTO and RPO concepts
- [ ] Review SLA management practices

### Phase 3: Review and Exam Prep (Weeks 6-8)

#### Week 6: Integration Practice
- [ ] End-to-end deployment scenario exercises
- [ ] Monitoring and incident response walkthroughs
- [ ] Fleet management simulations
- [ ] Practice multi-domain questions

#### Week 7: Review and Gap Analysis
- [ ] Review every area in the README blueprint map
- [ ] Create flashcards for key metrics and commands
- [ ] Re-read documentation for weak areas
- [ ] Timed practice question sessions

#### Week 8: Final Preparation
- [ ] Review fact sheet and quick reference
- [ ] Full-length timed practice session
- [ ] Final review of weak areas
- [ ] Exam logistics preparation

## Self-Assessment Questions
- Can I describe how BCM installs a node, and find out why one did not boot?
- Can I explain why a Run:ai workload is pending while GPUs are free?
- Do I know key DCGM metrics and diagnostic commands?
- Can I design a driver update strategy for a GPU fleet?
- Do I know Xid error codes and appropriate responses?
- Can I design disaster recovery for training and inference?
