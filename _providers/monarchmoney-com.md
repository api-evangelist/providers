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
artifact_total: 3
common:
- group: start
  title: ''
  type: Login
  url: https://app.monarch.com/login
- group: commercial
  href: https://artifacts.apis.io/monarchmoney-com/plans/monarchmoney-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monarchmoney-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.monarch.com/security
- group: agent
  href: https://artifacts.apis.io/monarchmoney-com/llms/monarchmoney-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monarchmoney-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/monarchmoney-com/well-known/monarchmoney-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monarchmoney-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/monarchmoney-com/hosts/monarchmoney-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monarchmoney-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/monarchmoney-com/vendors/monarchmoney-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monarchmoney-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monarch.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.monarch.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.monarch.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monarch.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.monarch.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.monarch.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.monarch.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.monarch.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.monarch.com/onboarding-welcome-proxy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.monarchmoney.com/
- group: auth
  href: https://artifacts.apis.io/monarchmoney-com/security/monarchmoney-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monarchmoney-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/monarchmoney-com/security/monarchmoney-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monarchmoney-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.monarchmoney.com/
- group: commercial
  href: https://artifacts.apis.io/monarchmoney-com/terms/monarchmoney-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monarchmoney-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monarchmoney-com/privacy/monarchmoney-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monarchmoney-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monarchmoney-com/compliance/monarchmoney-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/monarchmoney-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/monarchmoney-com/eligibility/monarchmoney-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monarchmoney-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monarchmoney-com/ai-preferences/monarchmoney-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monarchmoney-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monarchmoney-com/data-license/monarchmoney-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monarchmoney-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.monarch.com/mcp
  - status: 403
    url: https://docs.monarchmoney.com/api/mcp
  - status: 403
    url: https://www.monarch.com/mcp/v1
  - status: 200
    url: https://www.monarchmoney.com/
  reason: partner-login
  state: gated
created: '2026-10-21'
description: Monarch provides a personal finance app that lets users connect bank accounts, credit cards, loans, real estate, and investments to view all financial data in one place. The app offers tracking, budgeting, goal planning, and collaborative features for partners or advisors at no extra cost. It is available on web, iOS, and Android and syncs with over 13,000 financial institutions.
image: https://cdn.sanity.io/images/mdewiujj/production/42e4e4b2c48f8120fd3102146cfb6cd334b3fd8a-1200x630.jpg?rect=0,2,1200,627&w=1200&h=627&fit=crop&auto=format
layout: provider
modified: '2026-10-21'
name: Monarch Money
nav: Providers
network: true
overview: 'Monarch Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Finance, Budgeting, and Financial Planning.


  Monarch Money''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Monarch Money Plans Pricing
  plan_count: 2
  slug: monarchmoney-com-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 28.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monarchmoney-com/monarchmoney-com-2026-11-03T135824.png
security:
- kind: domain-security
  name: Monarch Money Domain Security
  slug: monarchmoney-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Monarch Money Trust Center
  slug: monarchmoney-com-trust-center
  summary_line: SOC 2
slug: monarchmoney-com
tags:
- Personal Finance
- Budgeting
- Financial Planning
website: https://www.monarchmoney.com/
---
