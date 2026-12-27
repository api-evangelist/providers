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
  url: https://safetywing.com/blog/
- group: company
  title: ''
  type: Website
  url: https://safetywing.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://safetywing.com/nomad-insurance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safetywing.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safetywing.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://safetywing.com/contact
- group: auth
  href: https://artifacts.apis.io/safety-wing/security/safety-wing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safety-wing-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/safety-wing/terms/safety-wing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/safety-wing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/safety-wing/privacy/safety-wing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/safety-wing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/safety-wing/eligibility/safety-wing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/safety-wing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/safety-wing/ai-preferences/safety-wing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/safety-wing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/safety-wing/data-license/safety-wing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/safety-wing-data-license.yml
created: '2026-07-17'
description: SafetyWing is a fintech and insurtech company providing global health and travel insurance for remote workers, digital nomads, and distributed teams. Its consumer product Nomad Insurance offers travel-medical and full health coverage across 180+ countries, while Remote Health lets companies cover employees and contractors worldwide under a single plan. Backed by Creandum, the company positions itself as building a global social safety net so that geography is no barrier to equal opportunity. As of this enrichment pass SafetyWing publishes no public developer API, developer portal, or API documentation; this profile captures its identity, public web properties, and probed domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/safety-wing.png
layout: provider
modified: '2026-10-06'
name: Safety Wing
nav: Providers
network: true
overview: 'Safety Wing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Insurtech, and Travel Insurance.


  Safety Wing''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.27
  coverage:
    artifact_dirs: 9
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
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/safety-wing/safety-wing-2026-09-02T154251.png
security:
- kind: domain-security
  name: Safety Wing Domain Security
  slug: safety-wing-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: safety-wing
tags:
- Company
- Fintech
- Insurance
- Insurtech
- Travel Insurance
- Health Insurance
- Remote Work
- Digital Nomads
website: https://safetywing.com/
---
