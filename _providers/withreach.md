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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Reach Agentic Access
  operation_count: 28
  slug: withreach-agentic-access
  summary_line: 28 operations · 15 acting
api_count: 4
apis:
- baseURL: https://api.withreach.com
  baseurl_source: declared
  description: The Transaction Details API lets partners submit comprehensive transaction data, including line-item tax breakdowns, to Reach.
  name: Transaction Details API
  phrasing_intents:
  - id: submitTransactionDetails
    intent: Submit line-item tax details for a transaction
    question: How do I send the tax breakdown for a payment processed through my PSP to Reach?
  phrasing_ops: 1
  slug: transaction-details-api
- baseURL: https://checkout.rch.how/v2.22
  baseurl_source: declared
  description: The GET API from Reach — 7 operation(s) for get.
  name: Reach GET API
  phrasing_intents:
  - id: badge
    intent: Get a checkout badge for a merchant
    question: How do I get the checkout badge for my supplier?
  - id: fingerprint
    intent: Collect a shopper's device fingerprint
    question: How do I collect a device fingerprint from a shopper's browser?
  - id: getCardInfo
    intent: Look up card details from an IIN
    question: What card brand and type does a given IIN belong to?
  - id: getPaymentMethods
    intent: List payment methods for a country and currency
    question: Which payment methods are available in a given country for a currency?
  - id: getRate
    intent: Get a single foreign exchange rate offer
    question: What are the details of one rate offer?
  - id: getRates
    intent: List current foreign exchange rate offers
    question: What foreign exchange rates are currently available?
  - id: localize
    intent: Get localized currency and country data
    question: How do I get currency symbols and units for a country?
  phrasing_ops: 7
  slug: withreach-get-api
- baseURL: https://api.withreach.com
  baseurl_source: declared
  description: Manage a Order within Reach.
  name: Reach Order API
  phrasing_intents:
  - id: createOrder
    intent: Create a drop-in order
    question: How do I create a drop-in order from a session?
  - id: retrieveOrder
    intent: Get a drop-in order
    question: What are the details of a drop-in order?
  - id: cancelOrder
    intent: Cancel a drop-in order
    question: How do I cancel a drop-in order?
  - id: captureOrder
    intent: Capture a drop-in order
    question: How do I capture a drop-in order?
  - id: createRefund
    intent: Refund an amount on an order
    question: How do I refund part of a drop-in order?
  - id: getRefundList
    intent: List refunds on an order
    question: Which refunds have been issued against an order?
  - id: getRefundById
    intent: Get a refund on an order
    question: What are the details of one refund on an order?
  phrasing_ops: 7
  slug: withreach-order-api
- baseURL: https://checkout.rch.how/v2.22
  baseurl_source: declared
  description: The POST API from Reach — 8 operation(s) for post.
  name: Reach POST API
  phrasing_intents:
  - id: cancel
    intent: Cancel a pre-authorized order
    question: Can I cancel an order before its payment is captured?
  - id: capture
    intent: Capture a pre-authorized order
    question: How do I capture the payment on an authorized order?
  - id: checkout
    intent: Create and authorize a supplier order
    question: How do I create a supplier order and authorize the customer's payment in one call?
  - id: listReports
    intent: List reports available for download
    question: Which reports can I download from the Reach admin portal?
  - id: modify
    intent: Modify an order before capture
    question: Can I change the amount of an order before it is captured?
  - id: openContract
    intent: Create a contract within Reach
    question: How do I create a new contract in Reach?
  - id: query
    intent: Look up an order, reference or contract
    question: How do I look up an order by its ID?
  - id: refund
    intent: Refund a captured order
    question: How do I refund a customer's captured order?
  phrasing_ops: 8
  slug: withreach-post-api
- baseURL: https://api.withreach.com
  baseurl_source: declared
  description: The Quote API from Reach — 1 operation(s) for quote.
  name: Reach Quote API
  phrasing_intents:
  - id: createQuote
    intent: Get a tax quote for an order
    question: How do I calculate the tax due on an order before I bill it?
  phrasing_ops: 1
  slug: withreach-quote-api
- baseURL: https://api.withreach.com
  baseurl_source: declared
  description: Manage a Session within Reach.
  name: Reach Session API
  phrasing_intents:
  - id: createSession
    intent: Create a drop-in payment session
    question: How do I start a drop-in checkout session for a customer?
  - id: retrieveSession
    intent: Get a drop-in session
    question: What is the state of a drop-in session I created?
  - id: updateSession
    intent: Update a drop-in session
    question: Can I change the items or amount in a drop-in session?
  - id: cancelSession
    intent: Cancel a drop-in session
    question: How do I cancel a drop-in session before it's paid?
  phrasing_ops: 4
  slug: withreach-session-api
- baseURL: https://checkout.rch.how/v2.22
  baseurl_source: declared
  description: The GET API from Reach, for get.
  name: Reach GET API
  phrasing_intents:
  - id: badge
    intent: Get the Reach checkout badge for a location
    question: How do I get the Reach checkout badge for a location?
  - id: cancel
    intent: Cancel a pre-authorized order
    question: How do I cancel a pre-authorized order before payment is captured?
  - id: capture
    intent: Capture a pre-authorized order
    question: How do I capture a pre-authorized order?
  - id: checkout
    intent: Authorize a payment for a supplier order
    question: How do I create a supplier order and authorize its payment?
  - id: fingerprint
    intent: Collect a shopper device fingerprint
    question: How do I collect a device fingerprint from the shopper's browser?
  - id: getCardInfo
    intent: Look up card issuer details from an IIN
    question: What issuer details can I get from a card's IIN?
  - id: getPaymentMethods
    intent: List payment methods for a country and currency
    question: Which payment methods are available in a given country and currency?
  - id: getRate
    intent: Get a single foreign exchange rate offer
    question: What does a specific rate offer say?
  phrasing_ops: 15
  slug: withreach-reach-checkout-api
- baseURL: https://api.withreach.com
  baseurl_source: declared
  description: Manage a Session within Reach.
  name: Reach Session API
  phrasing_intents:
  - id: createOrder
    intent: Create an order from a session
    question: How do I turn a customer's session into a paid order?
  - id: retrieveOrder
    intent: Get an order
    question: What is the status of a particular order?
  - id: cancelOrder
    intent: Cancel an order
    question: How do I cancel an order before it is captured?
  - id: captureOrder
    intent: Capture an authorized order
    question: How do I capture the funds on an authorized order?
  - id: createRefund
    intent: Issue a refund against an order
    question: How do I refund a customer after they've paid?
  - id: getRefundList
    intent: List refunds on an order
    question: Which refunds have been issued against an order?
  - id: getRefundById
    intent: Get a refund on an order
    question: What is the status of one specific refund on an order?
  - id: createSession
    intent: Create a payment session
    question: How do I start a payment session for a customer?
  phrasing_ops: 11
  slug: withreach-reach-s-drop-in-api
- baseURL: https://api.withreach.com
  baseurl_source: declared
  description: The Tax Quote API from Reach, for tax quote.
  name: Reach Tax Quote API
  phrasing_intents:
  - id: createQuote
    intent: Request a tax quote for an order
    question: How much tax will a customer owe on an order in a given state?
  phrasing_ops: 1
  slug: withreach-tax-quote-api
artifact_total: 26
asyncapis:
- description: ''
  name: Withreach Webhooks
  slug: withreach-webhooks
common:
- group: design
  href: https://artifacts.apis.io/withreach/asyncapi/withreach-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/withreach-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/withreach/well-known/withreach-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/withreach-status-security.txt
- group: other
  href: https://artifacts.apis.io/withreach/capabilities/withreach-capability-edges.yml
  title: Reach Business Capability Map
  type: CapabilityMap
  url: capabilities/withreach-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/withreach/agentic-access/withreach-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/withreach-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/withreach/rules/withreach-rules.yml
  title: ''
  type: Spectral
  url: rules/withreach-rules.yml
- group: design
  href: https://artifacts.apis.io/withreach/json-ld/withreach-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/withreach-context.jsonld
- group: design
  href: https://artifacts.apis.io/withreach/vocabulary/withreach-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/withreach-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/withreach/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/withreach/data-model/withreach-data-model.yml
  title: ''
  type: DataModel
  url: data-model/withreach-data-model.yml
- group: operate
  href: https://artifacts.apis.io/withreach/changelog/withreach-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/withreach-changelog.yml
- group: auth
  href: https://artifacts.apis.io/withreach/authentication/withreach-authentication.yml
  title: ''
  type: Authentication
  url: authentication/withreach-authentication.yml
- group: design
  href: https://artifacts.apis.io/withreach/errors/withreach-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/withreach-problem-types.yml
- group: design
  href: https://artifacts.apis.io/withreach/conformance/withreach-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withreach-conformance.yml
- group: other
  href: https://artifacts.apis.io/withreach/overlays/withreach-reach-checkout-api-overlay.yml
  title: ''
  type: Overlay
  url: overlays/withreach-reach-checkout-api-overlay.yml
- group: agent
  href: https://artifacts.apis.io/withreach/llms/withreach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withreach-llms.txt
- group: agent
  href: https://artifacts.apis.io/withreach/mcp/withreach-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/withreach-mcp.yml
- group: agent
  href: https://artifacts.apis.io/withreach/well-known/withreach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withreach-well-known.yml
- group: other
  href: https://artifacts.apis.io/withreach/hosts/withreach-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withreach-hosts.yml
- group: other
  href: https://artifacts.apis.io/withreach/vendors/withreach-vendors.yml
  title: ''
  type: Vendors
  url: vendors/withreach-vendors.yml
- group: build
  href: https://artifacts.apis.io/withreach/packages/withreach-packages.yml
  title: ''
  type: SDKs
  url: packages/withreach-packages.yml
- group: build
  href: https://artifacts.apis.io/withreach/packages/withreach-packages.yml
  title: ''
  type: Packages
  url: packages/withreach-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withreach.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withreach.com/privacy-center
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.withreach.com/docs/shopify-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withreach
- group: auth
  href: https://artifacts.apis.io/withreach/security/withreach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withreach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withreach.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withreach.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.withreach.com/reference
- group: operate
  title: ''
  type: Support
  url: https://www.withreach.com/request-a-call
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.withreach.com/
- group: other
  href: https://artifacts.apis.io/withreach/privacy/withreach-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/withreach-privacy-policy.yml
created: '2026-10-28'
description: Reach is the premier partner for ambitious, forward‑thinking online brands that want to connect with consumers around the world. Using its unique, local service provider model, Reach helps retailers process global payment transactions wherever a merchant’s customer is based. The company brings consistency to cross‑border currency conversions with its Guaranteed FX solution, has relationships with banks worldwide to enable local credit‑card processing, offers consumers alternative payment methods where they are accustomed to using them, and provides best‑in‑class fraud detection and prevention services.
image: https://zncv0trv7vajq2xt.public.blob.vercel-storage.com/Reach-OG-Image-1200x630.png
json_schemas:
- name: CaptureResultResource
  property_count: 1
  slug: withreach-capture-result-resource
- name: Order
  property_count: 28
  slug: withreach-order
- name: Quote
  property_count: 9
  slug: withreach-quote
- name: Refund
  property_count: 5
  slug: withreach-refund
- name: Session
  property_count: 24
  slug: withreach-session
- name: Tax linking
  property_count: 13
  slug: withreach-transaction-details-mode-a
- name: Tax only
  property_count: 10
  slug: withreach-transaction-details-mode-b
jsonld:
- class_count: 22
  name: Withreach Context
  property_count: 83
  slug: withreach-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.withreach.com.
  name: Reach MCP Server
  slug: withreach-mcp-yml
modified: '2026-10-28'
name: Reach
nav: Providers
network: true
overview: 'Reach publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Transaction Details API, GET API, Order API, and 6 more. Tagged areas include Company, Payments, Tax, Compliance, and E-Commerce.


  The Reach catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Reach''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, support, and 26 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Reach API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 10
  slug: withreach-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 19.5
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.51
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 43.6
    discoverability: 90.0
    operational_transparency: 50.0
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/withreach/withreach-2026-11-03T150216.png
security:
- kind: authentication
  name: Reach Authentication
  slug: withreach-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Reach Domain Security
  slug: withreach-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: withreach-create-manage-session
  slug: withreach-create-manage-session
  url: https://artifacts.apis.io/withreach/skills/withreach-create-manage-session.md
- name: reach-checkout-api
  slug: withreach-reach-checkout-api
  url: https://artifacts.apis.io/withreach/skills/withreach-reach-checkout-api.md
- name: reach-drop-in-api
  slug: withreach-reach-s-drop-in-api
  url: https://artifacts.apis.io/withreach/skills/withreach-reach-s-drop-in-api.md
slug: withreach
tags:
- Company
- Payments
- Tax
- Compliance
- E-Commerce
- Merchant of Record
website: https://www.withreach.com/
---
