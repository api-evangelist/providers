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
  href: https://artifacts.apis.io/hipcamp/security/hipcamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hipcamp-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hipcamp/llms/hipcamp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hipcamp-llms.txt
- group: company
  title: ''
  type: Website
  url: https://hipcamp.com
- group: company
  title: ''
  type: Blog
  url: https://www.hipcamp.com/en-US/journal
- group: operate
  title: ''
  type: Support
  url: https://support.hipcamp.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://www.hipcamp.com/users/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hipcamp.com/en-US/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hipcamp.com/en-US/privacy
- group: commercial
  href: https://artifacts.apis.io/hipcamp/terms/hipcamp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hipcamp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hipcamp/privacy/hipcamp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hipcamp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hipcamp/eligibility/hipcamp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hipcamp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hipcamp/ai-preferences/hipcamp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hipcamp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hipcamp/data-license/hipcamp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hipcamp-data-license.yml
created: '2026-07-17'
description: 'Hipcamp is the #1 app to find and book campsites globally, with real-time availability across more than 500,000 sites in the United States, Canada, Australia, and the United Kingdom. Campers search national parks, state parks, RV resorts, and private land stays (farms, ranches, vineyards) in one app, with filters, Pro map layers (BLM/USFS land, cell coverage, dark skies), road-trip search, and free availability alerts. Hosts list and manage campsites, sync calendars, and take weekly payouts. Hipcamp integrates with campground reservation systems (ResNexus, Cloudbeds, Newbook, RMS, Bedful) but publishes no public developer API — /api and /graphql are internal-only. Surfaced as an a16z / Bond Capital / Slow Ventures portfolio company and profiled in the API Evangelist network.'
image: https://hipcamp-res.cloudinary.com/image/upload/c_fill,f_auto,g_auto,h_400,q_60,w_780/v1626916641/homepage/W15-2024/W15-USA-BEST-OF-HEADER.png
layout: provider
modified: '2026-07-19'
name: Hipcamp
nav: Providers
network: true
overview: 'Hipcamp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Camping, Travel, Booking, and Reservations.


  Hipcamp''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hipcamp/hipcamp-2026-07-25T221244.png
security:
- kind: domain-security
  name: Hipcamp Domain Security
  slug: hipcamp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hipcamp
tags:
- Company
- Camping
- Travel
- Booking
- Reservations
- Outdoors
- Hospitality
- Marketplace
website: https://hipcamp.com
---
