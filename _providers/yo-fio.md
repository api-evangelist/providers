---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/yo-fio/security/yo-fio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yo-fio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yofio.co
- group: company
  title: ''
  type: Blog
  url: https://blog.yofio.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mx.yofio.app/aviso-de-privacidad
- group: start
  title: ''
  type: SignUp
  url: https://prod.registration-lp.web.yofio.app/home
- group: other
  href: https://artifacts.apis.io/yo-fio/privacy/yo-fio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yo-fio-privacy-policy.yml
created: '2026-07-17'
description: YoFio is a Mexican fintech founded in 2019 that provides working-capital credit to micro and small businesses, particularly neighborhood corner stores (tienditas). Through a mobile app and web platform it offers revolving credit lines of 7,000 to 200,000 Mexican pesos with up to 14 days of interest-free financing so merchants can restock inventory and pay suppliers. YoFio uses AI-powered machine-vision technology to assess creditworthiness from photos and videos of a store and its inventory, cutting the evaluation process to roughly 15 minutes. It is backed by 500 Global and Oikocredit, and serves thousands of businesses across the Valley of Mexico, Puebla, and Guadalajara. YoFio publishes no public API or developer platform; this profile captures its identity and public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yo-fio.png
layout: provider
modified: '2026-07-21'
name: Yo Fio
nav: Providers
network: true
overview: 'Yo Fio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Credit, and SME Finance.


  Yo Fio''s developer surface includes engineering blog, signup flow, and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.08
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 1.2
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yo Fio Domain Security
  slug: yo-fio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: yo-fio
tags:
- Company
- Fintech
- Lending
- Credit
- SME Finance
- Financial Inclusion
- Microfinance
- Mexico
website: https://yofio.co
---
