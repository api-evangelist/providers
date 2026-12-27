---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Pandora GraphQL API provides access to Pandora's music catalog and listener data, enabling developers to build applications with playback controls, search, user collection management, feedback (th
  name: Pandora GraphQL API
  slug: pandora-graphql-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.pandora.com/
- group: auth
  href: https://artifacts.apis.io/pandora/security/pandora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pandora-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.pandora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pandora.com/docs/key-concepts/apis/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.pandora.com/docs/key-concepts/authorization-oauth2/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.pandora.com/docs/getting-started/accessing-developer-portal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.pandora.com/terms-and-conditions/
- group: company
  title: ''
  type: PartnerAccess
  url: https://developer.pandora.com/docs/overview/partner-access/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/pandora/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/pandora/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/pandora/refs/heads/main/finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/pandora/terms/pandora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pandora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pandora/eligibility/pandora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pandora-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pandora/ai-preferences/pandora-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pandora-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pandora/data-license/pandora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pandora-data-license.yml
created: '2026-06-13'
description: Pandora is an internet radio and music streaming service powered by the Music Genome Project, offering personalized radio stations and on-demand streaming with a catalog of over 30 million tracks including songs, comedy albums, podcasts, and more. The Pandora GraphQL API enables developers to build applications that access stations, tracks, artist information, user listening history, feedback, playlists, and personalized radio content across Free, Plus, and Premium subscription tiers.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pandora.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: Pandora
nav: Providers
network: true
overview: 'Pandora is listed with 1 API on the [APIs.io](https://apis.io/) network: GraphQL API. Tagged areas include Music, Streaming, Radio, Podcasts, and Music Genome Project.


  The Pandora catalog on APIs.io includes 1 JSON-LD context.


  Pandora''s developer surface includes developer portal, documentation, authentication, getting-started guide, and 11 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 21
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 29.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.99
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 36.5
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 30.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pandora/pandora-2026-06-20T191335.png
security:
- kind: domain-security
  name: Pandora Domain Security
  slug: pandora-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: pandora
tags:
- Music
- Streaming
- Radio
- Podcasts
- Music Genome Project
- Personalization
- Audio
website: https://www.pandora.com/
---
