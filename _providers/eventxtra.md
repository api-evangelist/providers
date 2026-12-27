---
access_model:
  confidence: high
  label: Public documentation, gated credentials
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://eventx.io/pricing
  - https://eventx-hq.gitbook.io/knowledge-base/api-doc/auth
  - https://esaas-api.eventx.io/api-docs/public-api/openApi.json
  trial: true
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: EventX Agentic Access
  operation_count: 58
  slug: eventxtra-agentic-access
  summary_line: 58 operations · 33 acting
api_count: 1
apis:
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Attendee API from EventX — 9 operation(s) for attendee.
  name: EventX Attendee API
  phrasing_intents:
  - id: getPaginatedAttendeeByEventId
    intent: List attendees at an event
    question: How do I get the list of attendees signed up for an event?
  - id: bulkUpsertAttendeeByEventId
    intent: Create or update attendees in bulk
    question: How do I add many attendees to an event at once?
  - id: bulkRemoveAttendeeByEventId
    intent: Remove attendees from an event
    question: How do I cancel attendee registrations without deleting the records?
  - id: bulkDeleteAttendeeByEventId
    intent: Permanently delete attendees
    question: Is there a way to permanently delete attendee records from an event?
  - id: getAttendeeById
    intent: Get an attendee by ID
    question: What details are stored for one attendee?
  - id: patchAttendeeById
    intent: Update an attendee's details
    question: How do I change an attendee's name or company?
  - id: patchAttendeeTicketByAttendeeId
    intent: Change an attendee's ticket class
    question: How do I move an attendee to a different ticket class?
  - id: getAttendeeByCheckInQRCodeToken
    intent: Look up an attendee by QR code
    question: How do I check in an attendee using their QR code?
  phrasing_ops: 10
  slug: eventxtra-attendee-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Auth API from EventX — 1 operation(s) for auth.
  name: EventX Auth API
  phrasing_intents:
  - id: issueJwt
    intent: Issue a short-lived JWT for API access
    question: Can I get a temporary JWT to call the EventXtra API?
  phrasing_ops: 1
  slug: eventxtra-auth-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Custom Field API from EventX — 2 operation(s) for custom field.
  name: EventX Custom Field API
  phrasing_intents:
  - id: getAllCustomFieldByEventId
    intent: List an event's custom fields
    question: What custom fields are defined for an event?
  - id: bulkUpsertCustomFieldByEventId
    intent: Create or update many custom fields at once
    question: How do I add several custom fields to an event in one call?
  phrasing_ops: 2
  slug: eventxtra-custom-field-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Event API from EventX — 4 operation(s) for event.
  name: EventX Event API
  phrasing_intents:
  - id: getPaginatedEvent
    intent: List events across all my organizations
    question: Which events do I host or manage across every organization I belong to?
  - id: createEvent
    intent: Create an event in my organization
    question: How do I create a new event for my organization?
  - id: getPaginatedHostingEvent
    intent: List events where I am a host
    question: Which events am I actually hosting, not just managing?
  - id: getEventById
    intent: Get an event by ID
    question: How do I look up one event by its ID?
  - id: updateEventById
    intent: Update an event's details
    question: How do I change the name, dates and estimated attendees of an existing event?
  - id: deleteEventById
    intent: Soft-delete an event
    question: How do I remove an event without deleting it permanently?
  - id: patchEventExtensionDataById
    intent: Merge custom data into an event
    question: How do I store custom fields on an event?
  phrasing_ops: 7
  slug: eventxtra-event-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Event Webhook API from EventX — 3 operation(s) for event webhook.
  name: EventX Event Webhook API
  phrasing_intents:
  - id: getAllEventWebhook
    intent: List an event's webhooks
    question: Which webhook subscriptions exist for an event?
  - id: createEventWebhook
    intent: Subscribe a URL to an event's lifecycle events
    question: How do I get notified when attendees register or update?
  - id: patchEventWebhookById
    intent: Change an event webhook's URL or actions
    question: Can I point an existing webhook at a new URL?
  - id: deleteEventWebhookById
    intent: Delete an event webhook
    question: How do I permanently remove a webhook from an event?
  phrasing_ops: 4
  slug: eventxtra-event-webhook-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Invoice API from EventX — 2 operation(s) for invoice.
  name: EventX Invoice API
  phrasing_intents:
  - id: invoiceDetails
    intent: Get an attendee's invoice details
    question: How do I get the invoice details for a user at an event?
  - id: getOneOrderInvoice
    intent: Get an order's invoice details
    question: Can I fetch an order's invoice by its order ID?
  phrasing_ops: 2
  slug: eventxtra-invoice-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Media API from EventX — 3 operation(s) for media.
  name: EventX Media API
  phrasing_intents:
  - id: createMedia
    intent: Create a media record and get an upload URL
    question: How do I get an upload URL for a file I want to attach to an event?
  - id: markMediaAsUploaded
    intent: Mark a media record as uploaded
    question: How do I tell EventXtra the file is uploaded after I've sent it?
  - id: getOneMedia
    intent: Get a media record
    question: What are the details of one media record?
  - id: removeOneMedia
    intent: Delete a media record
    question: How do I delete a media record I no longer need?
  phrasing_ops: 4
  slug: eventxtra-media-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Order API from EventX — 2 operation(s) for order.
  name: EventX Order API
  phrasing_intents:
  - id: getPaginatedOrderByEventId
    intent: List orders for an event
    question: Which orders were placed for an event?
  - id: getOrderById
    intent: Get an order by ID
    question: How do I look up one order by its ID?
  phrasing_ops: 2
  slug: eventxtra-order-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Outreach API from EventX — 6 operation(s) for outreach.
  name: EventX Outreach API
  phrasing_intents:
  - id: bulkSendConfirmationEmailByEventId
    intent: Send confirmation emails to attendees
    question: How do I send out confirmation emails to attendees of an event?
  - id: sendTestConfirmationEmailByEventId
    intent: Send test confirmation emails
    question: How do I send a test confirmation email to a list of addresses?
  - id: upsertEmailTemplateByType
    intent: Create or update an event email template
    question: How do I customize the subject and HTML of an event confirmation email?
  - id: bulkSendConfirmationSmsByEventId
    intent: Send confirmation SMS to attendees
    question: How do I text attendees a confirmation message?
  - id: bulkSendConfirmationWhatsAppMessageByEventId
    intent: Send confirmation WhatsApp messages to attendees
    question: How do I message attendees a confirmation on WhatsApp?
  - id: sendManualEmailByEventId
    intent: Send a draft manual email to attendees
    question: How do I send a draft outreach email to attendees?
  phrasing_ops: 6
  slug: eventxtra-outreach-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Public Api API from EventX — 5 operation(s) for public api.
  name: EventX Public API
  phrasing_intents:
  - id: listCustomDomains
    intent: List an organization's custom domains
    question: Which custom domains has my organization set up?
  - id: createCustomDomain
    intent: Create a custom domain via Cloudflare
    question: How do I point my event site at my own domain?
  - id: getCustomDomainDetail
    intent: Get a custom domain's details and DNS records
    question: What DNS records does a custom domain need?
  - id: updateCustomDomain
    intent: Change a custom domain's default redirect URL
    question: Can I change where a custom domain points after it's created?
  - id: deleteCustomDomain
    intent: Delete a custom domain
    question: How do I remove a custom domain from my organization?
  - id: verifyCustomDomain
    intent: Verify a custom domain's DNS and SSL
    question: How do I prove I own a custom domain?
  - id: listPathMappings
    intent: List path mappings for a custom domain
    question: Which paths are mapped to events on a custom domain?
  - id: createPathMapping
    intent: Map a path on a custom domain to an event
    question: How do I make a custom domain path point at an event?
  phrasing_ops: 10
  slug: eventxtra-public-api-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Registration Form API from EventX — 1 operation(s) for registration form.
  name: EventX Registration Form API
  phrasing_intents:
  - id: createRegForm
    intent: Create a registration form for an event
    question: How do I turn on online registration for an event?
  phrasing_ops: 1
  slug: eventxtra-registration-form-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Registration Order API from EventX — 3 operation(s) for registration order.
  name: EventX Registration Order API
  phrasing_intents:
  - id: createOrder
    intent: Buy tickets for an event
    question: How do I buy tickets for an event through the public API?
  - id: getOrderStatus
    intent: Check an order's status
    question: Has my order been paid for yet?
  - id: getOrderQuotation
    intent: Preview ticket prices before buying
    question: What would my tickets cost before I place an order?
  phrasing_ops: 3
  slug: eventxtra-registration-order-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Registration Service API from EventX — 2 operation(s) for registration service.
  name: EventX Registration Service API
  phrasing_intents:
  - id: getPaymentConfigByEventId
    intent: Get an event's payment configuration
    question: What payment methods are enabled for an event?
  - id: getRegFormByEventIdAndId
    intent: Get a public registration form
    question: What tickets and fields does a public registration form have?
  phrasing_ops: 2
  slug: eventxtra-registration-service-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Salesforce API from EventX — 1 operation(s) for salesforce.
  name: EventX Salesforce API
  phrasing_intents:
  - id: getSalesforceAccount
    intent: Look up the salesforce account
    question: Which Salesforce account is linked to my EventXtra account?
  phrasing_ops: 1
  slug: eventxtra-salesforce-api
- baseURL: https://esaas-api.eventx.io
  baseurl_source: declared
  description: The Ticket Class API from EventX — 3 operation(s) for ticket class.
  name: EventX Ticket Class API
  phrasing_intents:
  - id: getAllTicketClassByEventId
    intent: List ticket classes for an event
    question: What ticket classes are available for my event?
  - id: createTicketClass
    intent: Create a ticket class for an event
    question: How do I add a new ticket class to an event?
  - id: getAllTicketClassAddOnByEventId
    intent: List ticket class add-ons for an event
    question: Which add-ons can be attached to ticket classes on an event?
  phrasing_ops: 3
  slug: eventxtra-ticket-class-api
artifact_total: 31
asyncapis:
- description: ''
  name: Eventxtra Webhooks
  slug: eventxtra-webhooks
common:
- group: other
  href: https://artifacts.apis.io/eventxtra/capabilities/eventxtra-capability-edges.yml
  title: EventX Business Capability Map
  type: CapabilityMap
  url: capabilities/eventxtra-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eventxtra/agentic-access/eventxtra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eventxtra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eventxtra/authentication/eventxtra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eventxtra-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://eventx.io
- group: docs
  title: ''
  type: Documentation
  url: https://help.eventx.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.eventx.io/
- group: operate
  title: ''
  type: Support
  url: https://eventx.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://eventx.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://eventx.io/pricing
- group: start
  title: ''
  type: Login
  url: https://portal.eventx.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eventx.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eventx.io/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eventxtra
- group: auth
  title: ''
  type: Compliance
  url: https://eventx.io/data-protection-and-security
- group: agent
  href: https://artifacts.apis.io/eventxtra/mcp/eventxtra-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eventxtra-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eventxtra/llms/eventxtra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eventxtra-llms.txt
- group: design
  href: https://artifacts.apis.io/eventxtra/conformance/eventxtra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eventxtra-conformance.yml
- group: auth
  href: https://artifacts.apis.io/eventxtra/security/eventxtra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eventxtra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eventxtra/security/eventxtra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventxtra-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://eventx-hq.gitbook.io/knowledge-base/api-doc/auth
- group: start
  title: ''
  type: GettingStarted
  url: https://eventx-hq.gitbook.io/knowledge-base
- group: start
  title: ''
  type: SignUp
  url: https://portal.eventx.io/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eventx.io/
- group: docs
  href: https://artifacts.apis.io/eventxtra/openapi/_original/eventxtra-public-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/eventxtra-public-api-openapi.json
- group: design
  href: https://artifacts.apis.io/eventxtra/asyncapi/eventxtra-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eventxtra-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/eventxtra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/eventxtra/mcp/eventxtra-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/eventxtra-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/eventxtra/conventions/eventxtra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eventxtra-conventions.yml
- group: design
  href: https://artifacts.apis.io/eventxtra/errors/eventxtra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eventxtra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eventxtra/lifecycle/eventxtra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eventxtra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eventxtra/data-model/eventxtra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eventxtra-data-model.yml
- group: other
  href: https://artifacts.apis.io/eventxtra/overlays/eventxtra-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eventxtra-public-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/eventxtra/packages/eventxtra-packages.yml
  title: ''
  type: Packages
  url: packages/eventxtra-packages.yml
- group: commercial
  href: https://artifacts.apis.io/eventxtra/plans/eventxtra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eventxtra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eventxtra/rate-limits/eventxtra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eventxtra-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/eventxtra/llms/eventxtra-knowledge-base-llms.txt
  title: EventX Knowledge Base llms.txt
  type: LLMsTxt
  url: llms/eventxtra-knowledge-base-llms.txt
- group: commercial
  href: https://artifacts.apis.io/eventxtra/terms/eventxtra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eventxtra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eventxtra/privacy/eventxtra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eventxtra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eventxtra/compliance/eventxtra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eventxtra-compliance.yml
- group: other
  href: https://artifacts.apis.io/eventxtra/eligibility/eventxtra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eventxtra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eventxtra/ai-preferences/eventxtra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eventxtra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eventxtra/data-license/eventxtra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eventxtra-data-license.yml
created: '2026-07-17'
description: EventX (EventXtra Limited) is an AI-powered, all-in-one event management and marketing platform for in-person, virtual, and hybrid events, headquartered in Hong Kong with offices across APAC. It provides event registration and RSVP, QR-code check-in and badge printing, ticketing and payment with 0% platform fees, AI Lead Finder, event website building, virtual event hosting, sponsor and exhibitor management, lead capture, and WhatsApp/email marketing. EventX serves 5,600+ brands and is ISO 27001 certified and GDPR compliant. It also offers an official hosted MCP server that lets AI assistants query live event data (registrations, sessions, ticket sales, attendance) in natural language, provisioned one-click from the EventX dashboard and compatible with Claude, ChatGPT, Cursor, and OpenCode. EventX publishes a REST Public API documented as an OpenAPI 3.2.0 contract (46 paths, 58 operations) at esaas-api.eventx.io, covering events, attendees, custom fields, ticket classes, orders,
  invoices, media, registration forms and outreach, plus a per-event webhook subscription API delivering five attendee lifecycle actions. Added to the API Evangelist network as a portfolio company of 500 Global and enriched via the pipeline.
finops:
- has_sources: true
  method: derived
  name: EventX Finops
  primary_unit: subscription
  service_category: ''
  slug: eventxtra-finops
  template: false
image: https://eventx.io/images/og/index-b41677e1.png
layout: provider
mcp_servers:
- description: EventX ships an official hosted (remote) MCP server that exposes an organization's live EventX data to MCP-compatible AI assistants in natural language, without SQL or API knowledge. It is provisioned
  name: EventX MCP Server
  slug: eventx-mcp-server
modified: '2026-09-16'
name: EventX
nav: Providers
network: true
overview: 'EventX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Attendee API, Auth API, Custom Field API, and 12 more. Tagged areas include Company, Event Management, Event Registration, Ticketing, and Check-in.


  The EventX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EventX''s developer surface includes authentication, documentation, support, engineering blog, pricing, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: EventX Plans Pricing
  plan_count: 4
  slug: eventxtra-plans-pricing
- name: EventX Price Estimates
  plan_count: 0
  slug: eventxtra-price-estimates
random_paper: 33
rate_limits:
- limit_count: 2
  name: EventX Rate Limits
  slug: eventxtra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: EventX API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 4
  slug: eventxtra-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.09
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 64.5
    developer_ergonomics: 32.0
    discoverability: 71.7
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/eventxtra/eventxtra-2026-07-25T213718.png
security:
- kind: authentication
  name: EventX Authentication
  slug: eventxtra-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: EventX Domain Security
  slug: eventxtra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: EventX Trust Center
  slug: eventxtra-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 5
skills:
- name: Authenticate against EventX and read events
  slug: eventxtra-authenticate-and-read-events
  url: https://artifacts.apis.io/eventxtra/skills/eventxtra-authenticate-and-read-events.md
- name: Bulk import and maintain EventX attendees
  slug: eventxtra-bulk-import-attendees
  url: https://artifacts.apis.io/eventxtra/skills/eventxtra-bulk-import-attendees.md
- name: Look up an EventX attendee at the door
  slug: eventxtra-onsite-checkin-lookup
  url: https://artifacts.apis.io/eventxtra/skills/eventxtra-onsite-checkin-lookup.md
- name: Quote, place and reconcile EventX ticketing orders
  slug: eventxtra-sell-tickets-and-reconcile-orders
  url: https://artifacts.apis.io/eventxtra/skills/eventxtra-sell-tickets-and-reconcile-orders.md
- name: Subscribe to EventX attendee webhooks
  slug: eventxtra-subscribe-to-attendee-webhooks
  url: https://artifacts.apis.io/eventxtra/skills/eventxtra-subscribe-to-attendee-webhooks.md
slug: eventxtra
tags:
- Company
- Event Management
- Event Registration
- Ticketing
- Check-in
- Event Marketing
- Virtual Events
- Webhook
- OpenAPI
- MCP
- Artificial Intelligence
- Hong Kong
- Asia Pacific
website: https://eventx.io
---
