---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    event_surface_described: verified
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
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for accepting card payments (NON-3DS and 3D Secure), hosted CheckoutForm and Pay with iyzico flows, iyzico Link, subscriptions, marketplace submerchant payments and payouts, card storage/toke
  name: iyzico Payment API
  slug: iyzico-payment-api
artifact_total: 5
asyncapis:
- description: ''
  name: Iyzico Webhooks
  slug: iyzico-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.iyzico.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iyzico.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.iyzico.com/en/getting-started/preliminaries/api-reference-beta
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.iyzico.com/en/getting-started/welcome
- group: company
  title: ''
  type: Website
  url: https://www.iyzico.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.iyzico.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.iyzico.com/en/support/help-center
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.iyzico.com/en/support/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iyzico
- group: start
  title: ''
  type: SignUp
  url: https://merchant.iyzipay.com/auth/register
- group: start
  title: ''
  type: Login
  url: https://merchant.iyzipay.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iyzico.com/en/general-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iyzico.com/en/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/iyzico/iyzico/overview
- group: operate
  title: ''
  type: StatusPage
  url: https://iyzico.statuspage.io
- group: agent
  href: https://artifacts.apis.io/iyzico/llms/iyzico-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iyzico-llms.txt
- group: build
  href: https://artifacts.apis.io/iyzico/packages/iyzico-packages.yml
  title: ''
  type: Packages
  url: packages/iyzico-packages.yml
- group: build
  href: https://artifacts.apis.io/iyzico/packages/iyzico-packages.yml
  title: ''
  type: SDKs
  url: packages/iyzico-packages.yml
- group: auth
  href: https://artifacts.apis.io/iyzico/authentication/iyzico-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iyzico-authentication.yml
- group: start
  href: https://artifacts.apis.io/iyzico/sandbox/iyzico-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/iyzico-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/iyzico/rate-limits/iyzico-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iyzico-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/iyzico/errors/iyzico-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/iyzico-error-codes.yml
- group: build
  href: https://artifacts.apis.io/iyzico/errors/iyzico-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/iyzico-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/iyzico/asyncapi/iyzico-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/iyzico-webhooks.yml
- group: design
  href: https://artifacts.apis.io/iyzico/conventions/iyzico-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iyzico-conventions.yml
- group: design
  href: https://artifacts.apis.io/iyzico/components/iyzico-components.yml
  title: ''
  type: Components
  url: components/iyzico-components.yml
- group: design
  href: https://artifacts.apis.io/iyzico/conformance/iyzico-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iyzico-conformance.yml
- group: design
  href: https://artifacts.apis.io/iyzico/lifecycle/iyzico-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/iyzico-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/iyzico/lifecycle/iyzico-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/iyzico-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/iyzico/mcp/iyzico-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/iyzico-mcp.yml
- group: auth
  href: https://artifacts.apis.io/iyzico/security/iyzico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iyzico-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/iyzico/terms/iyzico-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iyzico-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iyzico/privacy/iyzico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iyzico-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iyzico/eligibility/iyzico-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iyzico-eligibility.yml
created: '2026-07-17'
description: iyzico is a Turkish payment service provider (part of PayU / Prosus) that gives online businesses a single API and hosted payment surface to accept cards and alternative payment methods across Turkey and cross-border. Its developer platform (docs.iyzico.com, api.iyzipay.com) covers NON-3DS and 3D Secure card payments, the hosted CheckoutForm and Pay with iyzico flows, iyzico Link, subscriptions/recurring billing, a marketplace/submerchant model with payouts, card storage/tokenization, installment and BIN services, reporting, and server-to-server webhooks. Authentication uses an HMACSHA256-signed IYZWSv2 scheme with an apiKey/secretKey pair, and a full sandbox (sandbox-api.iyzipay.com) with published test cards mirrors production. First party SDKs are published for PHP, Python, Node.js, Java, Ruby and .NET plus e-commerce plugins (WooCommerce, Magento 2, PrestaShop, OpenCart).
image: https://www.iyzico.com/en/
layout: provider
modified: '2026-07-19'
name: Iyzico
nav: Providers
network: true
overview: 'Iyzico is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Payment Gateway, and Card Payments.


  The Iyzico catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Iyzico''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 27 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 6
  name: Iyzico Rate Limits
  slug: iyzico-rate-limits
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 47.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.05
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 70.9
    discoverability: 73.2
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 48.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iyzico/iyzico-2026-07-25T223026.png
security:
- kind: authentication
  name: Iyzico Authentication
  slug: iyzico-authentication
  summary_line: custom-hmac · 1 scheme
- kind: domain-security
  name: Iyzico Domain Security
  slug: iyzico-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iyzico
tags:
- Company
- Payments
- Fintech
- Payment Gateway
- Card Payments
- Checkout
- Subscription
- Marketplace
- Turkey
- 3D Secure
website: https://www.iyzico.com/en/
---
