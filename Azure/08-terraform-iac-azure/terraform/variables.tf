variable "location" {
  description = "Azure region"
  type        = string
  default     = "indiasouthcentral"
}

variable "vm_size" {
  description = "VM size"
  type        = string
  default     = "Standard_B2ls_v2"
}

variable "admin_username" {
  description = "Linux admin user"
  type        = string
  default     = "azureuser"
}

variable "ssh_public_key_path" {
  description = "Path to the SSH public key"
  type        = string
  default     = "~/.ssh/cie_p08.pub"
}

variable "my_ip_cidr" {
  description = "Public IP allowed to use SSH, in /32 form"
  type        = string

  validation {
    condition     = can(cidrhost(var.my_ip_cidr, 0)) && endswith(var.my_ip_cidr, "/32")
    error_message = "my_ip_cidr must be a single IPv4 address ending in /32."
  }
}
