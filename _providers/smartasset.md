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
  href: https://artifacts.apis.io/smartasset/security/smartasset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartasset-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartasset.com/
- group: company
  title: ''
  type: Blog
  url: https://smartasset.com/blog
- group: operate
  title: ''
  type: Support
  url: https://smartasset.com/about#contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartasset.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartasset.com/privacy
- group: commercial
  href: https://artifacts.apis.io/smartasset/terms/smartasset-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartasset-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartasset/privacy/smartasset-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smartasset-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smartasset/eligibility/smartasset-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartasset-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smartasset/ai-preferences/smartasset-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smartasset-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smartasset/data-license/smartasset-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartasset-data-license.yml
created: '2026-07-17'
description: SmartAsset is a financial technology company that runs the largest online marketplace connecting consumers with fiduciary financial advisors. Its SmartAdvisor matching service pairs more than 50,000 retail investors each month with up to three vetted advisors based on geography, investable assets, and preferences, while the SmartAsset Advisor Marketing Platform (AMP) delivers advisors a subscription stream of qualified referrals plus lead automation that syncs into their CRMs (Salesforce, HubSpot, Wealthbox, Redtail, Zoho, Pipedrive, SmartOffice). SmartAsset also publishes a large library of consumer personal-finance calculators and editorial content across taxes, retirement, mortgages, investing, and banking. Backed by a16z and Y Combinator, SmartAsset is a lead-generation and media business and does not currently expose a public developer API.
image: https://d31s10tn3clc14.cloudfront.net/imgs/sa_logo_blue.png
layout: provider
modified: '2026-07-21'
name: SmartAsset
nav: Providers
network: true
overview: 'SmartAsset is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Financial Advisors, and Lead Generation.


  SmartAsset''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smartasset/smartasset-2026-09-02T155909.png
security:
- kind: domain-security
  name: SmartAsset Domain Security
  slug: smartasset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartasset
tags:
- Company
- Financial Services
- Fintech
- Financial Advisors
- Lead Generation
- Personal Finance
- Wealth Management
- Marketplace
website: https://smartasset.com/
---
