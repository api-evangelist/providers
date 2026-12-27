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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.outdoorvoices.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.outdoorvoices.com/pages/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outdoorvoices.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outdoorvoices.com/pages/terms-of-use
- group: auth
  href: https://artifacts.apis.io/outdoor-voices/security/outdoor-voices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outdoor-voices-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/outdoor-voices/terms/outdoor-voices-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outdoor-voices-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outdoor-voices/privacy/outdoor-voices-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/outdoor-voices-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/outdoor-voices/eligibility/outdoor-voices-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outdoor-voices-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/outdoor-voices/ai-preferences/outdoor-voices-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/outdoor-voices-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/outdoor-voices/data-license/outdoor-voices-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/outdoor-voices-data-license.yml
created: '2026-07-17'
description: 'Outdoor Voices is an Austin-founded direct-to-consumer activewear and athletic apparel brand designing clothing for everyday recreation — running, hiking, studio workouts, and rest days — for women and men. The company sells exclusively through its own Shopify-hosted e-commerce storefront and retail presence rather than a public developer platform. It was surfaced as a portfolio company of GV and added to the API Evangelist network. An enrichment pass found no first-party public API, SDK, webhook, or developer surface: the site runs on Shopify commerce infrastructure with only consumer-facing help, privacy, and terms pages.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/outdoor-voices.png
layout: provider
modified: '2026-07-20'
name: Outdoor Voices
nav: Providers
network: true
overview: Outdoor Voices is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Activewear.
random_paper: 34
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 9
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.0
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
screenshot: https://apis.io/screenshots/outdoor-voices/outdoor-voices-2026-08-07T191051.png
security:
- kind: domain-security
  name: Outdoor Voices Domain Security
  slug: outdoor-voices-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: outdoor-voices
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Activewear
- Apparel
- Direct to Consumer
- Shopify
website: https://www.outdoorvoices.com
---
