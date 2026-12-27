---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The trading, market data and post-trade interfaces A5X exposes to exchange participants — order entry and drop copy over FIX, a binary market data feed, and post-trade capture, allocation, positioning
  name: A5X Technical Interfaces
  slug: a5x-technical-interfaces
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/a5x/security/a5x-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a5x-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a5x.com.br/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal-tecnico.a5x.com.br/login
- group: company
  title: ''
  type: Blog
  url: https://a5x.com.br/en/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://a5x.com.br/en/feed/
- group: operate
  title: ''
  type: Support
  url: https://a5x.com.br/en/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://a5x.com.br/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a5x.com.br/en/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/a5x
- group: agent
  href: https://artifacts.apis.io/a5x/llms/a5x-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a5x-llms.txt
- group: commercial
  href: https://artifacts.apis.io/a5x/plans/a5x-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a5x-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/a5x/rate-limits/a5x-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/a5x-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/a5x/lifecycle/a5x-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/a5x-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/a5x/conformance/a5x-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a5x-conformance.yml
coverage:
  checked: '2026-09-05'
  detail: Every A5X technical specification — FIX and binary order entry, market data, drop copy, and the post-trade message catalogs — sits inside the Portal Tecnico wiki at portal-tecnico.a5x.com.br, which returns HTTP 403 to every anonymous request for a document path while the public /docs/ archive on the marketing site holds only three billing pages whose bodies are placeholder text.
  evidence:
  - status: 403
    url: https://portal-tecnico.a5x.com.br/docs
  - status: 403
    url: https://portaldev.a5x.com.br/openapi.json
  - status: 200
    url: https://a5x.com.br/docs/documentacao-sobre-faturamento/
  - status: 404
    url: https://a5x.com.br/.well-known/security.txt
  reason: partner-login
  state: gated
created: '2026-09-05'
description: A5X S.A. is a next-generation derivatives and futures exchange and clearing house being built for the Brazilian market, founded in 2023 in Sao Paulo by former XP executives Carlos Ferreira Filho and Karel Luketic together with Nilson Monteiro (Ideal) and Julian Chediak. It is an asset-light, technology-first venue running on London Stock Exchange Group trading, clearing and market surveillance technology, and it has raised R$385 million (about USD 72.6 million) from investors including IMC Trading, Jump Trading Group, Optiver, XTX Markets and ABN AMRO Clearing. Its listed, financially settled contract set covers stock index futures and options (local and offshore), single stock futures and options, currency futures and options, local interest rate futures and options, and cryptocurrency futures, with European-style options exercised automatically at expiry. For integrators, A5X publishes a technical developer portal covering connectivity (site-to-site VPN, LAN-to-LAN, cross
  connect at Equinix SP3, AWS Direct Connect), order entry, market data, drop copy and post-trade settlement, allocation, positioning and risk interfaces over FIX and binary protocols. The portal requires a login, so those specifications are not publicly readable.
image: https://a5x.com.br/wp-content/uploads/2025/07/A5X-Logo-Vetorizado-Azul-1.png
layout: provider
modified: '2026-09-05'
name: A5X
nav: Providers
network: true
overview: 'A5X is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Capital Markets, Stock Exchange, and Derivatives.


  A5X''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: A5X Plans Pricing
  plan_count: 0
  slug: a5x-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: A5X Rate Limits
  slug: a5x-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.61
      facet: regulatory
      mean: 20.6
      score: 24.7
      weight: 0.15
    base: 17.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.75
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 17.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/a5x/a5x-2026-10-11T092337.png
security:
- kind: domain-security
  name: A5X Domain Security
  slug: a5x-domain-security
  summary_line: TLSv1.3 · DMARC
slug: a5x
tags:
- Company
- Financial Services
- Capital Markets
- Stock Exchange
- Derivatives
- Futures
- Trading
- Market Data
- Clearing
- FIX Protocol
- Brazil
website: https://a5x.com.br/en/
---
