---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Wompi Agentic Access
  operation_count: 11
  slug: wompi-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- description: Server-to-server webhook notifications (HTTP POST) for transaction and payment-source state changes, validated with an asymmetric integrity checksum carried in the X-Event-Checksum header and the even
  name: Wompi Events (Webhooks)
  slug: wompi-events-webhooks
- baseURL: https://production.wompi.co/v1
  baseurl_source: declared
  description: Merchant info and presigned acceptance tokens.
  name: Wompi Merchants API
  phrasing_intents:
  - id: getMerchant
    intent: Get a merchant's configuration and acceptance tokens
    question: Which payment methods does my merchant accept?
  phrasing_ops: 1
  slug: wompi-merchants-api
- baseURL: https://production.wompi.co/v1
  baseurl_source: declared
  description: Hosted, shareable payment links.
  name: Wompi Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a shareable payment link
    question: How do I create a checkout link that customers can pay by card, Nequi or PSE?
  - id: getPaymentLink
    intent: Get a payment link
    question: What is the status of a payment link I created?
  phrasing_ops: 2
  slug: wompi-payment-links-api
- baseURL: https://production.wompi.co/v1
  baseurl_source: declared
  description: Reusable payment sources for recurring charges.
  name: Wompi Payment Sources API
  phrasing_intents:
  - id: createPaymentSource
    intent: Save a card or Nequi token as a payment source
    question: How do I save a customer's card so I can charge it later?
  phrasing_ops: 1
  slug: wompi-payment-sources-api
- baseURL: https://production.wompi.co/v1
  baseurl_source: declared
  description: PSE financial institution catalog.
  name: Wompi PSE API
  phrasing_intents:
  - id: listPseFinancialInstitutions
    intent: List banks for PSE online bank debit
    question: Which Colombian banks can a customer pay through PSE online bank debit?
  phrasing_ops: 1
  slug: wompi-pse-api
- baseURL: https://production.wompi.co/v1
  baseurl_source: declared
  description: Tokenize cards and Nequi accounts.
  name: Wompi Tokenization API
  phrasing_intents:
  - id: tokenizeCard
    intent: Tokenize a credit or debit card
    question: How do I turn a card number into a single-use token?
  - id: tokenizeNequi
    intent: Start Nequi enrollment for a phone number
    question: How do I enroll a Colombian user in Nequi so I can charge them later?
  - id: getNequiToken
    intent: Check a Nequi token's approval status
    question: Has the user approved the Nequi subscription behind a Nequi token?
  phrasing_ops: 3
  slug: wompi-tokenization-api
- baseURL: https://production.wompi.co/v1
  baseurl_source: declared
  description: Create and track payment transactions.
  name: Wompi Transactions API
  phrasing_intents:
  - id: createTransaction
    intent: Create a payment transaction
    question: How do I take a card payment through Wompi?
  - id: getTransaction
    intent: Get a transaction's status
    question: Has a customer's payment been approved yet?
  - id: voidTransaction
    intent: Void an approved card transaction
    question: Can I cancel a card payment that was already approved?
  phrasing_ops: 3
  slug: wompi-transactions-api
artifact_total: 32
asyncapis:
- description: ''
  name: Wompi Webhooks
  slug: wompi-webhooks
collections:
- collection_type: postman
  name: Wompi Merchants API
  slug: postman-wompi-merchants-api
- collection_type: postman
  name: Wompi Merchants Payment Links API
  slug: postman-wompi-payment-links-api
- collection_type: postman
  name: Wompi Merchants Payment Sources API
  slug: postman-wompi-payment-sources-api
- collection_type: postman
  name: Wompi Merchants PSE API
  slug: postman-wompi-pse-api
- collection_type: postman
  name: Wompi Merchants Tokenization API
  slug: postman-wompi-tokenization-api
- collection_type: postman
  name: Wompi Merchants Transactions API
  slug: postman-wompi-transactions-api
- collection_type: open
  name: Wompi Merchants API
  slug: open-wompi-merchants-api
- collection_type: open
  name: Wompi Merchants Payment Links API
  slug: open-wompi-payment-links-api
- collection_type: open
  name: Wompi Merchants Payment Sources API
  slug: open-wompi-payment-sources-api
- collection_type: open
  name: Wompi Merchants PSE API
  slug: open-wompi-pse-api
- collection_type: open
  name: Wompi Merchants Tokenization API
  slug: open-wompi-tokenization-api
- collection_type: open
  name: Wompi Merchants Transactions API
  slug: open-wompi-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/wompi/capabilities/wompi-capability-edges.yml
  title: Wompi Business Capability Map
  type: CapabilityMap
  url: capabilities/wompi-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wompi/overview
- group: agent
  href: https://artifacts.apis.io/wompi/agentic-access/wompi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wompi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wompi/security/wompi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wompi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wompi/security/wompi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wompi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wompi/security/wompi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wompi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wompi/authentication/wompi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wompi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wompi.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wompi.co/
- group: commercial
  href: https://artifacts.apis.io/wompi/plans/wompi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wompi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wompi/rate-limits/wompi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wompi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wompi/finops/wompi-finops.yml
  title: ''
  type: FinOps
  url: finops/wompi-finops.yml
- group: start
  href: https://artifacts.apis.io/wompi/sandbox/wompi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wompi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wompi/asyncapi/wompi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wompi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wompi/components/wompi-components.yml
  title: ''
  type: Components
  url: components/wompi-components.yml
- group: design
  href: https://artifacts.apis.io/wompi/conventions/wompi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wompi-conventions.yml
- group: design
  href: https://artifacts.apis.io/wompi/errors/wompi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wompi-problem-types.yml
- group: build
  href: https://artifacts.apis.io/wompi/errors/wompi-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/wompi-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/wompi/lifecycle/wompi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wompi-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://wompi.statuspage.io/
- group: design
  href: https://artifacts.apis.io/wompi/conformance/wompi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wompi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/wompi/security/wompi-trust-center.yml
  title: ''
  type: Compliance
  url: security/wompi-trust-center.yml
- group: design
  href: https://artifacts.apis.io/wompi/data-model/wompi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wompi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wompi/mcp/wompi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wompi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wompi/llms/wompi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wompi-llms.txt
- group: other
  href: https://artifacts.apis.io/wompi/overlays/wompi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wompi-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/wompi/packages/wompi-packages.yml
  title: ''
  type: Packages
  url: packages/wompi-packages.yml
- group: agent
  href: https://artifacts.apis.io/wompi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://comercios.wompi.co/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wompi.co/en/docs/colombia/referencia/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wompi.co/en/docs/colombia/inicio-rapido/
- group: start
  title: ''
  type: SignUp
  url: https://comercios.wompi.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wompi.co/es/co/terminos-y-condiciones
- group: build
  href: https://artifacts.apis.io/wompi/collections/wompi.postman_collection.json
  title: ''
  type: Postman
  url: collections/wompi.postman_collection.json
- group: other
  href: https://artifacts.apis.io/wompi/compliance/wompi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wompi-compliance.yml
created: '2026-07-17'
description: Wompi is the payment gateway of Grupo Bancolombia, serving Colombia (COP). Its REST API creates and tracks transactions across local payment methods - CARD, NEQUI (mobile wallet), PSE (online bank debit), and Bancolombia Transfer / Collect - plus card and Nequi tokenization, reusable payment sources, and hosted payment links. Public-key endpoints are browser-safe; private-key endpoints are server-side.
finops:
- has_sources: true
  method: generated
  name: Wompi Finops
  primary_unit: ''
  service_category: Payments
  slug: wompi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wompi.png
layout: provider
modified: '2026-07-17'
name: Wompi
nav: Providers
network: true
overview: 'Wompi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Merchants API, Payment Links API, Payment Sources API, and 4 more. Tagged areas include Payments, Fintech, Colombia, Latin America, and Payment Gateway.


  The Wompi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Wompi''s developer surface includes authentication, documentation, sandbox, API reference, getting-started guide, signup flow, and 29 more developer resources.'
plans:
- name: Wompi Plans Pricing
  plan_count: 2
  slug: wompi-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Wompi Rate Limits
  slug: wompi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Wompi API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: wompi-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 19.5
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.55
  coverage:
    artifact_dirs: 33
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 58.1
    developer_ergonomics: 49.4
    discoverability: 66.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wompi/wompi-2026-08-17T082934.png
security:
- kind: authentication
  name: Wompi Authentication
  slug: wompi-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Wompi Domain Security
  slug: wompi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wompi Vulnerability Disclosure
  slug: wompi-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Wompi Trust Center
  slug: wompi-trust-center
  summary_line: PCI DSS, Grupo Bancolombia security & risk controls
skill_count: 3
skills:
- name: Charge a card end-to-end
  slug: wompi-card-charge
  url: https://artifacts.apis.io/wompi/skills/wompi-card-charge.md
- name: Create and track a payment link
  slug: wompi-payment-link
  url: https://artifacts.apis.io/wompi/skills/wompi-payment-link.md
- name: Store a payment source and charge it
  slug: wompi-recurring-charge
  url: https://artifacts.apis.io/wompi/skills/wompi-recurring-charge.md
slug: wompi
tags:
- Payments
- Fintech
- Colombia
- Latin America
- Payment Gateway
- PSE
- Nequi
website: https://wompi.co/
---
