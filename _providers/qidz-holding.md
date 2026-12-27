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
  url: https://qidz.com
- group: company
  title: theQapp (current brand)
  type: Website
  url: https://theqapp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theqapp.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theqapp.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://theqapp.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://theqapp.com/frequently-asked-questions
- group: company
  title: ''
  type: Blog
  url: https://theqapp.com/blogs
- group: start
  title: Download on the Apple App Store
  type: SignUp
  url: https://apps.apple.com/gb/app/qidz-uae-family-activities/id1265147563
- group: start
  title: Get it on Google Play
  type: SignUp
  url: https://play.google.com/store/apps/details?id=com.qidz
- group: auth
  href: https://artifacts.apis.io/qidz-holding/security/qidz-holding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qidz-holding-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/qidz-holding/terms/qidz-holding-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qidz-holding-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qidz-holding/privacy/qidz-holding-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qidz-holding-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qidz-holding/eligibility/qidz-holding-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qidz-holding-eligibility.yml
created: '2026-07-17'
description: QiDZ Holding operates theQapp (formerly QiDZ), a consumer mobile platform that helps families discover, compare, and book activities, entertainment, and dining experiences across the United Arab Emirates and the wider Middle East (Dubai, Abu Dhabi, Riyadh, Jeddah, Eastern Province, Manama, and Cairo). The app curates theme parks, water parks, indoor play areas, sports and creative classes, kid-friendly restaurants, camps, staycations, museums, and birthday and event packages, and offers a Q-Club membership with exclusive promo codes and discounts. Backed by 500 Global, QiDZ is a B2C mobile experience distributed through the Apple App Store and Google Play; it exposes no public developer API, developer portal, or machine specification, so this profile captures its identity and a domain-security probe rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qidz-holding.png
layout: provider
modified: '2026-07-20'
name: QiDZ Holding
nav: Providers
network: true
overview: 'QiDZ Holding is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Family Activities, Event, Booking, and Entertainment.


  QiDZ Holding''s developer surface includes support, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 12.9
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
screenshot: https://apis.io/screenshots/qidz-holding/qidz-holding-2026-09-02T152543.png
security:
- kind: domain-security
  name: QiDZ Holding Domain Security
  slug: qidz-holding-domain-security
  summary_line: TLSv1.2 · DMARC
slug: qidz-holding
tags:
- Company
- Family Activities
- Event
- Booking
- Entertainment
- Mobile App
- Consumer
- United Arab Emirates
- Middle East
- Discovery
website: https://qidz.com
---
