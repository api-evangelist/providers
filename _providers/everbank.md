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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/everbank/security/everbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.everbank.com/
- group: company
  title: ''
  type: About
  url: https://www.everbank.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.everbank.com/about/news
- group: auth
  title: ''
  type: Security
  url: https://www.everbank.com/security
- group: operate
  title: ''
  type: Support
  url: https://www.everbank.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.everbank.com/legal/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy-central.securiti.ai/#/notices/b47ec243-ddfe-430d-8d01-17047bea9f8d
- group: start
  title: ''
  type: Login
  url: https://secure.everbank.com/
- group: start
  title: ''
  type: SignUp
  url: https://apply.everbank.com/openaccount-sb/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.everbank.com/rates
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/everbank
- group: commercial
  href: https://artifacts.apis.io/everbank/terms/everbank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everbank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everbank/privacy/everbank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everbank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everbank/eligibility/everbank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everbank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everbank/ai-preferences/everbank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everbank-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everbank/data-license/everbank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everbank-data-license.yml
created: '2026-07-23'
description: EverBank, N.A. is a Jacksonville, Florida based national bank (Member FDIC) focused on high-yield consumer deposits, business and treasury banking, and commercial lending, serving customers nationwide online plus a small network of financial centers in Florida, California and New York. The bank operated as TIAA Bank from 2017 until 2023, when it was acquired by an investor group and reverted to the EverBank brand as an independent institution. Like most US banks, EverBank publishes NO first-party public developer API or developer portal; there is no documented open-banking, FDX, or CFPB Section 1033 data-access API exposed directly. Consumer-permissioned account data is reached only through third-party aggregators (e.g. Plaid, MX, Finicity), which is the honest, non-fabricated posture recorded here.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: EverBank
nav: Providers
network: true
overview: 'EverBank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, National Bank, and Deposits.


  EverBank''s developer surface includes engineering blog, support, signup flow, pricing, and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.4
      score: 12.6
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.37
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/everbank/everbank-2026-07-25T213722.png
security:
- kind: domain-security
  name: EverBank Domain Security
  slug: everbank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: everbank
tags:
- Financial Services
- Banking
- United States
- National Bank
- Deposits
- Commercial Banking
- Open Finance
website: https://www.everbank.com/
---
