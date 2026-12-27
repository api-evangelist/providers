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
  href: https://artifacts.apis.io/donkey/security/donkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donkey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://donkey.trade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://donkey.trade/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://donkey.trade/privacy
- group: commercial
  href: https://artifacts.apis.io/donkey/terms/donkey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/donkey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/donkey/privacy/donkey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/donkey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/donkey/eligibility/donkey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/donkey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/donkey/ai-preferences/donkey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/donkey-ai-preferences.yml
created: '2026-07-17'
description: Donkey is an AI-native trading company (Y Combinator, Summer 2026) that buys directly from Chinese factories and sells delivered duty-paid to US importers. Donkey mines public US customs records to identify the factory that actually makes a product, returns a landed DDP quote within 72 hours, runs its own on-the-floor quality inspections before the factory is paid, clears customs, moves the money, and offers credit-insured net-45 terms to qualified buyers. Founded by Benjamin Martindale (CEO) and Minghao Tan (CTO), the company runs small teams in San Francisco and China. Donkey publishes no public API, SDK, or developer platform today; this profile tracks its company identity in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/donkey.png
layout: provider
modified: '2026-07-18'
name: Donkey
nav: Providers
network: true
overview: Donkey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Logistics, Supply Chain, and Manufacturing.
random_paper: 10
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 20.6
      score: 8.5
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.97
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
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donkey/donkey-2026-07-25T212249.png
security:
- kind: domain-security
  name: Donkey Domain Security
  slug: donkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: donkey
tags:
- Company
- Trading
- Logistics
- Supply Chain
- Manufacturing
- Import
- Customs
- Cross-Border
- Y Combinator
- Artificial Intelligence
website: https://donkey.trade
---
