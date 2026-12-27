---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Bitso Agentic Access
  operation_count: 12
  slug: bitso-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- description: Real-time streaming channels for trades, order-book diffs, and full order-book snapshots. Used by trading clients and market-data consumers that need sub-second updates.
  name: Bitso WebSocket API
  slug: websocket
- description: Cross-border disbursement and collection API powered by stablecoin and LATAM rails. Lets businesses fund into Bitso, convert between assets and fiat, and pay out to destination accounts across support
  name: Bitso Payouts and Pay-Ins API
  slug: payouts-funding
- description: Juno is Bitso's programmable-money platform for Mexican peso (MXN) rails and stablecoin operations. The API supports account creation, SPEI funding, MXNB stablecoin mint / redeem and on-chain transfer
  name: Juno API
  slug: juno
- baseURL: https://api.bitso.com/v3
  baseurl_source: declared
  description: Authenticated account and trading endpoints.
  name: Bitso Private API
  slug: bitso-private-api
- baseURL: https://api.bitso.com/v3
  baseurl_source: declared
  conformant_ops: 2
  description: Public market data endpoints. No authentication required.
  name: Bitso Public API
  slug: bitso-public-api
artifact_total: 17
asyncapis:
- description: Bitso's public real-time WebSocket feed for the Bitso cryptocurrency exchange. Clients connect to a single endpoint and subscribe to one or more channels per order book (e.g. btc_mxn). Three public ch
  name: Bitso WebSocket API
  slug: bitso-asyncapi
collections:
- collection_type: open
  name: Bitso Trading Private API
  slug: open-bitso-private-api
- collection_type: open
  name: Bitso Trading Private Public API
  slug: open-bitso-public-api
- collection_type: open
  name: Bitso Trading API
  slug: open-bitso
common:
- group: other
  href: https://artifacts.apis.io/bitso/capabilities/bitso-capability-edges.yml
  title: Bitso Business Capability Map
  type: CapabilityMap
  url: capabilities/bitso-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/bitso/plans/bitso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitso-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bitso/rate-limits/bitso-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitso-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitso/finops/bitso-finops.yml
  title: ''
  type: FinOps
  url: finops/bitso-finops.yml
- group: agent
  href: https://artifacts.apis.io/bitso/agentic-access/bitso-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitso-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bitso/security/bitso-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bitso-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bitso/security/bitso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitso-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bitso/authentication/bitso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitso-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bitso.com/
- group: other
  title: ''
  type: Business
  url: https://bitso.com/business
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitso.com/
- group: docs
  title: ''
  type: OpenAPI Index
  url: https://docs.bitso.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitso
- group: build
  title: ''
  type: GitHub
  url: https://github.com/bitso
- group: operate
  title: ''
  type: Status
  url: https://status.bitso.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.bitso.com/
- group: other
  href: https://artifacts.apis.io/bitso/compliance/bitso-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bitso-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bitso.com/.well-known/agent-skills/index.json
created: '2026-05-23'
description: Bitso is one of Latin America's largest cryptocurrency exchanges and stablecoin-rail providers, serving Mexico, Argentina, Brazil, Colombia, and other LATAM markets. Bitso exposes a public REST trading API and a WebSocket feed at bitso.com/api/v3 for market data, order management, conversions, OTC / RFQ, and account operations; a Payouts & Pay-Ins API for cross-border crypto and fiat disbursements; and the Juno API for Mexican peso (MXN) rails and stablecoin programmable money. API and OpenAPI references are catalogued at docs.bitso.com.
finops:
- has_sources: false
  method: generated
  name: Bitso Finops
  primary_unit: ''
  service_category: API
  slug: bitso-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitso.png
layout: provider
modified: '2026-05-23'
name: Bitso
nav: Providers
network: true
overview: 'Bitso publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including WebSocket API, Private API, Public API, and 2 more. Tagged areas include Cryptocurrency, Exchange, Trading, Stablecoins, and Payouts.


  The Bitso catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bitso''s developer surface includes authentication, documentation, GitHub presence, status page, engineering blog, and 13 more developer resources.'
plans:
- name: Bitso Plans Pricing
  plan_count: 1
  slug: bitso-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Bitso Rate Limits
  slug: bitso-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Bitso — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: bitso-asyncapi-spectral-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.6
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.8
    catalog_earned_first_party: 0.0
    catalog_gap: 73.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 11.4
    contract_quality: 51.2
    developer_ergonomics: 29.5
    discoverability: 60.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitso/bitso-2026-06-20T173323.png
security:
- kind: authentication
  name: Bitso Authentication
  slug: bitso-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bitso Domain Security
  slug: bitso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bitso Trust Center
  slug: bitso-trust-center
  summary_line: ISO 27001
slug: bitso
tags:
- Cryptocurrency
- Exchange
- Trading
- Stablecoins
- Payouts
- Cross-Border
- Latin America
- Mexico
- Fintech
- Real-Time
website: https://bitso.com/
---
