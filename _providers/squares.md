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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://squares.kz/press
- group: auth
  href: https://artifacts.apis.io/squares/security/squares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squares-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squares.kz
- group: commercial
  title: ''
  type: Pricing
  url: https://squares.kz/upgrade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://squares.kz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://squares.kz/privacy
- group: operate
  title: ''
  type: Support
  url: https://squares.kz/contact
- group: commercial
  href: https://artifacts.apis.io/squares/terms/squares-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/squares-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/squares/privacy/squares-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/squares-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/squares/eligibility/squares-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/squares-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/squares/ai-preferences/squares-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/squares-ai-preferences.yml
created: '2026-07-17'
description: Squares is a marketplace platform for discovering and booking curated, personally-vetted workspaces around the world — lofts, photo studios, rooftops, and villas suited to remote workers, creatives, and digital nomads. Spaces are scouted across 13+ cities including Almaty, Da Nang, and Austin, and hosts can list their own spaces on the platform. Squares is a portfolio company of 500 Global and is tracked in the API Evangelist network. As of this enrichment pass the company publishes a consumer marketplace website but no public API, developer portal, or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/squares.png
layout: provider
modified: '2026-10-06'
name: Squares
nav: Providers
network: true
overview: 'Squares is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Workspace, Co-Working, and Travel.


  Squares'' developer surface includes engineering blog, pricing, support, and 8 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 10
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
  previous_composite: 13.1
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
screenshot: https://apis.io/screenshots/squares/squares-2026-09-02T160644.png
security:
- kind: domain-security
  name: Squares Domain Security
  slug: squares-domain-security
  summary_line: TLSv1.3 · HSTS
slug: squares
tags:
- Company
- Marketplace
- Workspace
- Co-Working
- Travel
- Booking
- Real Estate
website: https://squares.kz
---
