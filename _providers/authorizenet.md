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
    agent_skills: documented
    agentic_access: derived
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Authorize.net Agentic Access
  operation_count: 1
  slug: authorizenet-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Payment gateway API for accepting credit card and eCheck.Net payments, storing customer payment profiles (CIM), recurring billing (ARB), hosted/tokenized card capture (Accept.js / Accept Hosted), tran
  name: Authorize.net API
  slug: authorizenet-api
- description: The Authorize.net Payment API enables merchants to process credit card, debit card, eCheck, Apple Pay, Google Pay, and PayPal transactions via a POST-based XML/JSON API with API Login ID and Transacti
  name: Authorize.net Payment API
  slug: authorize-net-payment-api
- description: The Authorize.net Automated Recurring Billing (ARB) API enables merchants to create, update, and cancel subscription-based payment schedules for recurring charges.
  name: Authorize.net Recurring Billing API
  slug: authorize-net-recurring-billing-api
- description: The Authorize.net Customer Information Manager (CIM) API enables secure storage and management of customer payment profiles including credit cards and bank accounts for reuse in future transactions.
  name: Authorize.net Customer Profiles API
  slug: authorize-net-customer-profiles-api
- description: Authorize.net Webhooks deliver real-time event notifications for transaction, subscription, and fraud management events to merchant-configured HTTP endpoints.
  name: Authorize.net Webhooks
  slug: authorize-net-webhooks
- baseURL: https://api.authorize.net
  baseurl_source: declared
  description: Charge, authorize, capture, void and refund transactions.
  name: Authorize.net Transactions API
  phrasing_intents:
  - id: submitRequest
    intent: Send an API request to Authorize.Net
    question: How do I send an API request to Authorize.Net?
  phrasing_ops: 1
  slug: authorizenet-transactions-api
artifact_total: 15
asyncapis:
- description: ''
  name: Authorizenet Webhooks
  slug: authorizenet-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/authorizenet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/authorizenet/agentic-access/authorizenet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/authorizenet-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/authorizenet/plans/authorizenet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/authorizenet-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/authorizenet/rules/authorizenet-rules.yml
  title: ''
  type: Spectral
  url: rules/authorizenet-rules.yml
- group: design
  href: https://artifacts.apis.io/authorizenet/json-ld/authorizenet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/authorizenet-context.jsonld
- group: design
  href: https://artifacts.apis.io/authorizenet/vocabulary/authorizenet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/authorizenet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/authorizenet/data-model/authorizenet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/authorizenet-data-model.yml
- group: other
  href: https://artifacts.apis.io/authorizenet/overlays/authorizenet-transactions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/authorizenet-transactions-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/authorizenet/hosts/authorizenet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/authorizenet-hosts.yml
- group: build
  href: https://artifacts.apis.io/authorizenet/integrations/authorizenet-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/authorizenet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/authorizenet/vendors/authorizenet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/authorizenet-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.authorize.net/blog/features.html
- group: other
  href: https://artifacts.apis.io/authorizenet/capabilities/authorizenet-capability-edges.yml
  title: Authorize.net Business Capability Map
  type: CapabilityMap
  url: capabilities/authorizenet-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/authorizenet/security/authorizenet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authorizenet-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.authorize.net/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.authorize.net/api/reference/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.authorize.net/api/reference/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.authorize.net/hello_world.html
- group: operate
  title: ''
  type: Support
  url: https://developer.authorize.net/support.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AuthorizeNet
- group: company
  title: ''
  type: Website
  url: https://www.authorize.net/
- group: start
  title: ''
  type: SignUp
  url: https://www.authorize.net/sign-up.html
- group: start
  title: ''
  type: Login
  url: https://account.authorize.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.authorize.net/sign-up/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.authorize.net/about-us/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.authorize.net/about-us/privacy.html
- group: build
  title: ''
  type: Postman
  url: https://github.com/AuthorizeNet/webhooks-postman-collection
- group: operate
  title: ''
  type: StatusPage
  url: https://status.authorize.net/
- group: build
  href: https://artifacts.apis.io/authorizenet/packages/authorizenet-packages.yml
  title: ''
  type: Packages
  url: packages/authorizenet-packages.yml
- group: build
  href: https://artifacts.apis.io/authorizenet/packages/authorizenet-packages.yml
  title: ''
  type: SDKs
  url: packages/authorizenet-packages.yml
- group: agent
  href: https://artifacts.apis.io/authorizenet/mcp/authorizenet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/authorizenet-mcp.yml
- group: design
  href: https://artifacts.apis.io/authorizenet/lifecycle/authorizenet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/authorizenet-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/authorizenet/sandbox/authorizenet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/authorizenet-sandbox.yml
- group: design
  href: https://artifacts.apis.io/authorizenet/asyncapi/authorizenet-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/authorizenet-webhooks.yml
- group: build
  href: https://artifacts.apis.io/authorizenet/errors/authorizenet-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/authorizenet-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/authorizenet/errors/authorizenet-decline-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/authorizenet-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/authorizenet/conformance/authorizenet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/authorizenet-conformance.yml
- group: auth
  href: https://artifacts.apis.io/authorizenet/authentication/authorizenet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/authorizenet-authentication.yml
- group: design
  href: https://artifacts.apis.io/authorizenet/conventions/authorizenet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/authorizenet-conventions.yml
- group: design
  href: https://artifacts.apis.io/authorizenet/conventions/authorizenet-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/authorizenet-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/authorizenet/terms/authorizenet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/authorizenet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/authorizenet/eligibility/authorizenet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/authorizenet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/authorizenet/data-license/authorizenet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/authorizenet-data-license.yml
coverage:
  checked: '2026-12-14'
  detail: Documentation pages are HTML rendered without a machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://developer.authorize.net/api/reference/index.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Authorize.net is a payment gateway operated by Visa (Visa Acceptance Solutions) that lets merchants and platforms accept credit card and eCheck.Net payments online, in person, and through mobile apps. Its developer platform exposes a transaction API (the XML/JSON gateway at /xml/v1 and a REST surface at /rest/v1) for one-time and recurring payments, the Customer Information Manager (CIM) for stored payment profiles, Accept.js and Accept Hosted for tokenized/hosted card capture, Automated Recurring Billing (ARB), transaction reporting, fraud detection (Advanced Fraud Detection Suite), and webhooks for asynchronous event notifications. Official server SDKs ship for PHP, .NET, Java, Python, Node.js, and Ruby, plus Accept mobile SDKs for iOS and Android. Authentication uses merchant API Login ID + Transaction Key, with OAuth 2.0 available for partner/Accept integrations. Added to the API Evangelist network from an Insight Partners portfolio lead and enriched from Authorize.net's
  public developer surface.
image: https://www.authorize.net/content/dam/authorize/images/logos/anet-logo.png
json_schemas:
- name: AnetApiRequest
  property_count: 0
  slug: authorizenet-anet-api-request
- name: AnetApiResponse
  property_count: 1
  slug: authorizenet-anet-api-response
jsonld:
- class_count: 4
  name: Authorizenet Context
  property_count: 10
  slug: authorizenet-context
layout: provider
modified: '2026-07-18'
name: Authorize.net
nav: Providers
network: true
overview: 'Authorize.net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Transactions API, and 5 more. Tagged areas include Company, Payments, Payment Gateway, Credit Cards, and E-Commerce.


  The Authorize.net catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Authorize.net''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, pricing, and 36 more developer resources.'
plans:
- name: Authorize.net Plans Pricing
  plan_count: 3
  slug: authorizenet-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Authorize.net API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: authorizenet-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 19.5
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.77
  coverage:
    artifact_dirs: 36
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 19.5
    developer_ergonomics: 69.1
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/authorizenet/authorizenet-2026-07-25T201810.png
security:
- kind: authentication
  name: Authorize.net Authentication
  slug: authorizenet-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Authorize.net Domain Security
  slug: authorizenet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: authorizenet
tags:
- Company
- Payments
- Payment Gateway
- Credit Cards
- E-Commerce
- Recurring Billing
- Fraud Prevention
- Webhook
- Financial Services
website: https://www.authorize.net/
---
