<img src="../assets/banner.svg" width="100%" alt="Composable, tested Terraform and OpenTofu modules for Oracle Cloud Infrastructure">

One repository per OCI service, each small and focused enough to combine with the others. Every module ships with examples, mock-provider tests that run without an OCI account, semantic-versioned releases and a changelog.

## Modules

<!-- modules:start -->
### Networking

- **[terraform-oci-vcn](https://github.com/terraform-oci-modules/terraform-oci-vcn)**: VCN, subnets, gateways, route tables, security lists, flow logs
- **[terraform-oci-load-balancer](https://github.com/terraform-oci-modules/terraform-oci-load-balancer)**: Load Balancer and Network Load Balancer

### Compute

- **[terraform-oci-compute-instance](https://github.com/terraform-oci-modules/terraform-oci-compute-instance)**: Compute instances, boot volumes, secondary VNICs
- **[terraform-oci-instance-pool](https://github.com/terraform-oci-modules/terraform-oci-instance-pool)**: Compute instance pools, instance configurations, autoscaling, load balancer attachment
- **[terraform-oci-oke](https://github.com/terraform-oci-modules/terraform-oci-oke)**: OKE clusters, node pools, virtual node pools, add-ons

### Security

- **[terraform-oci-iam](https://github.com/terraform-oci-modules/terraform-oci-iam)**: Compartments, groups, dynamic groups, policies
- **[terraform-oci-vault](https://github.com/terraform-oci-modules/terraform-oci-vault)**: Vaults and KMS keys
- **[terraform-oci-secret](https://github.com/terraform-oci-modules/terraform-oci-secret)**: Vault secrets

### Storage

- **[terraform-oci-objectstorage-bucket](https://github.com/terraform-oci-modules/terraform-oci-objectstorage-bucket)**: Object Storage buckets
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

Requires Terraform >= 1.7 (or OpenTofu) and the `oracle/oci` provider. The same `source` works with `terraform init` and `tofu init`: every module is published on the [Terraform Registry](https://registry.terraform.io/namespaces/terraform-oci-modules) and the [OpenTofu Registry](https://search.opentofu.org/), and each module's README links its page on both.

Coming from AWS? The interfaces follow [terraform-aws-modules](https://github.com/terraform-aws-modules) wherever the concepts match, and each module's README has a short comparison.

---

<sub>Community project, not affiliated with or endorsed by Oracle or HashiCorp. Oracle and OCI are trademarks of Oracle and/or its affiliates; Terraform is a trademark of HashiCorp. Names are used only to describe compatibility.</sub>
