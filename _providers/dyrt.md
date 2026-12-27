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
  type: Blog
  url: https://thedyrt.com/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://thedyrt.com/magazine/feed/
- group: auth
  href: https://artifacts.apis.io/dyrt/security/dyrt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dyrt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thedyrt.com/
- group: company
  title: ''
  type: About
  url: https://thedyrt.com/about/us
- group: operate
  title: ''
  type: Support
  url: https://support.thedyrt.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://thedyrt.com/magazine/
- group: commercial
  title: ''
  type: Pricing
  url: https://thedyrt.com/pro
- group: start
  title: ''
  type: Login
  url: https://thedyrt.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thedyrt.com/about/tacos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thedyrt.com/about/privacy
- group: commercial
  href: https://artifacts.apis.io/dyrt/terms/dyrt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dyrt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dyrt/privacy/dyrt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dyrt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dyrt/eligibility/dyrt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dyrt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dyrt/ai-preferences/dyrt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dyrt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dyrt/data-license/dyrt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dyrt-data-license.yml
created: '2026-07-17'
description: The Dyrt is a camping discovery and booking platform for the United States, covering public and private campgrounds, RV parks, glamping, cabins, and free dispersed camping. It is a community-driven service built on user-contributed reviews, photos, and campground details, layered with trip-planning tools, real-time availability, and direct booking for many locations. Its Dyrt PRO subscription adds offline maps, cancellation ("Scan Canceled Sites") alerts, curated free-camping data, and discounts at 1,000+ campgrounds. The Dyrt also offers free listings, dashboards, analytics, and marketing tools for campground owners. It has been featured by the New York Times, NPR, National Geographic, and Forbes. Surfaced as a Techstars portfolio company and added to the API Evangelist network; The Dyrt publishes a consumer web/mobile product and does not expose a documented public developer API at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dyrt.png
layout: provider
modified: '2026-10-06'
name: Dyrt
nav: Providers
network: true
overview: 'Dyrt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Camping, Campgrounds, RV, and Travel.


  Dyrt''s developer surface includes engineering blog, support, pricing, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.85
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dyrt/dyrt-2026-07-25T212606.png
security:
- kind: domain-security
  name: Dyrt Domain Security
  slug: dyrt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dyrt
tags:
- Company
- Camping
- Campgrounds
- RV
- Travel
- Outdoor Recreation
- Reviews
- Booking
- Consumer App
website: https://thedyrt.com/
---
