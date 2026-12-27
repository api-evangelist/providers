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
- group: company
  title: ''
  type: Website
  url: https://pelikan-mobility.com
- group: company
  title: ''
  type: About
  url: https://pelikan-mobility.com/a-propos
- group: operate
  title: ''
  type: Contact
  url: https://pelikan-mobility.com/nous-contacter
- group: company
  title: ''
  type: Careers
  url: https://www.welcometothejungle.com/fr/companies/pelikan-mobility-1
- group: company
  title: ''
  type: Blog
  url: https://pelikan-mobility.com/ressources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pelikan-mobility.com/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pelikan-mobility.com/mentions-legales
- group: auth
  href: https://artifacts.apis.io/pelikan-mobility/security/pelikan-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pelikan-mobility-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pelikan-mobility/terms/pelikan-mobility-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pelikan-mobility-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pelikan-mobility/privacy/pelikan-mobility-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pelikan-mobility-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/pelikan-mobility/data-license/pelikan-mobility-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pelikan-mobility-data-license.yml
created: '2026-07-17'
description: 'Pelikan Mobility is a Paris-based smart-leasing and fleet-management company for electric commercial vehicles, founded in late 2022 by David Salfati and Vincent Schachter. It operates two products: Pelikan Lease, a very-long-term leasing offer (up to 10 years / 300,000 km) for electric utility vans that targets a 20% lower total cost of ownership, and Pelikan FleetPilot, a SaaS platform using digital twins, optimization algorithms and generative AI to plan fleet renewal, electrification and vehicle redeployment across large B2B fleets in utilities, maintenance, construction and logistics. The company is backed by Seedcamp, Frst and PaleBlueDot Ventures. It publishes a marketing and resources website but exposes no public API or developer surface at this time; this profile records its identity and web-domain security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pelikan-mobility.png
layout: provider
modified: '2026-07-20'
name: Pelikan Mobility
nav: Providers
network: true
overview: 'Pelikan Mobility is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Electric Vehicles, Fleet Management, and Leasing.


  Pelikan Mobility''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pelikan-mobility/pelikan-mobility-2026-09-02T150946.png
security:
- kind: domain-security
  name: Pelikan Mobility Domain Security
  slug: pelikan-mobility-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pelikan-mobility
tags:
- Company
- Mobility
- Electric Vehicles
- Fleet Management
- Leasing
- Sustainability
website: https://pelikan-mobility.com
---
