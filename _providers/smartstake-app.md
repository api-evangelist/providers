---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SmartStake provides sports odds, analytics, and betting tools via its API. Documentation is available at the API reference page.
  name: SmartStake API
  slug: smartstake-api
- description: Smartstake API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Smartstake API
  slug: smartstake-app-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/smartstake-app/capabilities/smartstake-app-capability-edges.yml
  title: Smartstake Business Capability Map
  type: CapabilityMap
  url: capabilities/smartstake-app-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://www.smartstake.app/support
- group: commercial
  href: https://artifacts.apis.io/smartstake-app/plans/smartstake-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartstake-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smartstake-app/rules/smartstake-app-rules.yml
  title: ''
  type: Spectral
  url: rules/smartstake-app-rules.yml
- group: design
  href: https://artifacts.apis.io/smartstake-app/json-ld/smartstake-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartstake-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartstake-app/vocabulary/smartstake-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartstake-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smartstake-app/data-model/smartstake-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartstake-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/smartstake-app/conformance/smartstake-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartstake-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartstake-app/llms/smartstake-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartstake-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartstake-app/well-known/smartstake-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartstake-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartstake-app/hosts/smartstake-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartstake-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartstake-app/vendors/smartstake-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartstake-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.smartstake.app/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartstake.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartstake.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartstake.app/privacy
- group: auth
  href: https://artifacts.apis.io/smartstake-app/security/smartstake-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartstake-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartstake.app
- group: docs
  title: ''
  type: Documentation
  url: https://www.smartstake.app/api
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.smartstake.app/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: SmartStake provides sports analytics tools that compare odds, research betting opportunities, and track bets across over 95 sportsbooks. Users can access live odds, instant alerts, arbitrage and promotional conversions, and bet tracking through its platform.
image: https://www.smartstake.app/images/og.jpg
json_schemas:
- name: GetV1EventsResponse
  property_count: 1
  slug: smartstake-app-get-v1-events-response
- name: GetV1OddsResponse
  property_count: 1
  slug: smartstake-app-get-v1-odds-response
- name: GetV1ResultsEventsResponse
  property_count: 1
  slug: smartstake-app-get-v1-results-events-response
- name: GetV1ResultsResponse
  property_count: 16
  slug: smartstake-app-get-v1-results-response
- name: GetV1TeamsResponse
  property_count: 4
  slug: smartstake-app-get-v1-teams-response
- name: PostV1SgpPriceRequest
  property_count: 2
  slug: smartstake-app-post-v1-sgp-price-request
jsonld:
- class_count: 6
  name: Smartstake App Context
  property_count: 23
  slug: smartstake-app-context
layout: provider
modified: '2026-11-26'
name: Smartstake
nav: Providers
network: true
overview: 'Smartstake is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Odds API, Arbitrage, Promo Converter, Fantasy, and Bet Tracker.


  The Smartstake catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Smartstake''s developer surface includes support, pricing, documentation, and 16 more developer resources.'
plans:
- name: Smartstake Plans Pricing
  plan_count: 5
  slug: smartstake-app-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Smartstake API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: smartstake-app-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Smartstake Domain Security
  slug: smartstake-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartstake-app
tags:
- Odds API
- Arbitrage
- Promo Converter
- Fantasy
- Bet Tracker
- Smart Money
- Lineup Dropper
- Sports Betting Analytics
website: https://www.smartstake.app
---
