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
  href: https://artifacts.apis.io/sweatcoin/security/sweatcoin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweatcoin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sweatco.in
- group: company
  title: ''
  type: Blog
  url: https://medium.com/sweat-economy
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.sweatco.in
- group: operate
  title: ''
  type: Support
  url: https://help.sweatco.in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sweatco.in/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sweatco.in/tnc
- group: company
  title: ''
  type: Partners
  url: https://lp.sweatco.in/partners
- group: other
  title: ''
  type: Whitepaper
  url: https://whitepaper.swe.at/
- group: company
  title: ''
  type: Website
  url: https://swe.at/
- group: commercial
  href: https://artifacts.apis.io/sweatcoin/terms/sweatcoin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sweatcoin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sweatcoin/privacy/sweatcoin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sweatcoin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sweatcoin/eligibility/sweatcoin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sweatcoin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sweatcoin/ai-preferences/sweatcoin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sweatcoin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sweatcoin/data-license/sweatcoin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sweatcoin-data-license.yml
created: '2026-07-17'
description: Sweatcoin is a health-and-fitness app that converts a user's physical steps and movement into a digital currency ("sweatcoins") that can be redeemed for gadgets, subscriptions, travel vouchers, charity donations, and cryptocurrency. Its proprietary movement-validation algorithms count outdoor steps while, the company states, not selling location data. Sweatcoin reports being a top-3 health & fitness app worldwide with tens of millions of users across 180+ countries, and partners with brands and organizations (NHS, Apple, Amazon and 600+ others) through sponsored challenges, clubs, boosts and an affiliate marketplace. The team also launched the Sweat Economy ($SWEAT), a NEAR-Protocol "movement economy" token, and the Sweat Wallet app, turning tracked movement into on-chain digital value. Sweatcoin exposes no public REST/OpenAPI developer surface; integration is via partner and marketplace programs and the SWEAT on-chain token.
image: https://sweatco.in/favicon.ico
layout: provider
modified: '2026-07-21'
name: Sweatcoin
nav: Providers
network: true
overview: 'Sweatcoin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Health, Wellness, and Movement.


  Sweatcoin''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.0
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
screenshot: https://apis.io/screenshots/sweatcoin/sweatcoin-2026-09-02T161341.png
security:
- kind: domain-security
  name: Sweatcoin Domain Security
  slug: sweatcoin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sweatcoin
tags:
- Company
- Fitness
- Health
- Wellness
- Movement
- Rewards
- Cryptocurrency
- Web3
- Consumer App
- Loyalty
website: https://sweatco.in
---
