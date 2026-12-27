---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Sydecar API lets developers programmatically run funding processes on Sydecar's legal, banking, and compliance rails, with the Special Purpose Vehicle (SPV) as the foundational unit — create, find
  name: Sydecar API
  slug: sydecar-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sydecar/security/sydecar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sydecar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sydecar/authentication/sydecar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sydecar-authentication.yml
- group: start
  href: https://artifacts.apis.io/sydecar/sandbox/sydecar-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sydecar-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/sydecar/llms/sydecar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sydecar-llms.txt
- group: company
  title: ''
  type: Website
  url: https://sydecar.io
- group: company
  title: ''
  type: Blog
  url: https://sydecar.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sydecar.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.sydecar.io/login
- group: start
  title: ''
  type: Login
  url: https://app.sydecar.io/login
- group: operate
  title: ''
  type: Support
  url: https://sydecar.io/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sydecar.io/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sydecar.io/policies/privacy-notice
- group: commercial
  href: https://artifacts.apis.io/sydecar/terms/sydecar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sydecar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sydecar/privacy/sydecar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sydecar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sydecar/eligibility/sydecar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sydecar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sydecar/ai-preferences/sydecar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sydecar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sydecar/data-license/sydecar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sydecar-data-license.yml
created: '2026-07-17'
description: Sydecar is a deal execution platform for venture investors that automates the operational back office of Special Purpose Vehicles (SPVs) — banking, compliance, KYC/AML, contracts, capital calls, and investor reporting — so syndicate leads, emerging fund managers, venture firms, and family offices can launch and administer SPVs, syndicates, secondary SPVs, and layered SPVs in hours instead of weeks. Sydecar also publishes a developer API (api-docs.sydecar.io) for programmatically creating and managing SPVs, subscriptions, and documents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sydecar.png
layout: provider
modified: '2026-07-21'
name: Sydecar
nav: Providers
network: true
overview: 'Sydecar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Venture Capital, and SPV.


  Sydecar''s developer surface includes authentication, sandbox, engineering blog, pricing, signup flow, support, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.32
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 23.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sydecar/sydecar-2026-09-02T161433.png
security:
- kind: authentication
  name: Sydecar Authentication
  slug: sydecar-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sydecar Domain Security
  slug: sydecar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sydecar
tags:
- Company
- Financial Services
- Fintech
- Venture Capital
- SPV
- Investment
- Compliance
website: https://sydecar.io
---
