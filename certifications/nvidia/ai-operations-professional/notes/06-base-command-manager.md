# Base Command Manager: Install, Provision and Repair

**Last reviewed:** 2026-12-26

NVIDIA Base Command Manager (BCM) builds and runs a cluster. It installs the operating system on every node, keeps nodes the same, sets up Slurm or Kubernetes, and watches health. The exam covers installing it, administering it and troubleshooting it, and half the score is a hands-on lab. The details below come from the BCM 11 manuals. I have not run the commands, because they need a cluster.

**Do not confuse two products.** Base Command **Manager** manages the machines. Base Command **Platform** was a service for submitting training jobs and managing datasets. Exam objectives that say BCM mean the first.

## The parts of a BCM cluster

| Part | What it does |
|---|---|
| Head node | Runs BCM, holds the images, and usually provides DHCP, DNS and network boot |
| Regular (compute) node | Boots from the network and receives its image from the head node |
| CMDaemon (`cmd`) | The service on every node that carries out changes and collects health data |
| `cmsh` | The command shell |
| Base View | The web interface |
| Software image | A complete Linux filesystem on the head node, under `/cm/images/`, copied to nodes |
| Category | A group of nodes that share an image, disk layout, roles and other settings |

- **Head node** - the BCM server that stores images and settings and installs all other nodes.
- **CMDaemon** - the BCM service that runs on every node, applies configuration and reports health.
- **Software image** - a full Linux filesystem kept on the head node and copied to compute nodes.
- **cmsh** - the BCM command shell, which can run interactively or take one command with `-c`.

## Installing the head node

1. Boot the server from the BCM ISO in UEFI mode, and start the graphical installer.
2. Choose the network layout, then define the internal, external and management networks.
3. Set names and addresses for the head node and compute nodes, and choose how BCM reaches each BMC.
4. Pick a workload manager, or none if you will add it later. NVIDIA's SuperPOD guide picks none here.
5. Choose the disk layout, set passwords, review and install.
6. After the reboot, check and install the licence.

```bash
cmsh -c "main licenseinfo"       # what is licensed, and until when
request-license                  # create a request with your product key
```

Keep the internal network free of other DHCP servers. A second one is a classic reason why nodes fail to boot.

**[📖 BCM 11 Installation Manual](https://docs.nvidia.com/base-command-manager/manuals/11/installation-manual.pdf)** - installer screens, licensing and first nodes

## Adding compute nodes

A compute node starts with nothing. This is how it joins:

1. The node boots over the network (PXE), and the head node's DHCP answers.
2. It loads a small system called the **node-installer**.
3. The node-installer asks which node this is. BCM matches the MAC address, or you assign it.
4. It partitions the disks and copies the software image.
5. The node boots into its own system, and CMDaemon reports it as up.

```bash
cmsh -c "device; list"           # all devices
cmsh -c "device; status"         # up, down, installing, closed
```

In the `device` mode of `cmsh`, `newnodes` lists machines that booted but are not identified yet.

What happens to the disk depends on the **install mode**:

| Mode | Effect |
|---|---|
| AUTO | Checks the disk layout. If it matches, copies only what changed. If not, does a full install |
| FULL | Repartitions and copies everything. **All local data is lost** |
| NOSYNC | Leaves the files alone if the layout is right, but does a full install if it is not |
| MAIN | Stops in maintenance mode, for repairs |
| SKIP | Skips the check and the copy, and boots what is there |

NOSYNC is not data protection. A changed disk layout still wipes the node.

- **Node-installer** - the small system a BCM node boots over the network, which identifies the node and copies its image.
- **Install mode** - the BCM setting that decides whether a booting node is repartitioned, synchronised or left as it is.

## Categories and images

Every compute node belongs to exactly one category. To make a new kind of node, clone and then change:

```
# cmsh
softwareimage
clone default-image dgx-image
commit
category
clone default dgx
set softwareimage dgx-image
commit
device use node001
set category dgx
commit
```

Nothing happens until `commit`. A value set on a node overrides the value from its category, so an odd node often has an old override. Several categories can use the same image.

**Changing software.** Change the image, not the node. A package installed directly on a node disappears at its next sync.

```bash
cm-chroot-sw-img /cm/images/dgx-image      # a shell inside the image
# apt install ... , then exit
cmsh -c "device; imageupdate -n node001"       # dry run, copies nothing
cmsh -c "device; imageupdate -n node001 -w"    # really copy it to the running node
```

`imageupdate` does a dry run unless you add `-w`. The reverse command, `grabimage`, copies a node's filesystem back into an image. After a kernel or driver change, rebuild the initial ramdisk with `createramdisk` in `softwareimage` mode, then reboot the nodes.

Test on one node, then a few, then all. Keep the old image, so that rolling back means setting the category back to it.

- **Category** - a BCM group that gives nodes the same image, disk setup and roles; each node belongs to exactly one.
- **imageupdate** - the `cmsh` command that copies image changes to running nodes; it is a dry run unless you add `-w`.
- **grabimage** - the `cmsh` command that copies a node's filesystem back into a software image.

## Head node high availability

If the only head node fails, running jobs may continue but nothing can be installed or managed. **High availability** adds a second one.

1. Check that BCM can power both head nodes on and off, and power off the compute nodes.
2. Run `cmha-setup` on the first head node. Give the shared (virtual) addresses and the name of the second node.
3. Boot the second machine over the network into rescue mode, and run `/cm/cm-clone-install --failover`.
4. Finalise the setup from the first node, then reboot the second.
5. Move `/cm/shared` and `/home` to shared storage.
6. Verify, then practise a failover before users arrive.

```bash
cmha status                      # ping, mysql, failoverping and status should be OK
cmha makeactive                  # run on the passive node to take over
cmha dbreclone <passive-node>    # recopy the database if it has fallen behind
```

If the two nodes lose contact, each might think the other is dead and take over. That is **split brain**, and it can corrupt shared data. BCM guards against it in steps:

1. The passive node notices the silence and goes into **fencing mode**. It holds its changes back until it knows more.
2. It asks all nodes in the cluster. More than half must agree that they cannot reach the active node either. This is the **quorum**.
3. It powers the other head node off and checks that it is off. The manual calls this STONITH, "shoot the other node in the head".
4. Only then does it become active.

Step 3 is why power control must work first. With manual failover, an administrator decides instead.

Shutting down the active head node cleanly does not trigger a failover. For planned work, use `cmha makeactive` first.

- **Split brain** - both head nodes believing they are active at once, which can corrupt shared data.
- **Fencing mode** - the BCM state in which the passive head node holds back its changes while it checks whether the active one is really gone.
- **STONITH** - powering off the unresponsive head node, and confirming it is off, before the other takes over.
- **cmha makeactive** - the command that starts a manual failover, run on the passive head node.

## Slurm with Enroot and Pyxis

`cm-wlm-setup` installs and connects the workload manager. It has menus, and it can detect GPUs through NVML and add Pyxis (`--with-pyxis` for a new setup, `--add-pyxis` later).

| Tool | Job |
|---|---|
| Slurm | Decides which job runs where |
| Enroot | Turns a container image into a plain directory that a normal user can run |
| Pyxis | The Slurm plugin that adds container options to `srun` and `sbatch` |

```bash
srun -N 2 --gpus-per-node=8 \
     --container-image=nvcr.io#nvidia/pytorch:<tag> \
     --container-mounts=/data:/data \
     nvidia-smi -L
```

Enroot gives little isolation on purpose. It is meant for performance and portability, not for separating tenants. Pyxis is compiled against one Slurm version. If Slurm is upgraded and Pyxis is not rebuilt, jobs fail with "Incompatible plugin version".

- **Enroot** - NVIDIA's tool that runs container images as unprivileged sandboxes, without a daemon.
- **Pyxis** - a Slurm plugin that lets `srun` start a job inside a container through Enroot.

**[📖 Enroot](https://github.com/NVIDIA/enroot)** and **[📖 Pyxis](https://github.com/NVIDIA/pyxis)** - usage and options

## Kubernetes with BCM

```bash
cm-kubernetes-setup --list-versions            # versions this BCM can deploy
cm-kubernetes-setup                            # wizard; choose Deploy
cm-kubernetes-setup -c cm-kubernetes-setup.conf   # repeat a saved setup
```

The wizard asks for control plane nodes, worker categories, networks, and the operators to install. For GPUs, include the NVIDIA GPU Operator. Use three control plane nodes in production, so `etcd` keeps its majority if one fails.

From BCM 11.34, Run:ai is a second step. Install Kubernetes first, then run `cm-runai-setup`.

Check the result:

```bash
kubectl get nodes
kubectl get pods -A | grep -v Running
kubectl describe node <node> | grep nvidia.com/gpu
```

If the last command shows nothing, the device plugin is not working. If setup itself fails, read `/var/log/cm-kubernetes-setup.log`.

**[📖 BCM 11 Containerization Manual](https://docs.nvidia.com/base-command-manager/manuals/11/containerization-manual.pdf)** - Kubernetes, registries, operators and Run:ai

## Troubleshooting BCM

| Symptom | Check |
|---|---|
| Node gets no address | Cable, VLAN, boot order, switch port still in spanning tree start-up, a second DHCP server |
| Node gets an address but no boot file | TFTP or HTTP service on the head node, firewall |
| Node-installer stops | `/var/log/node-installer` on the head node, disk layout, unknown MAC address |
| Provisioning waits | `provisioningstatus -a` in `cmsh`, and a locked image (`softwareimage islocked`) |
| Node shows as down but answers ping | `systemctl status cmd` on the node, clock difference, certificates |
| A change did not take effect | Forgotten `commit`, a node-level override, or a missing `imageupdate -w` |
| A fix on a node keeps disappearing | It was made on the node, not in the image |
| `cmsh` refuses to connect | `/var/log/cmdaemon`, a full disk, an expired licence |

Start with `cmsh -c "device; status"`, then the node's console through its BMC, then the logs. Look at what differs between a bad node and a good one in the same category. `cm-diagnose` collects logs for a support case. Read what it gathers before you send it outside your organization.

**[📖 BCM 11 Administrator Manual](https://docs.nvidia.com/base-command-manager/manuals/11/admin-manual.pdf)** - provisioning, categories, high availability and troubleshooting

## Check yourself against the objectives

You should be able to list the installer's main choices; describe how a bare node becomes a working one; say which install modes can erase a disk; clone a category and image and roll them out safely; explain quorum and STONITH, and fail over by hand; name what Slurm, Enroot and Pyxis each do; install Kubernetes with the wizard; and work through a node that will not boot.
