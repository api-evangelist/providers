---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: verified
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Beam's v1 REST payments API — payment links, charges, refunds, transactions, card authorizations (auth/capture/cancel), network tokenization, and Beam Bolt in-person payments.
  name: Beam API v1
  slug: beam-api-v1
artifact_total: 8
asyncapis:
- description: ''
  name: Beam Checkout Webhooks
  slug: beam-checkout-webhooks
collections:
- collection_type: postman
  name: '[For merchant test] Playground (SANDBOX) version 1.14.0'
  slug: postman-beam-checkout-playground
common:
- group: commercial
  href: https://artifacts.apis.io/beam-checkout/plans/beam-checkout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beam-checkout-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.beamcheckout.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.beamcheckout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beamcheckout.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.beamcheckout.com/v1/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.beamcheckout.com/get-started/quickstart
- group: auth
  href: https://artifacts.apis.io/beam-checkout/authentication/beam-checkout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beam-checkout-authentication.yml
- group: design
  href: https://artifacts.apis.io/beam-checkout/conventions/beam-checkout-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beam-checkout-conventions.yml
- group: design
  href: https://artifacts.apis.io/beam-checkout/conventions/beam-checkout-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/beam-checkout-conventions.yml
- group: design
  href: https://artifacts.apis.io/beam-checkout/errors/beam-checkout-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beam-checkout-problem-types.yml
- group: build
  href: https://artifacts.apis.io/beam-checkout/errors/beam-checkout-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/beam-checkout-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/beam-checkout/lifecycle/beam-checkout-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beam-checkout-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.beamcheckout.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.beamcheckout.com/get-started/migrating-from-v0
- group: operate
  href: https://artifacts.apis.io/beam-checkout/changelog/beam-checkout-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beam-checkout-changelog.yml
- group: start
  href: https://artifacts.apis.io/beam-checkout/sandbox/beam-checkout-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/beam-checkout-sandbox.yml
- group: design
  href: https://artifacts.apis.io/beam-checkout/conformance/beam-checkout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beam-checkout-conformance.yml
- group: auth
  href: https://artifacts.apis.io/beam-checkout/conformance/beam-checkout-conformance.yml
  title: ''
  type: Compliance
  url: conformance/beam-checkout-conformance.yml
- group: design
  href: https://artifacts.apis.io/beam-checkout/asyncapi/beam-checkout-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beam-checkout-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/beam-checkout/mcp/beam-checkout-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/beam-checkout-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beam-checkout/llms/beam-checkout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beam-checkout-llms.txt
- group: design
  href: https://artifacts.apis.io/beam-checkout/data-model/beam-checkout-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beam-checkout-data-model.yml
- group: build
  href: https://artifacts.apis.io/beam-checkout/postman/beam-checkout-playground.postman_collection.json
  title: ''
  type: Postman
  url: postman/beam-checkout-playground.postman_collection.json
- group: auth
  href: https://artifacts.apis.io/beam-checkout/security/beam-checkout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beam-checkout-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.beamcheckout.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.beamcheckout.com/getstarted
- group: operate
  title: ''
  type: Support
  url: https://guides.beamcheckout.com/hc/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beamcheckout.com/tncs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beamcheckout.com/privacy
- group: commercial
  href: https://artifacts.apis.io/beam-checkout/terms/beam-checkout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beam-checkout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beam-checkout/privacy/beam-checkout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beam-checkout-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/beam-checkout/deprecation/beam-checkout-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/beam-checkout-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/beam-checkout/eligibility/beam-checkout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beam-checkout-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beam-checkout/ai-preferences/beam-checkout-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beam-checkout-ai-preferences.yml
created: '2026-07-17'
description: Beam is a Thailand-focused payments platform that lets businesses accept payments across in-person and online channels. Its products include Beam Checkout (online payments for social media, websites, and apps via hosted payment links and a Charges API), Beam Bolt (an in-person payment device), and Beam Bridge (embedded payments for partner platforms). Beam supports cards, e-wallets, QR PromptPay, installments, and Alipay+, with card authorization/capture, refunds, tokenization, 3DS, and CIT/MIT recurring flows. The v1 REST API uses HTTP Basic auth (merchantId:apiKey), idempotency keys, HMAC-signed webhooks, and a playground sandbox. Beam states it is PCI DSS compliant and compliant with Bank of Thailand regulations. Backed by Peak XV, Partech, and SeaX Ventures.
finops:
- has_sources: true
  method: derived
  name: Beam Checkout Finops
  primary_unit: transaction
  service_category: ''
  slug: beam-checkout-finops
  template: false
image: https://www.beamcheckout.com/assets/beam-thumbnail.jpg
layout: provider
modified: '2026-07-18'
name: Beam Checkout
nav: Providers
network: true
overview: 'Beam Checkout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Payments, Checkout, and Card Payments.


  The Beam Checkout catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Beam Checkout''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, pricing, and 27 more developer resources.'
plans:
- name: Beam Checkout Plans Pricing
  plan_count: 5
  slug: beam-checkout-plans-pricing
- name: Beam Checkout Price Estimates
  plan_count: 0
  slug: beam-checkout-price-estimates
random_paper: 24
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 19.5
      score: 35.3
      weight: 0.15
    base: 56.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.82
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 64.7
    discoverability: 73.2
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 58.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beam-checkout/beam-checkout-2026-07-25T202537.png
security:
- kind: authentication
  name: Beam Checkout Authentication
  slug: beam-checkout-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Beam Checkout Domain Security
  slug: beam-checkout-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: beam-checkout
tags:
- Company
- Financial Services
- Payments
- Checkout
- Card Payments
- Webhook
- Thailand
- Fintech
website: https://www.beamcheckout.com/
---
