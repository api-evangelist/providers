---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Amazon Aurora Agentic Access
  operation_count: 21
  slug: amazon-aurora-agentic-access
  summary_line: 21 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://rds.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Aurora cluster endpoints
  name: Amazon Aurora DB Cluster Endpoints API
  slug: amazon-aurora-db-cluster-endpoints-api
- baseURL: https://rds.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Aurora cluster parameter groups
  name: Amazon Aurora DB Cluster Parameter Groups API
  slug: amazon-aurora-db-cluster-parameter-groups-api
- baseURL: https://rds.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Aurora cluster snapshots
  name: Amazon Aurora DB Cluster Snapshots API
  slug: amazon-aurora-db-cluster-snapshots-api
- baseURL: https://rds.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Aurora DB clusters
  name: Amazon Aurora DB Clusters API
  slug: amazon-aurora-db-clusters-api
- baseURL: https://rds.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Aurora DB instances within clusters
  name: Amazon Aurora DB Instances API
  slug: amazon-aurora-db-instances-api
- baseURL: https://rds.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Aurora Global Databases
  name: Amazon Aurora Global Clusters API
  slug: amazon-aurora-global-clusters-api
artifact_total: 215
collections:
- collection_type: open
  name: Amazon Aurora DB Cluster Endpoints API
  slug: open-amazon-aurora-db-cluster-endpoints-api
- collection_type: open
  name: Amazon Aurora DB Cluster Endpoints DB Cluster Parameter Groups API
  slug: open-amazon-aurora-db-cluster-parameter-groups-api
- collection_type: open
  name: Amazon Aurora DB Cluster Endpoints DB Cluster Snapshots API
  slug: open-amazon-aurora-db-cluster-snapshots-api
- collection_type: open
  name: Amazon Aurora DB Cluster Endpoints DB Clusters API
  slug: open-amazon-aurora-db-clusters-api
- collection_type: open
  name: Amazon Aurora DB Cluster Endpoints DB Instances API
  slug: open-amazon-aurora-db-instances-api
- collection_type: open
  name: Amazon Aurora DB Cluster Endpoints Global Clusters API
  slug: open-amazon-aurora-global-clusters-api
common:
- group: operate
  href: https://artifacts.apis.io/amazon-aurora/rate-limits/amazon-aurora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-aurora-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-aurora/plans/amazon-aurora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-aurora-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora/rules/amazon-aurora-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-aurora-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora/rules/amazon-aurora-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-aurora-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora/rules/amazon-aurora-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-aurora-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora/json-ld/amazon-aurora-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-aurora-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-aurora/vocabulary/amazon-aurora-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-aurora-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-aurora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora/data-model/amazon-aurora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-aurora-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-aurora/cli/amazon-aurora-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-aurora-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-aurora/changelog/amazon-aurora-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-aurora-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora/conventions/amazon-aurora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-aurora-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.VersionPolicy.Support.html
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/amazon-aurora/lifecycle/amazon-aurora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-aurora-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora/errors/amazon-aurora-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-aurora-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora/conformance/amazon-aurora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-aurora-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-aurora/llms/amazon-aurora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-aurora-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-aurora/mcp/amazon-aurora-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-aurora-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-aurora/well-known/amazon-aurora-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-aurora-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-aurora/well-known/amazon-aurora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-aurora-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-aurora/hosts/amazon-aurora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-aurora-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-aurora/integrations/amazon-aurora-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-aurora-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-aurora/vendors/amazon-aurora-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-aurora-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-aurora/packages/amazon-aurora-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-aurora-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-aurora/packages/amazon-aurora-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-aurora-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/rds/aurora/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: auth
  href: https://artifacts.apis.io/amazon-aurora/security/amazon-aurora-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-aurora-trust-center.yml
- group: other
  href: https://artifacts.apis.io/amazon-aurora/capabilities/amazon-aurora-capability-edges.yml
  title: Amazon Aurora Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-aurora-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/rds/aurora/
- group: other
  href: https://artifacts.apis.io/amazon-aurora/overlays/amazon-aurora-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-aurora-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-aurora/agentic-access/amazon-aurora-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-aurora-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-aurora/security/amazon-aurora-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-aurora-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-aurora/security/amazon-aurora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-aurora-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-aurora/authentication/amazon-aurora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-aurora-authentication.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/Welcome.html
- group: start
  title: ''
  type: Login
  url: https://console.aws.amazon.com/
created: '2024-01-15'
description: Amazon Aurora is a MySQL and PostgreSQL-compatible relational database built for the cloud that combines the performance and availability of traditional enterprise databases with the simplicity and cost-effectiveness of open source databases.
examples:
- key_count: 3
  name: Aurora Create Db Cluster Endpoint Input Example
  slug: aurora-create-db-cluster-endpoint-input-example
- key_count: 3
  name: Aurora Create Db Cluster Endpoint Output Example
  slug: aurora-create-db-cluster-endpoint-output-example
- key_count: 3
  name: Aurora Create Db Cluster Input Example
  slug: aurora-create-db-cluster-input-example
- key_count: 3
  name: Aurora Create Db Cluster Output Example
  slug: aurora-create-db-cluster-output-example
- key_count: 3
  name: Aurora Create Db Cluster Parameter Group Input Example
  slug: aurora-create-db-cluster-parameter-group-input-example
- key_count: 3
  name: Aurora Create Db Cluster Parameter Group Output Example
  slug: aurora-create-db-cluster-parameter-group-output-example
- key_count: 3
  name: Aurora Create Db Cluster Snapshot Input Example
  slug: aurora-create-db-cluster-snapshot-input-example
- key_count: 3
  name: Aurora Create Db Cluster Snapshot Output Example
  slug: aurora-create-db-cluster-snapshot-output-example
- key_count: 3
  name: Aurora Create Db Instance Input Example
  slug: aurora-create-db-instance-input-example
- key_count: 3
  name: Aurora Create Db Instance Output Example
  slug: aurora-create-db-instance-output-example
- key_count: 3
  name: Aurora Create Global Cluster Input Example
  slug: aurora-create-global-cluster-input-example
- key_count: 3
  name: Aurora Create Global Cluster Output Example
  slug: aurora-create-global-cluster-output-example
- key_count: 3
  name: Aurora Db Cluster Endpoint Example
  slug: aurora-db-cluster-endpoint-example
- key_count: 3
  name: Aurora Db Cluster Example
  slug: aurora-db-cluster-example
- key_count: 3
  name: Aurora Db Cluster Member Example
  slug: aurora-db-cluster-member-example
- key_count: 3
  name: Aurora Db Cluster Parameter Group Example
  slug: aurora-db-cluster-parameter-group-example
- key_count: 3
  name: Aurora Db Cluster Snapshot Example
  slug: aurora-db-cluster-snapshot-example
- key_count: 3
  name: Aurora Db Instance Example
  slug: aurora-db-instance-example
- key_count: 3
  name: Aurora Delete Db Cluster Input Example
  slug: aurora-delete-db-cluster-input-example
- key_count: 3
  name: Aurora Delete Db Cluster Output Example
  slug: aurora-delete-db-cluster-output-example
- key_count: 3
  name: Aurora Delete Db Cluster Snapshot Input Example
  slug: aurora-delete-db-cluster-snapshot-input-example
- key_count: 3
  name: Aurora Delete Db Cluster Snapshot Output Example
  slug: aurora-delete-db-cluster-snapshot-output-example
- key_count: 3
  name: Aurora Delete Db Instance Input Example
  slug: aurora-delete-db-instance-input-example
- key_count: 3
  name: Aurora Delete Db Instance Output Example
  slug: aurora-delete-db-instance-output-example
- key_count: 3
  name: Aurora Delete Global Cluster Input Example
  slug: aurora-delete-global-cluster-input-example
- key_count: 3
  name: Aurora Delete Global Cluster Output Example
  slug: aurora-delete-global-cluster-output-example
- key_count: 3
  name: Aurora Describe Db Cluster Endpoints Input Example
  slug: aurora-describe-db-cluster-endpoints-input-example
- key_count: 3
  name: Aurora Describe Db Cluster Endpoints Output Example
  slug: aurora-describe-db-cluster-endpoints-output-example
- key_count: 3
  name: Aurora Describe Db Cluster Parameter Groups Input Example
  slug: aurora-describe-db-cluster-parameter-groups-input-example
- key_count: 3
  name: Aurora Describe Db Cluster Parameter Groups Output Example
  slug: aurora-describe-db-cluster-parameter-groups-output-example
- key_count: 3
  name: Aurora Describe Db Cluster Snapshots Input Example
  slug: aurora-describe-db-cluster-snapshots-input-example
- key_count: 3
  name: Aurora Describe Db Cluster Snapshots Output Example
  slug: aurora-describe-db-cluster-snapshots-output-example
- key_count: 3
  name: Aurora Describe Db Clusters Input Example
  slug: aurora-describe-db-clusters-input-example
- key_count: 3
  name: Aurora Describe Db Clusters Output Example
  slug: aurora-describe-db-clusters-output-example
- key_count: 3
  name: Aurora Describe Db Instances Input Example
  slug: aurora-describe-db-instances-input-example
- key_count: 3
  name: Aurora Describe Db Instances Output Example
  slug: aurora-describe-db-instances-output-example
- key_count: 3
  name: Aurora Describe Global Clusters Input Example
  slug: aurora-describe-global-clusters-input-example
- key_count: 3
  name: Aurora Describe Global Clusters Output Example
  slug: aurora-describe-global-clusters-output-example
- key_count: 3
  name: Aurora Endpoint Example
  slug: aurora-endpoint-example
- key_count: 3
  name: Aurora Filter Example
  slug: aurora-filter-example
- key_count: 3
  name: Aurora Global Cluster Example
  slug: aurora-global-cluster-example
- key_count: 3
  name: Aurora Global Cluster Member Example
  slug: aurora-global-cluster-member-example
- key_count: 3
  name: Aurora Modify Db Cluster Input Example
  slug: aurora-modify-db-cluster-input-example
- key_count: 3
  name: Aurora Modify Db Cluster Output Example
  slug: aurora-modify-db-cluster-output-example
- key_count: 3
  name: Aurora Reboot Db Cluster Input Example
  slug: aurora-reboot-db-cluster-input-example
- key_count: 3
  name: Aurora Reboot Db Cluster Output Example
  slug: aurora-reboot-db-cluster-output-example
- key_count: 3
  name: Aurora Restore Db Cluster From Snapshot Input Example
  slug: aurora-restore-db-cluster-from-snapshot-input-example
- key_count: 3
  name: Aurora Restore Db Cluster From Snapshot Output Example
  slug: aurora-restore-db-cluster-from-snapshot-output-example
- key_count: 3
  name: Aurora Start Db Cluster Input Example
  slug: aurora-start-db-cluster-input-example
- key_count: 3
  name: Aurora Start Db Cluster Output Example
  slug: aurora-start-db-cluster-output-example
- key_count: 3
  name: Aurora Stop Db Cluster Input Example
  slug: aurora-stop-db-cluster-input-example
- key_count: 3
  name: Aurora Stop Db Cluster Output Example
  slug: aurora-stop-db-cluster-output-example
- key_count: 3
  name: Aurora Tag Example
  slug: aurora-tag-example
- key_count: 3
  name: Aurora Vpc Security Group Membership Example
  slug: aurora-vpc-security-group-membership-example
features:
- MySQL and PostgreSQL compatible relational database engine
- Up to 5x throughput of standard MySQL and 3x of standard PostgreSQL
- Auto-scaling storage from 10GB to 128TB
- Up to 15 low-latency read replicas
- Aurora Serverless for intermittent and unpredictable workloads
- Aurora Global Database for multi-region deployments
- Continuous backup to Amazon S3 with point-in-time recovery
- Fast database cloning for testing and development
- Parallel query for faster analytical queries
- Machine learning integration through Aurora ML
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-aurora.png
integrations:
- Amazon RDS
- Amazon S3
- AWS Lambda
- Amazon CloudWatch
- AWS IAM
- Amazon VPC
- AWS KMS
- AWS Secrets Manager
- Amazon SageMaker
- AWS DMS
json_schemas:
- name: Amazon Aurora DB Cluster
  property_count: 22
  slug: amazon-aurora
- name: CreateDBClusterEndpointInput
  property_count: 0
  slug: aurora-create-db-cluster-endpoint-input
- name: CreateDBClusterEndpointOutput
  property_count: 0
  slug: aurora-create-db-cluster-endpoint-output
- name: CreateDBClusterInput
  property_count: 0
  slug: aurora-create-db-cluster-input
- name: CreateDBClusterOutput
  property_count: 0
  slug: aurora-create-db-cluster-output
- name: CreateDBClusterParameterGroupInput
  property_count: 0
  slug: aurora-create-db-cluster-parameter-group-input
- name: CreateDBClusterParameterGroupOutput
  property_count: 0
  slug: aurora-create-db-cluster-parameter-group-output
- name: CreateDBClusterSnapshotInput
  property_count: 0
  slug: aurora-create-db-cluster-snapshot-input
- name: CreateDBClusterSnapshotOutput
  property_count: 0
  slug: aurora-create-db-cluster-snapshot-output
- name: CreateDBInstanceInput
  property_count: 0
  slug: aurora-create-db-instance-input
- name: CreateDBInstanceOutput
  property_count: 0
  slug: aurora-create-db-instance-output
- name: CreateGlobalClusterInput
  property_count: 0
  slug: aurora-create-global-cluster-input
- name: CreateGlobalClusterOutput
  property_count: 0
  slug: aurora-create-global-cluster-output
- name: DBClusterEndpoint
  property_count: 0
  slug: aurora-db-cluster-endpoint
- name: DBClusterMember
  property_count: 0
  slug: aurora-db-cluster-member
- name: DBClusterParameterGroup
  property_count: 0
  slug: aurora-db-cluster-parameter-group
- name: DBCluster
  property_count: 0
  slug: aurora-db-cluster
- name: DBClusterSnapshot
  property_count: 0
  slug: aurora-db-cluster-snapshot
- name: DBInstance
  property_count: 0
  slug: aurora-db-instance
- name: DeleteDBClusterInput
  property_count: 0
  slug: aurora-delete-db-cluster-input
- name: DeleteDBClusterOutput
  property_count: 0
  slug: aurora-delete-db-cluster-output
- name: DeleteDBClusterSnapshotInput
  property_count: 0
  slug: aurora-delete-db-cluster-snapshot-input
- name: DeleteDBClusterSnapshotOutput
  property_count: 0
  slug: aurora-delete-db-cluster-snapshot-output
- name: DeleteDBInstanceInput
  property_count: 0
  slug: aurora-delete-db-instance-input
- name: DeleteDBInstanceOutput
  property_count: 0
  slug: aurora-delete-db-instance-output
- name: DeleteGlobalClusterInput
  property_count: 0
  slug: aurora-delete-global-cluster-input
- name: DeleteGlobalClusterOutput
  property_count: 0
  slug: aurora-delete-global-cluster-output
- name: DescribeDBClusterEndpointsInput
  property_count: 0
  slug: aurora-describe-db-cluster-endpoints-input
- name: DescribeDBClusterEndpointsOutput
  property_count: 0
  slug: aurora-describe-db-cluster-endpoints-output
- name: DescribeDBClusterParameterGroupsInput
  property_count: 0
  slug: aurora-describe-db-cluster-parameter-groups-input
- name: DescribeDBClusterParameterGroupsOutput
  property_count: 0
  slug: aurora-describe-db-cluster-parameter-groups-output
- name: DescribeDBClusterSnapshotsInput
  property_count: 0
  slug: aurora-describe-db-cluster-snapshots-input
- name: DescribeDBClusterSnapshotsOutput
  property_count: 0
  slug: aurora-describe-db-cluster-snapshots-output
- name: DescribeDBClustersInput
  property_count: 0
  slug: aurora-describe-db-clusters-input
- name: DescribeDBClustersOutput
  property_count: 0
  slug: aurora-describe-db-clusters-output
- name: DescribeDBInstancesInput
  property_count: 0
  slug: aurora-describe-db-instances-input
- name: DescribeDBInstancesOutput
  property_count: 0
  slug: aurora-describe-db-instances-output
- name: DescribeGlobalClustersInput
  property_count: 0
  slug: aurora-describe-global-clusters-input
- name: DescribeGlobalClustersOutput
  property_count: 0
  slug: aurora-describe-global-clusters-output
- name: Endpoint
  property_count: 0
  slug: aurora-endpoint
- name: Filter
  property_count: 0
  slug: aurora-filter
- name: GlobalClusterMember
  property_count: 0
  slug: aurora-global-cluster-member
- name: GlobalCluster
  property_count: 0
  slug: aurora-global-cluster
- name: ModifyDBClusterInput
  property_count: 0
  slug: aurora-modify-db-cluster-input
- name: ModifyDBClusterOutput
  property_count: 0
  slug: aurora-modify-db-cluster-output
- name: RebootDBClusterInput
  property_count: 0
  slug: aurora-reboot-db-cluster-input
- name: RebootDBClusterOutput
  property_count: 0
  slug: aurora-reboot-db-cluster-output
- name: RestoreDBClusterFromSnapshotInput
  property_count: 0
  slug: aurora-restore-db-cluster-from-snapshot-input
- name: RestoreDBClusterFromSnapshotOutput
  property_count: 0
  slug: aurora-restore-db-cluster-from-snapshot-output
- name: StartDBClusterInput
  property_count: 0
  slug: aurora-start-db-cluster-input
- name: StartDBClusterOutput
  property_count: 0
  slug: aurora-start-db-cluster-output
- name: StopDBClusterInput
  property_count: 0
  slug: aurora-stop-db-cluster-input
- name: StopDBClusterOutput
  property_count: 0
  slug: aurora-stop-db-cluster-output
- name: Tag
  property_count: 0
  slug: aurora-tag
- name: VpcSecurityGroupMembership
  property_count: 0
  slug: aurora-vpc-security-group-membership
json_structures:
- name: Aurora Create Db Cluster Endpoint Input Structure
  property_count: 0
  slug: aurora-create-db-cluster-endpoint-input-structure
- name: Aurora Create Db Cluster Endpoint Output Structure
  property_count: 0
  slug: aurora-create-db-cluster-endpoint-output-structure
- name: Aurora Create Db Cluster Input Structure
  property_count: 0
  slug: aurora-create-db-cluster-input-structure
- name: Aurora Create Db Cluster Output Structure
  property_count: 0
  slug: aurora-create-db-cluster-output-structure
- name: Aurora Create Db Cluster Parameter Group Input Structure
  property_count: 0
  slug: aurora-create-db-cluster-parameter-group-input-structure
- name: Aurora Create Db Cluster Parameter Group Output Structure
  property_count: 0
  slug: aurora-create-db-cluster-parameter-group-output-structure
- name: Aurora Create Db Cluster Snapshot Input Structure
  property_count: 0
  slug: aurora-create-db-cluster-snapshot-input-structure
- name: Aurora Create Db Cluster Snapshot Output Structure
  property_count: 0
  slug: aurora-create-db-cluster-snapshot-output-structure
- name: Aurora Create Db Instance Input Structure
  property_count: 0
  slug: aurora-create-db-instance-input-structure
- name: Aurora Create Db Instance Output Structure
  property_count: 0
  slug: aurora-create-db-instance-output-structure
- name: Aurora Create Global Cluster Input Structure
  property_count: 0
  slug: aurora-create-global-cluster-input-structure
- name: Aurora Create Global Cluster Output Structure
  property_count: 0
  slug: aurora-create-global-cluster-output-structure
- name: Aurora Db Cluster Endpoint Structure
  property_count: 0
  slug: aurora-db-cluster-endpoint-structure
- name: Aurora Db Cluster Member Structure
  property_count: 0
  slug: aurora-db-cluster-member-structure
- name: Aurora Db Cluster Parameter Group Structure
  property_count: 0
  slug: aurora-db-cluster-parameter-group-structure
- name: Aurora Db Cluster Snapshot Structure
  property_count: 0
  slug: aurora-db-cluster-snapshot-structure
- name: Aurora Db Cluster Structure
  property_count: 0
  slug: aurora-db-cluster-structure
- name: Aurora Db Instance Structure
  property_count: 0
  slug: aurora-db-instance-structure
- name: Aurora Delete Db Cluster Input Structure
  property_count: 0
  slug: aurora-delete-db-cluster-input-structure
- name: Aurora Delete Db Cluster Output Structure
  property_count: 0
  slug: aurora-delete-db-cluster-output-structure
- name: Aurora Delete Db Cluster Snapshot Input Structure
  property_count: 0
  slug: aurora-delete-db-cluster-snapshot-input-structure
- name: Aurora Delete Db Cluster Snapshot Output Structure
  property_count: 0
  slug: aurora-delete-db-cluster-snapshot-output-structure
- name: Aurora Delete Db Instance Input Structure
  property_count: 0
  slug: aurora-delete-db-instance-input-structure
- name: Aurora Delete Db Instance Output Structure
  property_count: 0
  slug: aurora-delete-db-instance-output-structure
- name: Aurora Delete Global Cluster Input Structure
  property_count: 0
  slug: aurora-delete-global-cluster-input-structure
- name: Aurora Delete Global Cluster Output Structure
  property_count: 0
  slug: aurora-delete-global-cluster-output-structure
- name: Aurora Describe Db Cluster Endpoints Input Structure
  property_count: 0
  slug: aurora-describe-db-cluster-endpoints-input-structure
- name: Aurora Describe Db Cluster Endpoints Output Structure
  property_count: 0
  slug: aurora-describe-db-cluster-endpoints-output-structure
- name: Aurora Describe Db Cluster Parameter Groups Input Structure
  property_count: 0
  slug: aurora-describe-db-cluster-parameter-groups-input-structure
- name: Aurora Describe Db Cluster Parameter Groups Output Structure
  property_count: 0
  slug: aurora-describe-db-cluster-parameter-groups-output-structure
- name: Aurora Describe Db Cluster Snapshots Input Structure
  property_count: 0
  slug: aurora-describe-db-cluster-snapshots-input-structure
- name: Aurora Describe Db Cluster Snapshots Output Structure
  property_count: 0
  slug: aurora-describe-db-cluster-snapshots-output-structure
- name: Aurora Describe Db Clusters Input Structure
  property_count: 0
  slug: aurora-describe-db-clusters-input-structure
- name: Aurora Describe Db Clusters Output Structure
  property_count: 0
  slug: aurora-describe-db-clusters-output-structure
- name: Aurora Describe Db Instances Input Structure
  property_count: 0
  slug: aurora-describe-db-instances-input-structure
- name: Aurora Describe Db Instances Output Structure
  property_count: 0
  slug: aurora-describe-db-instances-output-structure
- name: Aurora Describe Global Clusters Input Structure
  property_count: 0
  slug: aurora-describe-global-clusters-input-structure
- name: Aurora Describe Global Clusters Output Structure
  property_count: 0
  slug: aurora-describe-global-clusters-output-structure
- name: Aurora Endpoint Structure
  property_count: 0
  slug: aurora-endpoint-structure
- name: Aurora Filter Structure
  property_count: 0
  slug: aurora-filter-structure
- name: Aurora Global Cluster Member Structure
  property_count: 0
  slug: aurora-global-cluster-member-structure
- name: Aurora Global Cluster Structure
  property_count: 0
  slug: aurora-global-cluster-structure
- name: Aurora Modify Db Cluster Input Structure
  property_count: 0
  slug: aurora-modify-db-cluster-input-structure
- name: Aurora Modify Db Cluster Output Structure
  property_count: 0
  slug: aurora-modify-db-cluster-output-structure
- name: Aurora Reboot Db Cluster Input Structure
  property_count: 0
  slug: aurora-reboot-db-cluster-input-structure
- name: Aurora Reboot Db Cluster Output Structure
  property_count: 0
  slug: aurora-reboot-db-cluster-output-structure
- name: Aurora Restore Db Cluster From Snapshot Input Structure
  property_count: 0
  slug: aurora-restore-db-cluster-from-snapshot-input-structure
- name: Aurora Restore Db Cluster From Snapshot Output Structure
  property_count: 0
  slug: aurora-restore-db-cluster-from-snapshot-output-structure
- name: Aurora Start Db Cluster Input Structure
  property_count: 0
  slug: aurora-start-db-cluster-input-structure
- name: Aurora Start Db Cluster Output Structure
  property_count: 0
  slug: aurora-start-db-cluster-output-structure
- name: Aurora Stop Db Cluster Input Structure
  property_count: 0
  slug: aurora-stop-db-cluster-input-structure
- name: Aurora Stop Db Cluster Output Structure
  property_count: 0
  slug: aurora-stop-db-cluster-output-structure
- name: Aurora Tag Structure
  property_count: 0
  slug: aurora-tag-structure
- name: Aurora Vpc Security Group Membership Structure
  property_count: 0
  slug: aurora-vpc-security-group-membership-structure
jsonld:
- class_count: 0
  name: Amazon Aurora Context
  property_count: 4
  slug: amazon-aurora-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon Aurora MCP Server
  slug: amazon-aurora-mcp-yml
modified: '2026-11-11'
name: Amazon Aurora
nav: Providers
network: true
overview: 'Amazon Aurora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including DB Cluster Endpoints API, DB Cluster Parameter Groups API, DB Cluster Snapshots API, and 3 more. Tagged areas include Amazon Aurora, MySQL, PostgreSQL, Relational Database, and Amazon Web Services.


  The Amazon Aurora catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Aurora''s developer surface includes CLI, changelog, support, signup flow, sandbox, pricing, getting-started guide, and 41 more developer resources.'
plans:
- name: Amazon Aurora Plans Pricing
  plan_count: 2
  slug: amazon-aurora-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Amazon Aurora Rate Limits
  slug: amazon-aurora-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Aurora — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-aurora-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Aurora API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: amazon-aurora-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Amazon Aurora API Rules
  rule_count: 20
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 11
  slug: amazon-aurora-spectral-rules
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.38
  coverage:
    artifact_dirs: 35
    catalog_earned: 71.5
    catalog_earned_first_party: 16.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 73.3
    developer_ergonomics: 69.2
    discoverability: 73.3
    operational_transparency: 69.0
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-aurora/amazon-aurora-2026-07-25T195929.png
security:
- kind: authentication
  name: Amazon Aurora Authentication
  slug: amazon-aurora-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Aurora Domain Security
  slug: amazon-aurora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Aurora Vulnerability Disclosure
  slug: amazon-aurora-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Aurora Trust Center
  slug: amazon-aurora-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: provision-aurora-cluster
  slug: amazon-aurora-provision-cluster
  url: https://artifacts.apis.io/amazon-aurora/skills/amazon-aurora-provision-cluster.md
- name: snapshot-and-restore-cluster
  slug: amazon-aurora-snapshot-restore
  url: https://artifacts.apis.io/amazon-aurora/skills/amazon-aurora-snapshot-restore.md
slug: amazon-aurora
tags:
- Amazon Aurora
- MySQL
- PostgreSQL
- Relational Database
- Amazon Web Services
- Database
use_cases:
- Enterprise applications requiring high availability and durability
- SaaS applications needing scalable multi-tenant databases
- E-commerce platforms with variable traffic patterns
- Financial applications requiring ACID compliance
- Global applications needing low-latency multi-region access
- Development and testing with fast database cloning
website: https://aws.amazon.com/rds/aurora/
---
