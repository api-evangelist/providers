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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Orderful Agentic Access
  operation_count: 21
  slug: orderful-agentic-access
  summary_line: 21 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.orderful.com
  baseurl_source: declared
  description: Convert data between EDI X12 and JSON formats.
  name: Orderful Conversion API
  phrasing_intents:
  - id: ConversionController_convertData
    intent: Convert data between JSON and X12
    question: Can I turn JSON EDI into an X12 file?
  phrasing_ops: 1
  slug: orderful-conversion-api
- baseURL: https://api.orderful.com
  baseurl_source: declared
  description: Approve or fail transaction deliveries.
  name: Orderful Delivery API
  phrasing_intents:
  - id: DeliveryController_handleDeliveryApproved
    intent: Approve a delivery
    question: How do I approve a delivery so the transaction status becomes delivered?
  - id: DeliveryController_handleFailDeliveryRequest
    intent: Fail a delivery
    question: How do I mark a delivery as failed?
  phrasing_ops: 2
  slug: orderful-delivery-api
- baseURL: https://api.orderful.com
  baseurl_source: declared
  description: Retrieve transactions from inboxes.
  name: Orderful Inbox API
  phrasing_intents:
  - id: InboxController_list
    intent: List transactions in an inbox
    question: What transactions are in my communication inbox?
  phrasing_ops: 1
  slug: orderful-inbox-api
- baseURL: https://api.orderful.com
  baseurl_source: declared
  description: Generate UCC-128 shipping labels.
  name: Orderful Label API
  phrasing_intents:
  - id: LabelController_generate
    intent: Generate a shipping label
    question: How do I generate a PDF or ZPL label for a package?
  phrasing_ops: 1
  slug: orderful-label-api
- baseURL: https://api.orderful.com
  baseurl_source: declared
  description: Retrieve organization information.
  name: Orderful Organization API
  phrasing_intents:
  - id: OrganizationV3Controller_getOwn
    intent: Get my organization's details
    question: Which organization does my Orderful API key belong to?
  phrasing_ops: 1
  slug: orderful-organization-api
- baseURL: https://api.orderful.com
  baseurl_source: declared
  description: Retrieve and confirm transactions from polling buckets.
  name: Orderful Poller API
  phrasing_intents:
  - id: PollingController_confirmDelivery
    intent: Remove transactions from a polling bucket
    question: How do I remove transactions from a polling bucket after retrieving them?
  - id: PollingController_list
    intent: Get transactions from a polling bucket
    question: What transactions are in a polling bucket?
  phrasing_ops: 2
  slug: orderful-poller-api
- baseURL: https://api.orderful.com
  baseurl_source: declared
  description: Manage trading partner relationships.
  name: Orderful Relationship API
  phrasing_intents:
  - id: RelationshipController_listV3
    intent: List relationships
    question: Which relationships does my organization have set up?
  phrasing_ops: 1
  slug: orderful-relationship-api
- baseURL: https://api.orderful.com
  baseurl_source: declared
  description: Create and manage EDI transactions.
  name: Orderful Transaction API
  phrasing_intents:
  - id: TransactionController_create
    intent: Create a transaction
    question: How do I send a transaction from one sender to a receiver?
  - id: TransactionController_getDelivery
    intent: Get a transaction delivery
    question: How do I look up one delivery of a transaction?
  - id: TransactionController_handleDeliveryApproved
    intent: Accept a transaction delivery
    question: How do I accept a transaction delivery I received?
  - id: TransactionController_handleFailDeliveryRequest
    intent: Fail a transaction delivery
    question: How do I reject a transaction delivery?
  phrasing_ops: 4
  slug: orderful-transaction-api
- baseURL: https://api.orderful.com
  baseurl_source: declared
  description: Create and manage EDI transactions using the v3 API.
  name: Orderful Transaction (v3) API
  phrasing_intents:
  - id: TransactionControllerV3_acknowledgeTransaction
    intent: Record an acknowledgment for a transaction
    question: How do I acknowledge a transaction with a status like accepted or declined?
  - id: TransactionControllerV3_getAcknowledgment
    intent: Get a transaction's acknowledgment
    question: What acknowledgment has been recorded for a transaction?
  - id: TransactionControllerV3_confirmDelivery
    intent: Confirm delivery of a batch of transactions
    question: How do I mark a batch of transactions as delivered?
  - id: TransactionControllerV3_create
    intent: Create a transaction with a message
    question: How do I create a transaction from a message or summary?
  - id: TransactionControllerV3_list
    intent: List transactions
    question: Which transactions were created on a certain date?
  - id: TransactionControllerV3_createRaw
    intent: Create an Orderful transaction from a raw document
    question: How do I import an X12 transaction when I only have the raw file?
  - id: TransactionControllerV3_getById
    intent: Get a transaction
    question: What are the details of a specific transaction?
  - id: TransactionControllerV3_getMessage
    intent: Get a transaction's message content
    question: How do I read the raw message content of a transaction?
  phrasing_ops: 8
  slug: orderful-transaction-v3-api
arazzos:
- description: Receive a Purchase Order from an inbox, approve delivery, acknowledge it, and send back the acknowledgment.
  name: Orderful Order-to-Cash
  slug: orderful-order-to-cash
artifact_total: 31
asyncapis:
- description: ''
  name: Orderful Webhooks
  slug: orderful-webhooks
collections:
- collection_type: open
  name: Orderful Conversion API
  slug: open-orderful-conversion-api
- collection_type: open
  name: Orderful Conversion Delivery API
  slug: open-orderful-delivery-api
- collection_type: open
  name: Orderful Conversion Inbox API
  slug: open-orderful-inbox-api
- collection_type: open
  name: Orderful Conversion Label API
  slug: open-orderful-label-api
- collection_type: open
  name: Orderful Conversion Organization API
  slug: open-orderful-organization-api
- collection_type: open
  name: Orderful Conversion Poller API
  slug: open-orderful-poller-api
- collection_type: open
  name: Orderful Conversion Relationship API
  slug: open-orderful-relationship-api
- collection_type: open
  name: Orderful Conversion Transaction API
  slug: open-orderful-transaction-api
- collection_type: open
  name: Orderful Conversion Transaction (v3) API
  slug: open-orderful-transaction-v3-api
common:
- group: other
  href: https://artifacts.apis.io/orderful/capabilities/orderful-capability-edges.yml
  title: Orderful Business Capability Map
  type: CapabilityMap
  url: capabilities/orderful-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/orderful/plans/orderful-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orderful-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/orderful/overlays/orderful-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orderful-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.orderful.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orderful.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.orderful.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.orderful.com/reference/welcome-to-mosaic
- group: operate
  title: ''
  type: Support
  url: https://support.orderful.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.orderful.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.orderful.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.orderful.com/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orderful.com/terms/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orderful.com/terms/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orderful
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orderful.com/
- group: auth
  href: https://artifacts.apis.io/orderful/authentication/orderful-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orderful-authentication.yml
- group: design
  href: https://artifacts.apis.io/orderful/conventions/orderful-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orderful-conventions.yml
- group: design
  href: https://artifacts.apis.io/orderful/errors/orderful-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orderful-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orderful/lifecycle/orderful-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orderful-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/orderful/lifecycle/orderful-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/orderful-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/orderful/changelog/orderful-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orderful-changelog.yml
- group: agent
  href: https://artifacts.apis.io/orderful/mcp/orderful-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/orderful-mcp.yml
- group: design
  href: https://artifacts.apis.io/orderful/conformance/orderful-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orderful-conformance.yml
- group: design
  href: https://artifacts.apis.io/orderful/data-model/orderful-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orderful-data-model.yml
- group: start
  href: https://artifacts.apis.io/orderful/sandbox/orderful-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orderful-sandbox.yml
- group: design
  href: https://artifacts.apis.io/orderful/asyncapi/orderful-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/orderful-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/orderful/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orderful/arazzo/orderful-order-to-cash.yml
  title: Orderful Order-to-Cash
  type: Arazzo
  url: arazzo/orderful-order-to-cash.yml
- group: agent
  href: https://artifacts.apis.io/orderful/agentic-access/orderful-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orderful-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/orderful/llms/orderful-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orderful-llms.txt
- group: agent
  href: https://artifacts.apis.io/orderful/well-known/orderful-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orderful-well-known.yml
- group: auth
  href: https://artifacts.apis.io/orderful/well-known/orderful-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orderful-security.txt
- group: auth
  href: https://artifacts.apis.io/orderful/security/orderful-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orderful-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orderful/security/orderful-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orderful-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orderful/security/orderful-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/orderful-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/orderful/security/orderful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orderful-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orderful.com/
- group: commercial
  href: https://artifacts.apis.io/orderful/terms/orderful-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orderful-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orderful/privacy/orderful-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orderful-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orderful/compliance/orderful-compliance.yml
  title: ''
  type: Attestations
  url: compliance/orderful-compliance.yml
- group: other
  href: https://artifacts.apis.io/orderful/eligibility/orderful-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orderful-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/orderful/ai-preferences/orderful-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/orderful-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/orderful/data-license/orderful-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orderful-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/orderful/orderful-netsuite-skills
created: '2026-07-17'
description: Orderful is a modern B2B trading and EDI platform that lets companies connect once to transact with any partner in their supply chain without building custom integrations. Its Mosaic API turns X12 and EDIFACT electronic data interchange into simple JSON, handling mapping, validation, testing, and compliance so suppliers, retailers, 3PLs, and carriers can exchange purchase orders (850), acknowledgments (855), ship notices (856), invoices (810), inventory advices (846), warehouse (940-series) and other transaction sets over a REST API, HTTP webhooks, AS2, SFTP, and VAN. The platform advertises 10,000+ trading partners, 50M+ transactions, and 99.99% network uptime, with US and EU regional data residency, Web EDI (Pixel), and GS1 UCC-128 shipping labels.
finops:
- has_sources: true
  method: derived
  name: Orderful Finops
  primary_unit: trading partner
  service_category: ''
  slug: orderful-finops
  template: false
image: https://www.orderful.com/cms/og-image.png
layout: provider
modified: '2026-07-20'
name: Orderful
nav: Providers
network: true
overview: 'Orderful publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Conversion API, Delivery API, Inbox API, and 6 more. Tagged areas include Company, EDI, Electronic Data Interchange, Supply Chain, and B2B.


  The Orderful catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Orderful''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Orderful Plans Pricing
  plan_count: 4
  slug: orderful-plans-pricing
- name: Orderful Price Estimates
  plan_count: 0
  slug: orderful-price-estimates
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Orderful API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 6
  slug: orderful-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.58
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orderful/orderful-2026-08-07T190910.png
security:
- kind: authentication
  name: Orderful Authentication
  slug: orderful-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Orderful Domain Security
  slug: orderful-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orderful Vulnerability Disclosure
  slug: orderful-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Orderful Trust Center
  slug: orderful-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Orderful convert and send an EDI document
  slug: orderful-convert-and-send-edi
  url: https://artifacts.apis.io/orderful/skills/orderful-convert-and-send-edi.md
- name: Orderful Order-to-Cash (seller)
  slug: orderful-order-to-cash
  url: https://artifacts.apis.io/orderful/skills/orderful-order-to-cash.md
slug: orderful
tags:
- Company
- EDI
- Electronic Data Interchange
- Supply Chain
- B2B
- Logistics
- Retail
- Transaction
- Integration
website: https://www.orderful.com/
---
