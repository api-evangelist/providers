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
  href: https://artifacts.apis.io/ayannah/security/ayannah-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ayannah-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ayannah.com
- group: company
  title: ''
  type: Blog
  url: https://www.ayannah.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ayannah.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/ayannah/privacy/ayannah-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ayannah-privacy-policy.yml
created: '2026-07-17'
description: Ayannah (Ayannah Information Systems, Inc.) is a Philippines-based fintech company providing digital finance and digital commerce services to the emerging middle class across emerging markets, many of whom are migrants and/or unbanked. It operates a market-proven stack of digital financial services spanning payments, commerce, and analytics, reporting 10K+ touchpoints and 50M+ transactions processed. Marquee products include Sendah Direct (a B2B SaaS payment platform for retailers offering mobile top-ups, game credits, and domestic remittance, adopted in 7,000+ outlets), Sendah Remit (bank-grade interoperable international and domestic remittance), Sendah (a B2C gift-remittance service for Overseas Filipinos), and Asira (Indonesian B2B2C/B2C lending, insurance, and investment apps). Ayannah is backed by 500 Global. This profile is maintained by the API Evangelist network; the company publishes a corporate marketing site but no public developer portal, API documentation, or machine-readable
  API specification at this time.
image: http://static1.squarespace.com/static/6215e70ea9ae1c443f61a2b5/t/6231558f6897d337f4bce90f/1647400403278/dan-freeman-G4E6PcOt4Ps-unsplash.jpg?format=1500w
layout: provider
modified: '2026-07-18'
name: Ayannah
nav: Providers
network: true
overview: 'Ayannah is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Remittances, and Digital Commerce.


  Ayannah''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.88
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ayannah/ayannah-2026-07-25T202107.png
security:
- kind: domain-security
  name: Ayannah Domain Security
  slug: ayannah-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ayannah
tags:
- Company
- Fintech
- Payments
- Remittances
- Digital Commerce
- Emerging Markets
- Philippines
- Financial Services
website: https://ayannah.com
---
