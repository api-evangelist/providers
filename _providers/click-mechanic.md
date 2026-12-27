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
  url: https://www.clickmechanic.com
- group: company
  title: ''
  type: Blog
  url: https://www.clickmechanic.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.clickmechanic.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clickmechanic.com/bookings/car
- group: start
  title: ''
  type: Login
  url: https://www.clickmechanic.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clickmechanic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clickmechanic.com/terms/privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClickMechanic
- group: auth
  href: https://artifacts.apis.io/click-mechanic/security/click-mechanic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/click-mechanic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/click-mechanic/well-known/click-mechanic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/click-mechanic-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/click-mechanic/terms/click-mechanic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/click-mechanic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/click-mechanic/privacy/click-mechanic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/click-mechanic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/click-mechanic/eligibility/click-mechanic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/click-mechanic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/click-mechanic/ai-preferences/click-mechanic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/click-mechanic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/click-mechanic/data-license/click-mechanic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/click-mechanic-data-license.yml
created: '2026-07-17'
description: ClickMechanic is the UK's leading online car-repair marketplace, founded in 2012, that connects car owners with vetted mobile mechanics and independent garages for repairs, servicing, diagnostics, and MOTs. Customers enter their registration and symptoms to get an instant fixed-price quote, then book a vetted mechanic for same- or next-day work at home or the roadside, with payment taken only after the job is completed. Surfaced as a portfolio company of 500 Global. ClickMechanic operates a consumer- and mechanic-facing web platform (Ruby on Rails on Heroku) and publishes no public developer API, developer portal, SDK, or machine-readable API catalog at this time; this profile captures its public identity and web properties for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/click-mechanic.png
layout: provider
modified: '2026-07-18'
name: Click Mechanic
nav: Providers
network: true
overview: 'Click Mechanic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Car Repair, Marketplace, and Mobile Mechanics.


  Click Mechanic''s developer surface includes engineering blog, pricing, and 13 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.0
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
screenshot: https://apis.io/screenshots/click-mechanic/click-mechanic-2026-07-25T205608.png
security:
- kind: domain-security
  name: Click Mechanic Domain Security
  slug: click-mechanic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: click-mechanic
tags:
- Company
- Automotive
- Car Repair
- Marketplace
- Mobile Mechanics
- MOT
- Servicing
- United Kingdom
- Booking Platform
website: https://www.clickmechanic.com
---
