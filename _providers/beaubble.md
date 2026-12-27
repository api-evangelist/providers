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
  href: https://artifacts.apis.io/beaubble/security/beaubble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beaubble-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beaubble.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beaubble.com/l/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beaubble.com/l/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/beaubble/terms/beaubble-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beaubble-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beaubble/privacy/beaubble-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beaubble-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beaubble/eligibility/beaubble-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beaubble-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beaubble/ai-preferences/beaubble-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beaubble-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beaubble/data-license/beaubble-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beaubble-data-license.yml
created: '2026-07-17'
description: Beaubble is a community-driven beauty commerce platform that lets creators launch their own customized, premium beauty brands and products by engaging their audiences. The company runs a direct-to-consumer storefront at beaubble.com featuring creator-led lines from talent such as Teni Panosian, Elsa Hosk, Shanina Shaik, Abbie Herbert, Rudi Berry, and Avrey Ovard, selling items like lip stains, freckle pens, and curated bundles. Backed by 500 Global, Beaubble is a consumer e-commerce brand with no public developer API surface; this profile was created by the API Evangelist enrichment pipeline and captures the company's public web presence and domain-security posture.
image: https://beaubble.com/1a7f3d6a357c4381434a0467179b1a46.jpg
layout: provider
modified: '2026-07-18'
name: Beaubble
nav: Providers
network: true
overview: Beaubble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Cosmetics, E-Commerce, and Creator Economy.
random_paper: 18
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beaubble/beaubble-2026-07-25T202559.png
security:
- kind: domain-security
  name: Beaubble Domain Security
  slug: beaubble-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: beaubble
tags:
- Company
- Beauty
- Cosmetics
- E-Commerce
- Creator Economy
- Direct to Consumer
- Consumer
website: https://beaubble.com
---
