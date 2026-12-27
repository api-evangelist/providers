---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 372
  human_in_the_loop: 23
  name: CloudGuard Agentic Access
  operation_count: 823
  slug: cloudguard-agentic-access
  summary_line: 823 operations · 372 acting · 23 human-in-the-loop
api_count: 23
apis:
- description: CloudGuard WAF (formerly CloudGuard AppSec) protects web applications and APIs with contextual machine-learning threat prevention. Its management API is GraphQL, reached through the Check Point Infini
  name: CloudGuard WAF API
  slug: cloudguard-waf-appsec-api
- description: 'CloudGuard Code Security (formerly Spectral) provides developer-first secrets detection, infrastructure-as-code scanning and SCA. It is a CLI-driven toolchain wired into CI/CD rather than a REST API; '
  name: CloudGuard Code Security (Spectral) API
  slug: cloudguard-code-security-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Access Lease API from CloudGuard — 3 operation(s) for access lease.
  name: CloudGuard Access Lease API
  slug: cloudguard-access-lease-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Access Lease Invitation API from CloudGuard — 3 operation(s) for access lease invitation.
  name: CloudGuard Access Lease Invitation API
  slug: cloudguard-access-lease-invitation-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Account Trust API from CloudGuard — 3 operation(s) for account trust.
  name: CloudGuard Account Trust API
  slug: cloudguard-account-trust-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: Agentless Workload Posture
  name: CloudGuard Agentless API
  slug: cloudguard-agentless-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Alibaba Cloud Account API from CloudGuard — 15 operation(s) for alibaba cloud account.
  name: CloudGuard Alibaba Cloud Account API
  slug: cloudguard-alibaba-cloud-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: Run and View Compliance Assessments
  name: CloudGuard Assessment API
  slug: cloudguard-assessment-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Assessment History V2 API from CloudGuard — 15 operation(s) for assessment history v2.
  name: CloudGuard Assessment History V2 API
  slug: cloudguard-assessment-history-v2-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: Audit logs
  name: CloudGuard Audit API
  slug: cloudguard-audit-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Automated Actions API from CloudGuard — 2 operation(s) for automated actions.
  name: CloudGuard Automated Actions API
  slug: cloudguard-automated-actions-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws App Sync API from CloudGuard — 1 operation(s) for aws app sync.
  name: CloudGuard Aws App Sync API
  slug: cloudguard-aws-app-sync-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Backup Vault API from CloudGuard — 1 operation(s) for aws backup vault.
  name: CloudGuard Aws Backup Vault API
  slug: cloudguard-aws-backup-vault-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Cloud Account API from CloudGuard — 16 operation(s) for aws cloud account.
  name: CloudGuard Aws  Cloud  Account API
  slug: cloudguard-aws-cloud-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Config Settings API from CloudGuard — 2 operation(s) for aws config settings.
  name: CloudGuard Aws Config Settings API
  slug: cloudguard-aws-config-settings-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Customer Gateway API from CloudGuard — 1 operation(s) for aws customer gateway.
  name: CloudGuard Aws Customer Gateway API
  slug: cloudguard-aws-customer-gateway-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Ecs Task API from CloudGuard — 1 operation(s) for aws ecs task.
  name: CloudGuard Aws Ecs Task API
  slug: cloudguard-aws-ecs-task-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Eks API from CloudGuard — 3 operation(s) for aws eks.
  name: CloudGuard Aws Eks API
  slug: cloudguard-aws-eks-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Elastic Ip API from CloudGuard — 1 operation(s) for aws elastic ip.
  name: CloudGuard Aws Elastic Ip API
  slug: cloudguard-aws-elastic-ip-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Elasticsearch Domain API from CloudGuard — 1 operation(s) for aws elasticsearch domain.
  name: CloudGuard Aws Elasticsearch Domain API
  slug: cloudguard-aws-elasticsearch-domain-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Emr Cluster API from CloudGuard — 2 operation(s) for aws emr cluster.
  name: CloudGuard Aws Emr Cluster API
  slug: cloudguard-aws-emr-cluster-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Load Balancers Network Interfaces API from CloudGuard — 1 operation(s) for aws load balancers network interfaces.
  name: CloudGuard Aws Load Balancers Network Interfaces API
  slug: cloudguard-aws-load-balancers-network-interfaces-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Organization Management API from CloudGuard — 5 operation(s) for aws organization management.
  name: CloudGuard Aws Organization Management API
  slug: cloudguard-aws-organization-management-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Organization Management Onboarding API from CloudGuard — 2 operation(s) for aws organization management onboarding.
  name: CloudGuard Aws Organization Management Onboarding API
  slug: cloudguard-aws-organization-management-onboarding-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Organizations API from CloudGuard — 2 operation(s) for aws organizations.
  name: CloudGuard Aws Organizations API
  slug: cloudguard-aws-organizations-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Quick Sight Account API from CloudGuard — 1 operation(s) for aws quick sight account.
  name: CloudGuard Aws Quick Sight Account API
  slug: cloudguard-aws-quick-sight-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Quick Sight Group API from CloudGuard — 1 operation(s) for aws quick sight group.
  name: CloudGuard Aws Quick Sight Group API
  slug: cloudguard-aws-quick-sight-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Quick Sight User API from CloudGuard — 1 operation(s) for aws quick sight user.
  name: CloudGuard Aws Quick Sight User API
  slug: cloudguard-aws-quick-sight-user-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Quick Sight Vpc Connections API from CloudGuard — 1 operation(s) for aws quick sight vpc connections.
  name: CloudGuard Aws Quick Sight Vpc Connections API
  slug: cloudguard-aws-quick-sight-vpc-connections-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Sage Maker API from CloudGuard — 1 operation(s) for aws sage maker.
  name: CloudGuard Aws Sage Maker API
  slug: cloudguard-aws-sage-maker-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Security Group API from CloudGuard — 2 operation(s) for aws security group.
  name: CloudGuard Aws Security Group API
  slug: cloudguard-aws-security-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Security Group Policy API from CloudGuard — 7 operation(s) for aws security group policy.
  name: CloudGuard Aws Security Group Policy API
  slug: cloudguard-aws-security-group-policy-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Unified Onboarding API from CloudGuard — 3 operation(s) for aws unified onboarding.
  name: CloudGuard Aws Unified Onboarding API
  slug: cloudguard-aws-unified-onboarding-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Aws Vpc Endpoint API from CloudGuard — 2 operation(s) for aws vpc endpoint.
  name: CloudGuard Aws Vpc Endpoint API
  slug: cloudguard-aws-vpc-endpoint-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Analysis Service API from CloudGuard — 2 operation(s) for azure analysis service.
  name: CloudGuard Azure Analysis Service API
  slug: cloudguard-azure-analysis-service-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure API from CloudGuard — 5 operation(s) for azure.
  name: CloudGuard Azure API
  slug: cloudguard-azure-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Application Gateway API from CloudGuard — 2 operation(s) for azure application gateway.
  name: CloudGuard Azure Application Gateway API
  slug: cloudguard-azure-application-gateway-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Application Security Group API from CloudGuard — 3 operation(s) for azure application security group.
  name: CloudGuard Azure Application Security Group API
  slug: cloudguard-azure-application-security-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Cloud Account API from CloudGuard — 18 operation(s) for azure cloud account.
  name: CloudGuard Azure Cloud Account API
  slug: cloudguard-azure-cloud-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Compute Gallery Image API from CloudGuard — 1 operation(s) for azure compute gallery image.
  name: CloudGuard Azure Compute Gallery Image API
  slug: cloudguard-azure-compute-gallery-image-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Cosmos Db Account API from CloudGuard — 2 operation(s) for azure cosmos db account.
  name: CloudGuard Azure Cosmos Db Account API
  slug: cloudguard-azure-cosmos-db-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Disk API from CloudGuard — 2 operation(s) for azure disk.
  name: CloudGuard Azure Disk API
  slug: cloudguard-azure-disk-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Function API from CloudGuard — 2 operation(s) for azure function.
  name: CloudGuard Azure Function API
  slug: cloudguard-azure-function-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Key Vault API from CloudGuard — 2 operation(s) for azure key vault.
  name: CloudGuard Azure Key Vault API
  slug: cloudguard-azure-key-vault-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Kubernetes API from CloudGuard — 2 operation(s) for azure kubernetes.
  name: CloudGuard Azure Kubernetes API
  slug: cloudguard-azure-kubernetes-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Load Balancer API from CloudGuard — 2 operation(s) for azure load balancer.
  name: CloudGuard Azure Load Balancer API
  slug: cloudguard-azure-load-balancer-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Lock API from CloudGuard — 2 operation(s) for azure lock.
  name: CloudGuard Azure Lock API
  slug: cloudguard-azure-lock-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Log Profile API from CloudGuard — 1 operation(s) for azure log profile.
  name: CloudGuard Azure Log Profile API
  slug: cloudguard-azure-log-profile-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Logic App API from CloudGuard — 2 operation(s) for azure logic app.
  name: CloudGuard Azure Logic App API
  slug: cloudguard-azure-logic-app-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Organization Management API from CloudGuard — 4 operation(s) for azure organization management.
  name: CloudGuard Azure Organization Management API
  slug: cloudguard-azure-organization-management-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Policy Assignment API from CloudGuard — 2 operation(s) for azure policy assignment.
  name: CloudGuard Azure Policy Assignment API
  slug: cloudguard-azure-policy-assignment-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Redis Cache API from CloudGuard — 2 operation(s) for azure redis cache.
  name: CloudGuard Azure Redis Cache API
  slug: cloudguard-azure-redis-cache-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Resource Group API from CloudGuard — 2 operation(s) for azure resource group.
  name: CloudGuard Azure Resource Group API
  slug: cloudguard-azure-resource-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Route Table API from CloudGuard — 2 operation(s) for azure route table.
  name: CloudGuard Azure Route Table API
  slug: cloudguard-azure-route-table-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Security Group API from CloudGuard — 2 operation(s) for azure security group.
  name: CloudGuard Azure Security Group API
  slug: cloudguard-azure-security-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Security Group Policy API from CloudGuard — 4 operation(s) for azure security group policy.
  name: CloudGuard Azure Security Group Policy API
  slug: cloudguard-azure-security-group-policy-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Snapshot API from CloudGuard — 2 operation(s) for azure snapshot.
  name: CloudGuard Azure Snapshot API
  slug: cloudguard-azure-snapshot-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Sql Server API from CloudGuard — 2 operation(s) for azure sql server.
  name: CloudGuard Azure Sql Server API
  slug: cloudguard-azure-sql-server-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Storage Accounts API from CloudGuard — 2 operation(s) for azure storage accounts.
  name: CloudGuard Azure Storage Accounts API
  slug: cloudguard-azure-storage-accounts-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Storage Blob Container API from CloudGuard — 1 operation(s) for azure storage blob container.
  name: CloudGuard Azure Storage Blob Container API
  slug: cloudguard-azure-storage-blob-container-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Subnet API from CloudGuard — 2 operation(s) for azure subnet.
  name: CloudGuard Azure Subnet API
  slug: cloudguard-azure-subnet-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure User API from CloudGuard — 2 operation(s) for azure user.
  name: CloudGuard Azure User API
  slug: cloudguard-azure-user-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Virtual Machine API from CloudGuard — 2 operation(s) for azure virtual machine.
  name: CloudGuard Azure Virtual Machine API
  slug: cloudguard-azure-virtual-machine-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Virtual Machine Image API from CloudGuard — 1 operation(s) for azure virtual machine image.
  name: CloudGuard Azure Virtual Machine Image API
  slug: cloudguard-azure-virtual-machine-image-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Virtual Machine Scale Set API from CloudGuard — 1 operation(s) for azure virtual machine scale set.
  name: CloudGuard Azure Virtual Machine Scale Set API
  slug: cloudguard-azure-virtual-machine-scale-set-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Virtual Network Peering API from CloudGuard — 2 operation(s) for azure virtual network peering.
  name: CloudGuard Azure Virtual Network Peering API
  slug: cloudguard-azure-virtual-network-peering-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Azure Web App API from CloudGuard — 2 operation(s) for azure web app.
  name: CloudGuard Azure Web App API
  slug: cloudguard-azure-web-app-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Big Table API from CloudGuard — 1 operation(s) for big table.
  name: CloudGuard Big Table API
  slug: cloudguard-big-table-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Billable Assets API from CloudGuard — 1 operation(s) for billable assets.
  name: CloudGuard Billable Assets API
  slug: cloudguard-billable-assets-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Billable Assets Report API from CloudGuard — 2 operation(s) for billable assets report.
  name: CloudGuard Billable Assets Report API
  slug: cloudguard-billable-assets-report-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Business Priority Modifier API from CloudGuard — 4 operation(s) for business priority modifier.
  name: CloudGuard Business Priority Modifier API
  slug: cloudguard-business-priority-modifier-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Acm Certificate API from CloudGuard — 1 operation(s) for cloud acm certificate.
  name: CloudGuard Cloud Acm Certificate API
  slug: cloudguard-cloud-acm-certificate-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Ami API from CloudGuard — 2 operation(s) for cloud ami.
  name: CloudGuard Cloud Ami API
  slug: cloudguard-cloud-ami-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Application Load Balancer API from CloudGuard — 2 operation(s) for cloud application load balancer.
  name: CloudGuard Cloud Application Load Balancer API
  slug: cloudguard-cloud-application-load-balancer-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Auto Scaling Group API from CloudGuard — 1 operation(s) for cloud auto scaling group.
  name: CloudGuard Cloud Auto Scaling Group API
  slug: cloudguard-cloud-auto-scaling-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Db Instance API from CloudGuard — 2 operation(s) for cloud db instance.
  name: CloudGuard Cloud Db Instance API
  slug: cloudguard-cloud-db-instance-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Direct Connect API from CloudGuard — 2 operation(s) for cloud direct connect.
  name: CloudGuard Cloud Direct Connect API
  slug: cloudguard-cloud-direct-connect-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Ecs Cluster API from CloudGuard — 1 operation(s) for cloud ecs cluster.
  name: CloudGuard Cloud Ecs Cluster API
  slug: cloudguard-cloud-ecs-cluster-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Ecs Service API from CloudGuard — 2 operation(s) for cloud ecs service.
  name: CloudGuard Cloud Ecs Service API
  slug: cloudguard-cloud-ecs-service-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Ecs Task Definition API from CloudGuard — 1 operation(s) for cloud ecs task definition.
  name: CloudGuard Cloud Ecs Task Definition API
  slug: cloudguard-cloud-ecs-task-definition-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Efs API from CloudGuard — 2 operation(s) for cloud efs.
  name: CloudGuard Cloud Efs API
  slug: cloudguard-cloud-efs-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Front Distribution API from CloudGuard — 1 operation(s) for cloud front distribution.
  name: CloudGuard Cloud Front Distribution API
  slug: cloudguard-cloud-front-distribution-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Iam Account Summary API from CloudGuard — 1 operation(s) for cloud iam account summary.
  name: CloudGuard Cloud Iam Account Summary API
  slug: cloudguard-cloud-iam-account-summary-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Iam Credential Report API from CloudGuard — 2 operation(s) for cloud iam credential report.
  name: CloudGuard Cloud Iam Credential Report API
  slug: cloudguard-cloud-iam-credential-report-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Iam Group API from CloudGuard — 1 operation(s) for cloud iam group.
  name: CloudGuard Cloud Iam Group API
  slug: cloudguard-cloud-iam-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Iam Password Policy API from CloudGuard — 1 operation(s) for cloud iam password policy.
  name: CloudGuard Cloud Iam Password Policy API
  slug: cloudguard-cloud-iam-password-policy-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Iam Policy API from CloudGuard — 2 operation(s) for cloud iam policy.
  name: CloudGuard Cloud Iam Policy API
  slug: cloudguard-cloud-iam-policy-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Iam Role API from CloudGuard — 1 operation(s) for cloud iam role.
  name: CloudGuard Cloud Iam Role API
  slug: cloudguard-cloud-iam-role-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Iam Server Certificate API from CloudGuard — 1 operation(s) for cloud iam server certificate.
  name: CloudGuard Cloud Iam Server Certificate API
  slug: cloudguard-cloud-iam-server-certificate-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Iam User API from CloudGuard — 1 operation(s) for cloud iam user.
  name: CloudGuard Cloud Iam User API
  slug: cloudguard-cloud-iam-user-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Iam Virtual Mfa Device API from CloudGuard — 1 operation(s) for cloud iam virtual mfa device.
  name: CloudGuard Cloud Iam Virtual Mfa Device API
  slug: cloudguard-cloud-iam-virtual-mfa-device-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Infra User API from CloudGuard — 1 operation(s) for cloud infra user.
  name: CloudGuard Cloud Infra User API
  slug: cloudguard-cloud-infra-user-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Instance API from CloudGuard — 5 operation(s) for cloud instance.
  name: CloudGuard Cloud Instance API
  slug: cloudguard-cloud-instance-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Internet Gateway API from CloudGuard — 1 operation(s) for cloud internet gateway.
  name: CloudGuard Cloud Internet Gateway API
  slug: cloudguard-cloud-internet-gateway-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Kinesis Stream API from CloudGuard — 1 operation(s) for cloud kinesis stream.
  name: CloudGuard Cloud Kinesis Stream API
  slug: cloudguard-cloud-kinesis-stream-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Kms Alias API from CloudGuard — 1 operation(s) for cloud kms alias.
  name: CloudGuard Cloud Kms Alias API
  slug: cloudguard-cloud-kms-alias-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Lambda Function API from CloudGuard — 3 operation(s) for cloud lambda function.
  name: CloudGuard Cloud Lambda Function API
  slug: cloudguard-cloud-lambda-function-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Load Balancer API from CloudGuard — 2 operation(s) for cloud load balancer.
  name: CloudGuard Cloud Load Balancer API
  slug: cloudguard-cloud-load-balancer-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Log Groups API from CloudGuard — 1 operation(s) for cloud log groups.
  name: CloudGuard Cloud Log Groups API
  slug: cloudguard-cloud-log-groups-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Metric Alarm API from CloudGuard — 1 operation(s) for cloud metric alarm.
  name: CloudGuard Cloud Metric Alarm API
  slug: cloudguard-cloud-metric-alarm-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Nacl API from CloudGuard — 1 operation(s) for cloud nacl.
  name: CloudGuard Cloud Nacl API
  slug: cloudguard-cloud-nacl-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Network Load Balancer API from CloudGuard — 2 operation(s) for cloud network load balancer.
  name: CloudGuard Cloud Network Load Balancer API
  slug: cloudguard-cloud-network-load-balancer-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Region API from CloudGuard — 1 operation(s) for cloud region.
  name: CloudGuard Cloud Region API
  slug: cloudguard-cloud-region-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Route Table API from CloudGuard — 1 operation(s) for cloud route table.
  name: CloudGuard Cloud Route Table API
  slug: cloudguard-cloud-route-table-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Route53 Domain API from CloudGuard — 2 operation(s) for cloud route53 domain.
  name: CloudGuard Cloud Route53 Domain API
  slug: cloudguard-cloud-route53-domain-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Route53 Hosted Zone API from CloudGuard — 1 operation(s) for cloud route53 hosted zone.
  name: CloudGuard Cloud Route53 Hosted Zone API
  slug: cloudguard-cloud-route53-hosted-zone-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Route53 Record Set Group API from CloudGuard — 1 operation(s) for cloud route53 record set group.
  name: CloudGuard Cloud Route53 Record Set Group API
  slug: cloudguard-cloud-route53-record-set-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud S3 Bucket API from CloudGuard — 1 operation(s) for cloud s3 bucket.
  name: CloudGuard Cloud S3 Bucket API
  slug: cloudguard-cloud-s3-bucket-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Security Group API from CloudGuard — 7 operation(s) for cloud security group.
  name: CloudGuard Cloud Security Group API
  slug: cloudguard-cloud-security-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Sns Subscription API from CloudGuard — 2 operation(s) for cloud sns subscription.
  name: CloudGuard Cloud Sns Subscription API
  slug: cloudguard-cloud-sns-subscription-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Sns Topic API from CloudGuard — 1 operation(s) for cloud sns topic.
  name: CloudGuard Cloud Sns Topic API
  slug: cloudguard-cloud-sns-topic-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Sql API from CloudGuard — 1 operation(s) for cloud sql.
  name: CloudGuard Cloud Sql API
  slug: cloudguard-cloud-sql-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Sqs API from CloudGuard — 1 operation(s) for cloud sqs.
  name: CloudGuard Cloud Sqs API
  slug: cloudguard-cloud-sqs-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Subnet API from CloudGuard — 1 operation(s) for cloud subnet.
  name: CloudGuard Cloud Subnet API
  slug: cloudguard-cloud-subnet-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Trail API from CloudGuard — 1 operation(s) for cloud trail.
  name: CloudGuard Cloud Trail API
  slug: cloudguard-cloud-trail-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Volume API from CloudGuard — 1 operation(s) for cloud volume.
  name: CloudGuard Cloud Volume API
  slug: cloudguard-cloud-volume-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Vpc API from CloudGuard — 2 operation(s) for cloud vpc.
  name: CloudGuard Cloud Vpc API
  slug: cloudguard-cloud-vpc-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Vpc Peering Connection API from CloudGuard — 1 operation(s) for cloud vpc peering connection.
  name: CloudGuard Cloud Vpc Peering Connection API
  slug: cloudguard-cloud-vpc-peering-connection-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Vpn Gateway API from CloudGuard — 1 operation(s) for cloud vpn gateway.
  name: CloudGuard Cloud Vpn Gateway API
  slug: cloudguard-cloud-vpn-gateway-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Cloud Watch Events Rule API from CloudGuard — 1 operation(s) for cloud watch events rule.
  name: CloudGuard Cloud Watch Events Rule API
  slug: cloudguard-cloud-watch-events-rule-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The CloudVPN Connection API from CloudGuard — 1 operation(s) for cloudvpn connection.
  name: CloudGuard CloudVPN Connection API
  slug: cloudguard-cloudvpn-connection-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The CloudWAF Regional API from CloudGuard — 1 operation(s) for cloudwaf regional.
  name: CloudGuard CloudWAF Regional API
  slug: cloudguard-cloudwaf-regional-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Compliance Exclusion API from CloudGuard — 5 operation(s) for compliance exclusion.
  name: CloudGuard Compliance Exclusion API
  slug: cloudguard-compliance-exclusion-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Compliance Remediation API from CloudGuard — 1 operation(s) for compliance remediation.
  name: CloudGuard Compliance Remediation API
  slug: cloudguard-compliance-remediation-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Compliance Remediation Old API from CloudGuard — 2 operation(s) for compliance remediation old.
  name: CloudGuard Compliance Remediation Old API
  slug: cloudguard-compliance-remediation-old-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Compliance Ruleset API from CloudGuard — 3 operation(s) for compliance ruleset.
  name: CloudGuard Compliance Ruleset API
  slug: cloudguard-compliance-ruleset-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Container Registry Account API from CloudGuard — 15 operation(s) for container registry account.
  name: CloudGuard Container Registry Account API
  slug: cloudguard-container-registry-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Continuous Compliance Notification API from CloudGuard — 8 operation(s) for continuous compliance notification.
  name: CloudGuard Continuous Compliance Notification API
  slug: cloudguard-continuous-compliance-notification-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Continuous Compliance Policy V2 API from CloudGuard — 4 operation(s) for continuous compliance policy v2.
  name: CloudGuard Continuous Compliance Policy V2 API
  slug: cloudguard-continuous-compliance-policy-v2-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Custom Ruleset API from CloudGuard — 4 operation(s) for custom ruleset.
  name: CloudGuard Custom Ruleset API
  slug: cloudguard-custom-ruleset-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: DSPM Controller
  name: CloudGuard Dspm API
  slug: cloudguard-dspm-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Ecs Image Scan API from CloudGuard — 1 operation(s) for ecs image scan.
  name: CloudGuard Ecs Image Scan API
  slug: cloudguard-ecs-image-scan-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Entity Fetch Status API from CloudGuard — 1 operation(s) for entity fetch status.
  name: CloudGuard Entity Fetch Status API
  slug: cloudguard-entity-fetch-status-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Entity Report API from CloudGuard — 2 operation(s) for entity report.
  name: CloudGuard Entity Report API
  slug: cloudguard-entity-report-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Entity Types API from CloudGuard — 1 operation(s) for entity types.
  name: CloudGuard Entity Types API
  slug: cloudguard-entity-types-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Evidence Path API from CloudGuard — 1 operation(s) for evidence path.
  name: CloudGuard Evidence Path API
  slug: cloudguard-evidence-path-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Exclusion Old API from CloudGuard — 2 operation(s) for exclusion old.
  name: CloudGuard Exclusion Old API
  slug: cloudguard-exclusion-old-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The exclusion endpoint provides API to perform CRUD operations on the resource.
  name: CloudGuard Exclusions API
  slug: cloudguard-exclusions-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The External Findings API from CloudGuard — 5 operation(s) for external findings.
  name: CloudGuard External Findings API
  slug: cloudguard-external-findings-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: Compliance Findings
  name: CloudGuard Finding API
  slug: cloudguard-finding-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Findings Report API from CloudGuard — 3 operation(s) for findings report.
  name: CloudGuard Findings Report API
  slug: cloudguard-findings-report-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Gcp Disk API from CloudGuard — 1 operation(s) for gcp disk.
  name: CloudGuard Gcp Disk API
  slug: cloudguard-gcp-disk-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Gcp Gke Cluster API from CloudGuard — 1 operation(s) for gcp gke cluster.
  name: CloudGuard Gcp Gke Cluster API
  slug: cloudguard-gcp-gke-cluster-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Gcp Image API from CloudGuard — 1 operation(s) for gcp image.
  name: CloudGuard Gcp Image API
  slug: cloudguard-gcp-image-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Gcp Machine Image API from CloudGuard — 1 operation(s) for gcp machine image.
  name: CloudGuard Gcp Machine Image API
  slug: cloudguard-gcp-machine-image-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Gcp Organization Management API from CloudGuard — 2 operation(s) for gcp organization management.
  name: CloudGuard Gcp Organization Management API
  slug: cloudguard-gcp-organization-management-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Gcp Project Info API from CloudGuard — 1 operation(s) for gcp project info.
  name: CloudGuard Gcp Project Info API
  slug: cloudguard-gcp-project-info-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Gcp Pub Sub API from CloudGuard — 3 operation(s) for gcp pub sub.
  name: CloudGuard Gcp Pub Sub API
  slug: cloudguard-gcp-pub-sub-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Generic List API from CloudGuard — 2 operation(s) for generic list.
  name: CloudGuard Generic List API
  slug: cloudguard-generic-list-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Global Search API from CloudGuard — 1 operation(s) for global search.
  name: CloudGuard Global Search API
  slug: cloudguard-global-search-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Google Cloud Account API from CloudGuard — 18 operation(s) for google cloud account.
  name: CloudGuard Google Cloud Account API
  slug: cloudguard-google-cloud-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Google Cloud Firewall Rule API from CloudGuard — 1 operation(s) for google cloud firewall rule.
  name: CloudGuard Google Cloud Firewall Rule API
  slug: cloudguard-google-cloud-firewall-rule-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Google Cloud Function API from CloudGuard — 1 operation(s) for google cloud function.
  name: CloudGuard Google Cloud Function API
  slug: cloudguard-google-cloud-function-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Google Cloud Iam Policy API from CloudGuard — 2 operation(s) for google cloud iam policy.
  name: CloudGuard Google Cloud Iam Policy API
  slug: cloudguard-google-cloud-iam-policy-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Google Cloud Network API from CloudGuard — 1 operation(s) for google cloud network.
  name: CloudGuard Google Cloud Network API
  slug: cloudguard-google-cloud-network-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Google Cloud Subnet API from CloudGuard — 1 operation(s) for google cloud subnet.
  name: CloudGuard Google Cloud Subnet API
  slug: cloudguard-google-cloud-subnet-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Google CloudVM Instance API from CloudGuard — 3 operation(s) for google cloudvm instance.
  name: CloudGuard Google CloudVM Instance API
  slug: cloudguard-google-cloudvm-instance-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Group Risk Management API from CloudGuard — 1 operation(s) for group risk management.
  name: CloudGuard Group Risk Management API
  slug: cloudguard-group-risk-management-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Iam Safe Lease API from CloudGuard — 4 operation(s) for iam safe lease.
  name: CloudGuard Iam Safe Lease API
  slug: cloudguard-iam-safe-lease-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Ignore Cves API from CloudGuard — 2 operation(s) for ignore cves.
  name: CloudGuard Ignore Cves API
  slug: cloudguard-ignore-cves-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Ignore Malwares API from CloudGuard — 2 operation(s) for ignore malwares.
  name: CloudGuard Ignore Malwares API
  slug: cloudguard-ignore-malwares-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Image Admission Exclusion API from CloudGuard — 2 operation(s) for image admission exclusion.
  name: CloudGuard Image Admission Exclusion API
  slug: cloudguard-image-admission-exclusion-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: Integration
  name: CloudGuard Integration API
  slug: cloudguard-integration-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: CloudGuard Intelligence allows you to visualize and analyze Account Activity and Network Traffic into and out of your cloud environment.
  name: CloudGuard Intelligence API
  slug: cloudguard-intelligence-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Ip Address Metadata API from CloudGuard — 1 operation(s) for ip address metadata.
  name: CloudGuard Ip Address Metadata API
  slug: cloudguard-ip-address-metadata-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Ip List API from CloudGuard — 2 operation(s) for ip list.
  name: CloudGuard Ip List API
  slug: cloudguard-ip-list-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Kubernetes Account API from CloudGuard — 18 operation(s) for kubernetes account.
  name: CloudGuard Kubernetes Account API
  slug: cloudguard-kubernetes-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Kubernetes Admission Control API from CloudGuard — 8 operation(s) for kubernetes admission control.
  name: CloudGuard Kubernetes Admission Control API
  slug: cloudguard-kubernetes-admission-control-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Kubernetes Image Admission Exclusion API from CloudGuard — 2 operation(s) for kubernetes image admission exclusion.
  name: CloudGuard Kubernetes Image Admission Exclusion API
  slug: cloudguard-kubernetes-image-admission-exclusion-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Kubernetes Image Assurance API from CloudGuard — 4 operation(s) for kubernetes image assurance.
  name: CloudGuard Kubernetes Image Assurance API
  slug: cloudguard-kubernetes-image-assurance-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Kubernetes Image Assurance Policy API from CloudGuard — 2 operation(s) for kubernetes image assurance policy.
  name: CloudGuard Kubernetes Image Assurance Policy API
  slug: cloudguard-kubernetes-image-assurance-policy-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Kubernetes Pod Group API from CloudGuard — 10 operation(s) for kubernetes pod group.
  name: CloudGuard Kubernetes Pod Group API
  slug: cloudguard-kubernetes-pod-group-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: Notification
  name: CloudGuard Notification API
  slug: cloudguard-notification-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Oci Cloud Account API from CloudGuard — 17 operation(s) for oci cloud account.
  name: CloudGuard Oci Cloud Account API
  slug: cloudguard-oci-cloud-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Oci Compartment API from CloudGuard — 2 operation(s) for oci compartment.
  name: CloudGuard Oci Compartment API
  slug: cloudguard-oci-compartment-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Organizational Unit API from CloudGuard — 6 operation(s) for organizational unit.
  name: CloudGuard Organizational Unit API
  slug: cloudguard-organizational-unit-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Protected Asset API from CloudGuard — 1 operation(s) for protected asset.
  name: CloudGuard Protected Asset API
  slug: cloudguard-protected-asset-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Protected Assets Report API from CloudGuard — 3 operation(s) for protected assets report.
  name: CloudGuard Protected Assets Report API
  slug: cloudguard-protected-assets-report-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Protego Statistics API from CloudGuard — 1 operation(s) for protego statistics.
  name: CloudGuard Protego Statistics API
  slug: cloudguard-protego-statistics-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Remediation Actions API from CloudGuard — 1 operation(s) for remediation actions.
  name: CloudGuard Remediation Actions API
  slug: cloudguard-remediation-actions-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: Remediation Actions
  name: CloudGuard Remediation API
  slug: cloudguard-remediation-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Reports API from CloudGuard — 2 operation(s) for reports.
  name: CloudGuard Reports API
  slug: cloudguard-reports-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Risk Modifiers API from CloudGuard — 1 operation(s) for risk modifiers.
  name: CloudGuard Risk Modifiers API
  slug: cloudguard-risk-modifiers-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: CloudGuard Roles
  name: CloudGuard Role API
  slug: cloudguard-role-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The rules endpoint provides APIs to get the security rules data
  name: CloudGuard Rules API
  slug: cloudguard-rules-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Security Graph Issues API from CloudGuard — 8 operation(s) for security graph issues.
  name: CloudGuard Security Graph Issues API
  slug: cloudguard-security-graph-issues-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Security Graph Query API from CloudGuard — 7 operation(s) for security graph query.
  name: CloudGuard Security Graph Query API
  slug: cloudguard-security-graph-query-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Security Issues API from CloudGuard — 5 operation(s) for security issues.
  name: CloudGuard Security Issues API
  slug: cloudguard-security-issues-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Serverless API from CloudGuard — 36 operation(s) for serverless.
  name: CloudGuard Serverless API
  slug: cloudguard-serverless-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Serverless Policy API from CloudGuard — 2 operation(s) for serverless policy.
  name: CloudGuard Serverless Policy API
  slug: cloudguard-serverless-policy-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Service Account API from CloudGuard — 5 operation(s) for service account.
  name: CloudGuard Service Account API
  slug: cloudguard-service-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: Account Settings
  name: CloudGuard Settings API
  slug: cloudguard-settings-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Shift Left Account API from CloudGuard — 9 operation(s) for shift left account.
  name: CloudGuard Shift Left Account API
  slug: cloudguard-shift-left-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Shift Left API from CloudGuard — 3 operation(s) for shift left.
  name: CloudGuard Shift Left API
  slug: cloudguard-shift-left-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Shift Left Policy API from CloudGuard — 2 operation(s) for shift left policy.
  name: CloudGuard Shift Left Policy API
  slug: cloudguard-shift-left-policy-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Tenable Account API from CloudGuard — 3 operation(s) for tenable account.
  name: CloudGuard Tenable Account API
  slug: cloudguard-tenable-account-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: CloudGuard account users
  name: CloudGuard User API
  slug: cloudguard-user-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: Vulnerabilities
  name: CloudGuard Vulnerabilities API
  slug: cloudguard-vulnerabilities-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Vulnerability Exclusions API from CloudGuard — 2 operation(s) for vulnerability exclusions.
  name: CloudGuard Vulnerability Exclusions API
  slug: cloudguard-vulnerability-exclusions-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Vulnerability Policy API from CloudGuard — 2 operation(s) for vulnerability policy.
  name: CloudGuard Vulnerability Policy API
  slug: cloudguard-vulnerability-policy-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: WAF Protection
  name: CloudGuard Waf API
  slug: cloudguard-waf-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Workload Account Setting API from CloudGuard — 1 operation(s) for workload account setting.
  name: CloudGuard Workload Account Setting API
  slug: cloudguard-workload-account-setting-api
- baseURL: https://api.dome9.com
  baseurl_source: declared
  description: The Workload Image Assurance API from CloudGuard — 9 operation(s) for workload image assurance.
  name: CloudGuard Workload Image Assurance API
  slug: cloudguard-workload-image-assurance-api
- baseURL: https://cloudinfra-gw.portal.checkpoint.com
  baseurl_source: declared
  description: The Sbomexport API from CloudGuard — 2 operation(s) for sbomexport.
  name: CloudGuard Sbomexport API
  slug: cloudguard-sbomexport-api
artifact_total: 219
asyncapis:
- description: ''
  name: Cloudguard Webhooks
  slug: cloudguard-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cloudguard/capabilities/cloudguard-capability-edges.yml
  title: CloudGuard Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudguard-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-onboarding-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-onboarding-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-posture-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-posture-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-events-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-administration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-administration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-risk-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-risk-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-workload-protection-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-workload-protection-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-network-security-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-network-security-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-identity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-identity-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-intelligence-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-intelligence-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-global-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-global-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-iam-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-iam-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-compute-and-containers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-compute-and-containers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-networking-and-content-delivery-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-networking-and-content-delivery-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-storage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-storage-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-analytics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-management-tools-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-management-tools-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-machine-learning-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-machine-learning-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-application-integration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-application-integration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-aws-security-identity-and-compliance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-aws-security-identity-and-compliance-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-azure-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-azure-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-gcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-gcp-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudguard/overlays/cloudguard-inventory-oci-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudguard-inventory-oci-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.checkpoint.com/cloudguard/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cgn.portal.checkpoint.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cgn.portal.checkpoint.com/reference
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cgn.portal.checkpoint.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cgn.portal.checkpoint.com/docs/getting-started-with-cloudguard
- group: auth
  title: ''
  type: Authentication
  url: https://docs.cgn.portal.checkpoint.com/reference/authentication
- group: start
  title: ''
  type: SignUp
  url: https://portal.checkpoint.com/create-account
- group: operate
  title: ''
  type: Support
  url: https://support.checkpoint.com/
- group: operate
  title: ''
  type: Community
  url: https://community.checkpoint.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.checkpoint.com/feed/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.checkpoint.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.checkpoint.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CheckPointSW
- group: other
  title: ''
  type: Terraform Provider
  url: https://registry.terraform.io/providers/dome9/dome9/latest/docs
- group: auth
  href: https://artifacts.apis.io/cloudguard/authentication/cloudguard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudguard-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cloudguard/agentic-access/cloudguard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudguard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudguard/security/cloudguard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudguard-domain-security.yml
- group: build
  href: https://artifacts.apis.io/cloudguard/packages/cloudguard-packages.yml
  title: ''
  type: Packages
  url: packages/cloudguard-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudguard/packages/cloudguard-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudguard-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudguard/cli/cloudguard-cli.yml
  title: ''
  type: CLI
  url: cli/cloudguard-cli.yml
- group: agent
  href: https://artifacts.apis.io/cloudguard/mcp/cloudguard-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudguard-mcp.yml
- group: build
  href: https://artifacts.apis.io/cloudguard/mcp/cloudguard-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudguard-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudguard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cloudguard/llms/cloudguard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudguard-llms.txt
- group: design
  href: https://artifacts.apis.io/cloudguard/conventions/cloudguard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudguard-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudguard/errors/cloudguard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudguard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudguard/data-model/cloudguard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudguard-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudguard/conformance/cloudguard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudguard-conformance.yml
- group: design
  href: https://artifacts.apis.io/cloudguard/lifecycle/cloudguard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudguard-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cloudguard/changelog/cloudguard-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudguard-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudguard/asyncapi/cloudguard-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudguard-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/cloudguard/rate-limits/cloudguard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudguard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudguard/plans/cloudguard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudguard-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/cloudguard/finops/cloudguard-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudguard-finops.yml
- group: design
  href: https://artifacts.apis.io/cloudguard/json-ld/cloudguard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudguard-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudguard/rules/cloudguard-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudguard-rules.yml
created: '2024-01-01'
description: 'Check Point CloudGuard is a Cloud Native Application Protection Platform (CNAPP) delivering cloud security posture management (CSPM), cloud workload protection (CWPP), code security, cloud network security and cloud detection and response across AWS, Azure, GCP, Alibaba Cloud, Oracle Cloud, Kubernetes and on-premises environments. The public CloudGuard REST API - originally Dome9, still served from api.dome9.com and mirrored on the Infinity Portal regional hosts - is documented across 23 first-party OpenAPI definitions covering 823 operations: onboarding cloud accounts, running compliance assessments, managing rulesets and policies, triaging findings, routing notifications, protecting Kubernetes and serverless workloads, and reading a cross-cloud protected-asset inventory. Authentication is HTTP Basic with a V2 API key id and secret created in the CloudGuard portal.'
finops:
- has_sources: true
  method: derived
  name: CloudGuard Finops
  primary_unit: ''
  service_category: ''
  slug: cloudguard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudguard.png
jsonld:
- class_count: 0
  name: Cloudguard Context
  property_count: 5
  slug: cloudguard-context
layout: provider
mcp_servers:
- description: Check Point publishes a monorepo of 22 official MCP servers under github.com/CheckPointSW/mcp-servers, each shipped to npm under the @chkp scope. One of them - @chkp/checkpoint-waf-mcp - covers a Clou
  name: CloudGuard MCP Server
  slug: cloudguard-mcp-yml
modified: '2026-09-05'
name: CloudGuard
nav: Providers
network: true
overview: 'CloudGuard publishes 23 API contracts, indexed on the [APIs.io](https://apis.io/) network as 204 APIs, including Access Lease API, Access Lease Invitation API, Account Trust API, and 201 more. Tagged areas include Check Point, CNAPP, Cloud Security, Cloud Security Posture Management, and Compliance.


  The CloudGuard catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CloudGuard''s developer surface includes documentation, API reference, getting-started guide, authentication, signup flow, support, engineering blog, and 53 more developer resources.'
plans:
- name: CloudGuard Plans Pricing
  plan_count: 0
  slug: cloudguard-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: CloudGuard Rate Limits
  slug: cloudguard-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: CloudGuard API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: cloudguard-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 45.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.72
  coverage:
    artifact_dirs: 35
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 15.9
    contract_quality: 58.8
    developer_ergonomics: 73.8
    discoverability: 68.3
    operational_transparency: 40.5
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 202
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/cloudguard/cloudguard-2026-06-20T174606.png
security:
- kind: authentication
  name: CloudGuard Authentication
  slug: cloudguard-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CloudGuard Domain Security
  slug: cloudguard-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: cloudguard-configure-compliance-notifications
  slug: cloudguard-configure-compliance-notifications
  url: https://artifacts.apis.io/cloudguard/skills/cloudguard-configure-compliance-notifications.md
- name: cloudguard-kubernetes-image-assurance
  slug: cloudguard-kubernetes-image-assurance
  url: https://artifacts.apis.io/cloudguard/skills/cloudguard-kubernetes-image-assurance.md
- name: cloudguard-onboard-aws-account
  slug: cloudguard-onboard-aws-account
  url: https://artifacts.apis.io/cloudguard/skills/cloudguard-onboard-aws-account.md
- name: cloudguard-run-posture-assessment
  slug: cloudguard-run-posture-assessment
  url: https://artifacts.apis.io/cloudguard/skills/cloudguard-run-posture-assessment.md
- name: cloudguard-triage-findings
  slug: cloudguard-triage-findings
  url: https://artifacts.apis.io/cloudguard/skills/cloudguard-triage-findings.md
slug: cloudguard
tags:
- Check Point
- CNAPP
- Cloud Security
- Cloud Security Posture Management
- Compliance
- CSPM
- CWPP
- Kubernetes Security
- Multi-Cloud
- Posture Management
- Workload Protection
- Dome9
website: https://www.checkpoint.com/cloudguard/
---
