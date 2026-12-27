---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: company
  title: ''
  type: Website
  url: https://www.settle.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.settle.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.settle.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.settle.co/sign-up/payers/product
- group: operate
  title: ''
  type: Support
  url: https://help.settle.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.settle.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.settle.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.settle.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/settle/security/settle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/settle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/settle/terms/settle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/settle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/settle/privacy/settle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/settle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/settle/eligibility/settle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/settle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/settle/ai-preferences/settle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/settle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/settle/data-license/settle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/settle-data-license.yml
created: '2026-07-17'
description: Settle is a financial operations platform built for consumer packaged goods (CPG) brands and ecommerce companies, unifying procurement, accounts payable automation, and working capital financing in one back office. Teams create and manage purchase orders, track goods received and true landed costs, collect and approve bills, pay vendors with real-time visibility, and access flexible inventory and growth financing ($20K-$15M) underwritten from payables and purchasing data. Founded in 2019 and backed by Ribbit Capital, Kleiner Perkins, and Founders Fund, Settle has funded more than $3 billion to brands. A developer API covering bill pay, payments, and landed-cost data is in early access via a public waitlist.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/settle.png
layout: provider
modified: '2026-07-21'
name: Settle
nav: Providers
network: true
overview: 'Settle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Accounts Payable, and Procurement.


  Settle''s developer surface includes pricing, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.85
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.8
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
screenshot: https://apis.io/screenshots/settle/settle-2026-09-02T155029.png
security:
- kind: domain-security
  name: Settle Domain Security
  slug: settle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: settle
tags:
- Company
- Fintech
- Payments
- Accounts Payable
- Procurement
- Working Capital
- Bill Pay
- Consumer Packaged Goods
- E-Commerce
- Financing
website: https://www.settle.com
---
