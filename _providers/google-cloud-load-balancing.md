---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Google Cloud Load Balancing Agentic Access
  operation_count: 7
  slug: google-cloud-load-balancing-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Manage backend services for load balancers
  name: Google Cloud Load Balancing BackendServices API
  phrasing_intents:
  - id: listBackendServices
    intent: List global backend services
    question: Which backend services exist in my project?
  - id: createBackendService
    intent: Create a global backend service
    question: How do I create a backend service for my load balancer?
  - id: getBackendService
    intent: Get a global backend service
    question: What protocol and health checks does a backend service use?
  - id: deleteBackendService
    intent: Delete a global backend service
    question: How do I remove a backend service from a project?
  phrasing_ops: 4
  slug: google-cloud-load-balancing-backendservices-api
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Manage forwarding rules for directing traffic
  name: Google Cloud Load Balancing Forwarding Rules API
  phrasing_intents:
  - id: listForwardingRules
    intent: List global forwarding rules
    question: Which global forwarding rules exist in my project?
  phrasing_ops: 1
  slug: google-cloud-load-balancing-forwarding-rules-api
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Manage health checks for backend services
  name: Google Cloud Load Balancing Health Checks API
  phrasing_intents:
  - id: listHealthChecks
    intent: List health checks for a project
    question: Which health checks are configured for my project?
  phrasing_ops: 1
  slug: google-cloud-load-balancing-health-checks-api
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Manage URL maps for routing traffic
  name: Google Cloud Load Balancing URL maps API
  phrasing_intents:
  - id: listUrlMaps
    intent: List URL maps
    question: Which URL maps are configured for my project?
  phrasing_ops: 1
  slug: google-cloud-load-balancing-url-maps-api
artifact_total: 25
collections:
- collection_type: postman
  name: Google Cloud Load Balancing BackendServices API
  slug: postman-google-cloud-load-balancing-backendservices-api
- collection_type: postman
  name: Google Cloud Load Balancing BackendServices ForwardingRules API
  slug: postman-google-cloud-load-balancing-forwardingrules-api
- collection_type: postman
  name: Google Cloud Load Balancing BackendServices HealthChecks API
  slug: postman-google-cloud-load-balancing-healthchecks-api
- collection_type: postman
  name: Google Cloud Load Balancing BackendServices UrlMaps API
  slug: postman-google-cloud-load-balancing-urlmaps-api
- collection_type: open
  name: Google Cloud Load Balancing BackendServices API
  slug: open-google-cloud-load-balancing-backendservices-api
- collection_type: open
  name: Google Cloud Load Balancing BackendServices ForwardingRules API
  slug: open-google-cloud-load-balancing-forwardingrules-api
- collection_type: open
  name: Google Cloud Load Balancing BackendServices HealthChecks API
  slug: open-google-cloud-load-balancing-healthchecks-api
- collection_type: open
  name: Google Cloud Load Balancing BackendServices UrlMaps API
  slug: open-google-cloud-load-balancing-urlmaps-api
- collection_type: open
  name: Google Cloud Load Balancing API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/rules/google-cloud-load-balancing-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-load-balancing-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/rules/google-cloud-load-balancing-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-load-balancing-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/json-ld/google-cloud-load-balancing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-load-balancing-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/vocabulary/google-cloud-load-balancing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-load-balancing-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/data-model/google-cloud-load-balancing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-load-balancing-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-load-balancing/cli/google-cloud-load-balancing-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-load-balancing-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-load-balancing/changelog/google-cloud-load-balancing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-load-balancing-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/conventions/google-cloud-load-balancing-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-load-balancing-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/conventions/google-cloud-load-balancing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-load-balancing-conventions.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-load-balancing/lifecycle/google-cloud-load-balancing-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/google-cloud-load-balancing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/lifecycle/google-cloud-load-balancing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-load-balancing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/conformance/google-cloud-load-balancing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-load-balancing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-load-balancing/llms/google-cloud-load-balancing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-load-balancing-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-load-balancing/mcp/google-cloud-load-balancing-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-load-balancing-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-load-balancing/mcp/google-cloud-load-balancing-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-load-balancing-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-load-balancing/well-known/google-cloud-load-balancing-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-load-balancing-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-load-balancing/well-known/google-cloud-load-balancing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-load-balancing-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-load-balancing/hosts/google-cloud-load-balancing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-load-balancing-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-load-balancing/packages/google-cloud-load-balancing-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-load-balancing-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-load-balancing/packages/google-cloud-load-balancing-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-load-balancing-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1580488676:1794450185921686
- group: operate
  href: https://artifacts.apis.io/google-cloud-load-balancing/rate-limits/google-cloud-load-balancing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-load-balancing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-load-balancing/finops/google-cloud-load-balancing-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-load-balancing-finops.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-load-balancing/plans/google-cloud-load-balancing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-load-balancing-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-cloud-load-balancing/capabilities/google-cloud-load-balancing-capability-edges.yml
  title: Google Cloud Load Balancing Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-load-balancing-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-load-balancing/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-load-balancing/agentic-access/google-cloud-load-balancing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-load-balancing-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-load-balancing/security/google-cloud-load-balancing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-load-balancing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-load-balancing/security/google-cloud-load-balancing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-load-balancing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-load-balancing/authentication/google-cloud-load-balancing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-load-balancing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-load-balancing/scopes/google-cloud-load-balancing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-load-balancing-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/load-balancing
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/load-balancing/docs/how-to
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/load-balancing/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/load-balancing/pricing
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
  url: https://cloud.google.com/load-balancing/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-load-balancing/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-load-balancing/terms/google-cloud-load-balancing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-load-balancing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-load-balancing/eligibility/google-cloud-load-balancing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-load-balancing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-load-balancing/ai-preferences/google-cloud-load-balancing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-load-balancing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-load-balancing/data-license/google-cloud-load-balancing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-load-balancing-data-license.yml
created: '2026-03-13'
description: Google Cloud Load Balancing provides high-performance, scalable load balancing for Google Cloud Platform services, distributing traffic across multiple instances, regions, and backends to ensure reliability and low latency.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Load Balancing Finops
  primary_unit: million requests
  service_category: ''
  slug: google-cloud-load-balancing-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-load-balancing.png
jsonld:
- class_count: 7
  name: Google Cloud Load Balancing Context
  property_count: 15
  slug: google-cloud-load-balancing-context
layout: provider
mcp_servers:
- description: Remote MCP server at compute.googleapis.com requiring OAuth; 25 tools listed.
  name: Compute Engine remote MCP server
  slug: compute-engine-remote-mcp-server
modified: '2026-05-19'
name: Google Cloud Load Balancing
nav: Providers
network: true
overview: 'Google Cloud Load Balancing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including BackendServices API, Forwarding Rules API, Health Checks API, and 1 more. Tagged areas include Google Cloud, Infrastructure, Load Balancing, Networking, and Traffic Management.


  The Google Cloud Load Balancing catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Load Balancing''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 43 more developer resources.'
plans:
- name: Google Cloud Load Balancing Plans Pricing
  plan_count: 11
  slug: google-cloud-load-balancing-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Google Cloud Load Balancing Rate Limits
  slug: google-cloud-load-balancing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Load Balancing — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-load-balancing-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Google Cloud Load Balancing API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-load-balancing-rules
scopes:
- name: Google Cloud Load Balancing Scopes
  scope_count: 2
  slug: google-cloud-load-balancing-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.1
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
    base: 66.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.13
  coverage:
    artifact_dirs: 41
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 70.9
    discoverability: 85.0
    operational_transparency: 69.0
  previous_composite: 70.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/google-cloud-load-balancing/google-cloud-load-balancing-2026-06-20T182118.png
security:
- kind: authentication
  name: Google Cloud Load Balancing Authentication
  slug: google-cloud-load-balancing-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Load Balancing Domain Security
  slug: google-cloud-load-balancing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Load Balancing Vulnerability Disclosure
  slug: google-cloud-load-balancing-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-load-balancing
tags:
- Google Cloud
- Infrastructure
- Load Balancing
- Networking
- Traffic Management
website: https://www.google.com/
---
