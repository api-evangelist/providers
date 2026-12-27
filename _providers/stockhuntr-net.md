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
- description: AI‑powered SEC filing data platform offering plain‑language answers, risk scores, and alerts.
  name: StockHuntr API
  slug: stockhuntr-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/stockhuntr-net/llms/stockhuntr-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stockhuntr-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/stockhuntr-net/well-known/stockhuntr-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stockhuntr-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/stockhuntr-net/hosts/stockhuntr-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stockhuntr-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/stockhuntr-net/vendors/stockhuntr-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stockhuntr-net-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.stockhuntr.net/news
- group: other
  title: ''
  type: Leadership
  url: https://www.stockhuntr.net/company/TEAM
- group: auth
  href: https://artifacts.apis.io/stockhuntr-net/security/stockhuntr-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockhuntr-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stockhuntr.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stockhuntr.net/
- group: docs
  title: ''
  type: APIReference
  url: https://www.stockhuntr.net/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stockhuntr.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stockhuntr.net/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.stockhuntr.net/faq
coverage:
  checked: '2026-11-26'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found despite probing documented MCP endpoint.
  evidence:
  - status: 406
    url: https://www.stockhuntr.net/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: StockHuntr provides an AI‑powered platform that reads and interprets SEC filings, delivering plain‑language answers, risk scores, and insights across over 800 U.S. public companies. Users can query 10‑K, 10‑Q, 8‑K documents, explore sector‑specific data, and receive real‑time alerts. The service is free, built by founder Kylie McKinley and backed by Great Falls Ventures, and aims to democratize financial analysis for investors and analysts.
image: https://www.stockhuntr.net/opengraph-image?5c989acae861c16e
layout: provider
modified: '2026-11-26'
name: StockHuntr
nav: Providers
network: true
overview: 'StockHuntr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, SEC, and Data Analytics.


  StockHuntr''s developer surface includes documentation, API reference, support, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 20.6
      score: 8.5
      weight: 0.15
    base: 13.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StockHuntr Domain Security
  slug: stockhuntr-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stockhuntr-net
tags:
- Finance
- Artificial Intelligence
- SEC
- Data Analytics
website: https://stockhuntr.net/
---
