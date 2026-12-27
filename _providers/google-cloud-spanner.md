---
access_model:
  confidence: high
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
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 0
  name: Google Cloud Spanner Agentic Access
  operation_count: 99
  slug: google-cloud-spanner-agentic-access
  summary_line: 99 operations · 61 acting
api_count: 2
apis:
- baseURL: https://spanner.googleapis.com
  baseurl_source: declared
  description: The Cloud Spanner Projects API from Google Cloud Spanner — 71 operation(s) for cloud spanner projects.
  name: Google Cloud Spanner Cloud Spanner Projects API
  phrasing_intents:
  - id: spanner.projects.instanceConfigs.get
    intent: Get an instance configuration
    question: What does a particular instance configuration define about node placement and replication?
  - id: spanner.projects.instanceConfigs.patch
    intent: Update an instance configuration
    question: Can I change the node placement of an existing instance configuration?
  - id: spanner.projects.instanceConfigs.delete
    intent: Delete an instance configuration
    question: How do I remove an instance configuration I no longer use?
  - id: spanner.projects.instanceConfigs.create
    intent: Create an instance configuration
    question: How do I add a new user-managed instance configuration?
  - id: spanner.projects.instanceConfigs.list
    intent: List instance configurations
    question: What instance configurations are available in my project?
  - id: spanner.projects.instanceConfigs.operations.delete
    intent: Delete an instance config operation
    question: How do I clean up an old instance config operation record?
  - id: spanner.projects.instanceConfigs.operations.get
    intent: Get an instance config operation
    question: Has the long-running operation on an instance configuration finished?
  - id: spanner.projects.instanceConfigs.operations.list
    intent: List instance configuration operations
    question: Which instance configuration changes are in progress across my project?
  phrasing_ops: 98
  slug: google-cloud-spanner-projects-api
- baseURL: https://spanner.googleapis.com
  baseurl_source: declared
  description: The Cloud Spanner Scans API from Google Cloud Spanner — 1 operation(s) for cloud spanner scans.
  name: Google Cloud Spanner Cloud Spanner Scans API
  phrasing_intents:
  - id: spanner.scans.list
    intent: List database scans
    question: Which scans are available on my Cloud Spanner database?
  phrasing_ops: 1
  slug: google-cloud-spanner-scans-api
artifact_total: 29
collections:
- collection_type: postman
  name: Google Cloud Spanner Databases API
  slug: postman-google-cloud-spanner-databases-api
- collection_type: postman
  name: Google Cloud Spanner Databases Instances API
  slug: postman-google-cloud-spanner-instances-api
- collection_type: postman
  name: Google Cloud Spanner Databases Sessions API
  slug: postman-google-cloud-spanner-sessions-api
- collection_type: open
  name: Google Cloud Spanner API
  slug: open-cloud-spanner
- collection_type: open
  name: Google Cloud Spanner Databases API
  slug: open-google-cloud-spanner-databases-api
- collection_type: open
  name: Google Cloud Spanner Databases Instances API
  slug: open-google-cloud-spanner-instances-api
- collection_type: open
  name: Google Cloud Spanner Databases Sessions API
  slug: open-google-cloud-spanner-sessions-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-spanner/rules/google-cloud-spanner-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-spanner-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-spanner/rules/google-cloud-spanner-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-spanner-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-spanner/vocabulary/google-cloud-spanner-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-spanner-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-spanner/data-model/google-cloud-spanner-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-spanner-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-spanner/changelog/google-cloud-spanner-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-spanner-changelog.yml
- group: start
  href: https://artifacts.apis.io/google-cloud-spanner/sandbox/google-cloud-spanner-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-cloud-spanner-sandbox.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-spanner/lifecycle/google-cloud-spanner-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-spanner-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-spanner/errors/google-cloud-spanner-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-spanner-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-spanner/errors/google-cloud-spanner-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-spanner-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-spanner/conformance/google-cloud-spanner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-spanner-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-spanner/grpc/google-cloud-spanner-spanner.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-spanner-spanner.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-spanner/grpc/google-cloud-spanner-instance-admin.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-spanner-instance-admin.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-spanner/grpc/google-cloud-spanner-database-admin.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-spanner-database-admin.proto
- group: agent
  href: https://artifacts.apis.io/google-cloud-spanner/llms/google-cloud-spanner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-spanner-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-spanner/mcp/google-cloud-spanner-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-spanner-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-spanner/mcp/google-cloud-spanner-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-spanner-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-spanner/well-known/google-cloud-spanner-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-spanner-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-spanner/hosts/google-cloud-spanner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-spanner-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-spanner/integrations/google-cloud-spanner-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-cloud-spanner-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-spanner/packages/google-cloud-spanner-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-spanner-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-spanner/packages/google-cloud-spanner-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-spanner-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S639346758:1794451869124516
- group: commercial
  href: https://artifacts.apis.io/google-cloud-spanner/plans/google-cloud-spanner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-spanner-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-spanner/rate-limits/google-cloud-spanner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-spanner-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-spanner/finops/google-cloud-spanner-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-spanner-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-spanner/capabilities/google-cloud-spanner-capability-edges.yml
  title: Google Cloud Spanner Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-spanner-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/spanner
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-spanner/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-spanner/agentic-access/google-cloud-spanner-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-spanner-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-spanner/security/google-cloud-spanner-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-spanner-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-spanner/security/google-cloud-spanner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-spanner-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-spanner/authentication/google-cloud-spanner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-spanner-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-spanner/scopes/google-cloud-spanner-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-spanner-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/spanner
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/spanner/docs/getting-started/rest
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/spanner/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/spanner/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/spanner/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/spanner/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-spanner/json-ld/google-cloud-spanner-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-spanner-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/feeds/spanner-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-spanner/terms/google-cloud-spanner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-spanner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-spanner/eligibility/google-cloud-spanner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-spanner-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-spanner/ai-preferences/google-cloud-spanner-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-spanner-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-spanner/data-license/google-cloud-spanner-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-spanner-data-license.yml
created: '2026-03-13'
description: Google Cloud Spanner is a fully managed, mission-critical relational database service that offers transactional consistency at global scale, automatic synchronous replication, and schemas with SQL support. It combines the benefits of relational database structure with non-relational horizontal scale, providing up to 99.999% availability.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Spanner Finops
  primary_unit: gibibyte hour
  service_category: ''
  slug: google-cloud-spanner-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-spanner.png
json_schemas:
- name: Backup
  property_count: 20
  slug: google-cloud-spanner-backup
- name: ExecuteSqlRequest
  property_count: 13
  slug: google-cloud-spanner-execute-sql-request
- name: InstanceConfig
  property_count: 14
  slug: google-cloud-spanner-instance-config
- name: Instance
  property_count: 17
  slug: google-cloud-spanner-instance
- name: ListScansResponse
  property_count: 2
  slug: google-cloud-spanner-list-scans-response
- name: PartialResultSet
  property_count: 7
  slug: google-cloud-spanner-partial-result-set
- name: Policy
  property_count: 3
  slug: google-cloud-spanner-policy
- name: Google Cloud Spanner Instance
  property_count: 10
  slug: instance
jsonld:
- class_count: 16
  name: Google Cloud Spanner Context
  property_count: 0
  slug: google-cloud-spanner-context
layout: provider
mcp_servers:
- description: Remote MCP server at spanner.googleapis.com requiring OAuth; 10 tools listed.
  name: Spanner MCP Server
  slug: spanner-mcp-server
modified: '2026-05-19'
name: Google Cloud Spanner
nav: Providers
network: true
overview: 'Google Cloud Spanner is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Cloud Spanner Projects API and Cloud Spanner Scans API. Tagged areas include Database, Distributed, Google Cloud, Relational, and SQL.


  The Google Cloud Spanner catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Spanner''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 45 more developer resources.'
plans:
- name: Google Cloud Spanner Plans Pricing
  plan_count: 13
  slug: google-cloud-spanner-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Google Cloud Spanner Rate Limits
  slug: google-cloud-spanner-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Spanner — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-spanner-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud Spanner API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: google-cloud-spanner-rules
scopes:
- name: Google Cloud Spanner Scopes
  scope_count: 3
  slug: google-cloud-spanner-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.18
  coverage:
    artifact_dirs: 46
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 67.0
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 69.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-spanner/google-cloud-spanner-2026-06-20T182136.png
security:
- kind: authentication
  name: Google Cloud Spanner Authentication
  slug: google-cloud-spanner-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Spanner Domain Security
  slug: google-cloud-spanner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Spanner Vulnerability Disclosure
  slug: google-cloud-spanner-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-spanner
tags:
- Database
- Distributed
- Google Cloud
- Relational
- SQL
website: https://cloud.google.com/spanner
---
