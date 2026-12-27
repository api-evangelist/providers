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
- group: auth
  href: https://artifacts.apis.io/edgefolio/security/edgefolio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgefolio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgefolio.com
- group: company
  title: ''
  type: Blog
  url: https://edgefolio.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edgefolio.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edgefolio.com/terms/
- group: start
  title: ''
  type: Login
  url: https://edgefolio.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Edgefolio
- group: other
  href: https://artifacts.apis.io/edgefolio/privacy/edgefolio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edgefolio-privacy-policy.yml
created: '2026-07-17'
description: 'Edgefolio is a London-based financial technology company providing a digital capital-raising and fund-marketing platform for the hedge fund industry. Its SaaS products connect hedge funds, prime brokers, and institutional investors: Edgefolio for Managers offers a secure data-room and CRM for fund managers to control their data, manage investor relationships, and collaborate; Edgefolio for Prime Brokers delivers capital introduction and consulting tooling for cap intro teams; and Edgefolio for Investors is a fund screening and research platform with integrated market data. Surfaced as a portfolio company of Seedcamp. As of this enrichment pass Edgefolio publishes no public API, developer portal, OpenAPI specification, or SDKs — the platform is delivered as a private B2B application accessed via demo and client login.'
image: https://edgefolio.com/wp-content/uploads/2025/10/hero-1.png
layout: provider
modified: '2026-07-19'
name: Edgefolio
nav: Providers
network: true
overview: 'Edgefolio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Hedge Funds, Capital Raising, and Fund Marketing.


  Edgefolio''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 12.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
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
screenshot: https://apis.io/screenshots/edgefolio/edgefolio-2026-07-25T212834.png
security:
- kind: domain-security
  name: Edgefolio Domain Security
  slug: edgefolio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edgefolio
tags:
- Company
- Fintech
- Hedge Funds
- Capital Raising
- Fund Marketing
- Investment Management
- Prime Brokerage
- Software-as-a-Service
website: https://edgefolio.com
---
