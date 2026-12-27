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
  href: https://artifacts.apis.io/kindara/security/kindara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kindara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kindara.com
- group: start
  title: ''
  type: Login
  url: https://app.kindara.com
- group: operate
  title: ''
  type: Support
  url: https://kindara.zendesk.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kindara.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kindara.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/kindara/terms/kindara-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kindara-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kindara/privacy/kindara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kindara-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kindara/eligibility/kindara-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kindara-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kindara/ai-preferences/kindara-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kindara-ai-preferences.yml
created: '2026-07-17'
description: Kindara is a fertility-awareness and reproductive-health company offering a digital fertility charting system across web (app.kindara.com) and iOS/Android mobile apps. It lets users track basal body temperature, cervical fluid, and menstrual cycle data to understand their fertility, time conception, or practice fertility-awareness-based birth control. Kindara pairs its charting app with the Wink basal thermometer and was surfaced as a 500 Global portfolio company. It is a consumer-facing femtech product and publishes no public developer API, SDK, or documentation surface as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kindara.png
layout: provider
modified: '2026-07-19'
name: Kindara
nav: Providers
network: true
overview: 'Kindara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fertility, Femtech, Reproductive Health, and Women''s Health.


  Kindara''s developer surface includes support and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.2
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
screenshot: https://apis.io/screenshots/kindara/kindara-2026-07-25T223759.png
security:
- kind: domain-security
  name: Kindara Domain Security
  slug: kindara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kindara
tags:
- Company
- Fertility
- Femtech
- Reproductive Health
- Women's Health
- Menstrual Cycle Tracking
- Health
- Mobile App
website: https://kindara.com
---
