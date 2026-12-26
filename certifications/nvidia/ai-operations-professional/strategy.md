# NCP-AIO AI Operations Professional Study Strategy

> **Exam blueprint:** NVIDIA weights the exam across four areas: Install and Deploy (31%), Administration (23%), Workload Management (23%) and Troubleshooting and Optimization (23%). The [README](README.md) maps each objective to study material. The phases and tips below are organised by topic, not by these areas. Practise on a real or cloud cluster: Slurm, Kubernetes and BCM tasks make up the lab, which is half the score.

## Study Approach

### Phase 1: Cluster Software (1-2 weeks)
1. **Base Command Manager**
   - Installing the head node and provisioning compute nodes
   - Categories, software images and install modes
   - High availability and troubleshooting
   - Notes: [06-base-command-manager.md](notes/06-base-command-manager.md)

2. **Cluster Services**
   - Run:ai quotas, projects and GPU fractions
   - NVSM and the fabric manager service
   - DOCA services on a DPU, and containers on a cloud VMI
   - Notes: [07-cluster-services.md](notes/07-cluster-services.md)

### Phase 2: Operations (2-3 weeks)
1. **GPU Monitoring**
   - DCGM architecture, metrics, and diagnostics
   - Prometheus/Grafana integration
   - Alerting strategy design
   - **[📖 DCGM Docs](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)**

2. **Fleet Management**
   - Driver and firmware lifecycle
   - Configuration management at scale
   - Security and compliance
   - **[📖 GPU Operator](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html)**

3. **Incident Response**
   - GPU failure modes and Xid errors
   - Troubleshooting procedures
   - Disaster recovery patterns

### Phase 3: Exam Prep (1-2 weeks)
1. Practice scenario-based questions
2. Review key metrics and commands
3. Focus on weak areas

## Recommended Resources

### Official NVIDIA Resources
- **[NVIDIA DLI Courses](https://www.nvidia.com/en-us/training/)** - Official training
- **[DCGM Documentation](https://docs.nvidia.com/datacenter/dcgm/latest/index.html)** - GPU monitoring
- **[Base Command Manager manuals](https://docs.nvidia.com/base-command-manager/)** - Installation, administration and containers
- **[Run:ai Documentation](https://run-ai-docs.nvidia.com/)** - Scheduling, quotas and administration
- **[NVIDIA Developer Blog](https://developer.nvidia.com/blog/)** - Technical articles

## Exam Tactics

### Keywords to Watch For
- "Monitoring" or "health" - think DCGM
- "Provision", "image" or "category" - think Base Command Manager
- "Quota" or "over-quota" - think Run:ai
- "System not ready" on an NVSwitch machine - think fabric manager
- Fans, power supplies or drives on a DGX - think NVSM
- "Failure" or "error" - think Xid codes and incident response
- "Update" or "patch" - think fleet management

### Common Pitfalls
- DCGM is for monitoring/diagnostics, Nsight is for profiling
- A package installed on a BCM node disappears at the next sync; change the software image instead
- `imageupdate` is a dry run until you add `-w`
- Single-bit ECC errors are normal at low rates but concerning when rising
- Double-bit ECC errors are always critical events
- A Run:ai notebook can wait while GPUs are free, because non-preemptible work must fit the quota

### Time Management
- 120 minutes for both sections: 30 multiple-choice questions and 3 hands-on lab problems
- Each section is half the score, so protect time for the lab: for example 45 minutes for the questions and 75 for the lab
- Flag specification-heavy questions for review
- Review flagged questions only after the lab problems are done

## Self-Assessment Questions
- Can I describe how BCM installs a node, and find out why one did not boot?
- Do I know DCGM diagnostic levels and key metric field IDs?
- Can I design an alerting strategy for a GPU cluster?
- Do I know key Xid error codes and appropriate responses?
- Can I plan a rolling driver update for a production fleet?
- Do I understand checkpointing and DR for training workloads?
