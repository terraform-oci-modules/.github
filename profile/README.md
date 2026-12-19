<p align="center"><img src="../assets/logo.svg" width="88" height="88" alt=""></p>

<h1 align="center">terraform-oci-modules</h1>

<p align="center">Composable, tested Terraform and OpenTofu modules for Oracle Cloud Infrastructure</p>

<p align="center"><a href="#modules">Modules</a> · <a href="#usage">Usage</a></p>

One repository per service. The interfaces follow [terraform-aws-modules](https://github.com/terraform-aws-modules): if you know `vpc`, `ec2-instance` or `eks` there, `vcn`, `compute-instance` and `oke` here work the same way.

Every module ships with examples, mock-provider tests that run without an OCI account, semantic-versioned releases and a changelog.

## Modules

<!-- modules:start -->
### Networking

<p><a href="https://github.com/terraform-oci-modules/terraform-oci-vcn"><img src="../assets/chips/vcn.svg" height="40" alt="terraform-oci-vcn"></a> <a href="https://github.com/terraform-oci-modules/terraform-oci-load-balancer"><img src="../assets/chips/load-balancer.svg" height="40" alt="terraform-oci-load-balancer"></a></p>

### Compute

<p><a href="https://github.com/terraform-oci-modules/terraform-oci-compute-instance"><img src="../assets/chips/compute-instance.svg" height="40" alt="terraform-oci-compute-instance"></a> <a href="https://github.com/terraform-oci-modules/terraform-oci-oke"><img src="../assets/chips/oke.svg" height="40" alt="terraform-oci-oke"></a></p>

### Security

<p><a href="https://github.com/terraform-oci-modules/terraform-oci-iam"><img src="../assets/chips/iam.svg" height="40" alt="terraform-oci-iam"></a> <a href="https://github.com/terraform-oci-modules/terraform-oci-vault"><img src="../assets/chips/vault.svg" height="40" alt="terraform-oci-vault"></a> <a href="https://github.com/terraform-oci-modules/terraform-oci-secret"><img src="../assets/chips/secret.svg" height="40" alt="terraform-oci-secret"></a></p>

### Storage

<p><a href="https://github.com/terraform-oci-modules/terraform-oci-objectstorage-bucket"><img src="../assets/chips/objectstorage-bucket.svg" height="40" alt="terraform-oci-objectstorage-bucket"></a></p>

<details>
<summary>What each module manages, its latest release and registry status</summary>

#### Networking

- <img align="absmiddle" src="../assets/icons/vcn.svg" width="20" height="20" alt=""> **[terraform-oci-vcn](https://github.com/terraform-oci-modules/terraform-oci-vcn)** <img align="absmiddle" alt="Latest release of terraform-oci-vcn" src="https://img.shields.io/github/v/release/terraform-oci-modules/terraform-oci-vcn?label=&color=48505a"> · [Registry](https://registry.terraform.io/modules/terraform-oci-modules/vcn/oci)  
  VCN, subnets, gateways, route tables, security lists, flow logs
- <img align="absmiddle" src="../assets/icons/load-balancer.svg" width="20" height="20" alt=""> **[terraform-oci-load-balancer](https://github.com/terraform-oci-modules/terraform-oci-load-balancer)** <img align="absmiddle" alt="Latest release of terraform-oci-load-balancer" src="https://img.shields.io/github/v/release/terraform-oci-modules/terraform-oci-load-balancer?label=&color=48505a"> · GitHub only for now  
  Load Balancer and Network Load Balancer

#### Compute

- <img align="absmiddle" src="../assets/icons/compute-instance.svg" width="20" height="20" alt=""> **[terraform-oci-compute-instance](https://github.com/terraform-oci-modules/terraform-oci-compute-instance)** <img align="absmiddle" alt="Latest release of terraform-oci-compute-instance" src="https://img.shields.io/github/v/release/terraform-oci-modules/terraform-oci-compute-instance?label=&color=48505a"> · [Registry](https://registry.terraform.io/modules/terraform-oci-modules/compute-instance/oci)  
  Compute instances, boot volumes, secondary VNICs
- <img align="absmiddle" src="../assets/icons/oke.svg" width="20" height="20" alt=""> **[terraform-oci-oke](https://github.com/terraform-oci-modules/terraform-oci-oke)** <img align="absmiddle" alt="Latest release of terraform-oci-oke" src="https://img.shields.io/github/v/release/terraform-oci-modules/terraform-oci-oke?label=&color=48505a"> · [Registry](https://registry.terraform.io/modules/terraform-oci-modules/oke/oci)  
  OKE clusters, node pools, virtual node pools, add-ons

#### Security

- <img align="absmiddle" src="../assets/icons/iam.svg" width="20" height="20" alt=""> **[terraform-oci-iam](https://github.com/terraform-oci-modules/terraform-oci-iam)** <img align="absmiddle" alt="Latest release of terraform-oci-iam" src="https://img.shields.io/github/v/release/terraform-oci-modules/terraform-oci-iam?label=&color=48505a"> · [Registry](https://registry.terraform.io/modules/terraform-oci-modules/iam/oci)  
  Compartments, groups, dynamic groups, policies
- <img align="absmiddle" src="../assets/icons/vault.svg" width="20" height="20" alt=""> **[terraform-oci-vault](https://github.com/terraform-oci-modules/terraform-oci-vault)** <img align="absmiddle" alt="Latest release of terraform-oci-vault" src="https://img.shields.io/github/v/release/terraform-oci-modules/terraform-oci-vault?label=&color=48505a"> · [Registry](https://registry.terraform.io/modules/terraform-oci-modules/vault/oci)  
  Vaults and KMS keys
- <img align="absmiddle" src="../assets/icons/secret.svg" width="20" height="20" alt=""> **[terraform-oci-secret](https://github.com/terraform-oci-modules/terraform-oci-secret)** <img align="absmiddle" alt="Latest release of terraform-oci-secret" src="https://img.shields.io/github/v/release/terraform-oci-modules/terraform-oci-secret?label=&color=48505a"> · [Registry](https://registry.terraform.io/modules/terraform-oci-modules/secret/oci)  
  Vault secrets

#### Storage

- <img align="absmiddle" src="../assets/icons/objectstorage-bucket.svg" width="20" height="20" alt=""> **[terraform-oci-objectstorage-bucket](https://github.com/terraform-oci-modules/terraform-oci-objectstorage-bucket)** <img align="absmiddle" alt="Latest release of terraform-oci-objectstorage-bucket" src="https://img.shields.io/github/v/release/terraform-oci-modules/terraform-oci-objectstorage-bucket?label=&color=48505a"> · [Registry](https://registry.terraform.io/modules/terraform-oci-modules/objectstorage-bucket/oci)  
  Object Storage buckets

</details>
<!-- modules:end -->

## Usage

```hcl
module "vcn" {
  source  = "terraform-oci-modules/vcn/oci"
  version = "~> 0.8"

  name           = "my-vcn"
  compartment_id = var.compartment_id
  vcn_cidr_block = "10.0.0.0/16"

  private_subnets = ["10.0.1.0/24", "10.0.2.0/24"]
  public_subnets  = ["10.0.101.0/24", "10.0.102.0/24"]
}
```

Requires Terraform >= 1.7 (or OpenTofu) and the `oracle/oci` provider.

---

<sub>Community project, not affiliated with or endorsed by Oracle or HashiCorp. Oracle and OCI are trademarks of Oracle and/or its affiliates; Terraform is a trademark of HashiCorp. Names are used only to describe compatibility.</sub>
