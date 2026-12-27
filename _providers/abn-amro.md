---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Tikkie API lets Tikkie Business customers programmatically create payment requests, send them to end-payers, and receive notifications when payments complete. Authentication uses an API token (Bus
  name: Tikkie API
  slug: tikkie
- description: PSD2-compliant Payment Initiation Service (PIS) API allowing licensed Third Party Providers (TPPs) to initiate SEPA payments from an ABN AMRO retail or business customer account and retrieve status. R
  name: Payment Initiation (PSD2) API
  slug: payment-initiation-psd2
- description: Corporate / business-account payment API used by ABN AMRO commercial customers to initiate payments from their own corporate accounts and retrieve transaction status. Uses OAuth 2.0 client-credentials
  name: Business Account Payment API
  slug: business-account-payment
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/abn-amro/plans/abn-amro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abn-amro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abn-amro/rate-limits/abn-amro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abn-amro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abn-amro/finops/abn-amro-finops.yml
  title: ''
  type: FinOps
  url: finops/abn-amro-finops.yml
- group: auth
  href: https://artifacts.apis.io/abn-amro/security/abn-amro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abn-amro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/abn-amro/security/abn-amro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abn-amro-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ABNAMRO
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abn-amro
- group: company
  title: ''
  type: Website
  url: https://www.abnamro.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.abnamro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.abnamro.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.abnamro.com/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.abnamro.com/content/terms-and-conditions
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
created: '2026-05-05'
description: A Dutch banking and financial services group serving retail, private, and corporate clients across Europe. ABN AMRO publishes a public developer portal exposing PSD2 Open Banking, Tikkie payment-request, and corporate payment APIs.
features:
- description: Create Tikkie payment requests and receive callbacks when an end-payer settles them.
  name: Payment Requests
- description: Initiate SEPA Credit Transfer and SEPA Instant payments under PSD2 PIS for both retail and business accounts.
  name: PSD2 Payment Initiation
- description: Submit own-account corporate payments and retrieve detailed transaction status.
  name: Corporate Payments
- description: Authorization Code (with PKCE) and Client Credentials flows for licensed TPPs and direct business clients.
  name: OAuth 2.0 Authorization
- description: PSD2 production access uses qualified eIDAS certificates (QWAC + QSeal) for transport and signing.
  name: eIDAS Certificate Onboarding
- description: Public sandbox with test certificates and synthetic accounts for all PSD2 and business-payment APIs.
  name: Sandbox
finops:
- has_sources: true
  method: generated
  name: ABN AMRO Finops
  primary_unit: ''
  service_category: Financial Services / Open Banking
  slug: abn-amro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abn-amro.png
integrations:
- description: ABN AMRO subsidiary providing the Tikkie consumer and business payment-request product.
  name: Tikkie
- description: Common European PSD2 specification used by ABN AMRO and most Dutch and German banks.
  name: Berlin Group XS2A
- description: PSD2 aggregators (e.g., Tink, TrueLayer, Plaid Europe) connect to ABN AMRO via the PSD2 endpoints.
  name: Open Banking Aggregators
layout: provider
modified: '2026-05-16'
name: ABN AMRO
nav: Providers
network: true
overview: 'ABN AMRO is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Banks, European Banking, Open Banking, and PSD2.


  ABN AMRO''s developer surface includes developer portal, documentation, getting-started guide, authentication, and 8 more developer resources.'
plans:
- name: ABN AMRO Plans Pricing
  plan_count: 3
  slug: abn-amro-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: ABN AMRO Rate Limits
  slug: abn-amro-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 20.4
      score: 21.8
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 62.5
    operational_transparency: 19.0
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abn-amro/abn-amro-2026-06-20T163250.png
security:
- kind: domain-security
  name: ABN AMRO Domain Security
  slug: abn-amro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ABN AMRO Vulnerability Disclosure
  slug: abn-amro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: abn-amro
tags:
- Finance
- Banks
- European Banking
- Open Banking
- PSD2
- Payments
use_cases:
- description: Use Tikkie to send a one-off or recurring payment request to a customer over a link instead of card-present checkout.
  name: Merchant Payment Collection
- description: Use PSD2 Payment Initiation as a low-cost alternative to card rails for e-commerce checkout in the Netherlands and EU.
  name: Account-to-Account Checkout
- description: Automate payroll, supplier payments, and treasury transfers from ABN AMRO business accounts.
  name: Corporate Treasury Automation
- description: PSD2 TPPs (PISP role) routing customer-authorized payments through ABN AMRO as one of the Dutch banks they cover.
  name: TPP Aggregation
website: https://www.abnamro.com/
---
