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
  type: Website
  url: https://www.hole19golf.com
- group: company
  title: ''
  type: Blog
  url: https://www.hole19golf.com/the-19th-hole
- group: operate
  title: ''
  type: Support
  url: https://help.hole19golf.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hole19golf.com/premium
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hole19golf.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hole19golf.com/terms/privacy-policy
- group: agent
  href: https://artifacts.apis.io/hole19/llms/hole19-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hole19-llms.txt
- group: auth
  href: https://artifacts.apis.io/hole19/security/hole19-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hole19-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hole19/terms/hole19-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hole19-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hole19/privacy/hole19-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hole19-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hole19/eligibility/hole19-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hole19-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hole19/ai-preferences/hole19-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hole19-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hole19/data-license/hole19-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hole19-data-license.yml
created: '2026-07-17'
description: Hole19 (Stat Track Technologies Lda) is a golf app for iOS, Android, and smartwatches used by 4.8M+ golfers across 42,000+ golf courses in 200+ countries. It provides GPS rangefinder distances, digital scorecards, shot tracking, performance statistics, an Otto AI game assistant, and a WHS handicap calculator, plus social features such as LivePlay live leaderboards and a social feed. The company also ships CORE Golf, a practice app with structured plans and 100+ drills, and operates a worldwide golf course directory, a golf glossary, and The 19th Hole magazine. The core app is free with two subscription tiers, Premium and Intelligence. Hole19 does not publish a public developer API; this profile captures its public web, legal, support, and llms.txt surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hole19.png
layout: provider
modified: '2026-07-19'
name: Hole19
nav: Providers
network: true
overview: 'Hole19 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Golf, Sports, GPS, and Mobile App.


  Hole19''s developer surface includes engineering blog, support, pricing, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/hole19/hole19-2026-07-25T221316.png
security:
- kind: domain-security
  name: Hole19 Domain Security
  slug: hole19-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hole19
tags:
- Company
- Golf
- Sports
- GPS
- Mobile App
- Scorecards
- Golf Courses
- Handicap
- Consumer
- Fitness
website: https://www.hole19golf.com
---
