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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RapidTradeView Agentic Access
  operation_count: 28
  slug: rapidtradeview-trade-agentic-access
  summary_line: 28 operations
api_count: 1
apis:
- baseURL: https://api.rapidtradeview.trade
  baseurl_source: declared
  description: Earnings dates, fundamentals and report summaries
  name: RapidTradeView Earnings API
  slug: rapidtradeview-trade-earnings-api
- baseURL: https://api.rapidtradeview.trade
  baseurl_source: declared
  description: Daily picks and the public scoreboard
  name: RapidTradeView Picks API
  slug: rapidtradeview-trade-picks-api
- baseURL: https://api.rapidtradeview.trade
  baseurl_source: declared
  description: Resolve names to tickers
  name: RapidTradeView Search API
  slug: rapidtradeview-trade-search-api
- baseURL: https://api.rapidtradeview.trade
  baseurl_source: declared
  description: Congress and insider trades
  name: RapidTradeView Smart Money API
  slug: rapidtradeview-trade-smart-money-api
- baseURL: https://api.rapidtradeview.trade
  baseurl_source: declared
  description: Per-ticker research tiles
  name: RapidTradeView Ticker API
  slug: rapidtradeview-trade-ticker-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/rapidtradeview-trade/capabilities/rapidtradeview-trade-capability-edges.yml
  title: RapidTradeView Business Capability Map
  type: CapabilityMap
  url: capabilities/rapidtradeview-trade-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rapidtradeview-trade/agentic-access/rapidtradeview-trade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rapidtradeview-trade-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rapidtradeview-trade/rules/rapidtradeview-trade-rules.yml
  title: ''
  type: Spectral
  url: rules/rapidtradeview-trade-rules.yml
- group: design
  href: https://artifacts.apis.io/rapidtradeview-trade/json-ld/rapidtradeview-trade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rapidtradeview-trade-context.jsonld
- group: design
  href: https://artifacts.apis.io/rapidtradeview-trade/vocabulary/rapidtradeview-trade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rapidtradeview-trade-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rapidtradeview-trade/data-model/rapidtradeview-trade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rapidtradeview-trade-data-model.yml
- group: design
  href: https://artifacts.apis.io/rapidtradeview-trade/errors/rapidtradeview-trade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rapidtradeview-trade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rapidtradeview-trade/conformance/rapidtradeview-trade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rapidtradeview-trade-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rapidtradeview-trade/llms/rapidtradeview-trade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rapidtradeview-trade-llms.txt
- group: agent
  href: https://artifacts.apis.io/rapidtradeview-trade/well-known/rapidtradeview-trade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rapidtradeview-trade-well-known.yml
- group: other
  href: https://artifacts.apis.io/rapidtradeview-trade/hosts/rapidtradeview-trade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rapidtradeview-trade-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.rapidtradeview.trade/press
- group: auth
  href: https://artifacts.apis.io/rapidtradeview-trade/security/rapidtradeview-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapidtradeview-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rapidtradeview.trade/
- group: company
  title: ''
  type: Blog
  url: https://www.rapidtradeview.trade/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rapidtradeview.trade/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rapidtradeview.trade/
created: '2026-11-22'
description: RapidTradeView is an educational research tool providing insider and congressional trade data, earnings reports, and daily stock picks. It aggregates market data, smart money insights, and Reddit buzz to help users track performance against benchmarks. Operated by Asaf Berreby, the platform offers free access to stock and ETF research, smart‑money dashboards, and customizable market maps.
image: https://www.rapidtradeview.trade/opengraph-image?57a5bbc0d9abc37e
json_schemas:
- name: EarningsWeek
  property_count: 8
  slug: rapidtradeview-trade-earnings-week
jsonld:
- class_count: 3
  name: Rapidtradeview Trade Context
  property_count: 22
  slug: rapidtradeview-trade-context
layout: provider
modified: '2026-11-22'
name: RapidTradeView
nav: Providers
network: true
overview: 'RapidTradeView publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Earnings API, Picks API, Search API, and 2 more. Tagged areas include Finance, Stock Market, Insider Trading, Data Analytics, and Education.


  The RapidTradeView catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RapidTradeView''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: RapidTradeView API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: rapidtradeview-trade-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 18.4
      score: 17.6
      weight: 0.15
    base: 32.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: RapidTradeView Domain Security
  slug: rapidtradeview-trade-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rapidtradeview-trade
tags:
- Finance
- Stock Market
- Insider Trading
- Data Analytics
- Education
website: https://www.rapidtradeview.trade/
---
