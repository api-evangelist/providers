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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://jaris.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jaris.io/developer-overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jaris.com
- group: start
  title: ''
  type: GettingStarted
  url: https://jaris.io/developer-overview
- group: start
  title: ''
  type: Login
  url: https://partner.jaris.com/
- group: company
  title: ''
  type: Blog
  url: https://jaris.io/news/
- group: operate
  title: ''
  type: Support
  url: https://jaris.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://jaris.io/platform/overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jaris.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jaris.io/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jaris.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.jaris.com/
- group: auth
  href: https://artifacts.apis.io/jaris/authentication/jaris-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jaris-authentication.yml
- group: design
  href: https://artifacts.apis.io/jaris/lifecycle/jaris-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jaris-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/jaris/well-known/jaris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jaris-well-known.yml
- group: auth
  href: https://artifacts.apis.io/jaris/well-known/jaris-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jaris-security.txt
- group: agent
  href: https://artifacts.apis.io/jaris/llms/jaris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jaris-llms.txt
- group: auth
  href: https://artifacts.apis.io/jaris/security/jaris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jaris-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jaris/security/jaris-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jaris-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://jaris.io/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/jaris/terms/jaris-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jaris-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jaris/privacy/jaris-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jaris-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jaris/compliance/jaris-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jaris-compliance.yml
- group: other
  href: https://artifacts.apis.io/jaris/eligibility/jaris-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jaris-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jaris/ai-preferences/jaris-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jaris-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jaris/data-license/jaris-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jaris-data-license.yml
created: '2026-07-17'
description: Jaris is an embedded-finance infrastructure company that lets payment processors, ISOs, payment service providers, and SaaS platforms embed and launch a suite of financial products through a single integration. Jaris is not a bank; deposits are held and loans are issued through First Internet Bank of Indiana (FDIC member). Its three integrated offerings are Business Loans with same-day funding, Instant Payouts giving merchants early access to earned revenue, and Banking Services (deposit accounts). Supporting capabilities include intelligent merchant onboarding with automated KYB/KYC, managed settlements with real-time control across payment processors, and white-labeled embeddable UI components (Jaris Connect / Jaris UI). Developers integrate via an API-key model generated in the Jaris Dashboard, embedding a brandable UI in a few lines of JavaScript. The public developer reference is hosted on a password-gated ReadMe portal, so no machine-readable OpenAPI is available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jaris.png
layout: provider
modified: '2026-07-19'
name: Jaris
nav: Providers
network: true
overview: 'Jaris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Embedded Finance, Fintech, Payments, and Lending.


  Jaris'' developer surface includes documentation, getting-started guide, engineering blog, support, pricing, authentication, and 20 more developer resources.'
random_paper: 17
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 19.5
      score: 26.1
      weight: 0.15
    base: 28.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 29.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jaris/jaris-2026-07-25T223054.png
security:
- kind: authentication
  name: Jaris Authentication
  slug: jaris-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Jaris Domain Security
  slug: jaris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jaris Vulnerability Disclosure
  slug: jaris-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Jaris Trust Center
  slug: jaris-trust-center
  summary_line: trust center published
slug: jaris
tags:
- Company
- Embedded Finance
- Fintech
- Payments
- Lending
- Banking as a Service
- Instant Payouts
- Merchant Onboarding
- KYB
- Settlement
website: https://jaris.io/
---
