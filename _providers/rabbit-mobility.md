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
  href: https://artifacts.apis.io/rabbit-mobility/security/rabbit-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rabbit-mobility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rabbit-app.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rabbit-app.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rabbit-app.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://rabbit-app.com/#contact
- group: company
  title: ''
  type: Blog
  url: https://rabbit-app.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rabbitmobility
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/rabbitmobility
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/rabbit_mobility
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@rabbitmobility
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/rabbit-scooters/id1468767626
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.Rabbit.rabbitApp
- group: commercial
  href: https://artifacts.apis.io/rabbit-mobility/terms/rabbit-mobility-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rabbit-mobility-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rabbit-mobility/privacy/rabbit-mobility-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rabbit-mobility-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rabbit-mobility/eligibility/rabbit-mobility-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rabbit-mobility-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rabbit-mobility/ai-preferences/rabbit-mobility-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rabbit-mobility-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rabbit-mobility/data-license/rabbit-mobility-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rabbit-mobility-data-license.yml
created: '2026-07-17'
description: 'Rabbit Mobility (Rabbit) is a clean-tech micro-mobility sharing company operating in Cairo and Giza, Egypt. Through its iOS and Android mobile apps, Rabbit offers shared standing electric scooters and electric bikes with two service models: on-demand "Unlock & Go" rides and multi-day "Day Rentals" that include delivery. The company reports covering more than one million kilometers and saving over 50 tons of CO2 emissions. Rabbit is a portfolio company of 500 Global. As a consumer mobile-app business, Rabbit publishes no public developer API, SDKs, or API documentation at this time; this profile is maintained in the API Evangelist network for discovery and enrichment.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rabbit-mobility.png
layout: provider
modified: '2026-07-20'
name: Rabbit Mobility
nav: Providers
network: true
overview: 'Rabbit Mobility is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Micromobility, Transportation, Electric Scooters, and Mobility.


  Rabbit Mobility''s developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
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
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/rabbit-mobility/rabbit-mobility-2026-09-02T152737.png
security:
- kind: domain-security
  name: Rabbit Mobility Domain Security
  slug: rabbit-mobility-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rabbit-mobility
tags:
- Company
- Micromobility
- Transportation
- Electric Scooters
- Mobility
- Cleantech
- Egypt
website: https://rabbit-app.com
---
