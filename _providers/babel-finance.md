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
  href: https://artifacts.apis.io/babel-finance/security/babel-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/babel-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://babel.finance
created: '2026-07-17'
description: Babel Finance was a Hong Kong-based crypto financial services provider offering crypto asset lending and borrowing, asset management, brokerage and derivatives trading, and mining-related financing to institutional and high-net-worth clients. It reached a USD 2B valuation on an USD 80M Series B in May 2022 with backing that included Multicoin Capital, then froze customer redemptions and withdrawals weeks later in June 2022 amid the Three Arrows Capital and Celsius contagion. The company disclosed roughly USD 766M in losses, pursued a Singapore court moratorium and a scheme of arrangement, and floated a crypto-backed stablecoin to repay creditors. As of this enrichment pass the company is listed as permanently closed and its primary domain babel.finance no longer resolves (no NS delegation), so there is no live developer portal, documentation, or API surface to catalog. This profile is retained as a historical record of a defunct crypto-lending provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/babel-finance.png
layout: provider
modified: '2026-07-20'
name: Babel Finance
nav: Providers
network: true
overview: Babel Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Cryptocurrency, Lending, and Financial Services.
random_paper: 31
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/babel-finance/babel-finance-2026-10-11T101347.png
security:
- kind: domain-security
  name: Babel Finance Domain Security
  slug: babel-finance-domain-security
  summary_line: TLSv1.3
slug: babel-finance
tags:
- Company
- Web3
- Cryptocurrency
- Lending
- Financial Services
- Digital Assets
- Institutional Trading
- Defunct
website: https://babel.finance
---
