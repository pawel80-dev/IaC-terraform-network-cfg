module "iosxe" {
  source  = "./modules/nac-iosxe"
  # version = ">= 1.0.0"
  yaml_files = ["system.nac.yaml"]
  save_config = true
}
