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
  href: https://artifacts.apis.io/homegp/security/homegp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homegp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homegp.asia
- group: commercial
  title: ''
  type: Pricing
  url: https://www.homegp.asia/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.homegp.asia/contact
created: '2026-07-17'
description: HomeGP is a Malaysian on-demand house-call healthcare platform, founded in 2015 and headquartered in Kuala Lumpur, that connects patients with a network of over 300 vetted healthcare practitioners who visit them at home. Services include general practitioner consultations, homecare nursing, licensed physiotherapy, blood and urine testing, medical concierge, wound dressing, and private and live-in caregivers. Bookings are placed through WhatsApp with confirmation typically within ten minutes, operating Monday to Saturday 8am-10pm. HomeGP positions itself as a marketplace connecting individuals to independent professionals rather than a healthcare provider itself, and is backed by 500 Global (500 Southeast Asia), 8capita, and IncuVest.
image: https://static1.squarespace.com/static/604b38302ff4d4040b3e5bdd/t/604b3cf4d64df043c18120b8/1615543543456/Logo-198x30.png?format=1500w
layout: provider
modified: '2026-07-19'
name: HomeGP
nav: Providers
network: true
overview: 'HomeGP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, House Calls, and Nursing.


  HomeGP''s developer surface includes pricing, support, and 2 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.92
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homegp/homegp-2026-07-25T221341.png
security:
- kind: domain-security
  name: HomeGP Domain Security
  slug: homegp-domain-security
  summary_line: TLSv1.3 · HSTS
slug: homegp
tags:
- Company
- Healthcare
- Home Care
- House Calls
- Nursing
- Physiotherapy
- Caregivers
- Telehealth
- Malaysia
- Marketplace
website: https://homegp.asia
---
