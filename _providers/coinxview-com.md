---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CoinXview Agentic Access
  operation_count: 6
  slug: coinxview-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://coinxview.com/api/v1
  baseurl_source: declared
  description: The Candles API from CoinXview, for candles.
  name: CoinXview Candles API
  slug: coinxview-com-candles-api
- baseURL: https://coinxview.com/api/v1
  baseurl_source: declared
  description: The Coins API from CoinXview, for coins.
  name: CoinXview Coins API
  slug: coinxview-com-coins-api
- baseURL: https://coinxview.com/api/v1
  baseurl_source: declared
  description: The Market API from CoinXview, for market.
  name: CoinXview Market API
  slug: coinxview-com-market-api
- baseURL: https://coinxview.com/api/v1
  baseurl_source: declared
  description: The Risk API from CoinXview, for risk.
  name: CoinXview Risk API
  slug: coinxview-com-risk-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/coinxview-com/capabilities/coinxview-com-capability-edges.yml
  title: CoinXview Business Capability Map
  type: CapabilityMap
  url: capabilities/coinxview-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coinxview-com/agentic-access/coinxview-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinxview-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/coinxview-com/rules/coinxview-com-rules.yml
  title: ''
  type: Spectral
  url: rules/coinxview-com-rules.yml
- group: design
  href: https://artifacts.apis.io/coinxview-com/json-ld/coinxview-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coinxview-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/coinxview-com/vocabulary/coinxview-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coinxview-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coinxview-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coinxview-com/data-model/coinxview-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinxview-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/coinxview-com/errors/coinxview-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinxview-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinxview-com/conformance/coinxview-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinxview-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coinxview-com/llms/coinxview-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinxview-com-llms.txt
- group: other
  href: https://artifacts.apis.io/coinxview-com/hosts/coinxview-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinxview-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coinxview-com/vendors/coinxview-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinxview-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://coinxview.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/coinxview-com/security/coinxview-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinxview-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coinxview.com
- group: docs
  title: ''
  type: Documentation
  url: https://coinxview.com/free-crypto-api
- group: start
  title: ''
  type: GettingStarted
  url: https://coinxview.com/free-crypto-api
coverage:
  checked: '2026-11-29'
  detail: OpenAPI spec was retrieved but not saved, so no machine-readable contract is present in the repo.
  evidence:
  - status: 200
    url: https://coinxview.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: CoinXview provides a free, keyless crypto price API delivering live JSON data for over 1,200 coins from 22 exchanges. The service offers real‑time prices, risk scores, market data, Fear & Greed index, and OHLC candles, all CORS‑enabled and limited to 60 requests per minute per IP. No sign‑up or API key is required, and the data can be used for personal or commercial projects as long as CoinXview is credited.
json_schemas:
- name: CoinDetail
  property_count: 25
  slug: coinxview-com-coin-detail
- name: Coin
  property_count: 18
  slug: coinxview-com-coin
- name: FearGreed
  property_count: 4
  slug: coinxview-com-fear-greed
- name: Global
  property_count: 7
  slug: coinxview-com-global
- name: Ohlc
  property_count: 4
  slug: coinxview-com-ohlc
- name: Risk
  property_count: 10
  slug: coinxview-com-risk
jsonld:
- class_count: 7
  name: Coinxview Com Context
  property_count: 39
  slug: coinxview-com-context
layout: provider
modified: '2026-11-29'
name: CoinXview
nav: Providers
network: true
overview: 'CoinXview publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Candles API, Coins API, Market API, and 1 more. Tagged areas include Company, Cryptocurrency, Market Data, and Free.


  The CoinXview catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CoinXview''s developer surface includes API reference, documentation, getting-started guide, and 14 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: CoinXview API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: coinxview-com-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.12
      facet: regulatory
      mean: 20.6
      score: 6.5
      weight: 0.15
    base: 34.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.68
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 34.2
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: CoinXview Domain Security
  slug: coinxview-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: coinxview-com
tags:
- Company
- Cryptocurrency
- Market Data
- Free
website: https://coinxview.com
---
