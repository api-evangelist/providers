---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for trip planning, itineraries, and bookings.
  name: Goyondo API
  slug: goyondo-api
- baseURL: https://goyondo.run
  baseurl_source: declared
  description: API for trip planning, itineraries, and bookings. Use with Bearer token (Clerk session or API key gyd_*).
  name: Goyondo API API
  slug: goyondo-api-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/goyondo-run/rules/goyondo-run-rules.yml
  title: ''
  type: Spectral
  url: rules/goyondo-run-rules.yml
- group: design
  href: https://artifacts.apis.io/goyondo-run/json-ld/goyondo-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goyondo-run-context.jsonld
- group: design
  href: https://artifacts.apis.io/goyondo-run/vocabulary/goyondo-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goyondo-run-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/goyondo-run/conventions/goyondo-run-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/goyondo-run-conventions.yml
- group: design
  href: https://artifacts.apis.io/goyondo-run/conventions/goyondo-run-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goyondo-run-conventions.yml
- group: design
  href: https://artifacts.apis.io/goyondo-run/conformance/goyondo-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goyondo-run-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/goyondo-run/plans/goyondo-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goyondo-run-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/goyondo-run/data-model/goyondo-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goyondo-run-data-model.yml
- group: design
  href: https://artifacts.apis.io/goyondo-run/errors/goyondo-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goyondo-run-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/goyondo-run/llms/goyondo-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goyondo-run-llms.txt
- group: agent
  href: https://artifacts.apis.io/goyondo-run/mcp/goyondo-run-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goyondo-run-mcp.yml
- group: agent
  href: https://artifacts.apis.io/goyondo-run/well-known/goyondo-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goyondo-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/goyondo-run/hosts/goyondo-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goyondo-run-hosts.yml
- group: auth
  href: https://artifacts.apis.io/goyondo-run/security/goyondo-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goyondo-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goyondo.run/
- group: docs
  title: ''
  type: Documentation
  url: https://goyondo.run/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://goyondo.run/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goyondo.run/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goyondo.run/privacy
- group: company
  title: ''
  type: Blog
  url: https://goyondo.run/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://goyondo.run/get-started
created: '2026-11-10'
description: Goyondo is an agent‑native trip planning platform that lets AI assistants like ChatGPT or Claude generate detailed itineraries, manage group travel, and integrate weather, traffic, and venue data. The service offers a free beta with optional paid plans, supports API access for developers, and provides tools for embedding AI‑driven travel planning into applications.
image: https://goyondo.run/assets/og/home.png?v=1
json_schemas:
- name: AgentTaskRequest
  property_count: 2
  slug: goyondo-run-agent-task-request
- name: DeviceAuthRequest
  property_count: 2
  slug: goyondo-run-device-auth-request
- name: DeviceAuthResponse
  property_count: 6
  slug: goyondo-run-device-auth-response
- name: DeviceTokenResponse
  property_count: 3
  slug: goyondo-run-device-token-response
- name: Location
  property_count: 3
  slug: goyondo-run-location
- name: TripCreate
  property_count: 17
  slug: goyondo-run-trip-create
jsonld:
- class_count: 12
  name: Goyondo Run Context
  property_count: 44
  slug: goyondo-run-context
layout: provider
mcp_servers:
- description: Remote MCP server at goyondo.run requiring OAuth.
  name: Goyondo MCP Server
  slug: goyondo-run-mcp-yml
modified: '2026-11-10'
name: Goyondo
nav: Providers
network: true
overview: 'Goyondo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Travel, Artificial Intelligence, Trip Planning, and Group Travel.


  The Goyondo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Goyondo''s developer surface includes documentation, pricing, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: Goyondo Plans Pricing
  plan_count: 2
  slug: goyondo-run-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Goyondo API Rules
  rule_count: 39
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 5
  slug: goyondo-run-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 38.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.42
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 0.0
  previous_composite: 40.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/goyondo-run/goyondo-run-2026-12-08T213021.png
security:
- kind: domain-security
  name: Goyondo Domain Security
  slug: goyondo-run-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goyondo-run
tags:
- Travel
- Artificial Intelligence
- Trip Planning
- Group Travel
website: https://goyondo.run/
---
