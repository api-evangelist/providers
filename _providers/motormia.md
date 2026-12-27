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
  href: https://artifacts.apis.io/motormia/security/motormia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motormia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.motormia.co
- group: company
  title: ''
  type: Blog
  url: https://www.motormia.co/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/6700750b91b503fe8622a511/6700750b91b503fe8622a655_PRIVACY%20POLICY.pdf
- group: other
  title: ''
  type: Store
  url: https://store.motormia.co
- group: other
  href: https://artifacts.apis.io/motormia/privacy/motormia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/motormia-privacy-policy.yml
created: '2026-07-17'
description: MotorMia is an AI-powered automotive platform for car enthusiasts, built around Mia, an AI modding partner, build advisor, and performance analyst. Users add their vehicles, set build and performance goals, and Mia returns personalized upgrade recommendations across engine, transmission, brakes, suspension, cooling, and exhaust systems, tuned to the user's level of mechanical experience. The platform is backed by a proprietary automotive intelligence dataset combining over 5 million aftermarket parts, more than 50 million fitment records, and real-world enthusiast build behavior from 1M+ community projects, and ships as iOS and Android mobile apps plus a web store. Founded in 2023 and headquartered in Scottsdale, Arizona, MotorMia raised $8M led by investors including Lerer Hippeau and Seedcamp. As of this profile MotorMia is a consumer mobile product and publishes no public developer API, documentation, or specification surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/motormia.png
layout: provider
modified: '2026-07-20'
name: MotorMia
nav: Providers
network: true
overview: 'MotorMia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Aftermarket, Car Modification, and Artificial Intelligence.


  MotorMia''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.57
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motormia/motormia-2026-08-07T184334.png
security:
- kind: domain-security
  name: MotorMia Domain Security
  slug: motormia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: motormia
tags:
- Company
- Automotive
- Aftermarket
- Car Modification
- Artificial Intelligence
- Vehicle Tuning
- Parts Fitment
- Mobile App
- Consumer
website: https://www.motormia.co
---
