---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Zayo Agentic Access
  operation_count: 26
  slug: zayo-agentic-access
  summary_line: 26 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.zayo.com
  baseurl_source: declared
  description: Monitor upcoming outages with Maintenance Cases API. The Zayo Maintenance Cases API is composed of a series of API calls that are intended to be leveraged sequentially with each request/response cycle
  name: Zayo Maintenance Cases API
  phrasing_intents:
  - id: getMaintenanceCases
    intent: List maintenance cases
    question: What maintenance cases are scheduled for my circuits?
  - id: getMaintenanceImpacts
    intent: List circuits affected by maintenance
    question: Which circuits will be impacted by a maintenance event?
  - id: getMaintenanceNotifications
    intent: List notifications for a maintenance case
    question: What notifications have been sent for a maintenance case?
  - id: getMaintenanceNotificationDetails
    intent: Get a maintenance notification's HTML body
    question: What does the email body of a maintenance notification say?
  - id: generateAuthToken
    intent: Generate an auth token for notifications
    question: How do I get an auth token to receive push notifications?
  - id: registerCallbackUrl
    intent: Register a callback URL for notifications
    question: How do I set up a callback URL to receive maintenance notifications?
  - id: sendTestNotification
    intent: Send a test notification to a callback URL
    question: How do I test that my callback URL receives maintenance notifications?
  phrasing_ops: 7
  slug: zayo-maintenance-cases-api
- baseURL: https://api.zayo.com
  baseurl_source: declared
  description: Grow your footprint by analyzing network availability by utilizing our Building, Locations, and Cloud Providers APIs.
  name: Zayo Network Discovery API
  phrasing_intents:
  - id: validateBuildings
    intent: Check if a building is on Zayo's network
    question: Is this address on Zayo's network?
  - id: getLocations
    intent: Get serviceable locations within a building
    question: Which floors and rooms in a building can be serviced?
  - id: getCloudSites
    intent: Find cloud on-ramp locations for buildings
    question: Where can I connect a building to AWS, Azure or Google Cloud?
  phrasing_ops: 3
  slug: zayo-network-discovery-api
- baseURL: https://api.zayo.com
  baseurl_source: declared
  description: Grow your footprint by reviewing Zayo products in our Product Catalog API, generating quotes with our Quoting API, and automating the ordering process through the Order API.
  name: Zayo Order API
  phrasing_intents:
  - id: getOrderContacts
    intent: Get the contacts for an order quote
    question: Which billing account and contacts belong to an order quote?
  - id: submitOrder
    intent: Order a quote
    question: How do I turn a quote into an order?
  - id: getJobDetails
    intent: Check an order submission job
    question: Has my order submission finished processing?
  phrasing_ops: 3
  slug: zayo-order-api
- baseURL: https://api.zayo.com
  baseurl_source: declared
  description: View available Zayo products and product detials to use in the Quoting API.
  name: Zayo Product Catalog API
  phrasing_intents:
  - id: getProductCatalog
    intent: List products available for quoting
    question: Which products can I request a quote for?
  - id: getProductCodeDetails
    intent: Get the quote schema for a product
    question: What attributes and preferences does a quote request need for a product?
  phrasing_ops: 2
  slug: zayo-product-catalog-api
- baseURL: https://api.zayo.com
  baseurl_source: declared
  description: Grow your footprint by reviewing Zayo products in our Product Catalog API, generating quotes with our Quoting API, and automating the ordering process through the Order API.
  name: Zayo Quote API
  phrasing_intents:
  - id: requestQuote
    intent: Request a quote for a network service
    question: How do I request a quote for a dark fiber or colocation service?
  - id: getQuoteDetails
    intent: Get a quote's details
    question: What product configuration and pricing does a quote include?
  - id: getNNIs
    intent: List network node identifiers
    question: Which network node identifiers (NNIs) are available for my quote?
  phrasing_ops: 3
  slug: zayo-quote-api
- baseURL: https://api.zayo.com
  baseurl_source: declared
  description: Monitor your critical services with our Service Inventory API.
  name: Zayo Service Inventory API
  phrasing_intents:
  - id: getservices
    intent: List existing services
    question: Which of my existing services are still connected?
  phrasing_ops: 1
  slug: zayo-service-inventory-api
- baseURL: https://api.zayo.com
  baseurl_source: declared
  description: View available tickets and ticket details to use in the Ticketing API.
  name: Zayo Ticket Catalog API
  phrasing_intents:
  - id: getTicketCatalog
    intent: List trouble ticket types
    question: What trouble ticket types can I create?
  - id: getTicketTypeDetails
    intent: Get the schema for a ticket type
    question: What attributes does a given ticket type require?
  phrasing_ops: 2
  slug: zayo-ticket-catalog-api
- baseURL: https://api.zayo.com
  baseurl_source: declared
  description: Create various types of tickets, view all tickets, and create ticket comments.
  name: Zayo Ticketing API
  phrasing_intents:
  - id: createTicket
    intent: Open a service management ticket
    question: How do I open a ticket against a circuit that is down?
  - id: addTicketComment
    intent: Comment on a service management ticket
    question: How do I tell the NOC team I'm waiting on a resolution?
  - id: getTicketDetails
    intent: Get a service management ticket and comments
    question: What does the NOC team know about a ticket I opened?
  - id: getAllTickets
    intent: List service management tickets
    question: Which service management tickets do I have open?
  - id: customerTicketAction
    intent: Approve a resolution or cancel a ticket
    question: How do I approve a resolution the NOC team sent?
  phrasing_ops: 5
  slug: zayo-ticketing-api
artifact_total: 30
asyncapis:
- description: ''
  name: Zayo Notifications Webhooks
  slug: zayo-notifications-webhooks
collections:
- collection_type: open
  name: Zayo APIs Maintenance Cases API
  slug: open-zayo-maintenance-cases-api
- collection_type: open
  name: Zayo APIs Maintenance Cases Network Discovery API
  slug: open-zayo-network-discovery-api
- collection_type: open
  name: Zayo APIs Maintenance Cases Order API
  slug: open-zayo-order-api
- collection_type: open
  name: Zayo APIs Maintenance Cases Product Catalog API
  slug: open-zayo-product-catalog-api
- collection_type: open
  name: Zayo APIs Maintenance Cases Quote API
  slug: open-zayo-quote-api
- collection_type: open
  name: Zayo APIs Maintenance Cases Service Inventory API
  slug: open-zayo-service-inventory-api
- collection_type: open
  name: Zayo APIs Maintenance Cases Ticket Catalog API
  slug: open-zayo-ticket-catalog-api
- collection_type: open
  name: Zayo APIs Maintenance Cases Ticketing API
  slug: open-zayo-ticketing-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.zayo.com/newsroom/
- group: company
  title: ''
  type: Website
  url: https://www.zayo.com
- group: start
  title: ''
  type: Login
  url: https://tranzact.zayo.com
- group: company
  title: ''
  type: Blog
  url: https://www.zayo.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zayo-group
- group: build
  title: ''
  type: Integrations
  url: https://www.zayo.com/partners/
- group: auth
  title: ''
  type: Security
  url: https://www.zayo.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zayo.com/security-program/security-compliance/
- group: auth
  href: https://artifacts.apis.io/zayo/security/zayo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zayo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zayo/security/zayo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zayo-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/zayo/packages/zayo-packages.yml
  title: ''
  type: Packages
  url: packages/zayo-packages.yml
- group: commercial
  href: https://artifacts.apis.io/zayo/plans/zayo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zayo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zayo/rate-limits/zayo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zayo-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/zayo/capabilities/zayo-capability-edges.yml
  title: Zayo Business Capability Map
  type: CapabilityMap
  url: capabilities/zayo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zayo/mcp/zayo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zayo-mcp.yml
- group: other
  href: https://artifacts.apis.io/zayo/overlays/zayo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zayo-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zayo/agentic-access/zayo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zayo-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.zayo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zayo.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.zayo.com/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zayo.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/zayo/authentication/zayo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zayo-authentication.yml
- group: design
  href: https://artifacts.apis.io/zayo/conventions/zayo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zayo-conventions.yml
- group: operate
  title: ''
  type: Support
  url: https://developer.zayo.com/docs/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://developer.zayo.com/docs/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zayo.com/policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zayo.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://developer.zayo.com/docs/contact
- group: auth
  href: https://artifacts.apis.io/zayo/security/zayo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zayo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/zayo/lifecycle/zayo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zayo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/zayo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zayo/llms/zayo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zayo-llms.txt
- group: other
  href: https://artifacts.apis.io/zayo/privacy/zayo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zayo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zayo/compliance/zayo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zayo-compliance.yml
created: '2026-07-17'
description: Zayo is a global communications infrastructure provider operating one of the largest independent fiber networks, delivering bandwidth, dark fiber, wavelengths, ethernet, IP, cloud connectivity and network management to carriers, enterprises, and hyperscalers. Zayo publishes a free public developer program at developer.zayo.com exposing REST APIs for network discovery (building validation, location and cloud-site lookup), quote and order management (product catalog, quoting, ordering), and service management (service inventory, ticketing, and maintenance-case notifications). The APIs are OpenAPI 3.1 described, secured with OAuth 2.0 client-credentials bearer tokens, and include a push-notification/callback surface for maintenance and ticket updates.
finops:
- has_sources: true
  method: derived
  name: Zayo Finops
  primary_unit: ''
  service_category: ''
  slug: zayo-finops
  template: true
image: https://developer.zayo.com/img/zayo-logo.svg
layout: provider
modified: '2026-10-06'
name: Zayo
nav: Providers
network: true
overview: 'Zayo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Maintenance Cases API, Network Discovery API, Order API, and 5 more. Tagged areas include Company, Telecommunications, Networking, Connectivity, and Fiber.


  The Zayo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zayo''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, support, signup flow, and 27 more developer resources.'
plans:
- name: Zayo Plans Pricing
  plan_count: 0
  slug: zayo-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Zayo Rate Limits
  slug: zayo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Zayo API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 3
  slug: zayo-rules
scopes:
- name: Zayo Scopes
  scope_count: 1
  slug: zayo-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 20.4
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.94
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 63.9
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zayo/zayo-2026-08-17T083035.png
security:
- kind: authentication
  name: Zayo Authentication
  slug: zayo-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Zayo Domain Security
  slug: zayo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zayo Vulnerability Disclosure
  slug: zayo-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Zayo Trust Center
  slug: zayo-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Submit a Zayo order from an existing quote
  slug: zayo-order-from-quote
  url: https://artifacts.apis.io/zayo/skills/zayo-order-from-quote.md
- name: Open a Zayo ticket and subscribe to maintenance notifications
  slug: zayo-ticketing-and-maintenance
  url: https://artifacts.apis.io/zayo/skills/zayo-ticketing-and-maintenance.md
- name: Validate a building and request a Zayo quote
  slug: zayo-validate-and-quote
  url: https://artifacts.apis.io/zayo/skills/zayo-validate-and-quote.md
slug: zayo
tags:
- Company
- Telecommunications
- Networking
- Connectivity
- Fiber
- Infrastructure
- Bandwidth
- Cloud Connectivity
- Ordering
- Ticketing
website: https://www.zayo.com
---
