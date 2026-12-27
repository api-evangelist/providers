---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Amazon Aurora DSQL Agentic Access
  operation_count: 16
  slug: amazon-aurora-dsql-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 4
apis:
- baseURL: https://dsql.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing Aurora DSQL clusters
  name: Amazon Aurora DSQL Clusters API
  slug: amazon-aurora-dsql-clusters-api
- baseURL: https://dsql.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Aurora Dsql Operations API from Amazon Aurora DSQL — 1 operation(s) for aurora dsql operations.
  name: Amazon Aurora DSQL Aurora Dsql Operations API
  slug: amazon-aurora-dsql-operations-api
- baseURL: https://dsql.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Aurora Dsql Policy API from Amazon Aurora DSQL — 1 operation(s) for aurora dsql policy.
  name: Amazon Aurora DSQL Aurora Dsql Policy API
  slug: amazon-aurora-dsql-policy-api
- baseURL: https://dsql.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Aurora Dsql Stream API from Amazon Aurora DSQL — 2 operation(s) for aurora dsql stream.
  name: Amazon Aurora DSQL Aurora Dsql Stream API
  slug: amazon-aurora-dsql-stream-api
artifact_total: 108
collections:
- collection_type: open
  name: Amazon Aurora DSQL Clusters API
  slug: open-amazon-aurora-dsql-clusters-api
common:
- group: operate
  href: https://artifacts.apis.io/amazon-aurora-dsql/rate-limits/amazon-aurora-dsql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-aurora-dsql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-aurora-dsql/plans/amazon-aurora-dsql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-aurora-dsql-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/rules/amazon-aurora-dsql-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-aurora-dsql-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/rules/amazon-aurora-dsql-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-aurora-dsql-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/rules/amazon-aurora-dsql-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-aurora-dsql-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/json-ld/amazon-aurora-dsql-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-aurora-dsql-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/vocabulary/amazon-aurora-dsql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-aurora-dsql-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-aurora-dsql/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/data-model/amazon-aurora-dsql-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-aurora-dsql-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-aurora-dsql/cli/amazon-aurora-dsql-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-aurora-dsql-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-aurora-dsql/changelog/amazon-aurora-dsql-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-aurora-dsql-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/conventions/amazon-aurora-dsql-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-aurora-dsql-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/conventions/amazon-aurora-dsql-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-aurora-dsql-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/aurora-dsql/latest/userguide/doc-history.html
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/lifecycle/amazon-aurora-dsql-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-aurora-dsql-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/errors/amazon-aurora-dsql-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-aurora-dsql-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-aurora-dsql/conformance/amazon-aurora-dsql-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-aurora-dsql-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-aurora-dsql/llms/amazon-aurora-dsql-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-aurora-dsql-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-aurora-dsql/well-known/amazon-aurora-dsql-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-aurora-dsql-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-aurora-dsql/well-known/amazon-aurora-dsql-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-aurora-dsql-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-aurora-dsql/hosts/amazon-aurora-dsql-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-aurora-dsql-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-aurora-dsql/integrations/amazon-aurora-dsql-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-aurora-dsql-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-aurora-dsql/vendors/amazon-aurora-dsql-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-aurora-dsql-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-aurora-dsql/packages/amazon-aurora-dsql-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-aurora-dsql-packages.yml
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
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: auth
  href: https://artifacts.apis.io/amazon-aurora-dsql/security/amazon-aurora-dsql-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-aurora-dsql-trust-center.yml
- group: other
  href: https://artifacts.apis.io/amazon-aurora-dsql/capabilities/amazon-aurora-dsql-capability-edges.yml
  title: Amazon Aurora DSQL Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-aurora-dsql-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/rds/aurora/dsql/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/aurora-dsql/latest/userguide/what-is-aurora-dsql.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/aurora-dsql/latest/APIReference/Welcome.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/aurora-dsql/latest/userguide/getting-started.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/rds/aurora/dsql/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/rds/aurora/dsql/faqs/
- group: agent
  href: https://artifacts.apis.io/amazon-aurora-dsql/mcp/amazon-aurora-dsql-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-aurora-dsql-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-aurora-dsql/overlays/amazon-aurora-dsql-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-aurora-dsql-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-aurora-dsql/agentic-access/amazon-aurora-dsql-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-aurora-dsql-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-aurora-dsql/security/amazon-aurora-dsql-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-aurora-dsql-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-aurora-dsql/security/amazon-aurora-dsql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-aurora-dsql-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-aurora-dsql/authentication/amazon-aurora-dsql-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-aurora-dsql-authentication.yml
created: '2026-03-16'
description: Amazon Aurora DSQL is a distributed SQL database service optimized for transactional workloads. It provides a serverless, fully managed PostgreSQL-compatible database with built-in high availability, scalability, and global distribution capabilities.
examples:
- key_count: 3
  name: Aurora Dsql Cluster Status Example
  slug: aurora-dsql-cluster-status-example
- key_count: 3
  name: Aurora Dsql Cluster Summary Example
  slug: aurora-dsql-cluster-summary-example
- key_count: 3
  name: Aurora Dsql Create Cluster Input Example
  slug: aurora-dsql-create-cluster-input-example
- key_count: 3
  name: Aurora Dsql Create Cluster Output Example
  slug: aurora-dsql-create-cluster-output-example
- key_count: 3
  name: Aurora Dsql Delete Cluster Output Example
  slug: aurora-dsql-delete-cluster-output-example
- key_count: 3
  name: Aurora Dsql Get Cluster Endpoint Output Example
  slug: aurora-dsql-get-cluster-endpoint-output-example
- key_count: 3
  name: Aurora Dsql Get Cluster Output Example
  slug: aurora-dsql-get-cluster-output-example
- key_count: 3
  name: Aurora Dsql Linked Cluster Properties Example
  slug: aurora-dsql-linked-cluster-properties-example
- key_count: 3
  name: Aurora Dsql List Clusters Output Example
  slug: aurora-dsql-list-clusters-output-example
- key_count: 3
  name: Aurora Dsql List Tags For Resource Output Example
  slug: aurora-dsql-list-tags-for-resource-output-example
- key_count: 3
  name: Aurora Dsql Tag Resource Input Example
  slug: aurora-dsql-tag-resource-input-example
- key_count: 3
  name: Aurora Dsql Tag Resource Output Example
  slug: aurora-dsql-tag-resource-output-example
- key_count: 3
  name: Aurora Dsql Untag Resource Output Example
  slug: aurora-dsql-untag-resource-output-example
- key_count: 3
  name: Aurora Dsql Update Cluster Input Example
  slug: aurora-dsql-update-cluster-input-example
- key_count: 3
  name: Aurora Dsql Update Cluster Output Example
  slug: aurora-dsql-update-cluster-output-example
features:
- Serverless PostgreSQL-compatible distributed SQL database
- Automatic scaling with no database instances to manage
- Multi-region active-active replication for global distribution
- Built-in high availability with automatic failover
- Pay-per-use pricing based on I/O and storage
- Standard PostgreSQL client compatibility
- Transactional consistency across distributed nodes
- Integrated with AWS IAM for authentication
- Automatic software patching and maintenance
- Point-in-time recovery with continuous backups
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-aurora-dsql.png
integrations:
- Amazon VPC
- AWS IAM
- Amazon CloudWatch
- AWS CloudTrail
- Amazon RDS
- AWS KMS
- Amazon Route 53
- AWS PrivateLink
- Amazon S3
- AWS Secrets Manager
json_schemas:
- name: CreateMultiRegionClustersInput
  property_count: 4
  slug: amazon-aurora-dsql-create-multi-region-clusters-input
- name: CreateMultiRegionClustersOutput
  property_count: 1
  slug: amazon-aurora-dsql-create-multi-region-clusters-output
- name: CreateStreamInput
  property_count: 6
  slug: amazon-aurora-dsql-create-stream-input
- name: CreateStreamOutput
  property_count: 7
  slug: amazon-aurora-dsql-create-stream-output
- name: DeleteClusterPolicyInput
  property_count: 3
  slug: amazon-aurora-dsql-delete-cluster-policy-input
- name: DeleteClusterPolicyOutput
  property_count: 1
  slug: amazon-aurora-dsql-delete-cluster-policy-output
- name: DeleteMultiRegionClustersInput
  property_count: 2
  slug: amazon-aurora-dsql-delete-multi-region-clusters-input
- name: DeleteMultiRegionClustersOutput
  property_count: 0
  slug: amazon-aurora-dsql-delete-multi-region-clusters-output
- name: DeleteStreamInput
  property_count: 3
  slug: amazon-aurora-dsql-delete-stream-input
- name: DeleteStreamOutput
  property_count: 5
  slug: amazon-aurora-dsql-delete-stream-output
- name: GetClusterPolicyInput
  property_count: 1
  slug: amazon-aurora-dsql-get-cluster-policy-input
- name: GetClusterPolicyOutput
  property_count: 2
  slug: amazon-aurora-dsql-get-cluster-policy-output
- name: GetStreamOutput
  property_count: 10
  slug: amazon-aurora-dsql-get-stream-output
- name: GetVpcEndpointServiceNameInput
  property_count: 1
  slug: amazon-aurora-dsql-get-vpc-endpoint-service-name-input
- name: GetVpcEndpointServiceNameOutput
  property_count: 2
  slug: amazon-aurora-dsql-get-vpc-endpoint-service-name-output
- name: ListStreamsInput
  property_count: 3
  slug: amazon-aurora-dsql-list-streams-input
- name: PutClusterPolicyInput
  property_count: 5
  slug: amazon-aurora-dsql-put-cluster-policy-input
- name: PutClusterPolicyOutput
  property_count: 1
  slug: amazon-aurora-dsql-put-cluster-policy-output
- name: ClusterStatus
  property_count: 0
  slug: aurora-dsql-cluster-status
- name: ClusterSummary
  property_count: 0
  slug: aurora-dsql-cluster-summary
- name: CreateClusterInput
  property_count: 0
  slug: aurora-dsql-create-cluster-input
- name: CreateClusterOutput
  property_count: 0
  slug: aurora-dsql-create-cluster-output
- name: DeleteClusterOutput
  property_count: 0
  slug: aurora-dsql-delete-cluster-output
- name: GetClusterEndpointOutput
  property_count: 0
  slug: aurora-dsql-get-cluster-endpoint-output
- name: GetClusterOutput
  property_count: 0
  slug: aurora-dsql-get-cluster-output
- name: LinkedClusterProperties
  property_count: 0
  slug: aurora-dsql-linked-cluster-properties
- name: ListClustersOutput
  property_count: 0
  slug: aurora-dsql-list-clusters-output
- name: ListTagsForResourceOutput
  property_count: 0
  slug: aurora-dsql-list-tags-for-resource-output
- name: TagResourceInput
  property_count: 0
  slug: aurora-dsql-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: aurora-dsql-tag-resource-output
- name: UntagResourceOutput
  property_count: 0
  slug: aurora-dsql-untag-resource-output
- name: UpdateClusterInput
  property_count: 0
  slug: aurora-dsql-update-cluster-input
- name: UpdateClusterOutput
  property_count: 0
  slug: aurora-dsql-update-cluster-output
json_structures:
- name: Aurora Dsql Cluster Status Structure
  property_count: 0
  slug: aurora-dsql-cluster-status-structure
- name: Aurora Dsql Cluster Summary Structure
  property_count: 0
  slug: aurora-dsql-cluster-summary-structure
- name: Aurora Dsql Create Cluster Input Structure
  property_count: 0
  slug: aurora-dsql-create-cluster-input-structure
- name: Aurora Dsql Create Cluster Output Structure
  property_count: 0
  slug: aurora-dsql-create-cluster-output-structure
- name: Aurora Dsql Delete Cluster Output Structure
  property_count: 0
  slug: aurora-dsql-delete-cluster-output-structure
- name: Aurora Dsql Get Cluster Endpoint Output Structure
  property_count: 0
  slug: aurora-dsql-get-cluster-endpoint-output-structure
- name: Aurora Dsql Get Cluster Output Structure
  property_count: 0
  slug: aurora-dsql-get-cluster-output-structure
- name: Aurora Dsql Linked Cluster Properties Structure
  property_count: 0
  slug: aurora-dsql-linked-cluster-properties-structure
- name: Aurora Dsql List Clusters Output Structure
  property_count: 0
  slug: aurora-dsql-list-clusters-output-structure
- name: Aurora Dsql List Tags For Resource Output Structure
  property_count: 0
  slug: aurora-dsql-list-tags-for-resource-output-structure
- name: Aurora Dsql Tag Resource Input Structure
  property_count: 0
  slug: aurora-dsql-tag-resource-input-structure
- name: Aurora Dsql Tag Resource Output Structure
  property_count: 0
  slug: aurora-dsql-tag-resource-output-structure
- name: Aurora Dsql Untag Resource Output Structure
  property_count: 0
  slug: aurora-dsql-untag-resource-output-structure
- name: Aurora Dsql Update Cluster Input Structure
  property_count: 0
  slug: aurora-dsql-update-cluster-input-structure
- name: Aurora Dsql Update Cluster Output Structure
  property_count: 0
  slug: aurora-dsql-update-cluster-output-structure
jsonld:
- class_count: 4
  name: Amazon Aurora Dsql Context
  property_count: 0
  slug: amazon-aurora-dsql-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 6 tools listed.
  name: Amazon Aurora DSQL MCP Server
  slug: awslabs-aurora-dsql-mcp-server
modified: '2026-09-16'
name: Amazon Aurora DSQL
nav: Providers
network: true
overview: 'Amazon Aurora DSQL is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Clusters API, Aurora Dsql Operations API, Aurora Dsql Policy API, and 1 more. Tagged areas include Amazon Aurora DSQL, Distributed SQL, PostgreSQL, Serverless, and Amazon Web Services.


  The Amazon Aurora DSQL catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Aurora DSQL''s developer surface includes CLI, changelog, support, signup flow, sandbox, documentation, API reference, and 42 more developer resources.'
plans:
- name: Amazon Aurora DSQL Plans Pricing
  plan_count: 2
  slug: amazon-aurora-dsql-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 11
  name: Amazon Aurora DSQL Rate Limits
  slug: amazon-aurora-dsql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Aurora DSQL — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-aurora-dsql-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon Aurora DSQL API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: amazon-aurora-dsql-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Amazon Aurora DSQL API Rules
  rule_count: 17
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 9
  slug: amazon-aurora-dsql-spectral-rules
score:
  band: exemplar
  composite: 74.4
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
    base: 71.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.4
  coverage:
    artifact_dirs: 39
    catalog_earned: 83.0
    catalog_earned_first_party: 20.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 84.4
    developer_ergonomics: 78.5
    discoverability: 78.3
    operational_transparency: 78.6
  previous_composite: 74.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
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
screenshot: https://apis.io/screenshots/amazon-aurora-dsql/amazon-aurora-dsql-2026-07-25T195931.png
security:
- kind: authentication
  name: Amazon Aurora DSQL Authentication
  slug: amazon-aurora-dsql-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Aurora DSQL Domain Security
  slug: amazon-aurora-dsql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Aurora DSQL Vulnerability Disclosure
  slug: amazon-aurora-dsql-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Aurora DSQL Trust Center
  slug: amazon-aurora-dsql-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: create-and-connect-cluster
  slug: amazon-aurora-dsql-create-and-connect-cluster
  url: https://artifacts.apis.io/amazon-aurora-dsql/skills/amazon-aurora-dsql-create-and-connect-cluster.md
- name: manage-cdc-streams
  slug: amazon-aurora-dsql-manage-cdc-streams
  url: https://artifacts.apis.io/amazon-aurora-dsql/skills/amazon-aurora-dsql-manage-cdc-streams.md
slug: amazon-aurora-dsql
tags:
- Amazon Aurora DSQL
- Distributed SQL
- PostgreSQL
- Serverless
- Amazon Web Services
use_cases:
- Build globally distributed transactional applications
- Run PostgreSQL workloads without managing instances
- Deploy active-active multi-region database architectures
- Migrate PostgreSQL applications to serverless infrastructure
- Build applications requiring strong consistency at global scale
- Implement high-throughput transactional microservices
website: https://aws.amazon.com/rds/aurora/dsql/
---
