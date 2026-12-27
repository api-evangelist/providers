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
  href: https://artifacts.apis.io/mazamaenergy/security/mazamaenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mazamaenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mazamaenergy.com/
- group: company
  title: ''
  type: Blog
  url: https://mazamaenergy.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://mazamaenergy.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mazamaenergy.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mazamaenergy.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mazama-energy/
- group: commercial
  href: https://artifacts.apis.io/mazamaenergy/terms/mazamaenergy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mazamaenergy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mazamaenergy/privacy/mazamaenergy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mazamaenergy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mazamaenergy/eligibility/mazamaenergy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mazamaenergy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mazamaenergy/ai-preferences/mazamaenergy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mazamaenergy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mazamaenergy/data-license/mazamaenergy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mazamaenergy-data-license.yml
created: '2026-07-17'
description: Mazama Energy is a geothermal energy company reinventing power generation with enhanced geothermal systems (EGS) that tap superhot rock to deliver universal, scalable, clean, and affordable electricity. Its Thermal Lattice sequential-stimulation technology improves connectivity between injectors and producers in super hot reservoirs (SHR). The company is developing the Newberry project in Oregon and runs the Mazama EMPOWER program, and is backed by Khosla Ventures. Headquartered in Frisco, Texas.
image: https://mazamaenergy.com/wp-content/uploads/2024/05/Mazama-Feature-Image.png
layout: provider
modified: '2026-07-20'
name: Mazama Energy
nav: Providers
network: true
overview: 'Mazama Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Geothermal, Clean Energy, and Renewable Energy.


  Mazama Energy''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 9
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mazamaenergy/mazamaenergy-2026-08-07T172143.png
security:
- kind: domain-security
  name: Mazama Energy Domain Security
  slug: mazamaenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mazamaenergy
tags:
- Company
- Energy
- Geothermal
- Clean Energy
- Renewable Energy
- Enhanced Geothermal Systems
- Power Generation
- Climate Tech
website: https://mazamaenergy.com/
---
