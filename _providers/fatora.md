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
  band: agent-aware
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
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fatora's REST API for hosted-checkout payment collection, card tokenization, refunds and payment verification, plus CRUD over invoices, clients and products and AI content helpers. Payment endpoints a
  name: Fatora REST API
  slug: fatora-rest-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/fatora/security/fatora-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fatora-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fatora.io/ar/security/
- group: company
  title: ''
  type: Website
  url: https://fatora.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fatora.io/api/
- group: docs
  title: ''
  type: Documentation
  url: https://fatora.io/api/
- group: docs
  title: ''
  type: APIReference
  url: https://fatora-api.stoplight.io/docs/API-reference/ZG9jOjE-fatora-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://fatora.io/api/introduction.php
- group: auth
  href: https://artifacts.apis.io/fatora/authentication/fatora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fatora-authentication.yml
- group: build
  href: https://artifacts.apis.io/fatora/packages/fatora-packages.yml
  title: ''
  type: SDKs
  url: packages/fatora-packages.yml
- group: build
  href: https://artifacts.apis.io/fatora/packages/fatora-packages.yml
  title: ''
  type: Packages
  url: packages/fatora-packages.yml
- group: start
  href: https://artifacts.apis.io/fatora/sandbox/fatora-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fatora-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fatora/errors/fatora-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fatora-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fatora/conventions/fatora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fatora-conventions.yml
- group: design
  href: https://artifacts.apis.io/fatora/data-model/fatora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fatora-data-model.yml
- group: design
  href: https://artifacts.apis.io/fatora/lifecycle/fatora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fatora-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fatora/security/fatora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fatora-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fatora/llms/fatora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fatora-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MaktApp
- group: commercial
  title: ''
  type: Pricing
  url: https://fatora.io/ar/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.fatora.io/register/
- group: start
  title: ''
  type: Login
  url: https://app.fatora.io/login/
- group: operate
  title: ''
  type: Support
  url: https://fatora.io/ar/help-center/
- group: operate
  title: ''
  type: HelpCenter
  url: https://fatora.io/ar/help-center/
- group: company
  title: ''
  type: Blog
  url: https://fatora.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fatora.io/ar/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fatora.io/en/privacy-en/
- group: commercial
  href: https://artifacts.apis.io/fatora/terms/fatora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fatora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fatora/privacy/fatora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fatora-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fatora/compliance/fatora-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fatora-compliance.yml
- group: other
  href: https://artifacts.apis.io/fatora/eligibility/fatora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fatora-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fatora/ai-preferences/fatora-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fatora-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fatora/data-license/fatora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fatora-data-license.yml
created: '2026-07-17'
description: Fatora is a Qatar-based online invoicing and payment platform operated by MaktApp, serving more than 120,000 merchants across Arabic-speaking markets in the Gulf and wider MENA region. It combines professional invoicing, a hosted online store, POS/cashier tooling, WhatsApp/SMS/email payment links, and a card payment gateway (routing through processors such as Stripe, TAP and TESS) behind a single merchant account. Fatora publishes a REST API at api.fatora.io/v1 for programmatic checkout, tokenization, refunds and payment verification, plus full CRUD over invoices, clients and products, and AI helpers for product content. First-party SDKs are provided for PHP, Laravel, .NET, JavaScript, React, iOS, Android and Ionic, alongside ready-made plugins for WooCommerce, Magento, OpenCart, PrestaShop, Shopify and Wix. This profile was enriched from Fatora's public developer surface.
image: https://fatora.io/assets/img/logo/fatora-logo.png
layout: provider
modified: '2026-07-19'
name: Fatora
nav: Providers
network: true
overview: 'Fatora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Invoicing, Payment Gateway, E-Commerce, and Billing.


  Fatora''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, pricing, signup flow, and 25 more developer resources.'
random_paper: 37
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 19.5
      score: 18.6
      weight: 0.15
    base: 35.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.39
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - qatar
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 35.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fatora/fatora-2026-07-25T214251.png
security:
- kind: authentication
  name: Fatora Authentication
  slug: fatora-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Fatora Domain Security
  slug: fatora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Fatora Trust Center
  slug: fatora-trust-center
  summary_line: PCI DSS
slug: fatora
tags:
- Payments
- Invoicing
- Payment Gateway
- E-Commerce
- Billing
- Fintech
- Checkout
- MENA
- Qatar
- Software-as-a-Service
website: https://fatora.io
---
