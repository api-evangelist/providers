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
- group: auth
  href: https://artifacts.apis.io/arro/security/arro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arrofinance.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.arrofinance.com/privacy-policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.arrofinance.com/terms-of-use.pdf
- group: commercial
  href: https://artifacts.apis.io/arro/terms/arro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arro/privacy/arro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arro/eligibility/arro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arro/ai-preferences/arro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arro/data-license/arro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arro-data-license.yml
created: '2026-07-17'
description: Arro is a consumer fintech company that helps people build or rebuild credit without traditional barriers. Its flagship product is the Arro Card, a Mastercard with no deposit and no hard credit check that starts at up to $300 and grows to $2,500, issued by Community Federal Savings Bank (member FDIC). The Arro app pairs the card with financial-education lessons, credit tracking, personalized guidance, and Artie, an AI money coach. Arro is a mobile-first consumer product and does not publish a public developer API, OpenAPI, or developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arro.png
layout: provider
modified: '2026-07-18'
name: Arro
nav: Providers
network: true
overview: Arro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Credit, and Credit Cards.
random_paper: 36
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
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
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arro/arro-2026-07-25T201306.png
security:
- kind: domain-security
  name: Arro Domain Security
  slug: arro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arro
tags:
- Company
- Financial Services
- Fintech
- Credit
- Credit Cards
- Consumer Lending
- Credit Building
website: https://www.arrofinance.com
---
