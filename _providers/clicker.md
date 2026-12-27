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
  href: https://artifacts.apis.io/clicker/security/clicker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clicker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clicker.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clicker.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clicker.com/terms-and-conditions/
- group: commercial
  href: https://artifacts.apis.io/clicker/terms/clicker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clicker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clicker/privacy/clicker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clicker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clicker/eligibility/clicker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clicker-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clicker/ai-preferences/clicker-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clicker-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clicker/data-license/clicker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clicker-data-license.yml
created: '2026-07-17'
description: Clicker is a consumer-facing streaming guide and discovery platform that helps people find where to watch popular and new movies and TV shows across streaming providers, aggregating title availability from services such as Netflix, Hulu, Disney+, Max, Amazon Prime Video, Apple TV+, Paramount+, Peacock, Starz, BET+, Philo, and FuboTV into a single searchable catalog. The product is a web application (Next.js) organized around TV Shows and Movies browse and search experiences. Clicker is backed by Redpoint Ventures. As of this enrichment pass Clicker publishes no public API, developer portal, SDKs, or developer documentation; its only backend surface is a private, robots disallowed internal application API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clicker.png
layout: provider
modified: '2026-07-18'
name: Clicker
nav: Providers
network: true
overview: Clicker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Streaming, Entertainment, Media, and Movies.
random_paper: 13
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clicker/clicker-2026-07-25T205609.png
security:
- kind: domain-security
  name: Clicker Domain Security
  slug: clicker-domain-security
  summary_line: TLSv1.3
slug: clicker
tags:
- Company
- Streaming
- Entertainment
- Media
- Movies
- Television
- Discovery
- Video
website: https://www.clicker.com/
---
