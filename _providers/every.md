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
  href: https://artifacts.apis.io/every/security/every-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/every-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.every.io/
- group: company
  title: ''
  type: Blog
  url: https://www.every.io/blog
- group: operate
  title: ''
  type: Support
  url: https://every.help.usepylon.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.every.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.every.io/get-started
- group: start
  title: ''
  type: Login
  url: https://app.every.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.every.io/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.every.io/legal/privacypolicy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/every-io
- group: commercial
  href: https://artifacts.apis.io/every/terms/every-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/every-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/every/privacy/every-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/every-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/every/eligibility/every-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/every-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/every/ai-preferences/every-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/every-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/every/data-license/every-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/every-data-license.yml
created: '2026-07-17'
description: Every is an AI-native, all-in-one back-office and finance platform built for startups, unifying incorporation, business banking and cards, treasury and cash management, global payroll, HR and benefits, AI-assisted bookkeeping, and startup tax preparation (including R&D tax credits) into a single system. It offers free Delaware C-corp formation, business checking with cashback debit cards, treasury-bill and money-market investing, and bundled per-stage plans for new founders through established startups. Backed by Redpoint Ventures. Every does not currently publish a public developer API, SDKs, or developer documentation; this profile captures its identity, commercial, and domain-security surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/every.png
layout: provider
modified: '2026-07-19'
name: Every
nav: Providers
network: true
overview: 'Every is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Payroll, and Human Resources.


  Every''s developer surface includes engineering blog, support, pricing, signup flow, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/every/every-2026-07-25T213744.png
security:
- kind: domain-security
  name: Every Domain Security
  slug: every-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: every
tags:
- Company
- Fintech
- Banking
- Payroll
- Human Resources
- Bookkeeping
- Accounting
- Tax
- Treasury
- Incorporation
- Startups
website: https://www.every.io/
---
