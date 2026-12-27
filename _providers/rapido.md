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
  url: https://www.rapido.bike/Home
- group: company
  title: ''
  type: Blog
  url: https://www.rapido.bike/Blog?page=1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rapido.bike/Privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rapido.bike/CustomerTerms
- group: operate
  title: ''
  type: Support
  url: https://www.rapido.bike/Contact
- group: auth
  href: https://artifacts.apis.io/rapido/security/rapido-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapido-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rapido/terms/rapido-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rapido-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rapido/privacy/rapido-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rapido-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rapido/eligibility/rapido-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rapido-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rapido/ai-preferences/rapido-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rapido-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rapido/data-license/rapido-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rapido-data-license.yml
created: '2026-07-17'
description: Rapido is an Indian on-demand urban mobility platform that connects riders with independent driver-partners (called "Captains") for bike taxis, auto rickshaws, and cabs through its consumer and Captain mobile apps. Founded in Bengaluru and backed by Accel, Rapido operates across hundreds of Indian cities and has expanded into parcel delivery and corporate mobility. As of this enrichment pass Rapido exposes only a consumer-facing web and app surface — no public developer API, developer portal, SDK, or machine-readable specification was found. This profile captures the company identity, its published policy and content pages, and a domain-security probe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rapido.png
layout: provider
modified: '2026-07-20'
name: Rapido
nav: Providers
network: true
overview: 'Rapido is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Services, Mobility, Transportation, and Ride Hailing.


  Rapido''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/rapido/rapido-2026-09-02T152858.png
security:
- kind: domain-security
  name: Rapido Domain Security
  slug: rapido-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rapido
tags:
- Company
- Services
- Mobility
- Transportation
- Ride Hailing
- Bike Taxi
- Logistics
- India
website: https://www.rapido.bike/Home
---
