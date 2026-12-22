<a id="top"></a>
<div align="center">

# ⌨️ Project 08 — Commands
### Infrastructure as Code with Terraform on Azure
**Project 08 — Cloud Infrastructure Engineering**

![Terraform](https://img.shields.io/badge/Terraform-1.17.3-844FBA?style=for-the-badge)
![azurerm](https://img.shields.io/badge/azurerm-5.16.0-0078D4?style=for-the-badge)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge)
![Region](https://img.shields.io/badge/Region-indiasouthcentral-2EA043?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

### [📖 README](../README.md) &nbsp;·&nbsp; [📑 Visual Index](../Terraform-INDEX.md) &nbsp;·&nbsp; [🧹 Cleanup](cleanup.md)

</div>

---

| Mark | Meaning |
|:---:|---|
| ✅ | The command or its output is visible in the screenshot |
| 📝 | The screenshot shows the result, not the exact command |

In a new Cloud Shell session, run first:

```bash
export ARM_SUBSCRIPTION_ID=$(az account show --query id -o tsv)
cd ~/08-terraform-iac-azure/terraform
```

### Step 1 — Check the Cloud Shell session &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 1** | Ephemeral session |


### Step 2 — Cloud Shell storage options &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🌐 Azure Portal | **Exhibit 2** | Mount option available |


### Step 3 — Read the allowed regions &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 3** | Five regions |

```bash
az policy assignment list --query "[].parameters.listOfAllowedLocations.value" -o json
```

### Step 4 — Create persistent storage &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 4** | Share <code>cloudshell</code> created |

```bash
SA=stciep08$RANDOM
az group create -n rg-cloudshell-storage -l uaenorth -o table
az storage account create -n $SA -g rg-cloudshell-storage -l uaenorth --sku Standard_LRS --kind StorageV2 --min-tls-version TLS1_2 --allow-blob-public-access false -o none
az storage share-rm create --storage-account $SA -g rg-cloudshell-storage -n cloudshell --quota 6 -o table
```

### Step 5 — Check vCPU quota and VM size &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 5** | 2 of 6 vCPUs used |

```bash
az vm list-usage -l indiasouthcentral --query "[?contains(localName,'Total Regional vCPUs') || contains(localName,'Bsv2')].{Name:localName, Used:currentValue, Limit:limit}" -o table
az vm list-skus -l indiasouthcentral --size Standard_B2ls_v2 --query "[].{SKU:name, Restriction:restrictions[0].reasonCode}" -o table
```

### Step 6 — Initialize and validate &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 6** | Valid |

```bash
export ARM_SUBSCRIPTION_ID=$(az account show --query id -o tsv)
terraform init
terraform validate
```

### Step 7 — Review the plan &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 7** | 10 to add |

```bash
terraform plan -out=tfplan
```

### Step 8 — Apply the plan &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 8** | 10 added |

```bash
terraform apply tfplan
```

### Step 9 — Verify state, HTTP and SSH rule &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 9** | 200 OK, SSH blocked |

```bash
terraform state list
IP=$(terraform output -raw public_ip)
curl -i --retry 10 --retry-delay 15 --retry-all-errors http://$IP
timeout 8 bash -c "</dev/tcp/$IP/22" 2>/dev/null && echo "SSH OPEN" || echo "SSH BLOCKED"
```

### Step 10 — Open the website from my PC &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 💻 Command Prompt | **Exhibit 10** | 200 OK |

```cmd
curl.exe -i http://<VM_PUBLIC_IP>
```

### Step 11 — Plan an SSH key change &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 12** | 1 to add, 1 to destroy |

```bash
ssh-keygen -t ed25519 -f ~/.ssh/cie_p08 -C cie-p08
terraform plan -lock-timeout=5m -out=tfplan
```

### Step 12 — Apply the key change &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 13** | VM replaced |

```bash
terraform apply tfplan
```

### Step 13 — Log in over SSH from my PC &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 💻 Command Prompt | **Exhibit 11** | nginx active |

```cmd
ssh -i "%USERPROFILE%\.ssh\cie_p08" azureuser@<VM_PUBLIC_IP> "hostname && systemctl is-active nginx"
```

### Step 14 — Destroy the project &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 14** | 10 destroyed |

```bash
terraform destroy -lock-timeout=5m
```

### Step 15 — Prove the group is gone &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ Cloud Shell | **Exhibit 15** | false |

```bash
az group exists -n rg-cie-p08-terraform
```

---

<div align="center">

[⬆️ Back to top](#top)

☁️ **[Microsoft Azure](https://azure.microsoft.com)** · 🟪 **[Terraform documentation](https://developer.hashicorp.com/terraform/docs)**

</div>
