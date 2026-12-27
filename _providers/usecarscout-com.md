---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CarScout Agentic Access
  operation_count: 6
  slug: usecarscout-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.usecarscout.com/api/v1
  baseurl_source: declared
  description: Market snapshots for each model year.
  name: CarScout Market API
  slug: usecarscout-com-market-api
- baseURL: https://api.usecarscout.com/api/v1
  baseurl_source: declared
  description: The MCP server for AI assistants.
  name: CarScout MCP API
  slug: usecarscout-com-mcp-api
- baseURL: https://api.usecarscout.com/api/v1
  baseurl_source: declared
  description: VIN decoding.
  name: CarScout VIN API
  slug: usecarscout-com-vin-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/usecarscout-com/capabilities/usecarscout-com-capability-edges.yml
  title: CarScout Business Capability Map
  type: CapabilityMap
  url: capabilities/usecarscout-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usecarscout-com/agentic-access/usecarscout-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usecarscout-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/usecarscout-com/rules/usecarscout-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usecarscout-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usecarscout-com/json-ld/usecarscout-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usecarscout-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usecarscout-com/vocabulary/usecarscout-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usecarscout-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usecarscout-com/data-model/usecarscout-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usecarscout-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/usecarscout-com/authentication/usecarscout-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usecarscout-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/usecarscout-com/errors/usecarscout-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usecarscout-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usecarscout-com/conformance/usecarscout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usecarscout-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usecarscout-com/llms/usecarscout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usecarscout-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usecarscout-com/well-known/usecarscout-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usecarscout-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usecarscout-com/hosts/usecarscout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usecarscout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usecarscout-com/vendors/usecarscout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usecarscout-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usecarscout.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usecarscout.com/privacy
- group: start
  title: ''
  type: Login
  url: https://usecarscout.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://usecarscout.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://usecarscout.com/docs
- group: auth
  href: https://artifacts.apis.io/usecarscout-com/scopes/usecarscout-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usecarscout-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/usecarscout-com/security/usecarscout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usecarscout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usecarscout.com/
created: '2026-11-27'
description: CarScout provides daily used car alerts, market price data, and inventory tracking across nationwide dealer listings. Built by Bruno, a software engineer and car enthusiast, the platform scans thousands of dealers, emails new matches and price drops, and offers public market price insights by model year. It aims to simplify car buying decisions with automated search and data-driven intelligence.
image: https://usecarscout.com/og-image.png
json_schemas:
- name: DecodedVin
  property_count: 13
  slug: usecarscout-com-decoded-vin
- name: JsonRpcRequest
  property_count: 4
  slug: usecarscout-com-json-rpc-request
- name: Model
  property_count: 4
  slug: usecarscout-com-model
- name: ModelSummary
  property_count: 6
  slug: usecarscout-com-model-summary
- name: Snapshot
  property_count: 8
  slug: usecarscout-com-snapshot
jsonld:
- class_count: 6
  name: Usecarscout Com Context
  property_count: 32
  slug: usecarscout-com-context
layout: provider
modified: '2026-11-27'
name: CarScout
nav: Providers
network: true
overview: 'CarScout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Market API, MCP API, and VIN API. Tagged areas include Car Scout, Used Cars, Market Data, Alerts, and Automotive.


  The CarScout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CarScout''s developer surface includes authentication, engineering blog, API reference, and 18 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: CarScout API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 1
  slug: usecarscout-com-rules
scopes:
- name: CarScout Scopes
  scope_count: 2
  slug: usecarscout-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.21
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CarScout Authentication
  slug: usecarscout-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CarScout Domain Security
  slug: usecarscout-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usecarscout-com
tags:
- Car Scout
- Used Cars
- Market Data
- Alerts
- Automotive
website: https://usecarscout.com/
---
