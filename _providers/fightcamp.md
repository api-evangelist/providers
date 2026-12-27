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
  type: BlogRSS
  url: https://blog.joinfightcamp.com/feed.xml
- group: auth
  href: https://artifacts.apis.io/fightcamp/security/fightcamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fightcamp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinfightcamp.com
- group: company
  title: ''
  type: Blog
  url: https://blog.joinfightcamp.com
- group: operate
  title: ''
  type: Support
  url: https://fightcamp.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://joinfightcamp.com/shop
- group: start
  title: ''
  type: SignUp
  url: https://account.joinfightcamp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinfightcamp.com/legal-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinfightcamp.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/fightcamp/terms/fightcamp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fightcamp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fightcamp/privacy/fightcamp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fightcamp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fightcamp/eligibility/fightcamp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fightcamp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fightcamp/ai-preferences/fightcamp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fightcamp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fightcamp/data-license/fightcamp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fightcamp-data-license.yml
created: '2026-07-17'
description: FightCamp is a consumer connected-fitness company that sells an at-home boxing and kickboxing training system combining physical equipment (a free-standing bag, quick-wrap gloves, and Bluetooth motion-tracking punch trackers) with a subscription app of on-demand classes led by professional fighters. The trackers use motion sensors and AI to measure punch output, speed, and workout stats, syncing to a member app and customer dashboard for progress tracking. FightCamp is a direct-to-consumer hardware-plus-membership business (backed by IVP) and does not publish a public developer API; this profile captures its public web, commerce, support, and domain-security surface for the API Evangelist network.
image: https://cdn.joinfightcamp.com/images/og/fc-og-2025.jpg
layout: provider
modified: '2026-10-06'
name: Fightcamp
nav: Providers
network: true
overview: 'Fightcamp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fitness, Connected Fitness, and Boxing.


  Fightcamp''s developer surface includes engineering blog, support, pricing, signup flow, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.66
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fightcamp/fightcamp-2026-07-25T214438.png
security:
- kind: domain-security
  name: Fightcamp Domain Security
  slug: fightcamp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fightcamp
tags:
- Company
- Consumer
- Fitness
- Connected Fitness
- Boxing
- Wearables
- Health
- Direct to Consumer
website: https://joinfightcamp.com
---
