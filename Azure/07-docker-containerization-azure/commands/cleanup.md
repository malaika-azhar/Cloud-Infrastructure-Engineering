<a id="top"></a>
<div align="center">

# 🧹 Project 07 — Cleanup
### Docker Containerization on Azure
**Project 07 — Cloud Infrastructure Engineering**

![Cleanup](https://img.shields.io/badge/Cleanup-Complete-brightgreen?style=for-the-badge)
![Scope](https://img.shields.io/badge/Scope-One_resource_group-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Proof](https://img.shields.io/badge/Proof-Exhibit_37-B9770E?style=for-the-badge)

**Cleanup was the last step. The delete command named only this project's resource group.**

### [📖 README](../README.md) &nbsp;·&nbsp; [📑 Visual Index](../Docker-INDEX.md) &nbsp;·&nbsp; [⌨️ Commands](commands.md)

</div>

---

## ⌨️ Cleanup Command

| # | 📍 Where | Action |
|:---:|:---:|---|
| 1 | ☁️ Cloud Shell | Delete `rg-cie-p07-docker` |
| 2 | ☁️ Cloud Shell | Check that the group no longer exists |

```bash
az group delete -n rg-cie-p07-docker --yes && az group exists -n rg-cie-p07-docker
```

| 🖼️ Proof | Result |
|:---:|---|
| **Exhibit 37** — `Screenshots/ss-37-rg-deleted.png` | `false` |

<p align="center">
  <img src="../Screenshots/ss-37-rg-deleted.png" alt="Exhibit 37 - Cleanup proof" width="850"><br>
  <em>Exhibit 37 — <code>false</code>: the resource group no longer exists</em>
</p>

---

## 🗑️ What This Removed

Everything inside `rg-cie-p07-docker`:

| Resource | Includes |
|---|---|
| 🖥️ VM `vm-cie-p07` | OS disk, network card, managed identity |
| 🌐 Networking | public IP, virtual network created with the VM |
| 🛡️ NSG `nsg-cie-p07` | SSH and HTTP rules |
| 📦 Registry `acrciep0718221` | repository `cie-p07-app`, tag `v1` |

```mermaid
flowchart LR
    G["🧹 Delete resource group<br/>rg-cie-p07-docker"]:::del --> V["🖥️ VM + disk, NIC"]:::gone
    G --> N["🛡️ NSG + 🌐 network"]:::gone
    G --> A["📦 Container registry"]:::gone
    classDef del fill:#943126,color:#FFFFFF
    classDef gone fill:#5D6D7E,color:#FFFFFF
```
<p align="center"><em>Diagram of the delete scope, not a screenshot.</em></p>

---

## ✅ What Proves It

| Check | Result |
|---|:---:|
| `az group exists -n rg-cie-p07-docker` | `false` |

---

<div align="center">

[⬆️ Back to top](#top) &nbsp;·&nbsp; [📖 README](../README.md) &nbsp;·&nbsp; [📑 Visual Index](../Docker-INDEX.md) &nbsp;·&nbsp; [⌨️ Commands](commands.md)

☁️ **[Microsoft Azure](https://azure.microsoft.com)** · 🐳 **[Docker documentation](https://docs.docker.com/)**

</div>
