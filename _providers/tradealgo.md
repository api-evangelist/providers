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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TradeAlgo developer documentation and API reference.
  name: TradeAlgo API
  slug: tradealgo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tradealgo/llms/tradealgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradealgo-llms.txt
- group: other
  href: https://artifacts.apis.io/tradealgo/hosts/tradealgo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradealgo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradealgo/vendors/tradealgo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradealgo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tradealgo.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.tradealgo.com/trading-guides/glossary/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tradealgo.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://news.tradealgo.com/news
- group: auth
  href: https://artifacts.apis.io/tradealgo/security/tradealgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradealgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tradealgo.com
coverage:
  checked: '2026-12-18'
  detail: Docs are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found despite probing known hosts.
  evidence:
  - status: 0
    url: https://api.tradealgo.com/openapi.json
  - status: 200
    url: https://dashboard.tradealgo.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: TradeAlgo is a global data leader providing real‑time analytics, live trading rooms, and trade alerts to help retail investors gain an edge in the stock market. The platform aggregates market data, offers algorithmic insights, and delivers educational resources, aiming to simplify investing for users of all experience levels.
image: https://www.tradealgo.com/opengraph-image.png?opengraph-image.951279ec.png
layout: provider
modified: '2026-12-17'
name: TradeAlgo
nav: Providers
network: true
overview: 'TradeAlgo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Data, Trading, and Analytics.


  TradeAlgo''s developer surface includes support and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TradeAlgo Domain Security
  slug: tradealgo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradealgo
tags:
- Company
- Finance
- Data
- Trading
- Analytics
website: https://www.tradealgo.com
---
