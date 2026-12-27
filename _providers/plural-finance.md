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
  href: https://artifacts.apis.io/plural-finance/security/plural-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plural-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pluralfinance.com
- group: company
  title: ''
  type: Blog
  url: https://www.pluralfinance.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pluralfinance.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pluralfinance.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.pluralfinance.com/login
- group: commercial
  href: https://artifacts.apis.io/plural-finance/terms/plural-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plural-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plural-finance/privacy/plural-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plural-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plural-finance/eligibility/plural-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plural-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plural-finance/ai-preferences/plural-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plural-finance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plural-finance/data-license/plural-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plural-finance-data-license.yml
created: '2026-07-17'
description: Plural Finance is a financial operating system for infrastructure — a programmable execution layer that automates ownership, payments, compliance, and reporting across the lifecycle of infrastructure and energy assets. Its AssetOS platform tokenizes infrastructure assets such as distributed renewables, data centers, public-private partnerships, and electricity sales contracts, so institutional and individual investors can underwrite, monitor, and trade projects, with smart-contract execution of capital contributions and distributions and embedded regulatory controls. The company holds broker-dealer licensing and is backed by Paradigm. Plural currently exposes no public developer API, SDK, or documentation surface; access is through its institutional web application.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plural-finance.png
layout: provider
modified: '2026-07-20'
name: Plural Finance
nav: Providers
network: true
overview: 'Plural Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Defi, Tokenization, Infrastructure, and Energy.


  Plural Finance''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plural-finance/plural-finance-2026-09-02T151540.png
security:
- kind: domain-security
  name: Plural Finance Domain Security
  slug: plural-finance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plural-finance
tags:
- Company
- Crypto Defi
- Tokenization
- Infrastructure
- Energy
- Real World Assets
- Financial Operating System
website: https://www.pluralfinance.com
---
