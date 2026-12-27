---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.n0brains.com
  baseurl_source: declared
  description: 'n0brains API as documented publicly: 63 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: n0brains API
  slug: n0brains-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/n0brains-com/capabilities/n0brains-com-capability-edges.yml
  title: n0brains Business Capability Map
  type: CapabilityMap
  url: capabilities/n0brains-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/n0brains-com/plans/n0brains-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/n0brains-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/n0brains-com/rules/n0brains-com-rules.yml
  title: ''
  type: Spectral
  url: rules/n0brains-com-rules.yml
- group: design
  href: https://artifacts.apis.io/n0brains-com/json-ld/n0brains-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/n0brains-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/n0brains-com/vocabulary/n0brains-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/n0brains-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/n0brains-com/data-model/n0brains-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/n0brains-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/n0brains-com/cli/n0brains-com-cli.yml
  title: ''
  type: CLI
  url: cli/n0brains-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/n0brains-com/authentication/n0brains-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/n0brains-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/n0brains-com/conformance/n0brains-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/n0brains-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/n0brains-com/llms/n0brains-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/n0brains-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/n0brains-com/well-known/n0brains-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/n0brains-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/n0brains-com/hosts/n0brains-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/n0brains-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/n0brains-com/vendors/n0brains-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/n0brains-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://n0brains.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://n0brains.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://n0brains.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://n0brains.com/pricing
- group: start
  title: ''
  type: Login
  url: https://n0brains.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://n0brains.com/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://n0brains.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://n0brains.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://n0brains.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/n0brains-com/security/n0brains-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/n0brains-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://n0brains.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation site returns HTML shells and blocks direct OpenAPI fetches, providing no machine‑readable spec.
  evidence:
  - status: 404
    url: https://n0brains.com/docs/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: n0brains provides a pre‑trade conditions assessment platform that helps traders and agents evaluate crowding, event risk, liquidity, volatility, price levels and stop‑geometry before executing a trade. Users submit asset, side, entry, stop, target, leverage and horizon details and receive a structured read‑out of market conditions, with each verdict logged and compared against real price data. The service offers a free tier with limited requests and a paid tier with higher limits, real‑time REST, WebSocket and webhook APIs, and detailed analytical charts. All data is for informational purposes only and not financial advice.
image: https://n0brains.com/og-default.png
json_schemas:
- name: GetLevelsCoinResponse
  property_count: 6
  slug: n0brains-com-get-levels-coin-response
- name: GetNarrativeCoinResponse
  property_count: 11
  slug: n0brains-com-get-narrative-coin-response
- name: GetSignalsIdResponse
  property_count: 15
  slug: n0brains-com-get-signals-id-response
- name: GetTrustCoinResponse
  property_count: 15
  slug: n0brains-com-get-trust-coin-response
- name: PostWebhooksRequest
  property_count: 4
  slug: n0brains-com-post-webhooks-request
- name: PostWebhooksResponse
  property_count: 5
  slug: n0brains-com-post-webhooks-response
jsonld:
- class_count: 31
  name: N0Brains Com Context
  property_count: 96
  slug: n0brains-com-context
layout: provider
modified: '2026-11-19'
name: n0brains
nav: Providers
network: true
overview: 'n0brains is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Finance, Market Data, and Pre-Trade.


  The n0brains catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  n0brains'' developer surface includes CLI, authentication, pricing, documentation, changelog, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: n0brains Plans Pricing
  plan_count: 2
  slug: n0brains-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: n0brains API Rules
  rule_count: 49
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 7
  slug: n0brains-com-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 41.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.26
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: n0brains Authentication
  slug: n0brains-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: n0brains Domain Security
  slug: n0brains-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: n0brains-com
tags:
- Company
- Trading
- Finance
- Market Data
- Pre-Trade
- Analytics
website: https://n0brains.com/
---
