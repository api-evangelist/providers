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
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 13
  name: Amazon Lightsail Agentic Access
  operation_count: 168
  slug: amazon-lightsail-agentic-access
  summary_line: 168 operations · 103 acting · 13 human-in-the-loop
api_count: 22
apis:
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Account API from Amazon Lightsail — 14 operation(s) for account.
  name: Amazon Lightsail Account API
  slug: amazon-lightsail-account-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Alarms API from Amazon Lightsail — 4 operation(s) for alarms.
  name: Amazon Lightsail Alarms API
  slug: amazon-lightsail-alarms-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Blueprints API from Amazon Lightsail — 1 operation(s) for blueprints.
  name: Amazon Lightsail Blueprints API
  slug: amazon-lightsail-blueprints-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Buckets API from Amazon Lightsail — 11 operation(s) for buckets.
  name: Amazon Lightsail Buckets API
  slug: amazon-lightsail-buckets-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Bundles API from Amazon Lightsail — 1 operation(s) for bundles.
  name: Amazon Lightsail Bundles API
  slug: amazon-lightsail-bundles-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Certificates API from Amazon Lightsail — 7 operation(s) for certificates.
  name: Amazon Lightsail Certificates API
  slug: amazon-lightsail-certificates-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Contact Methods API from Amazon Lightsail — 4 operation(s) for contact methods.
  name: Amazon Lightsail Contact Methods API
  slug: amazon-lightsail-contact-methods-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Container Services API from Amazon Lightsail — 10 operation(s) for container services.
  name: Amazon Lightsail Container Services API
  slug: amazon-lightsail-container-services-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cost Estimate API from Amazon Lightsail — 1 operation(s) for cost estimate.
  name: Amazon Lightsail Cost Estimate API
  slug: amazon-lightsail-cost-estimate-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Distributions API from Amazon Lightsail — 11 operation(s) for distributions.
  name: Amazon Lightsail Distributions API
  slug: amazon-lightsail-distributions-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Domains API from Amazon Lightsail — 7 operation(s) for domains.
  name: Amazon Lightsail Domains API
  slug: amazon-lightsail-domains-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Lightsail virtual server instance management
  name: Amazon Lightsail Instances API
  slug: amazon-lightsail-instances-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Load Balancers API from Amazon Lightsail — 9 operation(s) for load balancers.
  name: Amazon Lightsail Load Balancers API
  slug: amazon-lightsail-load-balancers-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Operations API from Amazon Lightsail — 3 operation(s) for operations.
  name: Amazon Lightsail Operations API
  slug: amazon-lightsail-operations-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Regions API from Amazon Lightsail — 1 operation(s) for regions.
  name: Amazon Lightsail Regions API
  slug: amazon-lightsail-regions-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Relational Databases API from Amazon Lightsail — 22 operation(s) for relational databases.
  name: Amazon Lightsail Relational Databases API
  slug: amazon-lightsail-relational-databases-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Setup API from Amazon Lightsail — 1 operation(s) for setup.
  name: Amazon Lightsail Setup API
  slug: amazon-lightsail-setup-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Snapshots API from Amazon Lightsail — 15 operation(s) for snapshots.
  name: Amazon Lightsail Snapshots API
  slug: amazon-lightsail-snapshots-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Static IPs API from Amazon Lightsail — 6 operation(s) for static ips.
  name: Amazon Lightsail Static IPs API
  slug: amazon-lightsail-static-ips-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Lightsail — 2 operation(s) for tags.
  name: Amazon Lightsail Tags API
  slug: amazon-lightsail-tags-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The blockstorage API from Amazon Lightsail — 6 operation(s) for blockstorage.
  name: Amazon Lightsail Blockstorage API
  slug: amazon-lightsail-blockstorage-api
- baseURL: https://lightsail.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Keypairs API from Amazon Lightsail — 6 operation(s) for keypairs.
  name: Amazon Lightsail Keypairs API
  slug: amazon-lightsail-keypairs-api
artifact_total: 156
collections:
- collection_type: postman
  name: Amazon Lightsail Instances API
  slug: postman-amazon-lightsail-instances-api
- collection_type: open
  name: Amazon Lightsail Instances API
  slug: open-amazon-lightsail-instances-api
- collection_type: open
  name: Amazon Lightsail API
  slug: open-amazon-lightsail
- collection_type: open
  name: Amazon Lightsail API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/rules/amazon-lightsail-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-lightsail-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/rules/amazon-lightsail-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-lightsail-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/rules/amazon-lightsail-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-lightsail-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/vocabulary/amazon-lightsail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-lightsail-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/amazon-lightsail/lifecycle/amazon-lightsail-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-lightsail-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/amazon-lightsail/hosts/amazon-lightsail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-lightsail-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-lightsail/vendors/amazon-lightsail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-lightsail-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  href: https://artifacts.apis.io/amazon-lightsail/capabilities/amazon-lightsail-capability-edges.yml
  title: Amazon Lightsail Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-lightsail-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-lightsail/overlays/amazon-lightsail-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-lightsail-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-lightsail/overview
- group: agent
  href: https://artifacts.apis.io/amazon-lightsail/agentic-access/amazon-lightsail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-lightsail-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lightsail/security/amazon-lightsail-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-lightsail-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lightsail/security/amazon-lightsail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-lightsail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lightsail/security/amazon-lightsail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-lightsail-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lightsail/authentication/amazon-lightsail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-lightsail-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/lightsail/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/lightsail/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/compute/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://lightsail.aws.amazon.com/
- group: start
  title: ''
  type: SignUp
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: knowledge-center
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-lightsail
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/amazon-lightsail/security/amazon-lightsail-vulnerability-disclosure.yml
  title: AWS vulnerability disclosure program
  type: Security
  url: security/amazon-lightsail-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/rules/amazon-lightsail-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-lightsail-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/vocabulary/amazon-lightsail-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-lightsail-vocabulary.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/lightsail/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/Welcome.html
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/lightsail/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/lightsail/pricing/
- group: other
  href: https://artifacts.apis.io/amazon-lightsail/smithy/amazon-lightsail-2016-11-28.json
  title: AWS-published Smithy 2.0 service model
  type: Smithy
  url: smithy/amazon-lightsail-2016-11-28.json
- group: build
  href: https://artifacts.apis.io/amazon-lightsail/packages/amazon-lightsail-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-lightsail-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-lightsail/packages/amazon-lightsail-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-lightsail-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-lightsail/cli/amazon-lightsail-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-lightsail-cli.yml
- group: agent
  href: https://artifacts.apis.io/amazon-lightsail/well-known/amazon-lightsail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-lightsail-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lightsail/well-known/amazon-lightsail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-lightsail-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-lightsail/mcp/amazon-lightsail-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-lightsail-mcp.yml
- group: build
  href: https://artifacts.apis.io/amazon-lightsail/mcp/amazon-lightsail-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-lightsail-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-lightsail/llms/amazon-lightsail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-lightsail-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-lightsail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/conformance/amazon-lightsail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-lightsail-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/errors/amazon-lightsail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-lightsail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/lifecycle/amazon-lightsail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-lightsail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/conventions/amazon-lightsail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-lightsail-conventions.yml
- group: operate
  href: https://artifacts.apis.io/amazon-lightsail/changelog/amazon-lightsail-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-lightsail-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-lightsail/data-model/amazon-lightsail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-lightsail-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-lightsail/plans/amazon-lightsail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-lightsail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-lightsail/rate-limits/amazon-lightsail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-lightsail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-lightsail/finops/amazon-lightsail-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-lightsail-finops.yml
- group: build
  href: https://artifacts.apis.io/amazon-lightsail/examples/amazon-lightsail-instance-example.json
  title: ''
  type: Examples
  url: examples/amazon-lightsail-instance-example.json
- group: build
  href: https://artifacts.apis.io/amazon-lightsail/postman/amazon-lightsail-instances-api.postman_collection.json
  title: ''
  type: Postman
  url: postman/amazon-lightsail-instances-api.postman_collection.json
- group: auth
  title: AWS security home
  type: SecurityPolicy
  url: https://aws.amazon.com/security/
- group: commercial
  href: https://artifacts.apis.io/amazon-lightsail/terms/amazon-lightsail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-lightsail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-lightsail/compliance/amazon-lightsail-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-lightsail-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-lightsail/eligibility/amazon-lightsail-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-lightsail-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-lightsail/data-license/amazon-lightsail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-lightsail-data-license.yml
created: '2024-01-15'
description: Amazon Lightsail is a virtual private server (VPS) provider and is the easiest way to get started with AWS for developers, small businesses, students, and other users who need a solution to build and host their applications on cloud. Lightsail provides developers compute, storage, and networking capacity and capabilities to deploy and manage websites and web applications in the cloud.
examples:
- key_count: 7
  name: Amazon Lightsail Instance Example
  slug: amazon-lightsail-instance-example
features:
- description: Launch virtual servers with pre-configured Linux/Windows environments in minutes.
  name: Simple Virtual Servers
- description: Deploy managed databases (MySQL, PostgreSQL) without server management.
  name: Managed Databases
- description: Deploy containerized applications using Lightsail container services.
  name: Containers
- description: Create CloudFront-powered CDN distributions for faster content delivery.
  name: CDN Distributions
- description: Fixed monthly pricing with no surprise bills including compute, storage, and data transfer.
  name: Predictable Pricing
finops:
- has_sources: true
  method: derived
  name: Amazon Lightsail Finops
  primary_unit: instance
  service_category: ''
  slug: amazon-lightsail-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Connect Lightsail instances to S3 buckets for object storage.
  name: Amazon S3
- description: Distribute Lightsail content globally via CloudFront CDN distributions.
  name: AWS CloudFront
- description: Manage DNS for Lightsail resources using Route 53.
  name: Amazon Route 53
- description: Migrate Lightsail instances to EC2 when you need more control.
  name: Amazon EC2
json_schemas:
- name: AllocateStaticIpResult
  property_count: 1
  slug: amazon-lightsail-allocate-static-ip-result
- name: AttachCertificateToDistributionRequest
  property_count: 2
  slug: amazon-lightsail-attach-certificate-to-distribution-request
- name: AttachDiskRequest
  property_count: 4
  slug: amazon-lightsail-attach-disk-request
- name: AttachDiskResult
  property_count: 1
  slug: amazon-lightsail-attach-disk-result
- name: AttachInstancesToLoadBalancerRequest
  property_count: 2
  slug: amazon-lightsail-attach-instances-to-load-balancer-request
- name: AttachStaticIpResult
  property_count: 1
  slug: amazon-lightsail-attach-static-ip-result
- name: CopySnapshotRequest
  property_count: 6
  slug: amazon-lightsail-copy-snapshot-request
- name: CreateBucketRequest
  property_count: 4
  slug: amazon-lightsail-create-bucket-request
- name: CreateCertificateRequest
  property_count: 4
  slug: amazon-lightsail-create-certificate-request
- name: CreateCertificateResult
  property_count: 2
  slug: amazon-lightsail-create-certificate-result
- name: CreateContactMethodRequest
  property_count: 3
  slug: amazon-lightsail-create-contact-method-request
- name: CreateContactMethodResult
  property_count: 1
  slug: amazon-lightsail-create-contact-method-result
- name: CreateContainerServiceRequest
  property_count: 7
  slug: amazon-lightsail-create-container-service-request
- name: CreateDiskFromSnapshotRequest
  property_count: 9
  slug: amazon-lightsail-create-disk-from-snapshot-request
- name: CreateDiskRequest
  property_count: 5
  slug: amazon-lightsail-create-disk-request
- name: CreateDiskResult
  property_count: 1
  slug: amazon-lightsail-create-disk-result
- name: CreateDiskSnapshotRequest
  property_count: 4
  slug: amazon-lightsail-create-disk-snapshot-request
- name: CreateDistributionRequest
  property_count: 13
  slug: amazon-lightsail-create-distribution-request
- name: CreateDomainEntryRequest
  property_count: 2
  slug: amazon-lightsail-create-domain-entry-request
- name: CreateDomainRequest
  property_count: 2
  slug: amazon-lightsail-create-domain-request
- name: CreateGUISessionAccessDetailsResult
  property_count: 5
  slug: amazon-lightsail-create-guisession-access-details-result
- name: CreateInstancesFromSnapshotRequest
  property_count: 13
  slug: amazon-lightsail-create-instances-from-snapshot-request
- name: CreateKeyPairRequest
  property_count: 2
  slug: amazon-lightsail-create-key-pair-request
- name: CreateKeyPairResult
  property_count: 4
  slug: amazon-lightsail-create-key-pair-result
- name: CreateLoadBalancerRequest
  property_count: 9
  slug: amazon-lightsail-create-load-balancer-request
- name: CreateLoadBalancerTlsCertificateRequest
  property_count: 5
  slug: amazon-lightsail-create-load-balancer-tls-certificate-request
- name: CreateRelationalDatabaseFromSnapshotRequest
  property_count: 9
  slug: amazon-lightsail-create-relational-database-from-snapshot-request
- name: CreateRelationalDatabaseRequest
  property_count: 11
  slug: amazon-lightsail-create-relational-database-request
- name: DeleteAlarmResult
  property_count: 1
  slug: amazon-lightsail-delete-alarm-result
- name: DeleteBucketRequest
  property_count: 2
  slug: amazon-lightsail-delete-bucket-request
- name: DeleteContactMethodRequest
  property_count: 1
  slug: amazon-lightsail-delete-contact-method-request
- name: DeleteContactMethodResult
  property_count: 1
  slug: amazon-lightsail-delete-contact-method-result
- name: DeleteDomainEntryRequest
  property_count: 2
  slug: amazon-lightsail-delete-domain-entry-request
- name: DeleteKeyPairRequest
  property_count: 2
  slug: amazon-lightsail-delete-key-pair-request
- name: DeleteLoadBalancerTlsCertificateRequest
  property_count: 3
  slug: amazon-lightsail-delete-load-balancer-tls-certificate-request
- name: DeleteRelationalDatabaseRequest
  property_count: 3
  slug: amazon-lightsail-delete-relational-database-request
- name: DetachStaticIpResult
  property_count: 1
  slug: amazon-lightsail-detach-static-ip-result
- name: DownloadDefaultKeyPairResult
  property_count: 3
  slug: amazon-lightsail-download-default-key-pair-result
- name: EnableAddOnRequest
  property_count: 2
  slug: amazon-lightsail-enable-add-on-request
- name: EndpointRequest
  property_count: 3
  slug: amazon-lightsail-endpoint-request
- name: GetActiveNamesResult
  property_count: 2
  slug: amazon-lightsail-get-active-names-result
- name: GetAlarmsResult
  property_count: 2
  slug: amazon-lightsail-get-alarms-result
- name: GetAutoSnapshotsResult
  property_count: 3
  slug: amazon-lightsail-get-auto-snapshots-result
- name: GetBlueprintsRequest
  property_count: 3
  slug: amazon-lightsail-get-blueprints-request
- name: GetBlueprintsResult
  property_count: 2
  slug: amazon-lightsail-get-blueprints-result
- name: GetBucketMetricDataRequest
  property_count: 7
  slug: amazon-lightsail-get-bucket-metric-data-request
- name: GetBucketsRequest
  property_count: 4
  slug: amazon-lightsail-get-buckets-request
- name: GetBucketsResult
  property_count: 3
  slug: amazon-lightsail-get-buckets-result
- name: GetBundlesRequest
  property_count: 3
  slug: amazon-lightsail-get-bundles-request
- name: GetBundlesResult
  property_count: 2
  slug: amazon-lightsail-get-bundles-result
- name: GetCertificatesRequest
  property_count: 4
  slug: amazon-lightsail-get-certificates-request
- name: GetCertificatesResult
  property_count: 2
  slug: amazon-lightsail-get-certificates-result
- name: GetCloudFormationStackRecordsResult
  property_count: 2
  slug: amazon-lightsail-get-cloud-formation-stack-records-result
- name: GetContainerAPIMetadataResult
  property_count: 1
  slug: amazon-lightsail-get-container-apimetadata-result
- name: GetContainerLogResult
  property_count: 2
  slug: amazon-lightsail-get-container-log-result
- name: GetContainerServiceMetricDataResult
  property_count: 2
  slug: amazon-lightsail-get-container-service-metric-data-result
- name: GetCostEstimateRequest
  property_count: 3
  slug: amazon-lightsail-get-cost-estimate-request
- name: GetCostEstimateResult
  property_count: 1
  slug: amazon-lightsail-get-cost-estimate-result
- name: GetDisksRequest
  property_count: 1
  slug: amazon-lightsail-get-disks-request
- name: GetDisksResult
  property_count: 2
  slug: amazon-lightsail-get-disks-result
- name: GetDistributionMetricDataRequest
  property_count: 7
  slug: amazon-lightsail-get-distribution-metric-data-request
- name: GetDistributionsRequest
  property_count: 2
  slug: amazon-lightsail-get-distributions-request
- name: GetDomainsRequest
  property_count: 1
  slug: amazon-lightsail-get-domains-request
- name: GetDomainsResult
  property_count: 2
  slug: amazon-lightsail-get-domains-result
- name: GetInstanceSnapshotsResult
  property_count: 2
  slug: amazon-lightsail-get-instance-snapshots-result
- name: GetKeyPairsRequest
  property_count: 2
  slug: amazon-lightsail-get-key-pairs-request
- name: GetKeyPairsResult
  property_count: 2
  slug: amazon-lightsail-get-key-pairs-result
- name: GetLoadBalancerMetricDataRequest
  property_count: 7
  slug: amazon-lightsail-get-load-balancer-metric-data-request
- name: GetLoadBalancerTlsPoliciesResult
  property_count: 2
  slug: amazon-lightsail-get-load-balancer-tls-policies-result
- name: GetLoadBalancersResult
  property_count: 2
  slug: amazon-lightsail-get-load-balancers-result
- name: GetOperationsForResourceResult
  property_count: 3
  slug: amazon-lightsail-get-operations-for-resource-result
- name: GetProfileResult
  property_count: 2
  slug: amazon-lightsail-get-profile-result
- name: GetRegionsRequest
  property_count: 2
  slug: amazon-lightsail-get-regions-request
- name: GetRegionsResult
  property_count: 1
  slug: amazon-lightsail-get-regions-result
- name: GetRelationalDatabaseLogEventsRequest
  property_count: 6
  slug: amazon-lightsail-get-relational-database-log-events-request
- name: GetRelationalDatabaseMetricDataRequest
  property_count: 7
  slug: amazon-lightsail-get-relational-database-metric-data-request
- name: GetSetupHistoryRequest
  property_count: 2
  slug: amazon-lightsail-get-setup-history-request
- name: GetSetupHistoryResult
  property_count: 2
  slug: amazon-lightsail-get-setup-history-result
- name: GetStaticIpsRequest
  property_count: 1
  slug: amazon-lightsail-get-static-ips-request
- name: GetStaticIpsResult
  property_count: 2
  slug: amazon-lightsail-get-static-ips-result
- name: Instance
  property_count: 7
  slug: amazon-lightsail-instance
- name: PrivateRegistryAccessRequest
  property_count: 1
  slug: amazon-lightsail-private-registry-access-request
- name: PutAlarmRequest
  property_count: 12
  slug: amazon-lightsail-put-alarm-request
- name: PutAlarmResult
  property_count: 1
  slug: amazon-lightsail-put-alarm-result
- name: ReleaseStaticIpResult
  property_count: 1
  slug: amazon-lightsail-release-static-ip-result
- name: ResetDistributionCacheResult
  property_count: 3
  slug: amazon-lightsail-reset-distribution-cache-result
- name: SendContactMethodVerificationRequest
  property_count: 1
  slug: amazon-lightsail-send-contact-method-verification-request
- name: SendContactMethodVerificationResult
  property_count: 1
  slug: amazon-lightsail-send-contact-method-verification-result
- name: SetIpAddressTypeRequest
  property_count: 4
  slug: amazon-lightsail-set-ip-address-type-request
- name: TagResourceRequest
  property_count: 3
  slug: amazon-lightsail-tag-resource-request
- name: TagResourceResult
  property_count: 1
  slug: amazon-lightsail-tag-resource-result
- name: TestAlarmResult
  property_count: 1
  slug: amazon-lightsail-test-alarm-result
- name: UntagResourceRequest
  property_count: 3
  slug: amazon-lightsail-untag-resource-request
- name: UntagResourceResult
  property_count: 1
  slug: amazon-lightsail-untag-resource-result
- name: UpdateBucketRequest
  property_count: 6
  slug: amazon-lightsail-update-bucket-request
- name: UpdateDistributionRequest
  property_count: 12
  slug: amazon-lightsail-update-distribution-request
- name: UpdateDomainEntryRequest
  property_count: 2
  slug: amazon-lightsail-update-domain-entry-request
- name: UpdateLoadBalancerAttributeRequest
  property_count: 3
  slug: amazon-lightsail-update-load-balancer-attribute-request
- name: UpdateRelationalDatabaseRequest
  property_count: 11
  slug: amazon-lightsail-update-relational-database-request
json_structures:
- name: Amazon Lightsail Instance Structure
  property_count: 7
  slug: amazon-lightsail-instance-structure
jsonld:
- class_count: 1
  name: Amazon Lightsail Context
  property_count: 7
  slug: amazon-lightsail-context
layout: provider
mcp_servers:
- description: Remote MCP server at aws-mcp.us-east-1.api.aws requiring an API key; 8 tools listed.
  name: Amazon Lightsail MCP Server
  slug: amazon-lightsail-mcp-yml
modified: '2026-09-17'
name: Amazon Lightsail
nav: Providers
network: true
overview: 'Amazon Lightsail is listed with 22 APIs on the [APIs.io](https://apis.io/) network, including Account API, Alarms API, Blueprints API, and 19 more. Tagged areas include Cloud, Compute, Virtual Private Server, Hosting, and Containers.


  The Amazon Lightsail catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Lightsail''s developer surface includes authentication, developer portal, documentation, support, engineering blog, developer console, signup flow, and 59 more developer resources.'
plans:
- name: Amazon Lightsail Plans Pricing
  plan_count: 16
  slug: amazon-lightsail-plans-pricing
- name: Amazon Lightsail Price Estimates
  plan_count: 0
  slug: amazon-lightsail-price-estimates
random_paper: 12
rate_limits:
- limit_count: 0
  name: Amazon Lightsail Rate Limits
  slug: amazon-lightsail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 3
  extends: []
  name: Amazon Lightsail — jsonschema rules
  rule_count: 3
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 2
  slug: amazon-lightsail-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon Lightsail API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 2
  slug: amazon-lightsail-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Lightsail API Rules
  rule_count: 23
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 14
  slug: amazon-lightsail-spectral-rules
score:
  band: exemplar
  composite: 78.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 75.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.9
  coverage:
    artifact_dirs: 48
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 45.5
    contract_quality: 80.7
    developer_ergonomics: 82.0
    discoverability: 81.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-lightsail/amazon-lightsail-2026-06-20T171728.png
security:
- kind: authentication
  name: Amazon Lightsail Authentication
  slug: amazon-lightsail-authentication
  summary_line: sigv4 · 1 scheme
- kind: domain-security
  name: Amazon Lightsail Domain Security
  slug: amazon-lightsail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Lightsail Vulnerability Disclosure
  slug: amazon-lightsail-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Lightsail Trust Center
  slug: amazon-lightsail-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: amazon-lightsail-back-up-before-you-destroy
  slug: amazon-lightsail-back-up-before-you-destroy
  url: https://artifacts.apis.io/amazon-lightsail/skills/amazon-lightsail-back-up-before-you-destroy.md
- name: amazon-lightsail-deploy-a-container-service
  slug: amazon-lightsail-deploy-a-container-service
  url: https://artifacts.apis.io/amazon-lightsail/skills/amazon-lightsail-deploy-a-container-service.md
- name: amazon-lightsail-launch-a-web-server
  slug: amazon-lightsail-launch-a-web-server
  url: https://artifacts.apis.io/amazon-lightsail/skills/amazon-lightsail-launch-a-web-server.md
slug: amazon-lightsail
tags:
- Cloud
- Compute
- Virtual Private Server
- Hosting
- Containers
- Database
- Storage
- CDN
- Networking
- Infrastructure
- DevOps
- Amazon Web Services
use_cases:
- description: Host WordPress sites with pre-configured LAMP stacks at low, predictable cost.
  name: WordPress Hosting
- description: Develop and test web applications on simple cloud infrastructure.
  name: Web Application Development
- description: Power small business websites with affordable, managed cloud hosting.
  name: Small Business Websites
website: https://aws.amazon.com/lightsail/
---
