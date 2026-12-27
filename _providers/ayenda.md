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
- group: company
  title: ''
  type: Website
  url: https://ayenda.com
- group: agent
  href: https://artifacts.apis.io/ayenda/llms/ayenda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ayenda-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ayenda.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ayenda.com/politica-de-privacidad
- group: operate
  title: ''
  type: Support
  url: https://ayenda.com/contactanos
- group: auth
  href: https://artifacts.apis.io/ayenda/security/ayenda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ayenda-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ayenda/terms/ayenda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ayenda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ayenda/privacy/ayenda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ayenda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ayenda/eligibility/ayenda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ayenda-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ayenda/data-license/ayenda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ayenda-data-license.yml
created: '2026-07-17'
description: Ayenda is a hotel-technology platform operating across Colombia, Mexico, and Peru. It combines a property management system (PMS), a channel manager for distributing hotel inventory, and a booking engine; ayenda.com is its consumer reservations channel where travelers search, compare, and book budget hotels, hostels, and aparthotels by city, neighborhood, or landmark, with both traveler and corporate (Empresas) rates. Ayenda began as a budget hotel chain and since 2023 has focused on software, management, and distribution for independent hoteliers across Latin America. Backed by 500 Global.
image: https://ayenda-images.imgix.net/vghduwg1m1sob6npxpkhybkkarg6?ixlib=react-9.0.2&w=1000&h=800&auto=format&q=80&fit=clip
layout: provider
modified: '2026-07-18'
name: Ayenda
nav: Providers
network: true
overview: 'Ayenda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hotels, Travel, Hospitality, and Booking.


  Ayenda''s developer surface includes support and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/ayenda/ayenda-2026-07-25T202111.png
security:
- kind: domain-security
  name: Ayenda Domain Security
  slug: ayenda-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ayenda
tags:
- Company
- Hotels
- Travel
- Hospitality
- Booking
- Reservations
- PMS
- Channel Manager
- Latin America
website: https://ayenda.com
---
