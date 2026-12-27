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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Cascade Agentic Access
  operation_count: 6
  slug: cascade-industries-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://ephemeris.cascade.industries/api/v1
  baseurl_source: declared
  description: The Balance API from Cascade — 1 operation(s) for balance.
  name: Cascade Balance API
  slug: cascade-industries-balance-api
- baseURL: https://ephemeris.cascade.industries/api/v1
  baseurl_source: declared
  description: The Device API from Cascade — 2 operation(s) for device.
  name: Cascade Device API
  slug: cascade-industries-device-api
- baseURL: https://ephemeris.cascade.industries/api/v1
  baseurl_source: declared
  description: The Forecast API from Cascade — 1 operation(s) for forecast.
  name: Cascade Forecast API
  slug: cascade-industries-forecast-api
- baseURL: https://ephemeris.cascade.industries/api/v1
  baseurl_source: declared
  description: The Models API from Cascade — 1 operation(s) for models.
  name: Cascade Models API
  slug: cascade-industries-models-api
- baseURL: https://ephemeris.cascade.industries/api/v1
  baseurl_source: declared
  description: The Usage API from Cascade — 1 operation(s) for usage.
  name: Cascade Usage API
  slug: cascade-industries-usage-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/cascade-industries/capabilities/cascade-industries-capability-edges.yml
  title: Cascade Business Capability Map
  type: CapabilityMap
  url: capabilities/cascade-industries-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cascade-industries/agentic-access/cascade-industries-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cascade-industries-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cascade-industries/rate-limits/cascade-industries-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cascade-industries-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cascade-industries/plans/cascade-industries-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cascade-industries-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cascade-industries/rules/cascade-industries-rules.yml
  title: ''
  type: Spectral
  url: rules/cascade-industries-rules.yml
- group: design
  href: https://artifacts.apis.io/cascade-industries/json-ld/cascade-industries-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cascade-industries-context.jsonld
- group: design
  href: https://artifacts.apis.io/cascade-industries/vocabulary/cascade-industries-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cascade-industries-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cascade-industries/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cascade-industries/data-model/cascade-industries-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cascade-industries-data-model.yml
- group: build
  href: https://artifacts.apis.io/cascade-industries/cli/cascade-industries-cli.yml
  title: ''
  type: CLI
  url: cli/cascade-industries-cli.yml
- group: design
  href: https://artifacts.apis.io/cascade-industries/conventions/cascade-industries-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cascade-industries-conventions.yml
- group: design
  href: https://artifacts.apis.io/cascade-industries/conventions/cascade-industries-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cascade-industries-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cascade-industries/lifecycle/cascade-industries-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cascade-industries-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cascade-industries/lifecycle/cascade-industries-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cascade-industries-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cascade-industries/errors/cascade-industries-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cascade-industries-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cascade-industries/conformance/cascade-industries-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cascade-industries-conformance.yml
- group: other
  href: https://artifacts.apis.io/cascade-industries/overlays/cascade-industries-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cascade-industries-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cascade-industries/llms/cascade-industries-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cascade-industries-llms.txt
- group: build
  href: https://artifacts.apis.io/cascade-industries/mcp/cascade-industries-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cascade-industries-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cascade-industries/mcp/cascade-industries-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cascade-industries-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cascade-industries/well-known/cascade-industries-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cascade-industries-well-known.yml
- group: other
  href: https://artifacts.apis.io/cascade-industries/hosts/cascade-industries-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cascade-industries-hosts.yml
- group: build
  href: https://artifacts.apis.io/cascade-industries/integrations/cascade-industries-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cascade-industries-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cascade-industries/vendors/cascade-industries-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cascade-industries-vendors.yml
- group: build
  href: https://artifacts.apis.io/cascade-industries/packages/cascade-industries-packages.yml
  title: ''
  type: SDKs
  url: packages/cascade-industries-packages.yml
- group: build
  href: https://artifacts.apis.io/cascade-industries/packages/cascade-industries-packages.yml
  title: ''
  type: Packages
  url: packages/cascade-industries-packages.yml
- group: auth
  href: https://artifacts.apis.io/cascade-industries/authentication/cascade-industries-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cascade-industries-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cascade-industries/security/cascade-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cascade-industries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cascade.industries/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ephemeris.cascade.industries/
- group: docs
  title: ''
  type: Documentation
  url: https://ephemeris.cascade.industries/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ephemeris.cascade.industries/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://ephemeris.cascade.industries/docs/cli
- group: commercial
  title: ''
  type: Pricing
  url: https://ephemeris.cascade.industries/pricing
- group: company
  title: ''
  type: Blog
  url: https://ephemeris.cascade.industries/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://ephemeris.cascade.industries/status
- group: start
  title: ''
  type: SignUp
  url: https://ephemeris.cascade.industries/sign-up
- group: start
  title: ''
  type: Login
  url: https://ephemeris.cascade.industries/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ephemeris.cascade.industries/docs/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TensorLink-AI
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/TensorLink-AI/Gnomon
- group: other
  title: ''
  type: Whitepaper
  url: https://www.cascade.industries/Cascade_litepaper.pdf
- group: other
  title: ''
  type: Leaderboard
  url: https://www.cascade.industries/weir/
- group: other
  href: https://artifacts.apis.io/cascade-industries/privacy/cascade-industries-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cascade-industries-privacy-policy.yml
created: '2026-11-03'
description: 'Cascade (cascade.industries) builds AI that understands time: it trains, tests, serves and verifies time-series foundation models in the open. Its products are an open training network (the Cascade subnet, SN91, where independent teams train and are ranked on forecasting accuracy), Weir (a live forecasting leaderboard powered by TSBench-Forge that stress-tests models on fresh series), Ephemeris (a time-series forecasting API that routes each request to the best-performing hosted model, available over REST at /api/v1, a remote MCP server and the ephemeris-cli npm package, billed with usage-based credits) and Gnomon (an open-source tool on GitHub for inspecting series, comparing forecasts and reviewing observed outcomes). Its code is published under the TensorLink-AI GitHub organization.'
finops:
- has_sources: true
  method: derived
  name: Cascade Finops
  primary_unit: ''
  service_category: ''
  slug: cascade-industries-finops
  template: true
image: https://www.cascade.industries/apple-touch-icon.png
json_schemas:
- name: Balance
  property_count: 2
  slug: cascade-industries-balance
- name: ForecastRequest
  property_count: 8
  slug: cascade-industries-forecast-request
- name: ForecastResponse
  property_count: 1
  slug: cascade-industries-forecast-response
- name: Model
  property_count: 5
  slug: cascade-industries-model
- name: UsagePage
  property_count: 4
  slug: cascade-industries-usage-page
jsonld:
- class_count: 11
  name: Cascade Industries Context
  property_count: 34
  slug: cascade-industries-context
layout: provider
mcp_servers:
- description: Remote MCP server at ephemeris.cascade.industries over streamable HTTP requiring an API key; 7 tools listed.
  name: Ephemeris MCP server
  slug: ephemeris
modified: '2026-11-03'
name: Cascade
nav: Providers
network: true
overview: 'Cascade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Balance API, Device API, Forecast API, and 2 more. Tagged areas include Company, Time Series, Forecasting, Artificial Intelligence, and Machine Learning.


  The Cascade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cascade''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 37 more developer resources.'
plans:
- name: Cascade Plans Pricing
  plan_count: 3
  slug: cascade-industries-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 8
  name: Cascade Rate Limits
  slug: cascade-industries-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Cascade API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: cascade-industries-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 17.9
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.4
  coverage:
    artifact_dirs: 37
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 65.3
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cascade Authentication
  slug: cascade-industries-authentication
  summary_line: http/oauth2-device-flow · 3 schemes
- kind: domain-security
  name: Cascade Domain Security
  slug: cascade-industries-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: agent-device-sign-in
  slug: cascade-industries-agent-device-sign-in
  url: https://artifacts.apis.io/cascade-industries/skills/cascade-industries-agent-device-sign-in.md
- name: check-credits-and-usage
  slug: cascade-industries-check-credits-and-usage
  url: https://artifacts.apis.io/cascade-industries/skills/cascade-industries-check-credits-and-usage.md
- name: run-a-forecast
  slug: cascade-industries-run-a-forecast
  url: https://artifacts.apis.io/cascade-industries/skills/cascade-industries-run-a-forecast.md
slug: cascade-industries
tags:
- Company
- Time Series
- Forecasting
- Artificial Intelligence
- Machine Learning
- Foundation Models
- MCP
- Benchmarks
website: https://www.cascade.industries/
---
