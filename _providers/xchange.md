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
  href: https://artifacts.apis.io/xchange/security/xchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://container-xchange.com
- group: company
  title: ''
  type: Blog
  url: https://www.container-xchange.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.container-xchange.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.container-xchange.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.container-xchange.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.container-xchange.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.container-xchange.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.container-xchange.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/container-xchange
- group: agent
  href: https://artifacts.apis.io/xchange/llms/xchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xchange-llms.txt
- group: commercial
  href: https://artifacts.apis.io/xchange/terms/xchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xchange/privacy/xchange-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xchange-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xchange/eligibility/xchange-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xchange-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xchange/ai-preferences/xchange-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xchange-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xchange/data-license/xchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xchange-data-license.yml
created: '2026-07-17'
description: Container xChange is a Hamburg-founded B2B online marketplace and operating platform for shipping containers, where container owners, users, traders, and lessors buy, sell, and lease standard and special containers worldwide. The platform covers container trading, one-way and long-term leasing, payment handling via the xChange Wallet, insurance, container tracking, and market-price insights, plus a live North America container inventory storefront. xChange publishes no public developer API; its xChange Connect integrations (customer supply-listing feeds and depot container-movement reporting) accept data via API or spreadsheet but are onboarded privately through an account manager.
image: https://www.container-xchange.com/xchange-logo-white.svg
layout: provider
modified: '2026-07-21'
name: xChange
nav: Providers
network: true
overview: 'xChange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping Containers, Logistics, Marketplace, and Container Leasing.


  xChange''s developer surface includes engineering blog, support, pricing, signup flow, and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xchange/xchange-2026-09-02T171104.png
security:
- kind: domain-security
  name: xChange Domain Security
  slug: xchange-domain-security
  summary_line: TLSv1.2 · DMARC
slug: xchange
tags:
- Company
- Shipping Containers
- Logistics
- Marketplace
- Container Leasing
- Container Trading
- Supply Chain
- Freight
website: https://container-xchange.com
---
