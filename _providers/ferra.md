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
  url: https://ferra.club
- group: company
  title: ''
  type: Blog
  url: https://ferra.club/blog
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/in/app/ferra-club/id6749311396
- group: operate
  title: ''
  type: Support
  url: mailto:hello@ferra.club
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ferra.club/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ferra.club/terms
- group: auth
  href: https://artifacts.apis.io/ferra/security/ferra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ferra-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ferra/terms/ferra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ferra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ferra/privacy/ferra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ferra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ferra/eligibility/ferra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ferra-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ferra/data-license/ferra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ferra-data-license.yml
created: '2026-07-17'
description: Ferra is a smart home strength-training system for adults aged 50 and over, built by Aroleap Fitness Private Limited in Bengaluru, India. It pairs a compact wall-mounted adaptive-resistance machine with a mobile app that queues a short guided daily workout of seven functional movements, adapts the weight in real time, tracks progress, and lets users share achievements with family. The service is sold as a no-lock-in monthly subscription (Individual, Duo, and Family tiers) billed through UPI auto-debit. Ferra is a consumer product with no public developer platform or API; this profile captures its identity and public web properties for the API Evangelist network. Backed by Prosus Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ferra.png
layout: provider
modified: '2026-07-19'
name: Ferra
nav: Providers
network: true
overview: 'Ferra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fitness, Health, and Wellness.


  Ferra''s developer surface includes engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ferra/ferra-2026-07-25T214345.png
security:
- kind: domain-security
  name: Ferra Domain Security
  slug: ferra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ferra
tags:
- Company
- Consumer
- Fitness
- Health
- Wellness
- Strength Training
- Connected Hardware
- Subscription
- Aging
- India
website: https://ferra.club
---
