---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 1
  name: Spot by Flexera Agentic Access
  operation_count: 119
  slug: flexera-agentic-access
  summary_line: 119 operations · 63 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Create, update, and manage access control policies for users and groups.
  name: Spot Access Policies API
  slug: flexera-access-policies-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Create, update, list, and delete Spot accounts within an organization.
  name: Spot Accounts API
  slug: flexera-accounts-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Retrieve audit logs for actions performed within the organization.
  name: Spot Audit API
  slug: flexera-audit-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage registered billing accounts and their configurations.
  name: Spot Billing Accounts API
  slug: flexera-billing-accounts-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Set up and configure Billing Engine for cloud accounts.
  name: Spot Billing Engine Setup API
  slug: flexera-billing-engine-setup-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Link and validate cloud provider credentials for AWS, Azure, and GCP accounts.
  name: Spot Cloud Credentials API
  slug: flexera-cloud-credentials-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Retrieve cost analysis and spending data across cloud accounts.
  name: Spot Cost Analysis API
  slug: flexera-cost-analysis-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Access Cost Intelligence analytics for actionable cost insights and recommendations.
  name: Spot Cost Intelligence API
  slug: flexera-cost-intelligence-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage rolling deployments for Elastigroups.
  name: Spot Deployments API
  slug: flexera-deployments-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Eco commitment optimization for AWS reserved instances and savings plans.
  name: Spot Eco AWS API
  slug: flexera-eco-aws-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Eco commitment optimization for Azure reserved instances.
  name: Spot Eco Azure API
  slug: flexera-eco-azure-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Eco commitment optimization for GCP committed use discounts.
  name: Spot Eco GCP API
  slug: flexera-eco-gcp-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Elastigroup compute groups in AWS.
  name: Spot Elastigroup AWS API
  slug: flexera-elastigroup-aws-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Elastigroup compute groups in Azure.
  name: Spot Elastigroup Azure API
  slug: flexera-elastigroup-azure-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Elastigroup compute groups in GCP.
  name: Spot Elastigroup GCP API
  slug: flexera-elastigroup-gcp-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Amazon EMR clusters with Elastigroup.
  name: Spot EMR API
  slug: flexera-emr-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage account families for grouping and cost allocation.
  name: Spot Families API
  slug: flexera-families-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Check the health status of the Spot API.
  name: Spot Health Check API
  slug: flexera-health-check-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Ocean clusters for Azure Kubernetes Service.
  name: Spot Ocean AKS API
  slug: flexera-ocean-aks-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Ocean clusters for AWS EKS.
  name: Spot Ocean AWS API
  slug: flexera-ocean-aws-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage continuous delivery for Ocean clusters.
  name: Spot Ocean CD API
  slug: flexera-ocean-cd-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Ocean clusters for Amazon ECS.
  name: Spot Ocean ECS API
  slug: flexera-ocean-ecs-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Ocean clusters for Google Kubernetes Engine.
  name: Spot Ocean GKE API
  slug: flexera-ocean-gke-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage Apache Spark clusters on Ocean.
  name: Spot Ocean Spark API
  slug: flexera-ocean-spark-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Create and manage Spot organizations.
  name: Spot Organizations API
  slug: flexera-organizations-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Get right-sizing recommendations for Ocean workloads.
  name: Spot Right Sizing API
  slug: flexera-right-sizing-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage rolling updates for Ocean clusters.
  name: Spot Rolls API
  slug: flexera-rolls-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Analyze potential and realized savings from cloud commitments.
  name: Spot Savings Analysis API
  slug: flexera-savings-analysis-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage stateful instances within Elastigroups.
  name: Spot Stateful Instances API
  slug: flexera-stateful-instances-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage event notification subscriptions for Spot resources.
  name: Spot Subscriptions API
  slug: flexera-subscriptions-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Create, get, update, and delete users. Manage user permissions and account assignments.
  name: Spot Users API
  slug: flexera-users-api
- baseURL: https://api.spotinst.io
  baseurl_source: declared
  description: Manage virtual node groups (launch specifications) within Ocean clusters.
  name: Spot Virtual Node Groups API
  slug: flexera-virtual-node-groups-api
artifact_total: 359
collections:
- collection_type: open
  name: Spot Administration Access Policies API
  slug: open-flexera-access-policies-api
- collection_type: open
  name: Spot Administration Access Policies Accounts API
  slug: open-flexera-accounts-api
- collection_type: open
  name: Spot Administration Access Policies Audit API
  slug: open-flexera-audit-api
- collection_type: open
  name: Spot Administration Access Policies Billing Accounts API
  slug: open-flexera-billing-accounts-api
- collection_type: open
  name: Spot Administration Access Policies Billing Engine Setup API
  slug: open-flexera-billing-engine-setup-api
- collection_type: open
  name: Spot Administration Access Policies Cloud Credentials API
  slug: open-flexera-cloud-credentials-api
- collection_type: open
  name: Spot Administration Access Policies Cost Analysis API
  slug: open-flexera-cost-analysis-api
- collection_type: open
  name: Spot Administration Access Policies Cost Intelligence API
  slug: open-flexera-cost-intelligence-api
- collection_type: open
  name: Spot Administration Access Policies Deployments API
  slug: open-flexera-deployments-api
- collection_type: open
  name: Spot Administration Access Policies Eco AWS API
  slug: open-flexera-eco-aws-api
- collection_type: open
  name: Spot Administration Access Policies Eco Azure API
  slug: open-flexera-eco-azure-api
- collection_type: open
  name: Spot Administration Access Policies Eco GCP API
  slug: open-flexera-eco-gcp-api
- collection_type: open
  name: Spot Administration Access Policies Elastigroup AWS API
  slug: open-flexera-elastigroup-aws-api
- collection_type: open
  name: Spot Administration Access Policies Elastigroup Azure API
  slug: open-flexera-elastigroup-azure-api
- collection_type: open
  name: Spot Administration Access Policies Elastigroup GCP API
  slug: open-flexera-elastigroup-gcp-api
- collection_type: open
  name: Spot Administration Access Policies EMR API
  slug: open-flexera-emr-api
- collection_type: open
  name: Spot Administration Access Policies Families API
  slug: open-flexera-families-api
- collection_type: open
  name: Spot Administration Access Policies Health Check API
  slug: open-flexera-health-check-api
- collection_type: open
  name: Spot Administration Access Policies Ocean AKS API
  slug: open-flexera-ocean-aks-api
- collection_type: open
  name: Spot Administration Access Policies Ocean AWS API
  slug: open-flexera-ocean-aws-api
- collection_type: open
  name: Spot Administration Access Policies Ocean CD API
  slug: open-flexera-ocean-cd-api
- collection_type: open
  name: Spot Administration Access Policies Ocean ECS API
  slug: open-flexera-ocean-ecs-api
- collection_type: open
  name: Spot Administration Access Policies Ocean GKE API
  slug: open-flexera-ocean-gke-api
- collection_type: open
  name: Spot Administration Access Policies Ocean Spark API
  slug: open-flexera-ocean-spark-api
- collection_type: open
  name: Spot Administration Access Policies Organizations API
  slug: open-flexera-organizations-api
- collection_type: open
  name: Spot Administration Access Policies Right Sizing API
  slug: open-flexera-right-sizing-api
- collection_type: open
  name: Spot Administration Access Policies Rolls API
  slug: open-flexera-rolls-api
- collection_type: open
  name: Spot Administration Access Policies Savings Analysis API
  slug: open-flexera-savings-analysis-api
- collection_type: open
  name: Spot Administration Access Policies Stateful Instances API
  slug: open-flexera-stateful-instances-api
- collection_type: open
  name: Spot Administration Access Policies Subscriptions API
  slug: open-flexera-subscriptions-api
- collection_type: open
  name: Spot Administration Access Policies Users API
  slug: open-flexera-users-api
- collection_type: open
  name: Spot Administration Access Policies Virtual Node Groups API
  slug: open-flexera-virtual-node-groups-api
- collection_type: open
  name: Spot Administration API
  slug: open-spot-administration-api
- collection_type: open
  name: Spot Billing Engine API
  slug: open-spot-billing-engine-api
- collection_type: open
  name: Spot Eco API
  slug: open-spot-eco-api
- collection_type: open
  name: Spot Elastigroup API
  slug: open-spot-elastigroup-api
- collection_type: open
  name: Spot Ocean API
  slug: open-spot-ocean-api
common:
- group: commercial
  href: https://artifacts.apis.io/flexera/plans/flexera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexera-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flexera/rate-limits/flexera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flexera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flexera/finops/flexera-finops.yml
  title: ''
  type: FinOps
  url: finops/flexera-finops.yml
- group: other
  href: https://artifacts.apis.io/flexera/capabilities/flexera-capability-edges.yml
  title: Spot by Flexera Business Capability Map
  type: CapabilityMap
  url: capabilities/flexera-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flexera/agentic-access/flexera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flexera-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flexera/security/flexera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flexera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flexera/security/flexera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexera-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flexera/authentication/flexera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flexera-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spothq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spotinst
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spot.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spot.io/api/
- group: docs
  title: ''
  type: OpenAPI
  url: https://github.com/spotinst/openapi
- group: auth
  title: ''
  type: Authentication
  url: https://docs.spot.io/administration/api/create-api-token
- group: company
  title: ''
  type: Blog
  url: https://spot.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spot.io/terms-of-use/
created: '2026-01-02'
description: Spot by Flexera provides cloud infrastructure automation and optimization solutions. The platform includes Elastigroup for compute workload management across spot, reserved, and on-demand instances, Ocean for Kubernetes and container infrastructure automation, and Eco for cloud commitment management. The Spot API enables programmatic control over all platform capabilities including administration, compute groups, Kubernetes clusters, and cost optimization.
examples:
- key_count: 1
  name: Spot Administration Access Policy Request Example
  slug: spot-administration-access-policy-request-example
- key_count: 3
  name: Spot Administration Account Example
  slug: spot-administration-account-example
- key_count: 2
  name: Spot Administration Account List Response Example
  slug: spot-administration-account-list-response-example
- key_count: 2
  name: Spot Administration Account Response Example
  slug: spot-administration-account-response-example
- key_count: 1
  name: Spot Administration Aws Credentials Request Example
  slug: spot-administration-aws-credentials-request-example
- key_count: 1
  name: Spot Administration Azure Credentials Request Example
  slug: spot-administration-azure-credentials-request-example
- key_count: 1
  name: Spot Administration Create Account Request Example
  slug: spot-administration-create-account-request-example
- key_count: 3
  name: Spot Administration Create Programmatic User Request Example
  slug: spot-administration-create-programmatic-user-request-example
- key_count: 4
  name: Spot Administration Create User Request Example
  slug: spot-administration-create-user-request-example
- key_count: 1
  name: Spot Administration Gcp Credentials Request Example
  slug: spot-administration-gcp-credentials-request-example
- key_count: 2
  name: Spot Administration Organization Example
  slug: spot-administration-organization-example
- key_count: 2
  name: Spot Administration Organization Response Example
  slug: spot-administration-organization-response-example
- key_count: 1
  name: Spot Administration Subscription Request Example
  slug: spot-administration-subscription-request-example
- key_count: 1
  name: Spot Administration Update Account Request Example
  slug: spot-administration-update-account-request-example
- key_count: 2
  name: Spot Administration Update User Permissions Request Example
  slug: spot-administration-update-user-permissions-request-example
- key_count: 5
  name: Spot Administration User Example
  slug: spot-administration-user-example
- key_count: 2
  name: Spot Administration User List Response Example
  slug: spot-administration-user-list-response-example
- key_count: 2
  name: Spot Administration User Response Example
  slug: spot-administration-user-response-example
- key_count: 1
  name: Spot Billing Engine Account Family Request Example
  slug: spot-billing-engine-account-family-request-example
- key_count: 4
  name: Spot Billing Engine Billing Account Example
  slug: spot-billing-engine-billing-account-example
- key_count: 2
  name: Spot Billing Engine Billing Account List Response Example
  slug: spot-billing-engine-billing-account-list-response-example
- key_count: 1
  name: Spot Billing Engine Billing Engine Setup Request Example
  slug: spot-billing-engine-billing-engine-setup-request-example
- key_count: 1
  name: Spot Billing Engine Billing Engine Validation Request Example
  slug: spot-billing-engine-billing-engine-validation-request-example
- key_count: 1
  name: Spot Billing Engine Cost Intelligence Setup Request Example
  slug: spot-billing-engine-cost-intelligence-setup-request-example
- key_count: 1
  name: Spot Billing Engine Cost Intelligence Validation Request Example
  slug: spot-billing-engine-cost-intelligence-validation-request-example
- key_count: 6
  name: Spot Createaccesspolicy Example
  slug: spot-createaccesspolicy-example
- key_count: 6
  name: Spot Createaccount Example
  slug: spot-createaccount-example
- key_count: 6
  name: Spot Createaccountfamily Example
  slug: spot-createaccountfamily-example
- key_count: 6
  name: Spot Createelastigroupaws Example
  slug: spot-createelastigroupaws-example
- key_count: 6
  name: Spot Createelastigroupazure Example
  slug: spot-createelastigroupazure-example
- key_count: 6
  name: Spot Createelastigroupgcp Example
  slug: spot-createelastigroupgcp-example
- key_count: 6
  name: Spot Createemrcluster Example
  slug: spot-createemrcluster-example
- key_count: 6
  name: Spot Createoceancdcluster Example
  slug: spot-createoceancdcluster-example
- key_count: 6
  name: Spot Createoceanclusteraks Example
  slug: spot-createoceanclusteraks-example
- key_count: 6
  name: Spot Createoceanclusteraws Example
  slug: spot-createoceanclusteraws-example
- key_count: 6
  name: Spot Createoceanclusterecs Example
  slug: spot-createoceanclusterecs-example
- key_count: 6
  name: Spot Createoceanclustergke Example
  slug: spot-createoceanclustergke-example
- key_count: 6
  name: Spot Createoceansparkcluster Example
  slug: spot-createoceansparkcluster-example
- key_count: 6
  name: Spot Createorganization Example
  slug: spot-createorganization-example
- key_count: 6
  name: Spot Createprogrammaticuser Example
  slug: spot-createprogrammaticuser-example
- key_count: 6
  name: Spot Createsubscription Example
  slug: spot-createsubscription-example
- key_count: 6
  name: Spot Createuser Example
  slug: spot-createuser-example
- key_count: 6
  name: Spot Createvirtualnodegroupaws Example
  slug: spot-createvirtualnodegroupaws-example
- key_count: 8
  name: Spot Eco Commitment Plan Example
  slug: spot-eco-commitment-plan-example
- key_count: 2
  name: Spot Eco Commitment Plan List Response Example
  slug: spot-eco-commitment-plan-list-response-example
- key_count: 2
  name: Spot Eco Commitment Plan Response Example
  slug: spot-eco-commitment-plan-response-example
- key_count: 1
  name: Spot Elastigroup Elastigroup Aws Request Example
  slug: spot-elastigroup-elastigroup-aws-request-example
- key_count: 1
  name: Spot Elastigroup Elastigroup Azure Request Example
  slug: spot-elastigroup-elastigroup-azure-request-example
- key_count: 7
  name: Spot Elastigroup Elastigroup Example
  slug: spot-elastigroup-elastigroup-example
- key_count: 1
  name: Spot Elastigroup Elastigroup Gcp Request Example
  slug: spot-elastigroup-elastigroup-gcp-request-example
- key_count: 2
  name: Spot Elastigroup Elastigroup List Response Example
  slug: spot-elastigroup-elastigroup-list-response-example
- key_count: 2
  name: Spot Elastigroup Elastigroup Response Example
  slug: spot-elastigroup-elastigroup-response-example
- key_count: 1
  name: Spot Elastigroup Emr Cluster Request Example
  slug: spot-elastigroup-emr-cluster-request-example
- key_count: 3
  name: Spot Elastigroup Roll Request Example
  slug: spot-elastigroup-roll-request-example
- key_count: 6
  name: Spot Getcommitmentplanaws Example
  slug: spot-getcommitmentplanaws-example
- key_count: 6
  name: Spot Getelastigroupaws Example
  slug: spot-getelastigroupaws-example
- key_count: 6
  name: Spot Getoceanclusteraws Example
  slug: spot-getoceanclusteraws-example
- key_count: 6
  name: Spot Getuser Example
  slug: spot-getuser-example
- key_count: 6
  name: Spot Initiaterollaws Example
  slug: spot-initiaterollaws-example
- key_count: 6
  name: Spot Listaccounts Example
  slug: spot-listaccounts-example
- key_count: 6
  name: Spot Listbillingengineaccounts Example
  slug: spot-listbillingengineaccounts-example
- key_count: 6
  name: Spot Listcommitmentplansaws Example
  slug: spot-listcommitmentplansaws-example
- key_count: 6
  name: Spot Listelastigroupsaws Example
  slug: spot-listelastigroupsaws-example
- key_count: 6
  name: Spot Listoceanclustersaws Example
  slug: spot-listoceanclustersaws-example
- key_count: 6
  name: Spot Listorganizationusers Example
  slug: spot-listorganizationusers-example
- key_count: 1
  name: Spot Ocean Ocean Aks Cluster Request Example
  slug: spot-ocean-ocean-aks-cluster-request-example
- key_count: 1
  name: Spot Ocean Ocean Aws Cluster Request Example
  slug: spot-ocean-ocean-aws-cluster-request-example
- key_count: 1
  name: Spot Ocean Ocean Cd Cluster Request Example
  slug: spot-ocean-ocean-cd-cluster-request-example
- key_count: 10
  name: Spot Ocean Ocean Cluster Example
  slug: spot-ocean-ocean-cluster-example
- key_count: 2
  name: Spot Ocean Ocean Cluster List Response Example
  slug: spot-ocean-ocean-cluster-list-response-example
- key_count: 2
  name: Spot Ocean Ocean Cluster Response Example
  slug: spot-ocean-ocean-cluster-response-example
- key_count: 1
  name: Spot Ocean Ocean Ecs Cluster Request Example
  slug: spot-ocean-ocean-ecs-cluster-request-example
- key_count: 1
  name: Spot Ocean Ocean Gke Cluster Request Example
  slug: spot-ocean-ocean-gke-cluster-request-example
- key_count: 1
  name: Spot Ocean Ocean Roll Request Example
  slug: spot-ocean-ocean-roll-request-example
- key_count: 1
  name: Spot Ocean Ocean Spark Cluster Request Example
  slug: spot-ocean-ocean-spark-cluster-request-example
- key_count: 1
  name: Spot Ocean Virtual Node Group Aws Request Example
  slug: spot-ocean-virtual-node-group-aws-request-example
- key_count: 6
  name: Spot Rollelastigroupaws Example
  slug: spot-rollelastigroupaws-example
- key_count: 6
  name: Spot Setawscloudcredentials Example
  slug: spot-setawscloudcredentials-example
- key_count: 6
  name: Spot Setazurecloudcredentials Example
  slug: spot-setazurecloudcredentials-example
- key_count: 6
  name: Spot Setgcpcloudcredentials Example
  slug: spot-setgcpcloudcredentials-example
- key_count: 6
  name: Spot Setupbillingengine Example
  slug: spot-setupbillingengine-example
- key_count: 6
  name: Spot Setupcostintelligence Example
  slug: spot-setupcostintelligence-example
- key_count: 6
  name: Spot Stoprollaws Example
  slug: spot-stoprollaws-example
- key_count: 6
  name: Spot Updateaccesspolicy Example
  slug: spot-updateaccesspolicy-example
- key_count: 6
  name: Spot Updateaccount Example
  slug: spot-updateaccount-example
- key_count: 6
  name: Spot Updateaccountfamily Example
  slug: spot-updateaccountfamily-example
- key_count: 6
  name: Spot Updateelastigroupaws Example
  slug: spot-updateelastigroupaws-example
- key_count: 6
  name: Spot Updateelastigroupazure Example
  slug: spot-updateelastigroupazure-example
- key_count: 6
  name: Spot Updateelastigroupgcp Example
  slug: spot-updateelastigroupgcp-example
- key_count: 6
  name: Spot Updateemrcluster Example
  slug: spot-updateemrcluster-example
- key_count: 6
  name: Spot Updateoceancdcluster Example
  slug: spot-updateoceancdcluster-example
- key_count: 6
  name: Spot Updateoceanclusteraks Example
  slug: spot-updateoceanclusteraks-example
- key_count: 6
  name: Spot Updateoceanclusteraws Example
  slug: spot-updateoceanclusteraws-example
- key_count: 6
  name: Spot Updateoceanclusterecs Example
  slug: spot-updateoceanclusterecs-example
- key_count: 6
  name: Spot Updateoceanclustergke Example
  slug: spot-updateoceanclustergke-example
- key_count: 6
  name: Spot Updaterollaws Example
  slug: spot-updaterollaws-example
- key_count: 6
  name: Spot Updatesubscription Example
  slug: spot-updatesubscription-example
- key_count: 6
  name: Spot Updateuserpermissions Example
  slug: spot-updateuserpermissions-example
- key_count: 6
  name: Spot Updatevirtualnodegroupaws Example
  slug: spot-updatevirtualnodegroupaws-example
- key_count: 6
  name: Spot Validatebillingenginesetup Example
  slug: spot-validatebillingenginesetup-example
- key_count: 6
  name: Spot Validatecostintelligencesetup Example
  slug: spot-validatecostintelligencesetup-example
features:
- description: Automated management of compute workloads across spot, reserved, and on-demand instances for optimal cost and availability.
  name: Elastigroup Compute Management
- description: Serverless container infrastructure that automatically right-sizes and scales Kubernetes node pools using the lowest-cost compute.
  name: Ocean Kubernetes Automation
- description: Automated purchase and management of reserved instances, savings plans, and committed use discounts across clouds.
  name: Eco Commitment Optimization
- description: Multi-cloud billing management with cost allocation, chargeback, showback, and invoicing analytics.
  name: Billing Engine
- description: Unified management across AWS, Azure, and GCP with consistent APIs and optimization strategies.
  name: Multi-Cloud Support
- description: Predictive and reactive autoscaling that analyzes workload patterns to optimize resource provisioning.
  name: Intelligent Autoscaling
- description: Support for stateful applications with persistent storage, ENI, and IP preservation during instance replacements.
  name: Stateful Workload Management
finops:
- has_sources: true
  method: generated
  name: Spot by Flexera Finops
  primary_unit: ''
  service_category: FinOps / Cloud Cost Optimization
  slug: flexera-finops
  template: false
- has_sources: true
  method: generated
  name: Spot Finops
  primary_unit: ''
  service_category: Cloud Cost Optimization
  slug: spot-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flexera.png
integrations:
- description: Deep integration with EC2, EKS, ECS, EMR, Auto Scaling Groups, and Savings Plans for AWS workload optimization.
  name: AWS
- description: Integration with Azure VMs, AKS, Virtual Machine Scale Sets, and Azure Reserved VM Instances.
  name: Azure
- description: Support for GCP Compute Engine, GKE, and Committed Use Discounts for Google Cloud optimization.
  name: Google Cloud
- description: Native integration with EKS, AKS, GKE, and self-managed Kubernetes clusters through the Ocean controller.
  name: Kubernetes
- description: Official Terraform provider for managing Elastigroup, Ocean, and Eco resources as infrastructure as code.
  name: Terraform
- description: Jenkins plugin for scaling CI/CD build agents dynamically using Elastigroup spot instances.
  name: Jenkins
- description: Ansible modules for automating Spot resource provisioning and configuration management.
  name: Ansible
json_schemas:
- name: Spot Access Policy
  property_count: 4
  slug: access-policy
- name: Spot Account
  property_count: 5
  slug: account
- name: Spot Elastigroup
  property_count: 9
  slug: elastigroup
- name: Spot Ocean Cluster
  property_count: 9
  slug: ocean-cluster
- name: Spot Organization
  property_count: 2
  slug: organization
- name: AccessPolicyRequest
  property_count: 1
  slug: spot-accesspolicyrequest
- name: Account
  property_count: 3
  slug: spot-account
- name: AccountFamilyRequest
  property_count: 1
  slug: spot-accountfamilyrequest
- name: AccountListResponse
  property_count: 2
  slug: spot-accountlistresponse
- name: AccountResponse
  property_count: 2
  slug: spot-accountresponse
- name: AccessPolicyRequest
  property_count: 1
  slug: spot-administration-access-policy-request
- name: AccountListResponse
  property_count: 2
  slug: spot-administration-account-list-response
- name: AccountResponse
  property_count: 2
  slug: spot-administration-account-response
- name: Account
  property_count: 3
  slug: spot-administration-account
- name: AWSCredentialsRequest
  property_count: 1
  slug: spot-administration-aws-credentials-request
- name: AzureCredentialsRequest
  property_count: 1
  slug: spot-administration-azure-credentials-request
- name: CreateAccountRequest
  property_count: 1
  slug: spot-administration-create-account-request
- name: CreateProgrammaticUserRequest
  property_count: 3
  slug: spot-administration-create-programmatic-user-request
- name: CreateUserRequest
  property_count: 4
  slug: spot-administration-create-user-request
- name: GCPCredentialsRequest
  property_count: 1
  slug: spot-administration-gcp-credentials-request
- name: OrganizationResponse
  property_count: 2
  slug: spot-administration-organization-response
- name: Organization
  property_count: 2
  slug: spot-administration-organization
- name: SubscriptionRequest
  property_count: 1
  slug: spot-administration-subscription-request
- name: UpdateAccountRequest
  property_count: 1
  slug: spot-administration-update-account-request
- name: UpdateUserPermissionsRequest
  property_count: 2
  slug: spot-administration-update-user-permissions-request
- name: UserListResponse
  property_count: 2
  slug: spot-administration-user-list-response
- name: UserResponse
  property_count: 2
  slug: spot-administration-user-response
- name: User
  property_count: 5
  slug: spot-administration-user
- name: AWSCredentialsRequest
  property_count: 1
  slug: spot-awscredentialsrequest
- name: AzureCredentialsRequest
  property_count: 1
  slug: spot-azurecredentialsrequest
- name: AccountFamilyRequest
  property_count: 1
  slug: spot-billing-engine-account-family-request
- name: BillingAccountListResponse
  property_count: 2
  slug: spot-billing-engine-billing-account-list-response
- name: BillingAccount
  property_count: 4
  slug: spot-billing-engine-billing-account
- name: BillingEngineSetupRequest
  property_count: 1
  slug: spot-billing-engine-billing-engine-setup-request
- name: BillingEngineValidationRequest
  property_count: 1
  slug: spot-billing-engine-billing-engine-validation-request
- name: CostIntelligenceSetupRequest
  property_count: 1
  slug: spot-billing-engine-cost-intelligence-setup-request
- name: CostIntelligenceValidationRequest
  property_count: 1
  slug: spot-billing-engine-cost-intelligence-validation-request
- name: BillingAccount
  property_count: 4
  slug: spot-billingaccount
- name: BillingAccountListResponse
  property_count: 2
  slug: spot-billingaccountlistresponse
- name: BillingEngineSetupRequest
  property_count: 1
  slug: spot-billingenginesetuprequest
- name: BillingEngineValidationRequest
  property_count: 1
  slug: spot-billingenginevalidationrequest
- name: CommitmentPlan
  property_count: 8
  slug: spot-commitmentplan
- name: CommitmentPlanListResponse
  property_count: 2
  slug: spot-commitmentplanlistresponse
- name: CommitmentPlanResponse
  property_count: 2
  slug: spot-commitmentplanresponse
- name: CostIntelligenceSetupRequest
  property_count: 1
  slug: spot-costintelligencesetuprequest
- name: CostIntelligenceValidationRequest
  property_count: 1
  slug: spot-costintelligencevalidationrequest
- name: CreateAccountRequest
  property_count: 1
  slug: spot-createaccountrequest
- name: CreateProgrammaticUserRequest
  property_count: 3
  slug: spot-createprogrammaticuserrequest
- name: CreateUserRequest
  property_count: 4
  slug: spot-createuserrequest
- name: CommitmentPlanListResponse
  property_count: 2
  slug: spot-eco-commitment-plan-list-response
- name: CommitmentPlanResponse
  property_count: 2
  slug: spot-eco-commitment-plan-response
- name: CommitmentPlan
  property_count: 8
  slug: spot-eco-commitment-plan
- name: ElastigroupAWSRequest
  property_count: 1
  slug: spot-elastigroup-elastigroup-aws-request
- name: ElastigroupAzureRequest
  property_count: 1
  slug: spot-elastigroup-elastigroup-azure-request
- name: ElastigroupGCPRequest
  property_count: 1
  slug: spot-elastigroup-elastigroup-gcp-request
- name: ElastigroupListResponse
  property_count: 2
  slug: spot-elastigroup-elastigroup-list-response
- name: ElastigroupResponse
  property_count: 2
  slug: spot-elastigroup-elastigroup-response
- name: Elastigroup
  property_count: 7
  slug: spot-elastigroup-elastigroup
- name: EMRClusterRequest
  property_count: 1
  slug: spot-elastigroup-emr-cluster-request
- name: RollRequest
  property_count: 3
  slug: spot-elastigroup-roll-request
- name: Elastigroup
  property_count: 7
  slug: spot-elastigroup
- name: ElastigroupAWSRequest
  property_count: 1
  slug: spot-elastigroupawsrequest
- name: ElastigroupAzureRequest
  property_count: 1
  slug: spot-elastigroupazurerequest
- name: ElastigroupGCPRequest
  property_count: 1
  slug: spot-elastigroupgcprequest
- name: ElastigroupListResponse
  property_count: 2
  slug: spot-elastigrouplistresponse
- name: ElastigroupResponse
  property_count: 2
  slug: spot-elastigroupresponse
- name: EMRClusterRequest
  property_count: 1
  slug: spot-emrclusterrequest
- name: GCPCredentialsRequest
  property_count: 1
  slug: spot-gcpcredentialsrequest
- name: OceanAKSClusterRequest
  property_count: 1
  slug: spot-ocean-ocean-aks-cluster-request
- name: OceanAWSClusterRequest
  property_count: 1
  slug: spot-ocean-ocean-aws-cluster-request
- name: OceanCDClusterRequest
  property_count: 1
  slug: spot-ocean-ocean-cd-cluster-request
- name: OceanClusterListResponse
  property_count: 2
  slug: spot-ocean-ocean-cluster-list-response
- name: OceanClusterResponse
  property_count: 2
  slug: spot-ocean-ocean-cluster-response
- name: OceanCluster
  property_count: 10
  slug: spot-ocean-ocean-cluster
- name: OceanECSClusterRequest
  property_count: 1
  slug: spot-ocean-ocean-ecs-cluster-request
- name: OceanGKEClusterRequest
  property_count: 1
  slug: spot-ocean-ocean-gke-cluster-request
- name: OceanRollRequest
  property_count: 1
  slug: spot-ocean-ocean-roll-request
- name: OceanSparkClusterRequest
  property_count: 1
  slug: spot-ocean-ocean-spark-cluster-request
- name: VirtualNodeGroupAWSRequest
  property_count: 1
  slug: spot-ocean-virtual-node-group-aws-request
- name: OceanAKSClusterRequest
  property_count: 1
  slug: spot-oceanaksclusterrequest
- name: OceanAWSClusterRequest
  property_count: 1
  slug: spot-oceanawsclusterrequest
- name: OceanCDClusterRequest
  property_count: 1
  slug: spot-oceancdclusterrequest
- name: OceanCluster
  property_count: 10
  slug: spot-oceancluster
- name: OceanClusterListResponse
  property_count: 2
  slug: spot-oceanclusterlistresponse
- name: OceanClusterResponse
  property_count: 2
  slug: spot-oceanclusterresponse
- name: OceanECSClusterRequest
  property_count: 1
  slug: spot-oceanecsclusterrequest
- name: OceanGKEClusterRequest
  property_count: 1
  slug: spot-oceangkeclusterrequest
- name: OceanRollRequest
  property_count: 1
  slug: spot-oceanrollrequest
- name: OceanSparkClusterRequest
  property_count: 1
  slug: spot-oceansparkclusterrequest
- name: Organization
  property_count: 2
  slug: spot-organization
- name: OrganizationResponse
  property_count: 2
  slug: spot-organizationresponse
- name: RollRequest
  property_count: 3
  slug: spot-rollrequest
- name: SubscriptionRequest
  property_count: 1
  slug: spot-subscriptionrequest
- name: UpdateAccountRequest
  property_count: 1
  slug: spot-updateaccountrequest
- name: UpdateUserPermissionsRequest
  property_count: 2
  slug: spot-updateuserpermissionsrequest
- name: User
  property_count: 5
  slug: spot-user
- name: UserListResponse
  property_count: 2
  slug: spot-userlistresponse
- name: UserResponse
  property_count: 2
  slug: spot-userresponse
- name: VirtualNodeGroupAWSRequest
  property_count: 1
  slug: spot-virtualnodegroupawsrequest
- name: Spot Subscription
  property_count: 6
  slug: subscription
- name: Spot User
  property_count: 8
  slug: user
- name: Spot Virtual Node Group
  property_count: 7
  slug: virtual-node-group
json_structures:
- name: Spot Administration Access Policy Request Structure
  property_count: 1
  slug: spot-administration-access-policy-request-structure
- name: Spot Administration Account List Response Structure
  property_count: 2
  slug: spot-administration-account-list-response-structure
- name: Spot Administration Account Response Structure
  property_count: 2
  slug: spot-administration-account-response-structure
- name: Spot Administration Account Structure
  property_count: 3
  slug: spot-administration-account-structure
- name: Spot Administration Aws Credentials Request Structure
  property_count: 1
  slug: spot-administration-aws-credentials-request-structure
- name: Spot Administration Azure Credentials Request Structure
  property_count: 1
  slug: spot-administration-azure-credentials-request-structure
- name: Spot Administration Create Account Request Structure
  property_count: 1
  slug: spot-administration-create-account-request-structure
- name: Spot Administration Create Programmatic User Request Structure
  property_count: 3
  slug: spot-administration-create-programmatic-user-request-structure
- name: Spot Administration Create User Request Structure
  property_count: 4
  slug: spot-administration-create-user-request-structure
- name: Spot Administration Gcp Credentials Request Structure
  property_count: 1
  slug: spot-administration-gcp-credentials-request-structure
- name: Spot Administration Organization Response Structure
  property_count: 2
  slug: spot-administration-organization-response-structure
- name: Spot Administration Organization Structure
  property_count: 2
  slug: spot-administration-organization-structure
- name: Spot Administration Subscription Request Structure
  property_count: 1
  slug: spot-administration-subscription-request-structure
- name: Spot Administration Update Account Request Structure
  property_count: 1
  slug: spot-administration-update-account-request-structure
- name: Spot Administration Update User Permissions Request Structure
  property_count: 2
  slug: spot-administration-update-user-permissions-request-structure
- name: Spot Administration User List Response Structure
  property_count: 2
  slug: spot-administration-user-list-response-structure
- name: Spot Administration User Response Structure
  property_count: 2
  slug: spot-administration-user-response-structure
- name: Spot Administration User Structure
  property_count: 5
  slug: spot-administration-user-structure
- name: Spot Billing Engine Account Family Request Structure
  property_count: 1
  slug: spot-billing-engine-account-family-request-structure
- name: Spot Billing Engine Billing Account List Response Structure
  property_count: 2
  slug: spot-billing-engine-billing-account-list-response-structure
- name: Spot Billing Engine Billing Account Structure
  property_count: 4
  slug: spot-billing-engine-billing-account-structure
- name: Spot Billing Engine Billing Engine Setup Request Structure
  property_count: 1
  slug: spot-billing-engine-billing-engine-setup-request-structure
- name: Spot Billing Engine Billing Engine Validation Request Structure
  property_count: 1
  slug: spot-billing-engine-billing-engine-validation-request-structure
- name: Spot Billing Engine Cost Intelligence Setup Request Structure
  property_count: 1
  slug: spot-billing-engine-cost-intelligence-setup-request-structure
- name: Spot Billing Engine Cost Intelligence Validation Request Structure
  property_count: 1
  slug: spot-billing-engine-cost-intelligence-validation-request-structure
- name: Spot Eco Commitment Plan List Response Structure
  property_count: 2
  slug: spot-eco-commitment-plan-list-response-structure
- name: Spot Eco Commitment Plan Response Structure
  property_count: 2
  slug: spot-eco-commitment-plan-response-structure
- name: Spot Eco Commitment Plan Structure
  property_count: 8
  slug: spot-eco-commitment-plan-structure
- name: Spot Elastigroup Elastigroup Aws Request Structure
  property_count: 1
  slug: spot-elastigroup-elastigroup-aws-request-structure
- name: Spot Elastigroup Elastigroup Azure Request Structure
  property_count: 1
  slug: spot-elastigroup-elastigroup-azure-request-structure
- name: Spot Elastigroup Elastigroup Gcp Request Structure
  property_count: 1
  slug: spot-elastigroup-elastigroup-gcp-request-structure
- name: Spot Elastigroup Elastigroup List Response Structure
  property_count: 2
  slug: spot-elastigroup-elastigroup-list-response-structure
- name: Spot Elastigroup Elastigroup Response Structure
  property_count: 2
  slug: spot-elastigroup-elastigroup-response-structure
- name: Spot Elastigroup Elastigroup Structure
  property_count: 7
  slug: spot-elastigroup-elastigroup-structure
- name: Spot Elastigroup Emr Cluster Request Structure
  property_count: 1
  slug: spot-elastigroup-emr-cluster-request-structure
- name: Spot Elastigroup Roll Request Structure
  property_count: 3
  slug: spot-elastigroup-roll-request-structure
- name: Spot Ocean Ocean Aks Cluster Request Structure
  property_count: 1
  slug: spot-ocean-ocean-aks-cluster-request-structure
- name: Spot Ocean Ocean Aws Cluster Request Structure
  property_count: 1
  slug: spot-ocean-ocean-aws-cluster-request-structure
- name: Spot Ocean Ocean Cd Cluster Request Structure
  property_count: 1
  slug: spot-ocean-ocean-cd-cluster-request-structure
- name: Spot Ocean Ocean Cluster List Response Structure
  property_count: 2
  slug: spot-ocean-ocean-cluster-list-response-structure
- name: Spot Ocean Ocean Cluster Response Structure
  property_count: 2
  slug: spot-ocean-ocean-cluster-response-structure
- name: Spot Ocean Ocean Cluster Structure
  property_count: 10
  slug: spot-ocean-ocean-cluster-structure
- name: Spot Ocean Ocean Ecs Cluster Request Structure
  property_count: 1
  slug: spot-ocean-ocean-ecs-cluster-request-structure
- name: Spot Ocean Ocean Gke Cluster Request Structure
  property_count: 1
  slug: spot-ocean-ocean-gke-cluster-request-structure
- name: Spot Ocean Ocean Roll Request Structure
  property_count: 1
  slug: spot-ocean-ocean-roll-request-structure
- name: Spot Ocean Ocean Spark Cluster Request Structure
  property_count: 1
  slug: spot-ocean-ocean-spark-cluster-request-structure
- name: Spot Ocean Virtual Node Group Aws Request Structure
  property_count: 1
  slug: spot-ocean-virtual-node-group-aws-request-structure
- name: Spot Structure
  property_count: 0
  slug: spot-structure
jsonld:
- class_count: 0
  name: Spot Administration Context
  property_count: 0
  slug: spot-administration-context
- class_count: 0
  name: Spot Billing Engine Context
  property_count: 0
  slug: spot-billing-engine-context
- class_count: 0
  name: Spot Context
  property_count: 9
  slug: spot-context
- class_count: 0
  name: Spot Eco Context
  property_count: 0
  slug: spot-eco-context
- class_count: 0
  name: Spot Elastigroup Context
  property_count: 0
  slug: spot-elastigroup-context
- class_count: 0
  name: Spot Ocean Context
  property_count: 0
  slug: spot-ocean-context
layout: provider
modified: '2026-05-19'
name: Spot by Flexera
nav: Providers
network: true
overview: 'Spot by Flexera publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Spot Access Policies API, Spot Accounts API, Spot Audit API, and 29 more. Tagged areas include Auto-Scaling, Cloud Infrastructure, Containers, Cost Optimization, and FinOps.


  The Spot by Flexera catalog on APIs.io includes 6 JSON-LD contexts and 3 Spectral governance rulesets.


  Spot by Flexera''s developer surface includes authentication, documentation, API reference, engineering blog, and 12 more developer resources.'
plans:
- name: Spot by Flexera Plans Pricing
  plan_count: 3
  slug: flexera-plans-pricing
- name: Spot Plans Pricing
  plan_count: 1
  slug: spot-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Spot by Flexera Rate Limits
  slug: flexera-rate-limits
- limit_count: 2
  name: Spot Rate Limits
  slug: spot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spot by Flexera — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: flexera-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Spot by Flexera API Rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: flexera-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Spot by Flexera — spot rules
  rule_count: 7
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 0
  slug: spot-spectral-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.09
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.5
    catalog_earned_first_party: 0.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 71.9
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flexera/flexera-2026-06-20T181307.png
security:
- kind: authentication
  name: Spot by Flexera Authentication
  slug: flexera-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spot by Flexera Domain Security
  slug: flexera-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Spot by Flexera Vulnerability Disclosure
  slug: flexera-vulnerability-disclosure
  summary_line: no policy recorded
slug: flexera
tags:
- Auto-Scaling
- Cloud Infrastructure
- Containers
- Cost Optimization
- FinOps
- Kubernetes
- Spot Instances
use_cases:
- description: Reduce cloud compute costs by up to 90% by leveraging spot instances with automated fallback to on-demand capacity.
  name: Cloud Cost Optimization
- description: Optimize Kubernetes infrastructure costs with bin-packing, right-sizing, and intelligent node pool management.
  name: Kubernetes Cost Management
- description: Centralized cloud cost visibility with chargeback, showback, and commitment utilization reporting across teams.
  name: FinOps Reporting
- description: Run Apache Spark and EMR workloads on spot instances with automatic scaling and cost optimization.
  name: Big Data Cost Reduction
- description: Automate the lifecycle of cloud commitments including purchasing, exchanging, and selling unused reservations.
  name: Reserved Instance Management
- description: Unified access control, audit logging, and policy management across AWS, Azure, and GCP accounts.
  name: Multi-Cloud Governance
---
