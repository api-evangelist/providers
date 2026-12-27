---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/bite-data/plans/bite-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bite-data-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://bitedata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bitedata.io/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://bitedata.io/wiki/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://bitedata.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.bitedata.io
- group: operate
  title: ''
  type: Support
  url: https://bitedata.io/contact
- group: company
  title: ''
  type: Blog
  url: https://bitedata.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitedata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitedata.io/privacy
- group: operate
  href: https://artifacts.apis.io/bite-data/changelog/bite-data-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bite-data-changelog.yml
- group: agent
  href: https://artifacts.apis.io/bite-data/llms/bite-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bite-data-llms.txt
- group: auth
  href: https://artifacts.apis.io/bite-data/security/bite-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bite-data-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bite-data/terms/bite-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bite-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bite-data/privacy/bite-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bite-data-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bite-data/eligibility/bite-data-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bite-data-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bite-data/ai-preferences/bite-data-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bite-data-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bite-data/data-license/bite-data-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bite-data-data-license.yml
created: '2026-07-17'
description: 'BITE Data is an AI-native trade compliance platform for global commerce, built by regulatory and national-security data veterans and backed by Techstars and Refashiond Ventures (Leesburg, Virginia). BITE helps import/export teams, brokers, and supply-chain operators monitor, analyze, and manage risk across the trade lifecycle: AI-driven HTS/ECCN classification for SKUs and BOMs, tariff and duty lookups, IEEPA/Section 301 refund analysis, ACE report auditing, restricted-party and sanctions screening, UFLPA forced-labor and beneficial-ownership checks, and continuous compliance monitoring with alerts. The platform is offered as self-service web tooling (Standard, Pro, Business) with Enterprise ERP/TMS integration via secure API feeds; there is no public developer API specification at this time.'
image: https://bitedata.io/assets/logo-dark-DSsZ73gN.png
layout: provider
modified: '2026-07-18'
name: BITE Data
nav: Providers
network: true
overview: 'BITE Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trade Compliance, Customs, Tariffs, and HTS Classification.


  BITE Data''s developer surface includes documentation, getting-started guide, pricing, signup flow, support, engineering blog, changelog, and 11 more developer resources.'
plans:
- name: BITE Data Plans Pricing
  plan_count: 4
  slug: bite-data-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 26.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.1
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 25.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bite-data/bite-data-2026-07-25T203146.png
security:
- kind: domain-security
  name: BITE Data Domain Security
  slug: bite-data-domain-security
  summary_line: TLSv1.3
slug: bite-data
tags:
- Company
- Trade Compliance
- Customs
- Tariffs
- HTS Classification
- Export Control
- Sanctions Screening
- Supply Chain
- Risk Management
- Artificial Intelligence
website: https://bitedata.io/
---
