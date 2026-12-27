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
  href: https://artifacts.apis.io/almostapps/security/almostapps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/almostapps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://almostapps.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://almostapps.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://almostapps.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/almostapps/privacy/almostapps-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/almostapps-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/almostapps/terms/almostapps-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/almostapps-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/almostapps/eligibility/almostapps-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/almostapps-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/almostapps/ai-preferences/almostapps-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/almostapps-ai-preferences.yml
created: '2026-07-17'
description: AlmostApps is a Sacramento, California sports-gaming studio founded in 2022 that builds free-to-play mobile entertainment experiences for sports fans, blending casual gameplay with real-life sports scores and stats. Its flagship product, Tailgate, is a free-to-play mobile sports entertainment app designed to enhance the game-day experience for casual sports enthusiasts. The company is backed by Andreessen Horowitz (a16z) and Parade Ventures. AlmostApps is a consumer application company and does not currently publish a public developer API, developer portal, SDK, or API documentation; only a marketing site with Terms of Service and Privacy Policy is publicly available. This profile was surfaced as an a16z portfolio company and added to the API Evangelist network as a company lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/almostapps.png
layout: provider
modified: '2026-07-18'
name: AlmostApps
nav: Providers
network: true
overview: AlmostApps is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Sports, Mobile, and Entertainment.
random_paper: 12
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.8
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
screenshot: https://apis.io/screenshots/almostapps/almostapps-2026-07-25T195736.png
security:
- kind: domain-security
  name: AlmostApps Domain Security
  slug: almostapps-domain-security
  summary_line: TLSv1.3 · DMARC
slug: almostapps
tags:
- Company
- Gaming
- Sports
- Mobile
- Entertainment
- Consumer App
website: https://almostapps.com/
---
