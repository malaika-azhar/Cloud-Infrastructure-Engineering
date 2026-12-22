<a id="top"></a>
<div align="center">

# ⌨️ Project 07 — Commands
### Docker Containerization on Azure
**Project 07 — Cloud Infrastructure Engineering**

![Azure_CLI](https://img.shields.io/badge/Azure_CLI-Cloud_Shell-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-VM-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Commands-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04_VM-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

**Every step of this project in order, with where it ran, the command, and which exhibit proves it.**

### [📖 README](../README.md) &nbsp;·&nbsp; [📑 Visual Index](../Docker-INDEX.md) &nbsp;·&nbsp; [🧹 Cleanup](cleanup.md)

</div>

---

## 🧭 How to Read This File

| Mark | Meaning |
|:---:|---|
| ✅ | The command or its output is visible in the screenshots. The exhibit number is given. |
| 📝 | The screenshot shows the result, but not the command. It is written from the lab steps and may differ from what was typed. |

| 📍 Where it ran | Shown as |
|---|:---:|
| Azure Cloud Shell (Bash) | ☁️ **Cloud Shell** |
| Inside the Ubuntu VM over SSH | 🖥️ **VM** |
| Windows Command Prompt | 💻 **Command Prompt** |

---

## 📊 At a Glance

| 🔵 Setup | 🟢 Docker | 🟠 Docker Compose | 🟣 Container Registry | 🟡 Tests | 🧹 Cleanup |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **Steps 1-7** | **Steps 8-12** | **Steps 13-15** | **Steps 16-21** | **Steps 22-26** | **Step 27** |

```mermaid
flowchart LR
    S1["🔵 Setup<br/>1-7"]:::c1 --> S2["🟢 Docker<br/>8-12"]:::c2 --> S3["🟠 Docker Compose<br/>13-15"]:::c3 --> S4["🟣 Container Registry<br/>16-21"]:::c4 --> S5["🟡 Tests<br/>22-26"]:::c5 --> S6["🧹 Cleanup<br/>27"]:::c6
    classDef c1 fill:#2C3E70,color:#FFFFFF
    classDef c2 fill:#117864,color:#FFFFFF
    classDef c3 fill:#B9770E,color:#FFFFFF
    classDef c4 fill:#76448A,color:#FFFFFF
    classDef c5 fill:#9A7D0A,color:#FFFFFF
    classDef c6 fill:#943126,color:#FFFFFF
```
<p align="center"><em>Order of the steps. Step numbers match the README.</em></p>

---

## 🔵 Setup &nbsp;·&nbsp; Steps 1-7

### Step 1 — Check quota and existing resources &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 1, 2** | 2 of 6 vCPUs used |

```bash
az account show --query "{Subscription:name, State:state}" -o table
az vm list-usage --location indiasouthcentral -o table | grep -iE "CurrentValue|Total Regional vCPUs|Bsv2"
az group list --query "[].{Name:name, Region:location}" -o table
az vm list -d --query "[].{Name:name, RG:resourceGroup, Size:hardwareProfile.vmSize, Power:powerState}" -o table
```

### Step 2 — Create the resource group &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 3** | Three tags, Succeeded |

```bash
az group create -n rg-cie-p07-docker --location indiasouthcentral --tags project=cie-p07 owner=malaika env=lab
```

### Step 3 — Prepare the Windows machine &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 💻 **Command Prompt** | **Exhibit 4, 5** | PowerShell failed, CMD used |

```bash
curl https://api.ipify.org
ssh -V
DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow
```

### Step 4 — Create the NSG rules &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 6** | 22 from my IP, 80 from Internet |

```bash
az network nsg create -g rg-cie-p07-docker -n nsg-cie-p07
az network nsg rule create -g rg-cie-p07-docker --nsg-name nsg-cie-p07 -n allow-ssh-myip --priority 100 --protocol Tcp --destination-port-ranges 22 --source-address-prefixes <MY_PUBLIC_IP>/32 --access Allow
az network nsg rule create -g rg-cie-p07-docker --nsg-name nsg-cie-p07 -n allow-http --priority 110 --protocol Tcp --destination-port-ranges 80 --source-address-prefixes Internet --access Allow
```

### Step 5 — Create an SSH key pair &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 💻 **Command Prompt** | **Exhibit 7** | Key cie_p07 with passphrase |

```bash
ssh-keygen -t ed25519 -f "%USERPROFILE%\.ssh\cie_p07"
```

### Step 6 — Create the VM &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 8** | Running, SystemAssigned identity |

```bash
az vm create -g rg-cie-p07-docker -n vm-cie-p07 --location indiasouthcentral --image Canonical:ubuntu-24_04-lts:server:latest --size Standard_B2ls_v2 --admin-username azureuser --authentication-type ssh --ssh-key-values "$PUBKEY" --nsg nsg-cie-p07 --public-ip-sku Standard --assign-identity --tags project=cie-p07 owner=malaika env=lab -o none
```

### Step 7 — Connect over SSH &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 💻 **Command Prompt** | **Exhibit 9** | Login on the second attempt |

```bash
ssh -i "%USERPROFILE%\.ssh\cie_p07" azureuser@<VM_PUBLIC_IP>
```

## 🟢 Docker &nbsp;·&nbsp; Steps 8-12

### Step 8 — Install Docker and Compose &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 10** | Packages installed |

```bash
sudo apt-get update && sudo apt-get install -y docker.io docker-compose-v2
```

### Step 9 — Verify Docker &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 11** | Active, hello-world ran |

```bash
docker --version
docker compose version
sudo systemctl is-active docker
sudo docker run --rm hello-world
```

### Step 10 — Write the app and Dockerfile &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 12** | Non-root image definition |

```bash
ls -l
cat Dockerfile
```

### Step 11 — Build the image &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 13** | cie-p07-app:v1 built |

```bash
sudo docker build -t cie-p07-app:v1 .
```

### Step 12 — Check the health endpoint &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 14** | 200 OK |

```bash
sudo docker run -d --name apptest -p 80:8000 cie-p07-app:v1
curl -i http://localhost/health
sudo docker ps
```

## 🟠 Docker Compose &nbsp;·&nbsp; Steps 13-15

### Step 13 — Check the Compose file &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 15** | COMPOSE-OK |

```bash
ls -a
sudo docker compose config -q && echo COMPOSE-OK
```

### Step 14 — Start the app and database &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 16** | db healthy, count 1 |

```bash
sudo docker compose up -d --wait
sudo docker compose ps
curl -i http://localhost
```

### Step 15 — Recreate the containers &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 17** | Data kept, count 2 then 3 |

```bash
sudo docker compose down && sudo docker compose up -d --wait
curl http://localhost
sudo docker volume ls
```

## 🟣 Container Registry &nbsp;·&nbsp; Steps 16-21

### Step 16 — Register the ACR provider &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 18, 19** | Error, then Registered |

```bash
az provider register -n Microsoft.ContainerRegistry --wait
```

### Step 17 — Create the registry &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 20** | Basic, admin disabled |

```bash
az acr create -g rg-cie-p07-docker -n acrciep0718221 --sku Basic
```

### Step 18 — Assign the AcrPush role &nbsp; 📝

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 21** | AcrPush listed |

```bash
az role assignment create --assignee <VM_PRINCIPAL_ID> --role AcrPush --scope <ACR_RESOURCE_ID>
```

### Step 19 — Log in to ACR from the VM &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 22, 23, 24** | Failed once, then succeeded |

```bash
getent hosts acrciep0718221.azurecr.io; curl -sS -i https://acrciep0718221.azurecr.io/v2/ | head -n 5
sudo az login --identity -o none && sudo az acr login -n acrciep0718221
```

### Step 20 — Push the image &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** and ☁️ **Cloud Shell** | **Exhibit 25, 26** | Tag v1 in the registry |

```bash
# VM
sudo docker tag cie-p07-app:v1 acrciep0718221.azurecr.io/cie-p07-app:v1
sudo docker push acrciep0718221.azurecr.io/cie-p07-app:v1
# Cloud Shell
az acr repository show-tags -n acrciep0718221 --repository cie-p07-app -o table
```

### Step 21 — Pull it back and run it &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 27, 28** | Same digest, app runs |

```bash
sudo docker compose down
sudo docker rmi cie-p07-app:v1 acrciep0718221.azurecr.io/cie-p07-app:v1
sudo docker pull acrciep0718221.azurecr.io/cie-p07-app:v1
sed -i 's#image: cie-p07-app:v1#image: acrciep0718221.azurecr.io/cie-p07-app:v1#' compose.yaml
sudo docker compose up -d --wait
sudo docker compose ps
curl -s http://localhost
```

## 🟡 Tests &nbsp;·&nbsp; Steps 22-26

### Step 22 — Open the app from outside &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** and 💻 **Command Prompt** | **Exhibit 29, 30, 31** | 200 OK |

```bash
curl -i -m 10 http://<VM_PUBLIC_IP>
```

### Step 23 — Record the code and Compose file &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 32, 33** | Files shown |

```bash
cat compose.yaml app.py requirements.txt
```

### Step 24 — Stop the database &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| 🖥️ **VM** | **Exhibit 34** | 503, then 200 |

```bash
sudo docker compose stop db
curl -i -s -m 15 http://localhost
sudo docker compose start db
sudo docker compose up -d --wait
curl -i -s -m 15 http://localhost
```

### Step 25 — Restart the VM &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 35** | App recovered |

```bash
az vm restart -g rg-cie-p07-docker -n vm-cie-p07 && sleep 60 && curl -i -m 15 http://<VM_PUBLIC_IP>
```

### Step 26 — Try SSH from another address &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 36** | SSH BLOCKED |

```bash
timeout 8 bash -c '</dev/tcp/<VM_PUBLIC_IP>/22' && echo "SSH OPEN" || echo "SSH BLOCKED"
```

## 🧹 Cleanup &nbsp;·&nbsp; Step 27

### Step 27 — Delete the resource group &nbsp; ✅

| 📍 Where | 🖼️ Proof | Result |
|:---:|:---:|---|
| ☁️ **Cloud Shell** | **Exhibit 37** | az group exists: false |

```bash
az group delete -n rg-cie-p07-docker --yes && az group exists -n rg-cie-p07-docker
```

---

<div align="center">

[⬆️ Back to top](#top) &nbsp;·&nbsp; [📖 README](../README.md) &nbsp;·&nbsp; [📑 Visual Index](../Docker-INDEX.md) &nbsp;·&nbsp; [🧹 Cleanup](cleanup.md)

☁️ **[Microsoft Azure](https://azure.microsoft.com)** · 🐳 **[Docker documentation](https://docs.docker.com/)**

</div>
