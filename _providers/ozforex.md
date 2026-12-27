---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful partner API for international mass payments — live FX rate quotes, recipient account management, and automated payment processing to 170+ countries in 50+ currencies. Authenticated with API ke
  name: OFX Payments API
  slug: ofx-payments-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.ofx.com/en-us/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ofx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ofx.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ofx.com/en-us/partner-with-us/api/
- group: start
  title: ''
  type: SignUp
  url: https://app.ofx.com/registration
- group: start
  title: ''
  type: Login
  url: https://app.ofx.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ofx.com/en-us/transfer-rates/
- group: operate
  title: ''
  type: Support
  url: https://www.ofx.com/en-us/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.ofx.com/en-us/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ofx.com/en-us/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ofx.com/en-us/legal/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.ofx.com/en-us/legal/sanctions-compliance-resources/
- group: auth
  href: https://artifacts.apis.io/ozforex/authentication/ozforex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ozforex-authentication.yml
- group: start
  href: https://artifacts.apis.io/ozforex/sandbox/ozforex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ozforex-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ozforex/conventions/ozforex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ozforex-conventions.yml
- group: design
  href: https://artifacts.apis.io/ozforex/conformance/ozforex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ozforex-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ozforex/security/ozforex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ozforex-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ozforex/well-known/ozforex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ozforex-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/ozforex/terms/ozforex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ozforex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ozforex/privacy/ozforex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ozforex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ozforex/eligibility/ozforex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ozforex-eligibility.yml
created: '2026-07-17'
description: 'OFX (formerly OzForex) is a global money-transfer and international-payments company that has been moving and managing money globally for over 25 years, trading as USForex Inc. in North America. Beyond consumer and business FX, OFX offers a partner Payments API: a RESTful API for international mass payments to 170+ countries in 50+ currencies, covering live exchange-rate quotes, recipient account management, and automated payment processing for invoices, payroll, and bulk supplier payments. Developers can build and test against an open sandbox environment before going live, authenticating with API keys. OFX is a registered Money Service Business with FinCEN (NMLS #1021624) and a licensed money transmitter across multiple U.S. states.'
image: https://www.ofx.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: OFX (OzForex)
nav: Providers
network: true
overview: 'OFX (OzForex) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Money Transfer, Foreign Exchange, and International Payments.


  OFX (OzForex)''s developer surface includes documentation, getting-started guide, signup flow, pricing, support, engineering blog, authentication, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    base: 24.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 25.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ozforex/ozforex-2026-08-07T191224.png
security:
- kind: authentication
  name: OFX (OzForex) Authentication
  slug: ozforex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OFX (OzForex) Domain Security
  slug: ozforex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ozforex
tags:
- Company
- Consumer
- Money Transfer
- Foreign Exchange
- International Payments
- Payments
- Currency
- Fintech
website: https://www.ofx.com/en-us/
---
