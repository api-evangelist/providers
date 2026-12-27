---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.splittytravel.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.splitty.com/ — a different registrable domain (splittytravel.com -> splitty.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://www.splittytravel.com/
- group: operate
  title: ''
  type: Support
  url: https://www.splittytravel.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splittytravel.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.splittytravel.com/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/splitty/security/splitty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splitty-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/splitty/terms/splitty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/splitty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/splitty/privacy/splitty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/splitty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/splitty/eligibility/splitty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/splitty-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/splitty/ai-preferences/splitty-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/splitty-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/splitty/data-license/splitty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/splitty-data-license.yml
created: '2026-07-17'
description: Splitty (splittytravel.com) is a Techstars-backed online travel company that offered discounted hotel bookings by algorithmically splitting a single multi-night stay across separate reservations to surface lower nightly rates. The consumer service has since been wound down and now operates as "Splitty by trivago DEALS Ltd." - it no longer accepts new bookings and only lets existing customers manage their reservations, redirecting new hotel searches to trivago DEALS (trivago.DEALS). Splitty publishes no public developer program, API, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/splitty.png
layout: provider
modified: '2026-07-21'
name: Splitty
nav: Providers
network: true
overview: 'Splitty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hotels, Booking, and Consumer.


  Splitty''s developer surface includes support and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/splitty/splitty-2026-09-02T160525.png
security:
- kind: domain-security
  name: Splitty Domain Security
  slug: splitty-domain-security
  summary_line: TLSv1.3 · DMARC
slug: splitty
tags:
- Company
- Travel
- Hotels
- Booking
- Consumer
- Techstars
- Trivago
website: https://www.splittytravel.com/
---
