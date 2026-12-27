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
  href: https://artifacts.apis.io/zibo/security/zibo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zibo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.azibo.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.azibo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.azibo.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.azibo.com/product-road-map
- group: operate
  title: ''
  type: Support
  url: https://azibo.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app.azibo.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.azibo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.azibo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.azibo.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/zibo/terms/zibo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zibo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zibo/privacy/zibo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zibo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zibo/eligibility/zibo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zibo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zibo/ai-preferences/zibo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zibo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zibo/data-license/zibo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zibo-data-license.yml
created: '2026-07-17'
description: Zibo (operating as Azibo) is a financial services and property-management platform for independent landlords and rental property owners. The company offers a free-to-use platform that bundles rent collection, tenant screening, online rental applications, lease agreements and eSignatures, document storage, maintenance and messaging, banking, and rental-property accounting. Azibo monetizes through interest on cash balances, card-transaction fees, paid lease/eSignature and screening products, and renter subscriptions such as credit-boost programs. The product is delivered as a SaaS web application (app.azibo.com) that integrates third-party providers including Stripe, Plaid, TransUnion, Latchel, and signNow; it does not publish a public developer API, documentation, or SDKs. Zibo was surfaced as a portfolio company of Canaan Partners.
image: https://cdn.prod.website-files.com/642f473d941777c50fefada7/674e2f29d44c51cf6436510f_azibo-open-graph.jpg
layout: provider
modified: '2026-07-21'
name: Zibo
nav: Providers
network: true
overview: 'Zibo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Management, Real Estate, Rentals, and Fintech.


  Zibo''s developer surface includes pricing, engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 15.3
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
screenshot: https://apis.io/screenshots/zibo/zibo-2026-09-02T171724.png
security:
- kind: domain-security
  name: Zibo Domain Security
  slug: zibo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zibo
tags:
- Company
- Property Management
- Real Estate
- Rentals
- Fintech
- Landlord Software
- Rent Collection
- Banking
- Accounting
website: https://www.azibo.com
---
