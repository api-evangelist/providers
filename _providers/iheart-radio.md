---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The iHeartRadio Catalog API provides search and discovery capabilities across the iHeartRadio content catalog, including live broadcast radio stations, digital-only stations, podcasts, artists, tracks
  name: iHeartRadio Catalog API
  slug: iheartradio-catalog-api
- description: The iHeartRadio Live Stations API provides access to live broadcast radio station information including station metadata, market information, genre classification, and streaming URLs across multiple f
  name: iHeartRadio Live Stations API
  slug: iheartradio-live-stations-api
- description: The iHeartRadio Podcasts API enables search and discovery of podcasts available on the iHeartRadio platform, along with retrieval of individual podcast episode listings and direct audio stream URLs fo
  name: iHeartRadio Podcasts API
  slug: iheartradio-podcasts-api
artifact_total: 7
common:
- group: docs
  title: ''
  type: Documentation
  url: https://help.iheart.com/
- group: agent
  href: https://artifacts.apis.io/iheart-radio/well-known/iheart-radio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iheart-radio-well-known.yml
- group: other
  href: https://artifacts.apis.io/iheart-radio/hosts/iheart-radio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iheart-radio-hosts.yml
- group: other
  href: https://artifacts.apis.io/iheart-radio/vendors/iheart-radio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iheart-radio-vendors.yml
- group: build
  href: https://artifacts.apis.io/iheart-radio/packages/iheart-radio-packages.yml
  title: ''
  type: SDKs
  url: packages/iheart-radio-packages.yml
- group: build
  href: https://artifacts.apis.io/iheart-radio/packages/iheart-radio-packages.yml
  title: ''
  type: Packages
  url: packages/iheart-radio-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.iheart.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iheart.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.iheart.com/news/
- group: start
  title: ''
  type: Login
  url: https://blog.iheart.com/user/login
- group: company
  title: ''
  type: Blog
  url: https://blog.iheart.com
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.iheart.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/iheart-radio/security/iheart-radio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iheart-radio-domain-security.yml
- group: operate
  title: ''
  type: Press Release
  url: https://www.iheartmedia.com/press/clear-channel-radio-launches-developer-program-iheartradio
- group: company
  title: ''
  type: Website
  url: https://www.iheart.com
- group: operate
  title: ''
  type: Help
  url: https://help.iheart.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iheart.com/content/terms-of-use/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/iheartradio
- group: company
  title: ''
  type: Tech Blog
  url: https://tech.iheart.com
- group: commercial
  title: ''
  type: Pricing
  url: https://help.iheart.com/hc/en-us/articles/20310091985549-iHeart-Plans
- group: operate
  title: ''
  type: Status
  url: https://instatus.com/now/iheart.com
- group: commercial
  href: https://artifacts.apis.io/iheart-radio/terms/iheart-radio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iheart-radio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iheart-radio/eligibility/iheart-radio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iheart-radio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/iheart-radio/ai-preferences/iheart-radio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/iheart-radio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/iheart-radio/data-license/iheart-radio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iheart-radio-data-license.yml
created: '2026-06-13'
description: iHeartRadio is a digital radio platform operated by iHeartMedia that provides access to over 800 live broadcast and digital-only radio stations from more than 150 U.S. cities, podcasts, artist-based custom stations, and curated music content. The platform offers REST APIs enabling programmatic access to live station streams, catalog search across stations, podcasts, artists and tracks, and podcast episode retrieval with direct audio stream URLs.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iheart-radio.png
layout: provider
modified: '2026-10-06'
name: iHeartRadio
nav: Providers
network: true
overview: 'iHeartRadio is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Catalog API, Live Stations API, and Podcasts API. Tagged areas include Radio, Podcasts, Music, Streaming, and Audio.


  iHeartRadio''s developer surface includes documentation, support, engineering blog, GitHub presence, pricing, status page, and 19 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 9
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 27.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iheart-radio/iheart-radio-2026-06-20T183223.png
security:
- kind: domain-security
  name: iHeartRadio Domain Security
  slug: iheart-radio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iheart-radio
tags:
- Radio
- Podcasts
- Music
- Streaming
- Audio
- Live Radio
- Digital Media
website: https://www.iheart.com
---
