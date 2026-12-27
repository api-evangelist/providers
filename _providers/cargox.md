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
  href: https://artifacts.apis.io/cargox/security/cargox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cargox-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cargox/llms/cargox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cargox-llms.txt
- group: company
  title: ''
  type: Website
  url: https://cargox.com.br/
- group: company
  title: ''
  type: Blog
  url: https://cargox.com.br/blog/
- group: operate
  title: ''
  type: Support
  url: https://cargox.com.br/contato/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cargox.com.br/politica-de-privacidade
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cargoxbr
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/cargoxbr
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/cargoxbr/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/cargox-stock
- group: other
  href: https://artifacts.apis.io/cargox/privacy/cargox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cargox-privacy-policy.yml
created: '2026-08-02'
description: Cargo X (CargoX) is a Sao Paulo based Brazilian logistics technology and fintech company, founded in 2013, that operates one of Brazil's largest digital freight marketplaces - matching shippers (embarcadores) with carriers (transportadoras) and independent truck drivers. Beyond freight brokerage the platform provides dedicated freight desk operations, driver qualification and real-time cargo monitoring, automated issuance of Brazilian transport tax documents (CT-e and MDF-e), cargo insurance, receivables financing and working-capital credit for carriers, and green-freight / ESG programs that reduce empty return trips. The company reached unicorn status with a USD 200M Series F in October 2021 co-led by Tencent and SoftBank, with Valor Capital Group, Lightrock and Oikos participating.
image: https://cargox.com.br/favicon.ico
layout: provider
modified: '2026-08-02'
name: Cargo X
nav: Providers
network: true
overview: 'Cargo X is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Transportation, and Trucking.


  Cargo X''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cargox/cargox-2026-08-07T163021.png
security:
- kind: domain-security
  name: Cargo X Domain Security
  slug: cargox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cargox
tags:
- Company
- Logistics
- Freight
- Transportation
- Trucking
- Marketplace
- Fintech
- Supply Chain
- Brazil
website: https://cargox.com.br/
---
