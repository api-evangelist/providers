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
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Airspace Technologies Agentic Access
  operation_count: 33
  slug: airspace-technologies-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 2
apis:
- baseURL: https://api.airspace.com/api/public/v3
  baseurl_source: declared
  description: We support listing reusable address entries.
  name: Airspace Technologies Address Books API
  phrasing_intents:
  - id: getAddressBooks
    intent: List address books
    question: Which address books exist in my Airspace account?
  phrasing_ops: 1
  slug: airspace-technologies-address-books-api
- baseURL: https://api.airspace.com/api/public/v3
  baseurl_source: declared
  description: We support listing invoices for Orders. Please reach out to account manager for setup
  name: Airspace Technologies Invoices API
  phrasing_intents:
  - id: getInvoices
    intent: List air cargo invoices
    question: Which air cargo invoices have been issued in a date range?
  - id: getInvoiceById
    intent: Retrieve an air cargo invoice
    question: How do I look up an air cargo invoice by tracking ID?
  phrasing_ops: 2
  slug: airspace-technologies-invoices-api
- baseURL: https://api.airspace.com/api/public/v3
  baseurl_source: declared
  description: We support generating labels for Orders.
  name: Airspace Technologies Labels API
  phrasing_intents:
  - id: getLabelByPieceId
    intent: Print a package label for a piece
    question: How do I print a label for a single package piece?
  phrasing_ops: 1
  slug: airspace-technologies-labels-api
- baseURL: https://api.airspace.com/api/public/v3
  baseurl_source: declared
  description: We support order creation, updates, cancellation, information, and document upload.
  name: Airspace Technologies Orders API
  phrasing_intents:
  - id: getOrders
    intent: List active orders
    question: Which active orders are in my account right now?
  - id: createOrder
    intent: Create a new order
    question: How do I create a new order to ship a package?
  - id: getOrderById
    intent: Get an order's status and location
    question: Where is a specific order and what is its status?
  - id: updateOrder
    intent: Update an order's details
    question: Can I change the pickup address on an order that hasn't been assigned a driver?
  - id: deleteOrder
    intent: Cancel an order
    question: How do I cancel an order that hasn't been assigned a driver yet?
  - id: uploadDocument
    intent: Attach a document to an order
    question: How do I upload a packing slip or invoice with an order?
  - id: activateWillCall
    intent: Activate a will call order
    question: How do I activate a will call order so it can be picked up?
  - id: getOrdersEvents
    intent: List events from active orders
    question: What events have happened on my active orders?
  phrasing_ops: 15
  slug: airspace-technologies-orders-api
- baseURL: https://api.airspace.com/api/public/v3
  baseurl_source: declared
  description: We support listing reusable piece entries.
  name: Airspace Technologies Piece Libraries API
  phrasing_intents:
  - id: getPieceLibraries
    intent: List piece libraries
    question: Which piece libraries are available for my project?
  phrasing_ops: 1
  slug: airspace-technologies-piece-libraries-api
- baseURL: https://api.airspace.com/api/public/v3
  baseurl_source: declared
  description: We support generating a Quote for a potential Order as well as confirming that Quote to place an Order.
  name: Airspace Technologies Quotes API
  phrasing_intents:
  - id: createQuote
    intent: Request a quote for a freight shipment
    question: How do I get a quote for a freight order from pickup to destination?
  - id: getQuoteById
    intent: Retrieve a freight quote
    question: Can I look up a freight quote by its tracking ID?
  - id: confirmQuote
    intent: Confirm a freight quote for fulfillment
    question: How do I accept a freight quote and submit it for delivery?
  phrasing_ops: 3
  slug: airspace-technologies-quotes-api
artifact_total: 21
asyncapis:
- description: ''
  name: Airspace Technologies Webhooks
  slug: airspace-technologies-webhooks
collections:
- collection_type: open
  name: Airspace API Documentation Address Books API
  slug: open-airspace-technologies-address-books-api
- collection_type: open
  name: Airspace API Documentation Address Books Invoices API
  slug: open-airspace-technologies-invoices-api
- collection_type: open
  name: Airspace API Documentation Address Books Labels API
  slug: open-airspace-technologies-labels-api
- collection_type: open
  name: Airspace API Documentation Address Books Orders API
  slug: open-airspace-technologies-orders-api
- collection_type: open
  name: Airspace API Documentation Address Books Piece Libraries API
  slug: open-airspace-technologies-piece-libraries-api
- collection_type: open
  name: Airspace API Documentation Address Books Quotes API
  slug: open-airspace-technologies-quotes-api
common:
- group: other
  href: https://artifacts.apis.io/airspace-technologies/capabilities/airspace-technologies-capability-edges.yml
  title: Airspace Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/airspace-technologies-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/airspace-technologies/overlays/airspace-technologies-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airspace-technologies-v3-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.airspace.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.airspace.com/api-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://api.airspace.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.airspace.com/api-docs/v3
- group: start
  title: ''
  type: GettingStarted
  url: https://api.airspace.com/api-docs/v3
- group: start
  title: ''
  type: Login
  url: https://app.airspacetechnologies.com/users/sign_in
- group: operate
  title: ''
  type: Support
  url: https://www.airspace.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airspace.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AirspaceTechnologies
- group: operate
  title: ''
  type: StatusPage
  url: https://airspace.statuspage.io
- group: auth
  href: https://artifacts.apis.io/airspace-technologies/security/airspace-technologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/airspace-technologies-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.airspace.com/
- group: auth
  href: https://artifacts.apis.io/airspace-technologies/security/airspace-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airspace-technologies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airspace-technologies/authentication/airspace-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airspace-technologies-authentication.yml
- group: design
  href: https://artifacts.apis.io/airspace-technologies/conventions/airspace-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airspace-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/airspace-technologies/errors/airspace-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airspace-technologies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airspace-technologies/lifecycle/airspace-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airspace-technologies-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/airspace-technologies/conformance/airspace-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airspace-technologies-conformance.yml
- group: design
  href: https://artifacts.apis.io/airspace-technologies/data-model/airspace-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airspace-technologies-data-model.yml
- group: start
  href: https://artifacts.apis.io/airspace-technologies/sandbox/airspace-technologies-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/airspace-technologies-sandbox.yml
- group: design
  href: https://artifacts.apis.io/airspace-technologies/asyncapi/airspace-technologies-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airspace-technologies-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/airspace-technologies/mcp/airspace-technologies-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/airspace-technologies-mcp.yml
- group: agent
  href: https://artifacts.apis.io/airspace-technologies/llms/airspace-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airspace-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/airspace-technologies/agentic-access/airspace-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airspace-technologies-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/airspace-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/airspace-technologies/privacy/airspace-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airspace-technologies-privacy-policy.yml
created: '2026-07-17'
description: Airspace Technologies is a time-critical logistics provider that uses AI-driven routing to move urgent, high-value freight via Next Flight Out (NFO), on-demand ground, charter, and specialty services across 80+ countries. Its public REST API (current V3, prior V2) supports order creation, quote generation, and active shipment monitoring. The API is asynchronous, authenticates with a non-expiring bearer token, paginates lists with page/page_limit, and pushes milestone, delay, and cancellation updates over webhooks correlated by request_id.
image: https://www.airspacetechnologies.com/hubfs/Updated%20logos/Airspace%20horizontal%20logotype%20black%20and%20green%20no%20background%20011321%20(1).png
layout: provider
modified: '2026-07-17'
name: Airspace Technologies
nav: Providers
network: true
overview: 'Airspace Technologies publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Address Books API, Invoices API, Labels API, and 3 more. Tagged areas include Company, Logistics, Shipping, Freight, and Supply Chain.


  The Airspace Technologies catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Airspace Technologies'' developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, and 22 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Airspace Technologies API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 5
    warn: 5
  slug: airspace-technologies-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.71
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 60.7
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airspace-technologies/airspace-technologies-2026-07-25T195443.png
security:
- kind: authentication
  name: Airspace Technologies Authentication
  slug: airspace-technologies-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Airspace Technologies Domain Security
  slug: airspace-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Airspace Technologies Trust Center
  slug: airspace-technologies-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: Create and track a shipment order
  slug: airspace-technologies-create-and-track-order
  url: https://artifacts.apis.io/airspace-technologies/skills/airspace-technologies-create-and-track-order.md
- name: Generate a shipping quote
  slug: airspace-technologies-generate-quote
  url: https://artifacts.apis.io/airspace-technologies/skills/airspace-technologies-generate-quote.md
- name: Monitor active shipments
  slug: airspace-technologies-monitor-shipments
  url: https://artifacts.apis.io/airspace-technologies/skills/airspace-technologies-monitor-shipments.md
slug: airspace-technologies
tags:
- Company
- Logistics
- Shipping
- Freight
- Supply Chain
- Transportation
- Webhook
- Order
website: https://www.airspace.com/
---
