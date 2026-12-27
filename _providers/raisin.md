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
- group: company
  title: ''
  type: Blog
  url: https://www.raisin.com/en-us/press/
- group: company
  title: ''
  type: Website
  url: https://www.raisin.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.raisin.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app.raisin.com/en-us/auth/register/
- group: start
  title: ''
  type: Login
  url: https://app.raisin.com/en-us/auth/login/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.raisin.com/en-us/explore-products/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets-us.raisin.com/en-us/raisin_terms_of_service_cash_account.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assets-us.raisin.com/en-us/privacy_policy.pdf
- group: auth
  href: https://artifacts.apis.io/raisin/security/raisin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raisin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/raisin/terms/raisin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raisin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raisin/privacy/raisin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raisin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raisin/eligibility/raisin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raisin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/raisin/ai-preferences/raisin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/raisin-ai-preferences.yml
created: '2026-07-17'
description: Raisin is a fintech savings and investment marketplace that gives consumers access to high-yield savings accounts, CDs, and cash deposit products from a network of banks and credit unions through a single account and login. Founded in Berlin (originally as WeltSparen / SavingGlobal) and operating in the US, Germany, and across Europe, Raisin connects more than one million customers with partner banks, handling onboarding, KYC, account management, and deposit brokerage. Its sister entity Raisin Bank provides a Banking-as-a-Service platform for fintechs. Raisin exposes no public, self-serve developer API or documentation portal; integrations are partner-only and its consumer surface is web and mobile apps. Backed by Index Ventures and Ribbit Capital, this profile was added to the API Evangelist network as a fintech portfolio lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/raisin.png
layout: provider
modified: '2026-10-06'
name: Raisin
nav: Providers
network: true
overview: 'Raisin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Savings, Deposits, and Banking.


  Raisin''s developer surface includes engineering blog, signup flow, pricing, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/raisin/raisin-2026-09-02T152831.png
security:
- kind: domain-security
  name: Raisin Domain Security
  slug: raisin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raisin
tags:
- Company
- Fintech
- Savings
- Deposits
- Banking
- Marketplace
- Banking as a Service
- Wealth
website: https://www.raisin.com
---
