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
  url: https://mybirdbuddy.com
- group: operate
  title: ''
  type: Support
  url: https://support.mybirdbuddy.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.mybirdbuddy.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://mybirdbuddy.com/shop/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mybirdbuddy.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mybirdbuddy.com/privacy-policy/
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/app/id1622355240
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.birdbuddy.app
- group: build
  href: https://artifacts.apis.io/birdbuddy/packages/birdbuddy-packages.yml
  title: ''
  type: Packages
  url: packages/birdbuddy-packages.yml
- group: auth
  href: https://artifacts.apis.io/birdbuddy/security/birdbuddy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/birdbuddy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/birdbuddy/terms/birdbuddy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/birdbuddy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/birdbuddy/privacy/birdbuddy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/birdbuddy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/birdbuddy/eligibility/birdbuddy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/birdbuddy-eligibility.yml
created: '2026-07-17'
description: Bird Buddy (Buddy Bird Inc, backed by General Catalyst) makes the world's most recognized smart bird feeder and companion mobile app for discovering and learning about birds. An AI vision-and-sound model identifies bird species from the photos and audio captured by its camera feeders, notifies owners of feathered visitors, and organizes captures into a personal collection with postcards and monthly reports. Bird Buddy does not publish an official public API; the app is powered by a private, account- authenticated GraphQL backend hosted on AWS, which the community has reverse-engineered through the third-party pybirdbuddy Python library and a Home Assistant integration.
image: https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/2a/09/e5/2a09e52c-853e-2331-391c-b86c56b57bec/AppIcon-0-0-1x_U007emarketing-0-8-0-85-220.png/512x512bb.jpg
layout: provider
modified: '2026-07-18'
name: BirdBuddy
nav: Providers
network: true
overview: 'BirdBuddy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Consumer Hardware, Smart Home, and IoT.


  BirdBuddy''s developer surface includes support, engineering blog, pricing, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/birdbuddy/birdbuddy-2026-07-25T203117.png
security:
- kind: domain-security
  name: BirdBuddy Domain Security
  slug: birdbuddy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: birdbuddy
tags:
- Company
- Consumer
- Consumer Hardware
- Smart Home
- IoT
- Birding
- Computer Vision
- Mobile App
- GraphQL
website: https://mybirdbuddy.com
---
