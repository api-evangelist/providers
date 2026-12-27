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
  url: https://styleseat.com
- group: company
  title: ''
  type: Blog
  url: https://www.styleseat.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.styleseat.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.styleseat.com/privacy
- group: auth
  href: https://artifacts.apis.io/styleseat/security/styleseat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/styleseat-domain-security.yml
- group: other
  href: https://artifacts.apis.io/styleseat/privacy/styleseat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/styleseat-privacy-policy.yml
created: '2026-07-17'
description: StyleSeat is an online booking and business-management marketplace for beauty and grooming professionals — hair stylists, barbers, nail technicians, estheticians, and other independent service providers. Professionals use StyleSeat to publish a bookable profile, manage their calendar and appointments, accept online payments and deposits, reduce no-shows, and market their services, while clients discover local pros, browse portfolios and reviews, and book appointments online. Founded in 2011 and based in San Francisco, StyleSeat operates as a consumer-facing web and mobile platform. It currently exposes no public developer API or partner API program; this profile was surfaced as a venture-portfolio company and enriched by the API Evangelist pipeline with domain-security and public-property signals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/styleseat.png
layout: provider
modified: '2026-07-21'
name: Styleseat
nav: Providers
network: true
overview: 'Styleseat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Booking, Marketplace, and Appointments.


  Styleseat''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.82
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.8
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
screenshot: https://apis.io/screenshots/styleseat/styleseat-2026-09-02T161049.png
security:
- kind: domain-security
  name: Styleseat Domain Security
  slug: styleseat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: styleseat
tags:
- Company
- Beauty
- Booking
- Marketplace
- Appointments
- Scheduling
- Payments
- Small Business
website: https://styleseat.com
---
