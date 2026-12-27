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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.picnic.photos
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/app/picnic-photo-organiser/id6450713784
- group: operate
  title: ''
  type: Support
  url: mailto:support@picnic.ventures
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.picnic.photos/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.picnic.photos/privacy
- group: auth
  href: https://artifacts.apis.io/picnic/security/picnic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picnic-domain-security.yml
- group: other
  href: https://artifacts.apis.io/picnic/privacy/picnic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/picnic-privacy-policy.yml
created: '2026-07-17'
description: 'Picnic is a London-based, privacy-first photo-organization app for iOS that helps people declutter and organize their camera roll through a swipe-based, gamified experience — sorting photos into albums, comparing and removing duplicate shots, building streaks, and resurfacing "on this day" memories. All processing happens on-device, so photos never leave the user''s phone: no cloud upload, no ads, and no tracking or selling of user data. Founded in 2019 and a certified B Corporation, Picnic grew to more than 1.5 million users and roughly €4M ARR before being acquired by Paris-based mobile app publisher MWM in April 2026. Picnic is a consumer mobile product and publishes no public developer API, SDK, or documentation surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/picnic.png
layout: provider
modified: '2026-07-20'
name: Picnic
nav: Providers
network: true
overview: 'Picnic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photos, Photo Organization, Photo Management, and Mobile App.


  Picnic''s developer surface includes signup flow, support, and 5 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - united-kingdom-ireland
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/picnic/picnic-2026-09-02T151227.png
security:
- kind: domain-security
  name: Picnic Domain Security
  slug: picnic-domain-security
  summary_line: TLSv1.3 · HSTS
slug: picnic
tags:
- Company
- Photos
- Photo Organization
- Photo Management
- Mobile App
- iOS
- Consumer
- Privacy
website: https://www.picnic.photos
---
