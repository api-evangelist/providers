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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://ledgifi.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.ledgifi.com
- group: operate
  title: ''
  type: Support
  url: https://docs.ledgifi.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ledgifi.com/category/5-primeros-pasos
- group: company
  title: ''
  type: Blog
  url: https://blog.ledgifi.com
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.ledgifi.com/rss
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ledgifi.com/
- group: design
  href: https://artifacts.apis.io/ledgifi/lifecycle/ledgifi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ledgifi-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ledgifi/llms/ledgifi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledgifi-llms.txt
- group: other
  href: https://artifacts.apis.io/ledgifi/well-known/ledgifi-learn-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/ledgifi-learn-robots.txt
- group: auth
  href: https://artifacts.apis.io/ledgifi/security/ledgifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledgifi-domain-security.yml
created: '2026-07-17'
description: LedgiFi (formerly Krypto Ledgers) is a Latin American cryptocurrency tax and portfolio-tracking platform founded in 2020 and headquartered in Antofagasta, Chile. The product syncs a user's transaction history from exchanges and wallets — Binance, Coinbase, Kraken and MetaMask among them — normalizes it across more than 25,000 assets, and computes realized capital gains using the valuation methods and monetary-correction adjustments each jurisdiction requires, so investors can file a compliant return. Its Chilean profile applies the SII's specific rules (IPC indexation and dollar-variation adjustments, Impuesto de Primera Categoría and Impuesto Global Complementario), and the platform has since expanded to Mexico, Spain, Colombia and Argentina. Alongside tax reporting it offers a portfolio view spanning crypto, stocks and ETFs, with per-asset performance and allocation. LedgiFi is a 500 Global (500 LatAm B18) portfolio company. It runs a monitored production API at api.ledgifi.com
  that backs its own web and mobile apps, but publishes no developer portal, no API specification and no self-service API program.
image: https://d33v4339jhl8k0.cloudfront.net/docs/assets/5f9c14e8cff47e00160b521c/images/67070a6744628317ef9050a6/apple-icon.png
layout: provider
modified: '2026-07-19'
name: LedgiFi
nav: Providers
network: true
overview: 'LedgiFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Tax, Portfolio Management, and Financial Services.


  LedgiFi''s developer surface includes documentation, support, getting-started guide, engineering blog, and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ledgifi/ledgifi-2026-07-25T224819.png
security:
- kind: domain-security
  name: LedgiFi Domain Security
  slug: ledgifi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ledgifi
tags:
- Company
- Cryptocurrency
- Tax
- Portfolio Management
- Financial Services
- Accounting
- Compliance
- Latin America
- Fintech
website: https://ledgifi.com
---
