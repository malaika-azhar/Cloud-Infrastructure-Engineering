<a id="top"></a>
<div align="center">

# 🏗️ Terraform on Azure
### Infrastructure as Code with Terraform on Azure
**Project 08 — Cloud Infrastructure Engineering**

![Terraform](https://img.shields.io/badge/Terraform-1.17.3-844FBA?style=for-the-badge)
![azurerm](https://img.shields.io/badge/azurerm-5.16.0-0078D4?style=for-the-badge)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge)
![Region](https://img.shields.io/badge/Region-indiasouthcentral-2EA043?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

One Ubuntu web server and its network, built, changed and destroyed with Terraform. cloud-init installs Nginx. The results are backed by screenshots.

### [📑 Open the visual index](Terraform-INDEX.md) &nbsp;·&nbsp; [⌨️ Commands](commands/commands.md) &nbsp;·&nbsp; [🧹 Cleanup](commands/cleanup.md)

</div>

---

## 📊 At a Glance

| 🧱 Resources | 🖼️ Screenshots | 🔁 Change | 🧹 Cleanup |
|:---:|:---:|:---:|:---:|
| **10** | **15** | **SSH key, VM replaced** | **Destroyed and proven** |

## 📖 Project Background

Building servers by clicking in a portal is hard to repeat and review. Here the whole setup is written as code: `plan` shows what will happen, `apply` does it and `destroy` removes it.

## 🖧 Environment

| Item | Value |
|---|---|
| Cloud | Azure for Students, Azure Cloud Shell (Bash), Windows PC |
| Region | `indiasouthcentral` |
| Resource group | `rg-cie-p08-terraform` |
| Network | `vnet-cie-p08` `10.8.0.0/16`, `snet-cie-p08` `10.8.1.0/24` |
| Public IP | `pip-cie-p08`, Standard, Static |
| NSG | `nsg-cie-p08`: port 22 from my IP `/32`, port 80 from Internet |
| VM | `vm-cie-p08`, `Standard_B2ls_v2`, Ubuntu 24.04, user `azureuser` |
| Tags | `project=cie-p08`, `owner=malaika`, `env=lab` |
| Cloud Shell storage | `rg-cloudshell-storage` (`uaenorth`), share `cloudshell` |
| Work date | Dec 22, 2026 |

> [!IMPORTANT]
> Sensitive values are blurred. State, plan, `tfvars` and key files are not part of this repo.

```mermaid
flowchart LR
    I["🌐 Internet"] -->|HTTP 80| N["🛡️ nsg-cie-p08"]
    M["💻 My IP"] -->|SSH 22| N
    N --> V["🖥️ vm-cie-p08<br/>Nginx"]
```
<p align="center"><em>Diagram of the layout, not a screenshot.</em></p>

---

## ⚪ Storage Setup

### Check the Cloud Shell session ✅


<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/setup-01-ephemeral-session.png" alt="Exhibit 1" width="850"><br>
  <em>Exhibit 1 — Cloud Shell warns that files will not persist</em>
</p>

### Cloud Shell storage options ✅


<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/setup-02-cloudshell-storage-options.png" alt="Exhibit 2" width="850"><br>
  <em>Exhibit 2 — The portal offers to mount a storage account</em>
</p>

### Read the allowed regions ✅

```bash
az policy assignment list --query "[].parameters.listOfAllowedLocations.value" -o json
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/setup-03-allowed-regions.png" alt="Exhibit 3" width="850"><br>
  <em>Exhibit 3 — The policy list includes <code>indiasouthcentral</code> and <code>uaenorth</code></em>
</p>

### Create persistent storage ✅

```bash
SA=stciep08$RANDOM
az group create -n rg-cloudshell-storage -l uaenorth -o table
az storage account create -n $SA -g rg-cloudshell-storage -l uaenorth --sku Standard_LRS --kind StorageV2 --min-tls-version TLS1_2 --allow-blob-public-access false -o none
az storage share-rm create --storage-account $SA -g rg-cloudshell-storage -n cloudshell --quota 6 -o table
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/setup-04-storage-created.png" alt="Exhibit 4" width="850"><br>
  <em>Exhibit 4 — Storage account and file share in <code>uaenorth</code></em>
</p>


---

## 🔵 Provision

### Check vCPU quota and VM size ✅

```bash
az vm list-usage -l indiasouthcentral --query "[?contains(localName,'Total Regional vCPUs') || contains(localName,'Bsv2')].{Name:localName, Used:currentValue, Limit:limit}" -o table
az vm list-skus -l indiasouthcentral --size Standard_B2ls_v2 --query "[].{SKU:name, Restriction:restrictions[0].reasonCode}" -o table
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-01-quota-check.png" alt="Exhibit 5" width="850"><br>
  <em>Exhibit 5 — Bsv2 2 of 10, regional 2 of 6, <code>Standard_B2ls_v2</code> not restricted</em>
</p>

### Initialize and validate ✅

```bash
export ARM_SUBSCRIPTION_ID=$(az account show --query id -o tsv)
terraform init
terraform validate
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-02-init-validate.png" alt="Exhibit 6" width="850"><br>
  <em>Exhibit 6 — azurerm <code>5.16.0</code> installed, configuration is valid</em>
</p>

### Review the plan ✅

```bash
terraform plan -out=tfplan
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-03-plan.png" alt="Exhibit 7" width="850"><br>
  <em>Exhibit 7 — <code>Plan: 10 to add, 0 to change, 0 to destroy</code></em>
</p>

### Apply the plan ✅

```bash
terraform apply tfplan
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-04-apply.png" alt="Exhibit 8" width="850"><br>
  <em>Exhibit 8 — <code>Apply complete</code>, 10 resources added</em>
</p>


---

## 🟢 Verify

### Verify state, HTTP and SSH rule ✅

```bash
terraform state list
IP=$(terraform output -raw public_ip)
curl -i --retry 10 --retry-delay 15 --retry-all-errors http://$IP
timeout 8 bash -c "</dev/tcp/$IP/22" 2>/dev/null && echo "SSH OPEN" || echo "SSH BLOCKED"
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-05-verify.png" alt="Exhibit 9" width="850"><br>
  <em>Exhibit 9 — 10 resources in state, <code>200 OK</code>, <code>SSH BLOCKED</code> from Cloud Shell</em>
</p>

### Open the website from my PC ✅

```cmd
curl.exe -i http://<VM_PUBLIC_IP>
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-06-website-from-pc.png" alt="Exhibit 10" width="850"><br>
  <em>Exhibit 10 — <code>200 OK</code> with the Project 08 page</em>
</p>

### Log in over SSH from my PC ✅

```cmd
ssh -i "%USERPROFILE%\.ssh\cie_p08" azureuser@<VM_PUBLIC_IP> "hostname && systemctl is-active nginx"
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-07-ssh-login.png" alt="Exhibit 11" width="850"><br>
  <em>Exhibit 11 — Returns <code>vm-cie-p08</code> and <code>active</code></em>
</p>


---

## 🟠 Change

### Plan an SSH key change ✅

```bash
ssh-keygen -t ed25519 -f ~/.ssh/cie_p08 -C cie-p08
terraform plan -lock-timeout=5m -out=tfplan
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-08-plan-key-change.png" alt="Exhibit 12" width="850"><br>
  <em>Exhibit 12 — The new public key forces the VM to be replaced</em>
</p>

### Apply the key change ✅

```bash
terraform apply tfplan
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-09-apply-key-change.png" alt="Exhibit 13" width="850"><br>
  <em>Exhibit 13 — 1 added, 1 destroyed, public IP unchanged</em>
</p>

> [!NOTE]
> The key was replaced a second time because the passphrase did not match. That run is not in the screenshots 📝. The SSH login (Exhibit 11) was taken after it.

---

## 🧹 Cleanup

### Destroy the project ✅

```bash
terraform destroy -lock-timeout=5m
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-10-destroy.png" alt="Exhibit 14" width="850"><br>
  <em>Exhibit 14 — <code>Destroy complete! Resources: 10 destroyed</code></em>
</p>

### Prove the group is gone ✅

```bash
az group exists -n rg-cie-p08-terraform
```

<p align="center">
  <img src="Azure/08-terraform-iac-azure/Screenshots/ss-11-rg-deleted.png" alt="Exhibit 15" width="850"><br>
  <em>Exhibit 15 — <code>az group exists</code> returns <code>false</code></em>
</p>


---

## ⚠️ Challenges & Fixes

| ❌ Challenge | ✅ Fix |
|---|---|
| Storage creation in West Europe was blocked by region policy 📝 | Read the allowed regions and used `uaenorth` (Exhibits 3 and 4) |
| `curl` from my PC showed a router page 📝 | The IP was wrong. Read it again with `terraform output` |
| A private key file was shared outside by mistake 📝 | Treated it as exposed, made a new key and replaced the VM (Exhibits 12 and 13) |
| `Error acquiring the state lock` after a hung session 📝 | Confirmed no Terraform process was running, then used `-lock-timeout=5m` |
| Download from `~/.ssh` failed in Cloud Shell 📝 | Downloaded a temporary copy, then removed it |
| Windows SSH rejected the key: permissions too open 📝 | Restricted the file with `icacls` |
| New passphrase was not accepted 📝 | Made another key and tested the passphrase before `apply` |

## 🧠 What I Learned

- **Read the plan before apply.** It showed that a new SSH key replaces the whole VM.
- **A static public IP is its own resource.** It stayed the same when the VM was replaced.
- **A private key never leaves your control.** If it does, rotate it.
- **Test a firewall rule from a blocked source**, not only from the allowed one.
- **Destroy, then prove it.**

## 🖼️ Screenshot Index

| # | File | Result |
|:---:|---|---|
| 1 | `setup-01-ephemeral-session.png` | Ephemeral session |
| 2 | `setup-02-cloudshell-storage-options.png` | Mount option available |
| 3 | `setup-03-allowed-regions.png` | Five regions |
| 4 | `setup-04-storage-created.png` | Share <code>cloudshell</code> created |
| 5 | `ss-01-quota-check.png` | 2 of 6 vCPUs used |
| 6 | `ss-02-init-validate.png` | Valid |
| 7 | `ss-03-plan.png` | 10 to add |
| 8 | `ss-04-apply.png` | 10 added |
| 9 | `ss-05-verify.png` | 200 OK, SSH blocked |
| 10 | `ss-06-website-from-pc.png` | 200 OK |
| 11 | `ss-07-ssh-login.png` | nginx active |
| 12 | `ss-08-plan-key-change.png` | 1 to add, 1 to destroy |
| 13 | `ss-09-apply-key-change.png` | VM replaced |
| 14 | `ss-10-destroy.png` | 10 destroyed |
| 15 | `ss-11-rg-deleted.png` | false |

## 📁 Repo Structure

```text
08-terraform-iac-azure/
|-- README.md
|-- Terraform-INDEX.md
|-- terraform/
|   |-- providers.tf, variables.tf, main.tf, outputs.tf
|   |-- cloud-init.yaml, terraform.tfvars.example
|   |-- .terraform.lock.hcl
|   `-- .gitignore
|-- commands/
|   |-- commands.md
|   `-- cleanup.md
`-- Azure/08-terraform-iac-azure/Screenshots/
```

---

<div align="center">

[⬆️ Back to top](#top)

☁️ **[Microsoft Azure](https://azure.microsoft.com)** · 🟪 **[Terraform documentation](https://developer.hashicorp.com/terraform/docs)**

</div>
