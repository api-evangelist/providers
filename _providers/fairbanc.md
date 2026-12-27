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
  href: https://artifacts.apis.io/fairbanc/security/fairbanc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairbanc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairbanc.app
- group: start
  title: ''
  type: GettingStarted
  url: https://fairbanc.app/get-started/
- group: operate
  title: ''
  type: Support
  url: https://api.whatsapp.com/send?phone=628113172222
- group: other
  title: ''
  type: ConsumerProtectionPolicy
  url: https://fairbanc.app/cpp/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/fairbanc
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/fairbancindonesia/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/fairbanctech
created: '2026-07-17'
description: Fairbanc (PT Fairbanc Technologies Indonesia) is a Jakarta-based digital finance platform that uses AI/ML-powered credit scoring to deliver embedded, revolving supply-chain financing and buy-now-pay-later "terms of payment" to micro, small, and medium enterprises (MSMEs) across Indonesia. Working with trusted financial institutions and distributor/supply-chain ecosystems, Fairbanc provides merchants with an instant digital facility limit and short-term working-capital liquidity at the point of purchase — with no formal loan application, smartphone, or app required — plus data intelligence and consulting that help distributors reduce bad-debt risk and grow transaction value. The company reports its terms-of-payment product drove roughly 35% distributor sales growth. This is a company profile in the API Evangelist network; Fairbanc publishes a consumer-facing marketing and onboarding site but no public developer/API program at this time.
image: https://fairbanc.app/wp-content/uploads/2021/11/1_s986xIGqhfsN8U-09_AdA-1024x254.png
layout: provider
modified: '2026-07-19'
name: Fairbanc
nav: Providers
network: true
overview: 'Fairbanc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Buy Now Pay Later.


  Fairbanc''s developer surface includes getting-started guide, support, and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.99
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 10.5
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 5.0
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
screenshot: https://apis.io/screenshots/fairbanc/fairbanc-2026-07-25T214153.png
security:
- kind: domain-security
  name: Fairbanc Domain Security
  slug: fairbanc-domain-security
  summary_line: DMARC
slug: fairbanc
tags:
- Company
- Financial Services
- Fintech
- Lending
- Buy Now Pay Later
- Embedded Finance
- Supply Chain Finance
- SME Financing
- Indonesia
website: https://fairbanc.app
---
