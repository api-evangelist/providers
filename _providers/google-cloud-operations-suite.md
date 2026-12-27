---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Google Cloud Observability Agentic Access
  operation_count: 45
  slug: google-cloud-operations-suite-agentic-access
  summary_line: 45 operations · 19 acting
api_count: 3
apis:
- baseURL: https://monitoring.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Operations Suite — 4 operation(s) for projects.
  name: Google Cloud Operations Suite Projects API
  phrasing_intents:
  - id: observability.projects.locations.getSettings
    intent: Get a location's observability settings
    question: What Cloud KMS key is configured for observability in a region?
  - id: observability.projects.locations.updateSettings
    intent: Update a location's observability settings
    question: How do I change the Cloud KMS key used for observability?
  - id: observability.projects.locations.get
    intent: Get a location's details
    question: What is the display name of a Cloud Observability location?
  - id: observability.projects.locations.list
    intent: List observability locations
    question: Which regions support Cloud Observability?
  - id: observability.projects.locations.buckets.list
    intent: List buckets in a location
    question: What data buckets exist in a region?
  - id: observability.projects.locations.buckets.create
    intent: Create a data bucket
    question: How do I create a new bucket to hold logs or metrics?
  - id: observability.projects.locations.buckets.patch
    intent: Update a data bucket
    question: How do I rename a bucket or change its description?
  - id: observability.projects.locations.buckets.get
    intent: Get a data bucket
    question: What are the settings of one bucket?
  phrasing_ops: 29
  slug: google-cloud-operations-suite-projects-api
- baseURL: https://observability.googleapis.com
  baseurl_source: declared
  description: The Cloud Operations Suite Folders API from Google Cloud Observability — 6 operation(s) for cloud operations suite folders.
  name: Google Cloud Observability Cloud Operations Suite Folders API
  phrasing_intents:
  - id: observability.folders.locations.get
    intent: Get an observability location
    question: What does a Cloud Observability location cover?
  - id: observability.folders.locations.list
    intent: List observability locations
    question: Which regions can I enable Cloud Observability in?
  - id: observability.folders.locations.updateSettings
    intent: Update observability location settings
    question: How do I change the default storage location of a folder location?
  - id: observability.folders.locations.getSettings
    intent: Get observability location settings
    question: What settings are configured for an observability location?
  - id: observability.folders.locations.operations.delete
    intent: Delete a long-running operation
    question: Can I delete an old operation record?
  - id: observability.folders.locations.operations.get
    intent: Get a long-running operation
    question: Has my long-running operation finished?
  - id: observability.folders.locations.operations.cancel
    intent: Cancel a long-running operation
    question: Can I cancel a long-running operation I no longer care about?
  - id: observability.folders.locations.operations.list
    intent: List long-running operations
    question: Which long-running operations are in progress for a folder location?
  phrasing_ops: 8
  slug: google-cloud-operations-suite-folders-api
- baseURL: https://observability.googleapis.com
  baseurl_source: declared
  description: The Cloud Operations Suite Organizations API from Google Cloud Observability — 6 operation(s) for cloud operations suite organizations.
  name: Google Cloud Observability Cloud Operations Suite Organizations API
  phrasing_intents:
  - id: observability.organizations.locations.getSettings
    intent: Get the Observability settings for a location
    question: What default storage location is set for observability in my organization?
  - id: observability.organizations.locations.updateSettings
    intent: Update the Observability settings for a location
    question: How do I change the default storage location for observability in a region?
  - id: observability.organizations.locations.list
    intent: List observability locations in an organization
    question: Which regions support observability in my organization?
  - id: observability.organizations.locations.get
    intent: Get an observability location
    question: What details are stored for one observability location?
  - id: observability.organizations.locations.operations.get
    intent: Get an observability operation
    question: Has my long-running observability operation finished?
  - id: observability.organizations.locations.operations.delete
    intent: Delete an observability operation
    question: Can I delete an observability operation I no longer care about?
  - id: observability.organizations.locations.operations.cancel
    intent: Cancel an observability operation
    question: Can I stop a long-running observability operation?
  - id: observability.organizations.locations.operations.list
    intent: List observability operations
    question: What long-running observability operations are in progress?
  phrasing_ops: 8
  slug: google-cloud-operations-suite-organizations-api
artifact_total: 23
collections:
- collection_type: postman
  name: Google Cloud Operations Suite Entries:list API
  slug: postman-google-cloud-operations-suite-entries-list-api
- collection_type: postman
  name: Google Cloud Operations Suite Entries:list Entries:write API
  slug: postman-google-cloud-operations-suite-entries-write-api
- collection_type: postman
  name: Google Cloud Operations Suite Entries:list Projects API
  slug: postman-google-cloud-operations-suite-projects-api
- collection_type: open
  name: Google Cloud Operations Suite Entries:list API
  slug: open-google-cloud-operations-suite-entries-list-api
- collection_type: open
  name: Google Cloud Operations Suite Entries:list Entries:write API
  slug: open-google-cloud-operations-suite-entries-write-api
- collection_type: open
  name: Google Cloud Operations Suite Entries:list Projects API
  slug: open-google-cloud-operations-suite-projects-api
- collection_type: open
  name: Google Cloud Operations Suite API
  slug: open-openapi
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: design
  href: https://artifacts.apis.io/google-cloud-operations-suite/rules/google-cloud-operations-suite-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-operations-suite-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-operations-suite/rules/google-cloud-operations-suite-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-operations-suite-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-operations-suite/json-ld/google-cloud-operations-suite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-operations-suite-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-operations-suite/vocabulary/google-cloud-operations-suite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-operations-suite-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-operations-suite/data-model/google-cloud-operations-suite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-operations-suite-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-operations-suite/errors/google-cloud-operations-suite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-operations-suite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-operations-suite/conformance/google-cloud-operations-suite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-operations-suite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-operations-suite/llms/google-cloud-operations-suite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-operations-suite-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-operations-suite/mcp/google-cloud-operations-suite-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-operations-suite-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-operations-suite/mcp/google-cloud-operations-suite-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-operations-suite-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-operations-suite/well-known/google-cloud-operations-suite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-operations-suite-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-operations-suite/hosts/google-cloud-operations-suite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-operations-suite-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-operations-suite/packages/google-cloud-operations-suite-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-operations-suite-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-operations-suite/packages/google-cloud-operations-suite-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-operations-suite-packages.yml
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1708942444:1794450215833035
- group: auth
  href: https://artifacts.apis.io/google-cloud-operations-suite/scopes/google-cloud-operations-suite-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-operations-suite-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-operations-suite/authentication/google-cloud-operations-suite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-operations-suite-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-operations-suite/plans/google-cloud-operations-suite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-operations-suite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-operations-suite/rate-limits/google-cloud-operations-suite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-operations-suite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-operations-suite/finops/google-cloud-operations-suite-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-operations-suite-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-operations-suite/capabilities/google-cloud-operations-suite-capability-edges.yml
  title: Google Cloud Observability Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-operations-suite-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/products/observability
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-operations-suite/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-operations-suite/agentic-access/google-cloud-operations-suite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-operations-suite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-operations-suite/security/google-cloud-operations-suite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-operations-suite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-operations-suite/security/google-cloud-operations-suite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-operations-suite-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/products/operations
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/monitoring/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/products/operations
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/products/observability/pricing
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
  url: https://cloud.google.com/support
- group: design
  href: https://artifacts.apis.io/google-cloud-operations-suite/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.google.com/stackdriver/docs
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/stackdriver/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/monitoring/api/ref_v3/rest
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/products/management-tools
- group: commercial
  href: https://artifacts.apis.io/google-cloud-operations-suite/terms/google-cloud-operations-suite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-operations-suite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-operations-suite/eligibility/google-cloud-operations-suite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-operations-suite-eligibility.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/release-notes
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.google.com/mcp/supported-products
created: '2026-03-13'
description: Google Cloud Operations Suite (formerly Stackdriver) provides integrated monitoring, logging, and diagnostics for applications and infrastructure running on Google Cloud. It encompasses Cloud Monitoring, Cloud Logging, Cloud Trace, Cloud Profiler, and Error Reporting to deliver comprehensive observability, real-time visibility, alerting, log analysis, distributed tracing, and performance profiling across cloud environments.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Observability Finops
  primary_unit: million samples
  service_category: ''
  slug: google-cloud-operations-suite-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-operations-suite.png
jsonld:
- class_count: 19
  name: Google Cloud Operations Suite Context
  property_count: 34
  slug: google-cloud-operations-suite-context
layout: provider
mcp_servers:
- description: Remote MCP server at monitoring.googleapis.com requiring OAuth; 17 tools listed.
  name: Google Cloud Observability MCP servers
  slug: google-cloud-observability-mcp-servers
modified: '2026-11-11'
name: Google Cloud Observability
nav: Providers
network: true
overview: 'Google Cloud Observability is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Google Cloud Operations Suite Projects API, Cloud Operations Suite Folders API, and Cloud Operations Suite Organizations API. Tagged areas include Error Reporting, Google Cloud, Logging, Monitoring, and Observability.


  The Google Cloud Observability catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Observability''s developer surface includes sandbox, authentication, developer portal, getting-started guide, documentation, pricing, support, and 41 more developer resources.'
plans:
- name: Google Cloud Observability Plans Pricing
  plan_count: 18
  slug: google-cloud-operations-suite-plans-pricing
- name: Google Cloud Observability Price Estimates
  plan_count: 0
  slug: google-cloud-operations-suite-price-estimates
random_paper: 33
rate_limits:
- limit_count: 5
  name: Google Cloud Observability Rate Limits
  slug: google-cloud-operations-suite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Observability — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-cloud-operations-suite-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Cloud Observability API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-operations-suite-rules
scopes:
- name: Google Cloud Observability Scopes
  scope_count: 1
  slug: google-cloud-operations-suite-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 69.5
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
    base: 66.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.52
  coverage:
    artifact_dirs: 39
    catalog_earned: 80.2
    catalog_earned_first_party: 12.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 70.9
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 69.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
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
screenshot: https://apis.io/screenshots/google-cloud-operations-suite/google-cloud-operations-suite-2026-06-20T182127.png
security:
- kind: authentication
  name: Google Cloud Observability Authentication
  slug: google-cloud-operations-suite-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Observability Domain Security
  slug: google-cloud-operations-suite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Observability Vulnerability Disclosure
  slug: google-cloud-operations-suite-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-operations-suite
tags:
- Error Reporting
- Google Cloud
- Logging
- Monitoring
- Observability
- Profiling
- Stackdriver
- Tracing
website: https://cloud.google.com/products/observability
---
