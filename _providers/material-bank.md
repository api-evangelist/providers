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
  href: https://artifacts.apis.io/material-bank/security/material-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/material-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.materialbank.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.materialbank.com/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.materialbank.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.materialbank.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.materialbank.com/customer/account/create
- group: start
  title: ''
  type: Login
  url: https://www.materialbank.com/customer/account/login
- group: operate
  title: ''
  type: Support
  url: https://www.materialbank.com/contact
- group: commercial
  href: https://artifacts.apis.io/material-bank/terms/material-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/material-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/material-bank/privacy/material-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/material-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/material-bank/eligibility/material-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/material-bank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/material-bank/ai-preferences/material-bank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/material-bank-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/material-bank/data-license/material-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/material-bank-data-license.yml
created: '2026-07-17'
description: Material Bank is a B2B digital marketplace that lets architects, interior designers, and other design professionals search, sample, and specify building and design materials from 650+ brands across hundreds of categories through a single platform, with free overnight sample delivery. The platform provides project boards, brand collections, sustainability filters (EPDs, CDPH), and a manufacturer portal for brands. Backed by bain-capital-ventures and general-catalyst. This profile was surfaced from a VC portfolio and enriched by the API Evangelist pipeline; no public developer API surface was found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/material-bank.png
layout: provider
modified: '2026-08-08'
name: Material Bank
nav: Providers
network: true
overview: 'Material Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Materials, Marketplace, and Architecture.


  Material Bank''s developer surface includes signup flow, support, and 11 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/material-bank/material-bank-2026-07-25T230416.png
security:
- kind: domain-security
  name: Material Bank Domain Security
  slug: material-bank-domain-security
  summary_line: TLSv1.3 · DMARC
slug: material-bank
tags:
- Company
- Commerce
- Materials
- Marketplace
- Architecture
- Interior Design
- Samples
- Building Products
- Sustainability
website: https://www.materialbank.com/
---
