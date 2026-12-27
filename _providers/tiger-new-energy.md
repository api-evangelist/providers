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
  url: https://tigernewenergy.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tigernewenergy.com/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tigernewenergy.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://tigernewenergy.com/Faqs
- group: company
  title: ''
  type: Blog
  url: https://tigernewenergy.com/media
- group: auth
  href: https://artifacts.apis.io/tiger-new-energy/security/tiger-new-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiger-new-energy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tiger-new-energy/well-known/tiger-new-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiger-new-energy-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/tiger-new-energy/terms/tiger-new-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tiger-new-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tiger-new-energy/privacy/tiger-new-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tiger-new-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tiger-new-energy/eligibility/tiger-new-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tiger-new-energy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tiger-new-energy/data-license/tiger-new-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tiger-new-energy-data-license.yml
created: '2026-07-17'
description: Tiger New Energy is a Bangladesh-based clean-energy company building a battery-swapping network for electric vehicles, primarily electric rickshaws and motorcycles. Drivers swap depleted lithium batteries for fully charged ones at Tiger swapping stations in seconds instead of waiting to recharge, and a "battery passport" tracks each pack's health and lifecycle. The company operates consumer and partner mobile apps (Tiger Driver, Tiger Partner, Tiger Dealer) on iOS and Android. Tiger New Energy is a portfolio company of 500 Global. As of this enrichment pass the company exposes no public developer portal, API documentation, SDKs, or machine-readable specifications; its mobile apps are backed by private, undocumented services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tiger-new-energy.png
layout: provider
modified: '2026-07-21'
name: Tiger New Energy
nav: Providers
network: true
overview: 'Tiger New Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electric Vehicles, Battery Swapping, and Clean Energy.


  Tiger New Energy''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bangladesh
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tiger-new-energy/tiger-new-energy-2026-09-02T163736.png
security:
- kind: domain-security
  name: Tiger New Energy Domain Security
  slug: tiger-new-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tiger-new-energy
tags:
- Company
- Energy
- Electric Vehicles
- Battery Swapping
- Clean Energy
- Mobility
- Bangladesh
- Sustainability
website: https://tigernewenergy.com
---
