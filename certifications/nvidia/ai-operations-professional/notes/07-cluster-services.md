# Run:ai, NVSM, Fabric Manager and DOCA Services

**Last reviewed:** 2026-12-26

These are the other tools that the exam names. Each section says what the tool is for, the commands or settings to know, and where to look when it breaks. Details come from NVIDIA's current documentation. I have not run the commands, because they need NVIDIA hardware or a licence.

## Administering Run:ai

**Run:ai** is a scheduler and control plane for GPU work on Kubernetes. Plain Kubernetes gives GPUs to whoever asks first. Run:ai adds quotas, fairness, queues and sharing.

| Object | What it is |
|---|---|
| Department | A group of projects, often one business unit |
| Project | A team's workspace, with a quota. It maps to a Kubernetes namespace |
| Node pool | A labelled group of nodes, such as one GPU model, with its own quotas |
| Workload | A workspace (interactive), a training job, or an inference service |

**Quota and over-quota.** A project's quota is what it can always get. If GPUs are idle, a project may use more, which is called **over-quota**. Only preemptible work can do that, because the owner may want its GPUs back at any time.

Here is an example with 16 GPUs, where teams A and B each have a quota of 8:

1. B is idle, so A runs 12 GPUs of training. Four of them are over-quota.
2. B submits an 8 GPU job.
3. The scheduler stops enough of A's preemptible work to free 4 GPUs, and B's job starts.
4. A's stopped job goes back to the queue. If it saves checkpoints, little is lost.

**Default behaviour by workload type:**

| Workload | Default priority | Can it be preempted? |
|---|---|---|
| Interactive (build) | High | No |
| Training | Low | Yes |
| Inference (deploy) | Very high | No |

Non-preemptible work must fit inside the quota. That explains a common ticket: "my notebook is pending, but GPUs are free." The project's quota is used up, and a notebook cannot go over it.

**Gang scheduling.** A distributed job needs all its pods at once. Run:ai starts all of them or none, so two half-started jobs cannot block each other.

**Sharing a GPU.** With GPU **fractions**, several workloads share one GPU. The memory share is enforced, and compute is time-sliced by default. With **MIG**, the hardware itself divides the GPU, so both memory and compute are separate. Use fractions for notebooks and light inference. Use MIG when users must not affect each other.

**Access.** An access rule joins three things: a subject (user, group or application), a role, and a scope (cluster, department or project). Connect single sign-on, assign roles to groups, and keep one local administrator account for when single sign-on is down.

**Maintenance.** To empty a node safely:

```bash
kubectl taint nodes <node> runai=drain:NoExecute      # move Run:ai workloads away
kubectl taint nodes <node> runai=drain:NoExecute-     # return the node to service
```

**When a workload will not start**, read its events in the Run:ai interface first, then check in this order: project quota, node pool, preemptible or not, whether any single node has enough free GPUs, image pull errors, and storage. `runai diagnostics collect-logs` gathers logs for support.

- **Project (Run:ai)** - a team's workspace with its own GPU quota and access rules, tied to a Kubernetes namespace.
- **Over-quota** - using idle GPUs beyond the guaranteed quota; allowed only for preemptible workloads.
- **GPU fraction** - part of one GPU given to a workload; memory is limited and compute is time-sliced by default.
- **Gang scheduling** - starting all pods of a distributed job together, or none of them.

**[📖 Run:ai documentation](https://run-ai-docs.nvidia.com/)** - self-hosted and SaaS guides

## Fleet Command

**Fleet Command** is on the exam page as NVIDIA's cloud service for managing AI at many edge sites, such as shops, factories and hospitals. On 2026-12-26 its documentation address redirected to NVIDIA's documentation home page, so I could not check current steps.

Know the ideas, which are general to edge management:

| Idea | Meaning |
|---|---|
| Location | One site with one or more systems |
| Pairing | Joining a new system to its location with a one-time code |
| Application | A container or Helm chart from a registry |
| Deployment | An application assigned to chosen locations |
| Remote access | A time-limited console through the cloud, with no open inbound port at the site |
| Over-the-air update | Updating the system software centrally, in stages |

Do not confuse it with **NVIDIA Fleet Intelligence**, a different service that reports the inventory, integrity and health of a GPU fleet. Check NVIDIA's exam page before your test date, in case the objective changes.

- **Fleet Command** - NVIDIA's cloud service, named in the exam, for deploying and managing AI applications on systems at many edge sites.

## NVSM on DGX systems

**NVSM** (NVIDIA System Management) reports the health of a whole DGX: GPUs, CPUs, memory, drives, fans, power supplies and network.

| Command | Use |
|---|---|
| `sudo nvsm show health` | First look: every check and its result |
| `sudo nvsm show alerts` | Current alerts, with advice |
| `sudo nvsm show psus` / `show fans` | Power supplies and fans |
| `sudo nvsm show volumes` | RAID state and rebuild progress |
| `sudo nvsm show versions` | Firmware and software versions |
| `sudo nvsm dump health` | Bundle of logs for a support case |
| `sudo nvsm stress-test` | Load test. Drain the node first |

Which tool should you start with?

| Tool | Scope | Best for |
|---|---|---|
| `nvidia-smi` | GPUs in one machine | A quick look at use, memory, temperature and processes |
| DCGM | GPUs across a cluster | Continuous metrics, health policies, diagnostics |
| NVSM | One whole DGX | Fans, power, drives and overall health |

Suppose a DGX runs hot and its GPUs slow down. `nvidia-smi -q -d PERFORMANCE` shows that clocks are reduced for thermal reasons. `nvsm show fans` shows that one fan has failed. Only the second tells you what to replace.

- **NVSM** - NVIDIA System Management, the DGX tool that reports health for the whole server, not only its GPUs.
- **nvsm dump health** - the command that collects DGX logs and state into one archive for support.

**[📖 NVSM command line guide](https://docs.nvidia.com/datacenter/nvsm/nvsm-user-guide/latest/using-nvsm-cli.html)** - targets, commands and alerts

## The fabric manager service

On systems with NVSwitch, such as HGX and DGX, the **fabric manager** sets up the switches and joins the GPUs into one NVLink fabric. Without it, `nvidia-smi` can look normal while CUDA programs fail to start.

**The typical fault:** a program stops with `cudaErrorSystemNotReady`, or "system not yet initialized". Check in this order:

```bash
systemctl status nvidia-fabricmanager
journalctl -u nvidia-fabricmanager -b
sudo tail -50 /var/log/fabricmanager.log
nvidia-smi --query-gpu=driver_version --format=csv,noheader | sort -u
dpkg -l | grep -i fabricmanager              # compare with the driver
nvidia-smi topo -m                           # NV links between GPUs, not PCIe paths
```

| Cause | Fix |
|---|---|
| Service not running after install | `sudo systemctl enable --now nvidia-fabricmanager`. Installing the package does not turn it on |
| Driver upgraded, fabric manager not | Before driver 620, install the same version of both. From 620, use the fabric manager release that NVIDIA lists for your driver |
| Service restarted while GPUs were in use | Stop GPU work and reset the GPUs, or reboot. Stopping the service loses the fabric state |
| A failed NVLink or NVSwitch | Read the log and Xid codes, run diagnostics, open a case |
| B200 or later | Also needs the NVLink subnet manager (NVLSM) and its InfiniBand libraries |

**The version rule changed.** Before driver 620, the fabric manager version had to equal the driver version. From 620 it has its own version numbers. Exam material may still use the older rule. Either way, pin both packages so an automatic update cannot split a working pair. Settings are in `/usr/share/nvidia/nvswitch/fabricmanager.cfg`.

Systems with no NVSwitch do not need this service. Plain PCIe servers are one example.

- **Fabric manager** - the service that configures NVSwitch and joins GPUs into one NVLink fabric; before driver 620 its version had to equal the driver version.
- **NVLSM** - the NVLink subnet manager, an extra service that B200 and later systems need beside the fabric manager.

**[📖 Fabric Manager user guide](https://docs.nvidia.com/datacenter/tesla/fabric-manager-user-guide/index.html)** - installation, configuration and errors

## Deploying DOCA services on a DPU

**DOCA services** are containers that run on a BlueField DPU's own Arm cores, not on the host. Examples are HBN (routing), Firefly (time synchronisation), DOCA Telemetry Service, and SNAP (storage). The card must be in DPU mode. In NIC mode a BlueField-3's Arm cores are inactive.

The card runs a standalone **kubelet**, with no Kubernetes cluster. It watches one folder and starts whatever is described there:

```bash
# On the DPU
ngc registry resource download-version "nvidia/doca/doca_firefly:1.7.7"
# edit doca_firefly.yaml for this card, then:
sudo cp doca_firefly.yaml /etc/kubelet.d/

sudo crictl pods                    # can take about 20 seconds to appear
sudo crictl ps -a
sudo crictl logs <container-id>
```

To stop the service, delete the file from `/etc/kubelet.d`. If you only stop the container, kubelet starts it again.

| Problem | Check |
|---|---|
| No pod appears | `sudo journalctl -u kubelet --since -5m`, and the YAML. It needs spaces, two per level |
| Pod waits | Huge pages: both size and count must match the service's needs. Restart `kubelet` and `containerd` after changing them |
| Container exits at once | `crictl logs`. A wrong interface name is common |
| Image does not download | The card's own network, DNS or proxy. The host's connection does not help |

Match the service version to the BlueField software version. For many cards, NVIDIA's DOCA Platform Framework does this through Kubernetes.

- **DOCA service** - an NVIDIA container that runs on a BlueField DPU's Arm cores, such as HBN, Firefly or telemetry.
- **Standalone kubelet** - a kubelet that runs containers from files in a local folder without a Kubernetes cluster.

**[📖 DOCA container deployment guide](https://networking-docs.nvidia.com/doca/archive/3-6-1/doca-container-deployment-guide)** - steps and common errors, DOCA 3.6.1

## Containers on a cloud VMI

A **VMI** (virtual machine image) is NVIDIA's ready-made image on a cloud marketplace. It includes the driver, Docker and the container toolkit.

1. Start a GPU instance from NVIDIA's image. Open SSH only to your own address.
2. Connect and run `nvidia-smi`.
3. Log in to NGC if the container needs it: `docker login nvcr.io`.
4. Run the container, and mount a disk for anything you want to keep.

```bash
docker run --gpus all --rm -it -v /data:/data nvcr.io/nvidia/pytorch:<tag>
docker run --gpus 2 ...                  # any two GPUs
docker run --gpus '"device=1,2"' ...     # two named GPUs
```

Images older than 19.10 used `--runtime=nvidia` instead of `--gpus`. Stop the instance when you finish, because an idle GPU still costs money. Files on temporary local disks are lost when it stops.

- **VMI** - virtual machine image; NVIDIA's cloud images come with the GPU driver, Docker and container toolkit installed.

**[📖 Running NGC containers on a cloud VM](https://docs.nvidia.com/ngc/ngc-deploy-public-cloud/latest/)** - NVIDIA's cloud guides

## Check yourself against the objectives

You should be able to explain why a notebook is pending while GPUs are free; choose between fractions and MIG; drain a Run:ai node; pick between `nvidia-smi`, DCGM and NVSM for a fault; fix a CUDA program that fails with "system not ready"; deploy and remove a DOCA service on a DPU; and start a GPU container on a cloud VMI.
