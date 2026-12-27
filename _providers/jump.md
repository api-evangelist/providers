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
  url: https://www.jump.com/news
- group: auth
  href: https://artifacts.apis.io/jump/security/jump-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jump-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jump.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jump.com/privacy-security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jump.com/legal
- group: commercial
  href: https://artifacts.apis.io/jump/terms/jump-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jump-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jump/privacy/jump-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jump-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jump/eligibility/jump-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jump-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jump/ai-preferences/jump-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jump-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jump/data-license/jump-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jump-data-license.yml
created: '2026-07-17'
description: Jump is a unified fan experience and ticketing platform built exclusively for professional sports teams. It combines primary and resale ticketing, team-branded mobile apps and websites, marketing and messaging, loyalty, fan identity and wallet, point-of-sale and scanning, dynamic pricing, and a unified fan-data foundation into a single system that teams own and control. Jump also embeds agentic AI agents to automate pricing, inventory, and revenue operations. It serves teams across the NBA, MLB, WNBA, NWSL, USL, and NCAA and is backed by Battery Ventures, Forerunner Ventures, Index Ventures, and Menlo Ventures. Jump connects to the tools teams already use through integration APIs, but publishes no public developer portal, OpenAPI, or self-serve API documentation.
image: https://cdn.prod.website-files.com/6620094ee446b5040f183aed/6865a7c9b810980812aca69d_Why.png
layout: provider
modified: '2026-10-06'
name: Jump
nav: Providers
network: true
overview: 'Jump is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Ticketing, Fan Experience, and Event.


  Jump''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jump/jump-2026-07-25T223314.png
security:
- kind: domain-security
  name: Jump Domain Security
  slug: jump-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jump
tags:
- Company
- Sports
- Ticketing
- Fan Experience
- Event
- Marketing
- Loyalty
- Artificial Intelligence
website: https://jump.com
---
