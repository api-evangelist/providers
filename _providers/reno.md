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
  href: https://artifacts.apis.io/reno/security/reno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reno-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.renohome.ae
- group: company
  title: ''
  type: Blog
  url: https://www.renohome.ae/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.renohome.ae/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://api.whatsapp.com/send?phone=971508864836
- group: other
  href: https://artifacts.apis.io/reno/privacy/reno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reno-privacy-policy.yml
created: '2026-07-17'
description: Reno (Reno Home) is a Dubai, UAE based one-stop home renovation platform that connects homeowners and businesses with professional interior designers and vetted contractors, managing renovation projects end-to-end from design and contracting through quality inspections and completion. Its Reno mobile app lets clients track project progress, budgets, timelines and change requests in real time, and it offers a "Renovate Now, Pay Later" financing model with 3, 6 or 12 month installment plans. Reno is backed by 500 Global (500 Sanabil), Hub71 and other regional investors. It is a consumer-facing service and publishes no public developer API.
image: https://cdn.prod.website-files.com/675342b60f026169692a8a8d/6795353899275dc937b55a30_Webclip.svg
layout: provider
modified: '2026-07-20'
name: Reno
nav: Providers
network: true
overview: 'Reno is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Home Renovation, Interior Design, and Construction.


  Reno''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reno/reno-2026-09-02T153423.png
security:
- kind: domain-security
  name: Reno Domain Security
  slug: reno-domain-security
  summary_line: TLSv1.3 · HSTS
slug: reno
tags:
- Company
- Real Estate
- Home Renovation
- Interior Design
- Construction
- PropTech
- Buy Now Pay Later
- Fintech
- Mobile App
- Dubai
- United Arab Emirates
website: https://www.renohome.ae
---
