---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: REST API for creating and managing payment jobs and payments — create, retrieve, and cancel payment jobs; capture, refund, and cancel individual payments; card tokenisation; and recurring payments. Pa
  name: Cashflows Gateway API
  slug: cashflows-gateway-api
- description: REST/JSON API for cardholder-not-present card payments with 3-D Secure support — authorisation, capture, void, refund, credit, IIN lookup, and 3-D Secure version 2 authentication and verification flow
  name: Cashflows Payments API
  slug: cashflows-payments-api
- description: API for connecting directly to the Cashflows acquiring network to authorise card transactions, authenticated with auth_id (Profile/Merchant ID) and auth_pass credential headers.
  name: Cashflows Remote Authentication API
  slug: cashflows-remote-authentication-api
- description: Standalone REST API for PCI-PTS secure Kinetic payment devices, served locally from the terminal (default http://127.0.0.1:8080) under /api/v2 — device info, ping/status, settings, transactions, scree
  name: Cashflows In-Person Payments API
  slug: cashflows-in-person-payments-api
artifact_total: 9
asyncapis:
- description: ''
  name: Cashflows Gateway Webhooks
  slug: cashflows-gateway-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/cashflows/plans/cashflows-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cashflows-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cashflows.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/cashflows/security/cashflows-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashflows-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cashflows.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cashflows.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cashflows.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cashflows.com/api_reference/api_reference_overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cashflows.com/getting_started/getting_started.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cashflows.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cashflows.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.cashflows.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.cashflows.com/contact/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cashflows.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cashflows.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://portal.cashflows.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cashflows
- group: auth
  href: https://artifacts.apis.io/cashflows/authentication/cashflows-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cashflows-authentication.yml
- group: design
  href: https://artifacts.apis.io/cashflows/conventions/cashflows-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cashflows-conventions.yml
- group: design
  href: https://artifacts.apis.io/cashflows/errors/cashflows-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cashflows-problem-types.yml
- group: build
  href: https://artifacts.apis.io/cashflows/errors/cashflows-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/cashflows-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/cashflows/asyncapi/cashflows-gateway-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cashflows-gateway-webhooks.yml
- group: build
  href: https://artifacts.apis.io/cashflows/packages/cashflows-packages.yml
  title: ''
  type: Packages
  url: packages/cashflows-packages.yml
- group: build
  href: https://artifacts.apis.io/cashflows/packages/cashflows-packages.yml
  title: ''
  type: SDKs
  url: packages/cashflows-packages.yml
- group: design
  href: https://artifacts.apis.io/cashflows/lifecycle/cashflows-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cashflows-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/cashflows/sandbox/cashflows-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cashflows-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cashflows/components/cashflows-components.yml
  title: ''
  type: Components
  url: components/cashflows-components.yml
- group: design
  href: https://artifacts.apis.io/cashflows/conformance/cashflows-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cashflows-conformance.yml
- group: design
  href: https://artifacts.apis.io/cashflows/data-model/cashflows-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cashflows-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cashflows/well-known/cashflows-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cashflows-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cashflows/mcp/cashflows-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cashflows-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cashflows/llms/cashflows-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cashflows-llms.txt
- group: other
  href: https://artifacts.apis.io/cashflows/privacy/cashflows-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cashflows-privacy-policy.yml
created: '2026-07-24'
description: Cashflows is a United Kingdom payment gateway and card acquirer, headquartered in London and a principal member of Visa and Mastercard, that helps businesses accept, process, and manage card payments across online, in-app, and in-person channels. Its product family spans a REST Cashflows Gateway (payment jobs, captures, refunds, tokenisation, recurring payments, and webhooks), hosted and embedded checkout, a cardholder-not-present Payments API with 3-D Secure, a Remote Authentication API for connecting to the acquiring network, and an In-Person Payments API served locally from Kinetic PCI-PTS terminals. Cashflows ships a genuine self-serve developer portal at developer.cashflows.com with reference documentation, a dedicated integration/sandbox environment, and webhook-based payment notifications, but it does not publish a downloadable OpenAPI/Swagger definition or a public Postman collection; its API reference is hand-authored HTML. Authentication is header-based (ConfigurationId
  plus a SHA-512 request hash for the Gateway, and auth_id/auth_pass for Remote Authentication) rather than OAuth.
finops:
- has_sources: true
  method: derived
  name: Cashflows Finops
  primary_unit: ''
  service_category: ''
  slug: cashflows-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Cashflows
nav: Providers
network: true
overview: 'Cashflows is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United Kingdom, Payment Gateway, Payment Processing, and Acquiring.


  The Cashflows catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Cashflows'' developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, authentication, and 25 more developer resources.'
plans:
- name: Cashflows Plans Pricing
  plan_count: 0
  slug: cashflows-plans-pricing
random_paper: 10
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 19.5
      score: 30.0
      weight: 0.15
    base: 44.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.92
  coverage:
    artifact_dirs: 25
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 69.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 45.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cashflows/cashflows-2026-07-25T204721.png
security:
- kind: authentication
  name: Cashflows Authentication
  slug: cashflows-authentication
  summary_line: apiKey/http-hash-signature/credential-pair · 3 schemes
- kind: domain-security
  name: Cashflows Domain Security
  slug: cashflows-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cashflows
tags:
- Payments
- United Kingdom
- Payment Gateway
- Payment Processing
- Acquiring
- Card Payments
- In-Person Payments
- 3D Secure
- Recurring Payments
- Webhook
website: https://www.cashflows.com/
---
