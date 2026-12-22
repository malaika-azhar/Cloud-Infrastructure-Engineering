<a id="top"></a>
<div align="center">

# 🐳 Project 07 — Index
### Docker Containerization on Azure
**Project 07 — Cloud Infrastructure Engineering**

![Azure](https://img.shields.io/badge/Azure-VM-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![ACR](https://img.shields.io/badge/ACR-Basic-0A6EBD?style=for-the-badge)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

**Quick guide to every step and screenshot in this project.**

### [📖 Open the full README](README.md) &nbsp;·&nbsp; [⌨️ Commands](commands/commands.md) &nbsp;·&nbsp; [🧹 Cleanup](commands/cleanup.md)

</div>

---

| 🧩 Modules | 🪜 Steps | 🖼️ Screenshots |
|:---:|:---:|:---:|
| **5** | **27** | **37** |

**🧩 Lab:** one Ubuntu VM · Flask and MySQL containers with Docker Compose · one Azure Container Registry · failure, restart and SSH tests · resource group deleted at the end

## 📑 Step Index

| # | Step | Module | Result | Evidence |
|:---:|---|---|---|---|
| 1 | Check quota and existing resources | 🔵 Module 1 | 2 of 6 vCPUs used | [Exhibit 1](#ex1) [Exhibit 2](#ex2) |
| 2 | Create the resource group | 🔵 Module 1 | Three tags, Succeeded | [Exhibit 3](#ex3) |
| 3 | Prepare the Windows machine | 🔵 Module 1 | PowerShell failed, CMD used | [Exhibit 4](#ex4) [Exhibit 5](#ex5) |
| 4 | Create the NSG rules | 🔵 Module 1 | 22 from my IP, 80 from Internet | [Exhibit 6](#ex6) |
| 5 | Create an SSH key pair | 🔵 Module 1 | Key cie_p07 with passphrase | [Exhibit 7](#ex7) |
| 6 | Create the VM | 🔵 Module 1 | Running, SystemAssigned identity | [Exhibit 8](#ex8) |
| 7 | Connect over SSH | 🔵 Module 1 | Login on the second attempt | [Exhibit 9](#ex9) |
| 8 | Install Docker and Compose | 🟢 Module 2 | Packages installed | [Exhibit 10](#ex10) |
| 9 | Verify Docker | 🟢 Module 2 | Active, hello-world ran | [Exhibit 11](#ex11) |
| 10 | Write the app and Dockerfile | 🟢 Module 2 | Non-root image definition | [Exhibit 12](#ex12) |
| 11 | Build the image | 🟢 Module 2 | cie-p07-app:v1 built | [Exhibit 13](#ex13) |
| 12 | Check the health endpoint | 🟢 Module 2 | 200 OK | [Exhibit 14](#ex14) |
| 13 | Check the Compose file | 🟠 Module 3 | COMPOSE-OK | [Exhibit 15](#ex15) |
| 14 | Start the app and database | 🟠 Module 3 | db healthy, count 1 | [Exhibit 16](#ex16) |
| 15 | Recreate the containers | 🟠 Module 3 | Data kept, count 2 then 3 | [Exhibit 17](#ex17) |
| 16 | Register the ACR provider | 🟣 Module 4 | Error, then Registered | [Exhibit 18](#ex18) [Exhibit 19](#ex19) |
| 17 | Create the registry | 🟣 Module 4 | Basic, admin disabled | [Exhibit 20](#ex20) |
| 18 | Assign the AcrPush role | 🟣 Module 4 | AcrPush listed | [Exhibit 21](#ex21) |
| 19 | Log in to ACR from the VM | 🟣 Module 4 | Failed once, then succeeded | [Exhibit 22](#ex22) [Exhibit 23](#ex23) [Exhibit 24](#ex24) |
| 20 | Push the image | 🟣 Module 4 | Tag v1 in the registry | [Exhibit 25](#ex25) [Exhibit 26](#ex26) |
| 21 | Pull it back and run it | 🟣 Module 4 | Same digest, app runs | [Exhibit 27](#ex27) [Exhibit 28](#ex28) |
| 22 | Open the app from outside | 🟡 Module 5 | 200 OK | [Exhibit 29](#ex29) [Exhibit 30](#ex30) [Exhibit 31](#ex31) |
| 23 | Record the code and Compose file | 🟡 Module 5 | Files shown | [Exhibit 32](#ex32) [Exhibit 33](#ex33) |
| 24 | Stop the database | 🟡 Module 5 | 503, then 200 | [Exhibit 34](#ex34) |
| 25 | Restart the VM | 🟡 Module 5 | App recovered | [Exhibit 35](#ex35) |
| 26 | Try SSH from another address | 🟡 Module 5 | SSH BLOCKED | [Exhibit 36](#ex36) |
| 27 | Delete the resource group | 🧹 Cleanup | az group exists: false | [Exhibit 37](#ex37) |

---

## 🔵 Module 1 — Setup

Exhibits 1 to 9.

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex1"></a><a href="Screenshots/ss-01-quota-check.png"><img src="Screenshots/ss-01-quota-check.png" alt="Exhibit 1" width="420"></a><br><b>Exhibit 1 — vCPU quota and existing resource groups</b><br><sub>Regional vCPUs: 2 used of 6. Four resource groups exist before the lab</sub></td>
<td align="center" valign="top" width="50%"><a id="ex2"></a><a href="Screenshots/ss-02-existing-vm-check.png"><img src="Screenshots/ss-02-existing-vm-check.png" alt="Exhibit 2" width="420"></a><br><b>Exhibit 2 — Existing VM is deallocated</b><br><sub>The older VM <code>lab-server</code> is deallocated</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex3"></a><a href="Screenshots/ss-03-resource-group.png"><img src="Screenshots/ss-03-resource-group.png" alt="Exhibit 3" width="420"></a><br><b>Exhibit 3 — Resource group with tags</b><br><sub><code>Succeeded</code>, with the three tags</sub></td>
<td align="center" valign="top" width="50%"><a id="ex4"></a><a href="Screenshots/ss-04-powershell-error-cmd-ssh.png"><img src="Screenshots/ss-04-powershell-error-cmd-ssh.png" alt="Exhibit 4" width="420"></a><br><b>Exhibit 4 — PowerShell error; SSH client checked in CMD</b><br><sub>PowerShell failed to load, so Command Prompt was used. OpenSSH 9.5 is available</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex5"></a><a href="Screenshots/ss-05-dism-error-740.png"><img src="Screenshots/ss-05-dism-error-740.png" alt="Exhibit 5" width="420"></a><br><b>Exhibit 5 — DISM and sfc need elevation</b><br><sub><code>DISM</code> and <code>sfc</code> need an elevated prompt</sub></td>
<td align="center" valign="top" width="50%"><a id="ex6"></a><a href="Screenshots/ss-06-nsg-rules.png"><img src="Screenshots/ss-06-nsg-rules.png" alt="Exhibit 6" width="420"></a><br><b>Exhibit 6 — NSG rules for ports 22 and 80</b><br><sub>Port 22 from one address (blurred), port 80 from <code>Internet</code></sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex7"></a><a href="Screenshots/ss-07-ssh-key.png"><img src="Screenshots/ss-07-ssh-key.png" alt="Exhibit 7" width="420"></a><br><b>Exhibit 7 — SSH key pair created</b><br><sub>Key <code>cie_p07</code> created with a passphrase</sub></td>
<td align="center" valign="top" width="50%"><a id="ex8"></a><a href="Screenshots/ss-08-vm-created.png"><img src="Screenshots/ss-08-vm-created.png" alt="Exhibit 8" width="420"></a><br><b>Exhibit 8 — VM running with system-assigned identity</b><br><sub><code>VM running</code>, identity <code>SystemAssigned</code></sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex9"></a><a href="Screenshots/ss-09-ssh-login.png"><img src="Screenshots/ss-09-ssh-login.png" alt="Exhibit 9" width="420"></a><br><b>Exhibit 9 — SSH login to the VM</b><br><sub>Login succeeded on the second attempt. Ubuntu 24.04.5</sub></td>
</tr>
</table>

---

## 🟢 Module 2 — Docker

Exhibits 10 to 14.

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex10"></a><a href="Screenshots/ss-10-docker-install.png"><img src="Screenshots/ss-10-docker-install.png" alt="Exhibit 10" width="420"></a><br><b>Exhibit 10 — Docker and Compose installed</b><br><sub>Packages <code>docker.io</code> and <code>docker-compose-v2</code> set up</sub></td>
<td align="center" valign="top" width="50%"><a id="ex11"></a><a href="Screenshots/ss-11-docker-verify.png"><img src="Screenshots/ss-11-docker-verify.png" alt="Exhibit 11" width="420"></a><br><b>Exhibit 11 — Versions and hello-world</b><br><sub>Service <code>active</code> and <code>hello-world</code> ran</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex12"></a><a href="Screenshots/ss-12-app-files.png"><img src="Screenshots/ss-12-app-files.png" alt="Exhibit 12" width="420"></a><br><b>Exhibit 12 — Application files and Dockerfile</b><br><sub>The image installs requirements first and runs as <code>appuser</code>, not root</sub></td>
<td align="center" valign="top" width="50%"><a id="ex13"></a><a href="Screenshots/ss-13-image-build.png"><img src="Screenshots/ss-13-image-build.png" alt="Exhibit 13" width="420"></a><br><b>Exhibit 13 — Image cie-p07-app:v1 built</b><br><sub><code>Successfully tagged cie-p07-app:v1</code></sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex14"></a><a href="Screenshots/ss-14-app-health-check.png"><img src="Screenshots/ss-14-app-health-check.png" alt="Exhibit 14" width="420"></a><br><b>Exhibit 14 — Single container health check</b><br><sub>Test container <code>apptest</code> returns <code>200 OK</code> and <code>OK</code></sub></td>
</tr>
</table>

---

## 🟠 Module 3 — Docker Compose

Exhibits 15 to 17.

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex15"></a><a href="Screenshots/ss-15-compose-config.png"><img src="Screenshots/ss-15-compose-config.png" alt="Exhibit 15" width="420"></a><br><b>Exhibit 15 — Compose configuration check</b><br><sub><code>.env</code> and <code>compose.yaml</code> present, check returns <code>COMPOSE-OK</code></sub></td>
<td align="center" valign="top" width="50%"><a id="ex16"></a><a href="Screenshots/ss-16-compose-running.png"><img src="Screenshots/ss-16-compose-running.png" alt="Exhibit 16" width="420"></a><br><b>Exhibit 16 — App and database running</b><br><sub><code>db</code> is healthy, the page shows <code>Visits saved in MySQL: 1</code></sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex17"></a><a href="Screenshots/ss-17-data-persistence.png"><img src="Screenshots/ss-17-data-persistence.png" alt="Exhibit 17" width="420"></a><br><b>Exhibit 17 — Data kept across recreate</b><br><sub>The count goes to 2, then 3 after a second recreate. Volume <code>app_dbdata</code> holds the data</sub></td>
</tr>
</table>

---

## 🟣 Module 4 — Container Registry

Exhibits 18 to 28.

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex18"></a><a href="Screenshots/ss-18-acr-provider-error.png"><img src="Screenshots/ss-18-acr-provider-error.png" alt="Exhibit 18" width="420"></a><br><b>Exhibit 18 — ACR provider not registered</b><br><sub>The first attempt failed with <code>MissingSubscriptionRegistration</code></sub></td>
<td align="center" valign="top" width="50%"><a id="ex19"></a><a href="Screenshots/ss-19-acr-provider-registered.png"><img src="Screenshots/ss-19-acr-provider-registered.png" alt="Exhibit 19" width="420"></a><br><b>Exhibit 19 — Provider registered</b><br><sub><code>Microsoft.ContainerRegistry</code> is <code>Registered</code></sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex20"></a><a href="Screenshots/ss-20-acr-created.png"><img src="Screenshots/ss-20-acr-created.png" alt="Exhibit 20" width="420"></a><br><b>Exhibit 20 — ACR Basic, admin disabled</b><br><sub>Basic, <code>Admin: False</code>, <code>Succeeded</code></sub></td>
<td align="center" valign="top" width="50%"><a id="ex21"></a><a href="Screenshots/ss-21-acrpush-role.png"><img src="Screenshots/ss-21-acrpush-role.png" alt="Exhibit 21" width="420"></a><br><b>Exhibit 21 — AcrPush role</b><br><sub>Role <code>AcrPush</code></sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex22"></a><a href="Screenshots/ss-22-acr-login-error.png"><img src="Screenshots/ss-22-acr-login-error.png" alt="Exhibit 22" width="420"></a><br><b>Exhibit 22 — First ACR login failure</b><br><sub>The first login could not reach the registry</sub></td>
<td align="center" valign="top" width="50%"><a id="ex23"></a><a href="Screenshots/ss-23-acr-dns-check.png"><img src="Screenshots/ss-23-acr-dns-check.png" alt="Exhibit 23" width="420"></a><br><b>Exhibit 23 — DNS and HTTPS reachability (401)</b><br><sub>The name resolves and <code>/v2/</code> returns <code>401</code>, so the registry is reachable</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex24"></a><a href="Screenshots/ss-24-acr-login.png"><img src="Screenshots/ss-24-acr-login.png" alt="Exhibit 24" width="420"></a><br><b>Exhibit 24 — Login succeeded with managed identity</b><br><sub><code>Login Succeeded</code></sub></td>
<td align="center" valign="top" width="50%"><a id="ex25"></a><a href="Screenshots/ss-25-acr-push.png"><img src="Screenshots/ss-25-acr-push.png" alt="Exhibit 25" width="420"></a><br><b>Exhibit 25 — Image pushed</b><br><sub>Pushed, digest <code>sha256:74e8c3...</code></sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex26"></a><a href="Screenshots/ss-26-acr-tags.png"><img src="Screenshots/ss-26-acr-tags.png" alt="Exhibit 26" width="420"></a><br><b>Exhibit 26 — Tag v1 listed in ACR</b><br><sub>The registry lists tag <code>v1</code></sub></td>
<td align="center" valign="top" width="50%"><a id="ex27"></a><a href="Screenshots/ss-27-acr-pull.png"><img src="Screenshots/ss-27-acr-pull.png" alt="Exhibit 27" width="420"></a><br><b>Exhibit 27 — Image pulled from ACR</b><br><sub>Local image deleted, then pulled with the same digest</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex28"></a><a href="Screenshots/ss-28-acr-run.png"><img src="Screenshots/ss-28-acr-run.png" alt="Exhibit 28" width="420"></a><br><b>Exhibit 28 — App running from the ACR image</b><br><sub><code>web</code> runs from the ACR image, count 6</sub></td>
</tr>
</table>

---

## 🟡 Module 5 — Tests

Exhibits 29 to 36.

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex29"></a><a href="Screenshots/ss-29-public-url.png"><img src="Screenshots/ss-29-public-url.png" alt="Exhibit 29" width="420"></a><br><b>Exhibit 29 — VM public URL</b><br><sub>The VM address (blurred)</sub></td>
<td align="center" valign="top" width="50%"><a id="ex30"></a><a href="Screenshots/ss-30-public-test.png"><img src="Screenshots/ss-30-public-test.png" alt="Exhibit 30" width="420"></a><br><b>Exhibit 30 — HTTP 200 from Cloud Shell</b><br><sub><code>200 OK</code> from Cloud Shell, count 8</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex31"></a><a href="Screenshots/ss-31-public-test-pc.png"><img src="Screenshots/ss-31-public-test-pc.png" alt="Exhibit 31" width="420"></a><br><b>Exhibit 31 — HTTP 200 from Windows</b><br><sub><code>200 OK</code> from my Windows machine, count 10</sub></td>
<td align="center" valign="top" width="50%"><a id="ex32"></a><a href="Screenshots/ss-32-app-code.png"><img src="Screenshots/ss-32-app-code.png" alt="Exhibit 32" width="420"></a><br><b>Exhibit 32 — app.py and requirements.txt</b><br><sub><code>app.py</code> and <code>requirements.txt</code></sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex33"></a><a href="Screenshots/ss-33-compose-file.png"><img src="Screenshots/ss-33-compose-file.png" alt="Exhibit 33" width="420"></a><br><b>Exhibit 33 — compose.yaml</b><br><sub>Passwords come from variables, the database has a health check</sub></td>
<td align="center" valign="top" width="50%"><a id="ex34"></a><a href="Screenshots/ss-34-db-failure-test.png"><img src="Screenshots/ss-34-db-failure-test.png" alt="Exhibit 34" width="420"></a><br><b>Exhibit 34 — 503 on database stop, then recovery</b><br><sub><code>503 Database not connected</code>, then <code>200</code> with count 11</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex35"></a><a href="Screenshots/ss-35-reboot-recovery.png"><img src="Screenshots/ss-35-reboot-recovery.png" alt="Exhibit 35" width="420"></a><br><b>Exhibit 35 — Recovery after VM restart</b><br><sub><code>200 OK</code> and count 12, with no manual container start</sub></td>
<td align="center" valign="top" width="50%"><a id="ex36"></a><a href="Screenshots/ss-36-ssh-blocked.png"><img src="Screenshots/ss-36-ssh-blocked.png" alt="Exhibit 36" width="420"></a><br><b>Exhibit 36 — SSH blocked from Cloud Shell</b><br><sub>Cloud Shell is not the allowed address: <code>SSH BLOCKED</code></sub></td>
</tr>
</table>

---

## 🧹 Cleanup

Exhibit 37.

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex37"></a><a href="Screenshots/ss-37-rg-deleted.png"><img src="Screenshots/ss-37-rg-deleted.png" alt="Exhibit 37" width="420"></a><br><b>Exhibit 37 — Resource group deleted</b><br><sub><code>false</code>: the resource group no longer exists</sub></td>
</tr>
</table>

---

## 🎯 Verification Checklist

| Check | Method | Module | Status |
|---|---|---|---|
| App answers on the health endpoint | `curl` on the VM | Module 2 | ✅ 200 OK |
| App and database run together | `docker compose ps` | Module 3 | ✅ db healthy |
| Data survives recreate | `compose down` and `up` | Module 3 | ✅ Count kept rising |
| Registry admin user is off | `az` output | Module 4 | ✅ False |
| Image pushed and pulled | Docker and `az` | Module 4 | ✅ Same digest |
| Reachable from outside the VM | `curl` | Module 5 | ✅ 200 OK |
| Database failure handled | Stop `db` | Module 5 | ✅ 503, then 200 |
| Recovery after restart | `az vm restart` | Module 5 | ✅ 200 OK |
| SSH closed to other addresses | Cloud Shell test | Module 5 | ✅ Blocked |
| Project group deleted | `az group exists` | Cleanup | ✅ false |

> [!NOTE]
> Public IP addresses, the subscription ID, my email and my tenant name are blurred. Commands marked 📝 are not visible in any screenshot.

---

<div align="center">

[⬆️ Back to top](#top) &nbsp;·&nbsp; [📖 Full README](README.md) &nbsp;·&nbsp; [⌨️ Commands](commands/commands.md)

☁️ **[Microsoft Azure](https://azure.microsoft.com)** · 🐳 **[Docker documentation](https://docs.docker.com/)**

</div>
