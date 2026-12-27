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
  href: https://artifacts.apis.io/trim/security/trim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onemainmymoney.com/
- group: operate
  title: ''
  type: Support
  url: https://onemainmymoney.zendesk.com/
- group: start
  title: ''
  type: SignUp
  url: https://go.onemainmymoney.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://go.onemainmymoney.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onemainmymoney.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onemainfinancial.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asktrim
- group: agent
  href: https://artifacts.apis.io/trim/llms/trim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trim-llms.txt
- group: commercial
  href: https://artifacts.apis.io/trim/terms/trim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trim/eligibility/trim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trim-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trim/ai-preferences/trim-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trim-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trim/data-license/trim-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trim-data-license.yml
created: '2026-07-17'
description: Trim is a consumer fintech company founded in 2015 that built an automated personal finance assistant which finds and cancels unwanted subscriptions, negotiates bills such as cable and internet, and automates savings for its users. Trim was backed by Version One Ventures and was acquired by OneMain Financial; its former asktrim.com home now redirects to OneMain MyMoney (onemainmymoney.com), where the product lives on as a personalized money insights and expense tracking app. Trim/MyMoney is a consumer application and does not publish a public developer API.
image: https://avatars.githubusercontent.com/u/20236547
layout: provider
modified: '2026-07-21'
name: Trim
nav: Providers
network: true
overview: 'Trim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Subscription Management, and Bill Negotiation.


  Trim''s developer surface includes support, signup flow, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/trim/trim-2026-10-11T193748.png
security:
- kind: domain-security
  name: Trim Domain Security
  slug: trim-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trim
tags:
- Company
- Fintech
- Personal Finance
- Subscription Management
- Bill Negotiation
- Savings
- Consumer Finance
website: https://www.onemainmymoney.com/
---
