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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.monarch.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.monarch.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.monarch.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.monarch.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monarch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monarch.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.monarch.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.monarch.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.monarch.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.monarch.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.monarch.com/whats-new
- group: operate
  href: https://artifacts.apis.io/monarch-money/changelog/monarch-money-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/monarch-money-changelog.yml
- group: design
  href: https://artifacts.apis.io/monarch-money/lifecycle/monarch-money-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monarch-money-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://www.monarch.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.monarch.com/security
- group: auth
  href: https://artifacts.apis.io/monarch-money/security/monarch-money-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monarch-money-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/monarch-money/security/monarch-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monarch-money-domain-security.yml
- group: build
  href: https://artifacts.apis.io/monarch-money/packages/monarch-money-packages.yml
  title: ''
  type: Packages
  url: packages/monarch-money-packages.yml
- group: agent
  href: https://artifacts.apis.io/monarch-money/well-known/monarch-money-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monarch-money-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/monarch-money/terms/monarch-money-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monarch-money-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monarch-money/privacy/monarch-money-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monarch-money-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monarch-money/compliance/monarch-money-compliance.yml
  title: ''
  type: Attestations
  url: compliance/monarch-money-compliance.yml
- group: other
  href: https://artifacts.apis.io/monarch-money/eligibility/monarch-money-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monarch-money-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monarch-money/ai-preferences/monarch-money-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monarch-money-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monarch-money/data-license/monarch-money-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monarch-money-data-license.yml
created: '2026-07-17'
description: Monarch (formerly Monarch Money) is a subscription personal-finance app for budgeting, net-worth and account tracking, investment monitoring, goals, forecasting, and collaborative money management for couples and financial professionals. Backed by Accel and Forerunner Ventures, it connects to users' bank, credit-card, loan, and investment accounts through vetted aggregation partners with read-only permissions, and positions itself as a privacy-first, ad-free alternative to Mint and similar apps. Monarch publishes no documented public developer API; programmatic access exists only via an unofficial community Python library that reverse-engineers the app's private GraphQL backend. The company operates a public status page, a SafeBase Trust Center, and is SOC 2 Type 2 certified. This profile was surfaced as a VC portfolio lead and enriched from Monarch's public web surface.
image: https://cdn.sanity.io/images/mdewiujj/production/42e4e4b2c48f8120fd3102146cfb6cd334b3fd8a-1200x630.jpg
layout: provider
modified: '2026-07-20'
name: Monarch Money
nav: Providers
network: true
overview: 'Monarch Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Budgeting, and Money Management.


  Monarch Money''s developer surface includes pricing, signup flow, engineering blog, support, changelog, and 20 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 23.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.77
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 35.7
  previous_composite: 23.8
  provenance: null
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
screenshot: https://apis.io/screenshots/monarch-money/monarch-money-2026-08-07T184137.png
security:
- kind: domain-security
  name: Monarch Money Domain Security
  slug: monarch-money-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Monarch Money Trust Center
  slug: monarch-money-trust-center
  summary_line: SOC 2
slug: monarch-money
tags:
- Company
- Fintech
- Personal Finance
- Budgeting
- Money Management
- Consumer
- Trust Center
website: https://www.monarch.com/
---
