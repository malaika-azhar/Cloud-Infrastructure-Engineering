<a id="top"></a>
<div align="center">

# 🏗️ Project 08 — Index
### Infrastructure as Code with Terraform on Azure
**Project 08 — Cloud Infrastructure Engineering**

![Terraform](https://img.shields.io/badge/Terraform-1.17.3-844FBA?style=for-the-badge)
![azurerm](https://img.shields.io/badge/azurerm-5.16.0-0078D4?style=for-the-badge)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge)
![Region](https://img.shields.io/badge/Region-indiasouthcentral-2EA043?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

### [📖 README](README.md) &nbsp;·&nbsp; [⌨️ Commands](commands/commands.md) &nbsp;·&nbsp; [🧹 Cleanup](commands/cleanup.md)

</div>

---

## 📑 Step Index

| # | Step | Module | Result | Evidence |
|:---:|---|---|---|---|
| 1 | Check the Cloud Shell session | ⚪ Storage Setup | Ephemeral session | [Exhibit 1](#ex1) |
| 2 | Cloud Shell storage options | ⚪ Storage Setup | Mount option available | [Exhibit 2](#ex2) |
| 3 | Read the allowed regions | ⚪ Storage Setup | Five regions | [Exhibit 3](#ex3) |
| 4 | Create persistent storage | ⚪ Storage Setup | Share <code>cloudshell</code> created | [Exhibit 4](#ex4) |
| 5 | Check vCPU quota and VM size | 🔵 Provision | 2 of 6 vCPUs used | [Exhibit 5](#ex5) |
| 6 | Initialize and validate | 🔵 Provision | Valid | [Exhibit 6](#ex6) |
| 7 | Review the plan | 🔵 Provision | 10 to add | [Exhibit 7](#ex7) |
| 8 | Apply the plan | 🔵 Provision | 10 added | [Exhibit 8](#ex8) |
| 9 | Verify state, HTTP and SSH rule | 🟢 Verify | 200 OK, SSH blocked | [Exhibit 9](#ex9) |
| 10 | Open the website from my PC | 🟢 Verify | 200 OK | [Exhibit 10](#ex10) |
| 11 | Plan an SSH key change | 🟠 Change | 1 to add, 1 to destroy | [Exhibit 12](#ex12) |
| 12 | Apply the key change | 🟠 Change | VM replaced | [Exhibit 13](#ex13) |
| 13 | Log in over SSH from my PC | 🟢 Verify | nginx active | [Exhibit 11](#ex11) |
| 14 | Destroy the project | 🧹 Cleanup | 10 destroyed | [Exhibit 14](#ex14) |
| 15 | Prove the group is gone | 🧹 Cleanup | false | [Exhibit 15](#ex15) |

---

## ⚪ Storage Setup

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex1"></a><a href="Azure/08-terraform-iac-azure/Screenshots/setup-01-ephemeral-session.png"><img src="Azure/08-terraform-iac-azure/Screenshots/setup-01-ephemeral-session.png" alt="Exhibit 1" width="420"></a><br><b>Exhibit 1 — Check the Cloud Shell session</b><br><sub>Cloud Shell warns that files will not persist</sub></td>
<td align="center" valign="top" width="50%"><a id="ex2"></a><a href="Azure/08-terraform-iac-azure/Screenshots/setup-02-cloudshell-storage-options.png"><img src="Azure/08-terraform-iac-azure/Screenshots/setup-02-cloudshell-storage-options.png" alt="Exhibit 2" width="420"></a><br><b>Exhibit 2 — Cloud Shell storage options</b><br><sub>The portal offers to mount a storage account</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex3"></a><a href="Azure/08-terraform-iac-azure/Screenshots/setup-03-allowed-regions.png"><img src="Azure/08-terraform-iac-azure/Screenshots/setup-03-allowed-regions.png" alt="Exhibit 3" width="420"></a><br><b>Exhibit 3 — Read the allowed regions</b><br><sub>The policy list includes <code>indiasouthcentral</code> and <code>uaenorth</code></sub></td>
<td align="center" valign="top" width="50%"><a id="ex4"></a><a href="Azure/08-terraform-iac-azure/Screenshots/setup-04-storage-created.png"><img src="Azure/08-terraform-iac-azure/Screenshots/setup-04-storage-created.png" alt="Exhibit 4" width="420"></a><br><b>Exhibit 4 — Create persistent storage</b><br><sub>Storage account and file share in <code>uaenorth</code></sub></td>
</tr>
</table>

---

## 🔵 Provision

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex5"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-01-quota-check.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-01-quota-check.png" alt="Exhibit 5" width="420"></a><br><b>Exhibit 5 — Check vCPU quota and VM size</b><br><sub>Bsv2 2 of 10, regional 2 of 6, <code>Standard_B2ls_v2</code> not restricted</sub></td>
<td align="center" valign="top" width="50%"><a id="ex6"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-02-init-validate.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-02-init-validate.png" alt="Exhibit 6" width="420"></a><br><b>Exhibit 6 — Initialize and validate</b><br><sub>azurerm <code>5.16.0</code> installed, configuration is valid</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex7"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-03-plan.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-03-plan.png" alt="Exhibit 7" width="420"></a><br><b>Exhibit 7 — Review the plan</b><br><sub><code>Plan: 10 to add, 0 to change, 0 to destroy</code></sub></td>
<td align="center" valign="top" width="50%"><a id="ex8"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-04-apply.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-04-apply.png" alt="Exhibit 8" width="420"></a><br><b>Exhibit 8 — Apply the plan</b><br><sub><code>Apply complete</code>, 10 resources added</sub></td>
</tr>
</table>

---

## 🟢 Verify

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex9"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-05-verify.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-05-verify.png" alt="Exhibit 9" width="420"></a><br><b>Exhibit 9 — Verify state, HTTP and SSH rule</b><br><sub>10 resources in state, <code>200 OK</code>, <code>SSH BLOCKED</code> from Cloud Shell</sub></td>
<td align="center" valign="top" width="50%"><a id="ex10"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-06-website-from-pc.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-06-website-from-pc.png" alt="Exhibit 10" width="420"></a><br><b>Exhibit 10 — Open the website from my PC</b><br><sub><code>200 OK</code> with the Project 08 page</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="50%"><a id="ex11"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-07-ssh-login.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-07-ssh-login.png" alt="Exhibit 11" width="420"></a><br><b>Exhibit 11 — Log in over SSH from my PC</b><br><sub>Returns <code>vm-cie-p08</code> and <code>active</code></sub></td>
</tr>
</table>

---

## 🟠 Change

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex12"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-08-plan-key-change.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-08-plan-key-change.png" alt="Exhibit 12" width="420"></a><br><b>Exhibit 12 — Plan an SSH key change</b><br><sub>The new public key forces the VM to be replaced</sub></td>
<td align="center" valign="top" width="50%"><a id="ex13"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-09-apply-key-change.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-09-apply-key-change.png" alt="Exhibit 13" width="420"></a><br><b>Exhibit 13 — Apply the key change</b><br><sub>1 added, 1 destroyed, public IP unchanged</sub></td>
</tr>
</table>

---

## 🧹 Cleanup

<table>
<tr>
<td align="center" valign="top" width="50%"><a id="ex14"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-10-destroy.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-10-destroy.png" alt="Exhibit 14" width="420"></a><br><b>Exhibit 14 — Destroy the project</b><br><sub><code>Destroy complete! Resources: 10 destroyed</code></sub></td>
<td align="center" valign="top" width="50%"><a id="ex15"></a><a href="Azure/08-terraform-iac-azure/Screenshots/ss-11-rg-deleted.png"><img src="Azure/08-terraform-iac-azure/Screenshots/ss-11-rg-deleted.png" alt="Exhibit 15" width="420"></a><br><b>Exhibit 15 — Prove the group is gone</b><br><sub><code>az group exists</code> returns <code>false</code></sub></td>
</tr>
</table>

---

<div align="center">

[⬆️ Back to top](#top)

☁️ **[Microsoft Azure](https://azure.microsoft.com)** · 🟪 **[Terraform documentation](https://developer.hashicorp.com/terraform/docs)**

</div>
