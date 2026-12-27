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
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Veho Agentic Access
  operation_count: 26
  slug: veho-agentic-access
  summary_line: 26 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.shipveho.com/v2
  baseurl_source: declared
  description: Labels
  name: Veho Labels API
  phrasing_intents:
  - id: getPackageLabel
    intent: Download a package shipping label
    question: Can I download the shipping label for a package?
  phrasing_ops: 1
  slug: veho-labels-api
- baseURL: https://api.shipveho.com/v2
  baseurl_source: declared
  description: Manifests
  name: Veho Manifests API
  phrasing_intents:
  - id: postManifestsAsync
    intent: Notify Veho to inject packages on a date
    question: How do I tell Veho to inject packages on a specific date?
  - id: postManifestsSync
    intent: Set packages' dispatch date
    question: How do I set the dispatch date on packages I already have?
  phrasing_ops: 2
  slug: veho-manifests-api
- baseURL: https://api.shipveho.com/v2
  baseurl_source: declared
  description: Merchants
  name: Veho Merchants API
  phrasing_intents:
  - id: createMerchants
    intent: Create a merchant for my 3PL account
    question: How do I register a new merchant I ship for on behalf of?
  - id: getMerchants
    intent: List merchants on my account
    question: Which merchants are registered under my 3PL account?
  - id: updateMerchants
    intent: Update a merchant on my account
    question: Can I change the name of a merchant I already registered?
  - id: deleteMerchant
    intent: Delete a merchant from my account
    question: How do I remove a merchant I no longer ship for?
  phrasing_ops: 4
  slug: veho-merchants-api
- baseURL: https://api.shipveho.com/v2
  baseurl_source: declared
  description: Orders
  name: Veho Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create an order to ship
    question: How do I tell Veho about a package I've fulfilled so it can print a shipping label?
  - id: findOrders
    intent: Find an order by external ID
    question: How do I look up an order I created earlier using my own order ID?
  - id: getOrderById
    intent: Get an order and its packages
    question: How do I see the packages and tracking for an order?
  - id: updateOrder
    intent: Update an order's delivery instructions
    question: Can I change the delivery instructions on an order after it's created?
  - id: cancelOrder
    intent: Cancel an order by ID
    question: How do I cancel an order I no longer need to ship?
  - id: cancelOrderById
    intent: Cancel an order by barcode
    question: Can I cancel an order using its barcode instead of its order ID?
  phrasing_ops: 6
  slug: veho-orders-api
- baseURL: https://api.shipveho.com/v2
  baseurl_source: declared
  description: Packages
  name: Veho Packages API
  phrasing_intents:
  - id: getPackageById
    intent: Get a package's details by ID
    question: How do I see all the details of a package I already created?
  - id: getPackageTrackingInformation
    intent: Track a package by any identifier
    question: How do I track a package when I only have its barcode or external ID?
  - id: getPackagesByBarcode
    intent: Get packages by barcode
    question: How do I find the package that has a particular barcode?
  phrasing_ops: 3
  slug: veho-packages-api
- baseURL: https://api.shipveho.com/v2
  baseurl_source: declared
  description: Quotes
  name: Veho Quotes API
  phrasing_intents:
  - id: createSimpleQuote
    intent: Get a rate and transit time for a package
    question: How much will it cost to ship a package from one zip to another?
  phrasing_ops: 1
  slug: veho-quotes-api
- baseURL: https://api.shipveho.com/v2
  baseurl_source: declared
  description: Webhooks
  name: Veho Webhooks API
  phrasing_intents:
  - id: getWebhookConfigurations
    intent: List webhook configurations
    question: Which webhook endpoints are set up for my account?
  - id: addWebhookConfiguration
    intent: Add a webhook endpoint
    question: How do I get package events pushed to my own endpoint?
  - id: findWebhookConfigurationById
    intent: Get a webhook configuration
    question: What endpoint and events does one webhook configuration use?
  - id: updateWebhookConfigurationById
    intent: Update a webhook configuration
    question: How do I change the endpoint of an existing webhook?
  - id: deleteWebhookConfigurationById
    intent: Delete a webhook configuration
    question: How do I stop a webhook from receiving events?
  - id: getWebhookEvents
    intent: List webhook events
    question: Which webhook events failed to reach my endpoint?
  - id: getWebhookEventsById
    intent: Get a webhook event
    question: What happened in a specific webhook event?
  - id: replayWebhookEvents
    intent: Replay failed webhook events
    question: How do I resend webhook events that failed to deliver?
  phrasing_ops: 8
  slug: veho-webhooks-api
- baseURL: https://api.shipveho.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Serviceable Zips
  name: Veho Zips API
  phrasing_intents:
  - id: getServiceableZips
    intent: List ZIP codes Veho ships to
    question: Which ZIP codes can I ship to with Veho?
  phrasing_ops: 1
  slug: veho-zips-api
artifact_total: 36
asyncapis:
- description: ''
  name: Veho Webhooks
  slug: veho-webhooks
collections:
- collection_type: open
  name: Veho labels API
  slug: open-veho-labels-api
- collection_type: open
  name: Veho labels manifests API
  slug: open-veho-manifests-api
- collection_type: open
  name: Veho labels merchants API
  slug: open-veho-merchants-api
- collection_type: open
  name: Veho labels orders API
  slug: open-veho-orders-api
- collection_type: open
  name: Veho labels packages API
  slug: open-veho-packages-api
- collection_type: open
  name: Veho labels quotes API
  slug: open-veho-quotes-api
- collection_type: open
  name: Veho labels webhooks API
  slug: open-veho-webhooks-api
- collection_type: open
  name: Veho labels zips API
  slug: open-veho-zips-api
common:
- group: other
  href: https://artifacts.apis.io/veho/capabilities/veho-capability-edges.yml
  title: Veho Business Capability Map
  type: CapabilityMap
  url: capabilities/veho-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.shipveho.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.shipveho.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.shipveho.com/docs/veho-api/j2rbld9w9jm76-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.shipveho.com/docs/veho-api/e777wryv1msks-veho-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.shipveho.com/docs/veho-api/j2rbld9w9jm76-introduction
- group: operate
  title: ''
  type: Support
  url: https://www.shipveho.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.shipveho.com/resource-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veho-technologies
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shipveho.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shipveho.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.shipveho.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.shipveho.com/security
- group: operate
  href: https://artifacts.apis.io/veho/changelog/veho-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/veho-changelog.yml
- group: design
  href: https://artifacts.apis.io/veho/lifecycle/veho-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/veho-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/veho/lifecycle/veho-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/veho-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veho/asyncapi/veho-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/veho-webhooks.yml
- group: design
  href: https://artifacts.apis.io/veho/conventions/veho-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veho-conventions.yml
- group: design
  href: https://artifacts.apis.io/veho/errors/veho-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veho-problem-types.yml
- group: start
  href: https://artifacts.apis.io/veho/sandbox/veho-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/veho-sandbox.yml
- group: design
  href: https://artifacts.apis.io/veho/conformance/veho-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veho-conformance.yml
- group: build
  href: https://artifacts.apis.io/veho/packages/veho-packages.yml
  title: ''
  type: Packages
  url: packages/veho-packages.yml
- group: agent
  href: https://artifacts.apis.io/veho/mcp/veho-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/veho-mcp.yml
- group: agent
  href: https://artifacts.apis.io/veho/llms/veho-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veho-llms.txt
- group: other
  href: https://artifacts.apis.io/veho/overlays/veho-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/veho-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/veho/data-model/veho-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veho-data-model.yml
- group: design
  href: https://artifacts.apis.io/veho/components/veho-components.yml
  title: ''
  type: Components
  url: components/veho-components.yml
- group: agent
  href: https://artifacts.apis.io/veho/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/veho/agentic-access/veho-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veho-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/veho/security/veho-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/veho-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/veho/security/veho-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veho-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veho/security/veho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veho-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/veho/authentication/veho-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veho-authentication.yml
- group: other
  href: https://artifacts.apis.io/veho/compliance/veho-compliance.yml
  title: ''
  type: Attestations
  url: compliance/veho-compliance.yml
- group: other
  href: https://artifacts.apis.io/veho/privacy/veho-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/veho-privacy-policy.yml
created: '2026-07-17'
description: Veho is a US last-mile delivery and returns carrier built for e-commerce brands, pairing a crowdsourced driver network with purpose-built logistics software. The Veho API (Version 2) is a REST/JSON API for shippers and 3PLs to create delivery orders, manage packages and shipping labels (PDF/PNG/ZPL), quote rates, check serviceable ZIP codes, manage merchants under a client account, and subscribe to 22 package milestone webhook event types, with a full sandbox environment and bulk manifest uploads over S3 or SFTP.
image: https://cdn.prod.website-files.com/64a643946cb644441bae82c9/64a652f0e51e8362078cfd2e_Group%2055.svg
json_schemas:
- name: ErrorResponse
  property_count: 3
  slug: veho-error-response
- name: MerchantResponse
  property_count: 3
  slug: veho-merchant
- name: OrderRequest
  property_count: 16
  slug: veho-order-request
- name: OrderResponse
  property_count: 21
  slug: veho-order
- name: PackageResponse
  property_count: 34
  slug: veho-package
- name: SimpleQuoteRequest
  property_count: 5
  slug: veho-quote-request
- name: WebhookConfigurationRequest
  property_count: 4
  slug: veho-webhook-configuration-request
- name: WebhookEvent
  property_count: 14
  slug: veho-webhook-event
layout: provider
modified: '2026-07-21'
name: Veho
nav: Providers
network: true
overview: 'Veho publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Labels API, Manifests API, Merchants API, and 5 more. Tagged areas include Company, Logistics, Shipping, Last Mile Delivery, and Package Tracking.


  The Veho catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Veho''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, sandbox, and 28 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Veho API Rules
  rule_count: 66
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 8
  slug: veho-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.21
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 65.1
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 42.9
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/veho/veho-2026-08-17T082724.png
security:
- kind: authentication
  name: Veho Authentication
  slug: veho-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Veho Domain Security
  slug: veho-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Veho Vulnerability Disclosure
  slug: veho-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Veho Trust Center
  slug: veho-trust-center
  summary_line: ISO 27001
skill_count: 5
skills:
- name: Create a Veho order and download its shipping label
  slug: veho-create-order-and-label
  url: https://artifacts.apis.io/veho/skills/veho-create-order-and-label.md
- name: Quote a Veho shipment and check serviceability
  slug: veho-quote-and-serviceability
  url: https://artifacts.apis.io/veho/skills/veho-quote-and-serviceability.md
- name: Subscribe to Veho package events via webhooks
  slug: veho-subscribe-to-package-events
  url: https://artifacts.apis.io/veho/skills/veho-subscribe-to-package-events.md
- name: Subscribe to Veho package-milestone webhooks
  slug: veho-subscribe-to-webhooks
  url: https://artifacts.apis.io/veho/skills/veho-subscribe-to-webhooks.md
- name: Track a Veho package
  slug: veho-track-a-package
  url: https://artifacts.apis.io/veho/skills/veho-track-a-package.md
slug: veho
tags:
- Company
- Logistics
- Shipping
- Last Mile Delivery
- Package Tracking
- E-Commerce
- Webhook
- Delivery
website: https://www.shipveho.com/
---
