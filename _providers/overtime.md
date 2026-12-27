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
  href: https://artifacts.apis.io/overtime/security/overtime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overtime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://overtime.tv
- group: commercial
  title: ''
  type: TermsOfService
  url: https://overtime.tv/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://overtime.tv/privacy
- group: operate
  title: ''
  type: Support
  url: https://overtime.tv/contact
- group: commercial
  href: https://artifacts.apis.io/overtime/terms/overtime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/overtime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/overtime/privacy/overtime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/overtime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/overtime/eligibility/overtime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/overtime-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/overtime/ai-preferences/overtime-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/overtime-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/overtime/data-license/overtime-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/overtime-data-license.yml
created: '2026-07-17'
description: Overtime is a sports media and entertainment company building disruptive, digital-first sports leagues and intellectual property aimed at the next generation of fans and athletes. It operates branded leagues including Overtime Elite (OTE) basketball, OT7 seven-on-seven football, and OT Select women's basketball, and reaches nearly 100 million followers across social platforms. Backed by a16z, Overtime generates revenue through sponsorships, merchandise, media rights, and brand partnerships, reimagining how Gen Z engages with sports through content-first entertainment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/overtime.png
layout: provider
modified: '2026-07-20'
name: Overtime
nav: Providers
network: true
overview: 'Overtime is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Media, Entertainment, and Sports League.


  Overtime''s developer surface includes support and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.71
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
  previous_composite: 11.7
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
screenshot: https://apis.io/screenshots/overtime/overtime-2026-08-07T191139.png
security:
- kind: domain-security
  name: Overtime Domain Security
  slug: overtime-domain-security
  summary_line: TLSv1.3
slug: overtime
tags:
- Company
- Sports
- Media
- Entertainment
- Sports League
- Basketball
- Content
- Gen Z
website: https://overtime.tv
---
