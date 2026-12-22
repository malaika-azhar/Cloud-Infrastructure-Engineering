<a id="top"></a>
<div align="center">

# 🧹 Project 08 — Cleanup
### Infrastructure as Code with Terraform on Azure
**Project 08 — Cloud Infrastructure Engineering**

![Terraform](https://img.shields.io/badge/Terraform-1.17.3-844FBA?style=for-the-badge)
![azurerm](https://img.shields.io/badge/azurerm-5.16.0-0078D4?style=for-the-badge)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge)
![Region](https://img.shields.io/badge/Region-indiasouthcentral-2EA043?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

### [📖 README](../README.md) &nbsp;·&nbsp; [📑 Visual Index](../Terraform-INDEX.md) &nbsp;·&nbsp; [⌨️ Commands](commands.md)

</div>

---

## ⌨️ Cleanup Commands

```bash
terraform destroy -lock-timeout=5m
```

<p align="center">
  <img src="../Azure/08-terraform-iac-azure/Screenshots/ss-10-destroy.png" alt="Exhibit 14" width="850"><br>
  <em>Exhibit 14 — <code>Destroy complete! Resources: 10 destroyed</code></em>
</p>

```bash
az group exists -n rg-cie-p08-terraform
```

<p align="center">
  <img src="../Azure/08-terraform-iac-azure/Screenshots/ss-11-rg-deleted.png" alt="Exhibit 15" width="850"><br>
  <em>Exhibit 15 — <code>az group exists</code> returns <code>false</code></em>
</p>

## 🗑️ What This Removed

The 10 Terraform resources: resource group, virtual network, subnet, public IP, NSG, two NSG rules, network card, NSG association and VM (with its OS disk).

## 📌 What Stays

`rg-cloudshell-storage` is separate from the project and is not removed by `destroy`.

---

<div align="center">

[⬆️ Back to top](#top)

☁️ **[Microsoft Azure](https://azure.microsoft.com)** · 🟪 **[Terraform documentation](https://developer.hashicorp.com/terraform/docs)**

</div>
