# terraform {
#   required_version = ">= 1.9.0"
#   # State file will be stored in GitLab's Terraform state storage
#   # backend "http" {}

#   required_providers {
#     iosxe = {
#       source  = "CiscoDevNet/iosxe"
#       version = ">= 1.2.0"
#     }
#     utils = {
#       source  = "netascode/utils"
#       version = ">= 2.1.0, < 3.0.0"
#     }
#     local = {
#       source  = "hashicorp/local"
#       version = ">= 2.5.0, < 3.0.0"
#     }
#   }
# }

module "iosxe" {
  source  = "netascode/nac-iosxe/iosxe"
  version = ">= 0.1.0"

  yaml_files = ["system.nac.yaml"]
}