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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 2
  name: Boom Ai Agentic Access
  operation_count: 117
  slug: boom-ai-agentic-access
  summary_line: 117 operations · 55 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The CDP Custom Objects API from Boom Ai — 5 operation(s) for cdp custom objects.
  name: Boom Ai CDP Custom Objects API
  phrasing_intents:
  - id: cdp_custom_objects_list
    intent: List custom objects of one type
    question: Which orders or other custom records have I stored in the CDP for a given type?
  - id: cdp_custom_objects_upsert
    intent: Create or update a custom object
    question: How do I save a single order or subscription record into the CDP?
  - id: cdp_custom_objects_delete
    intent: Delete a custom object
    question: What happens to a custom object's relationships when I delete it?
  - id: cdp_custom_objects_get
    intent: Read one custom object
    question: What attributes are stored on a specific custom object?
  - id: cdp_custom_objects_batch_upsert
    intent: Bulk upsert custom objects
    question: How many custom objects can I load into the CDP in a single request?
  - id: cdp_custom_object_types_list
    intent: List custom object types
    question: Which custom object types have been defined for my organization?
  - id: cdp_custom_object_types_create
    intent: Define a new custom object type
    question: How do I define a new kind of custom record, like orders, before loading any?
  - id: cdp_custom_object_types_get
    intent: Read one custom object type
    question: What is the label and description of a particular custom object type?
  phrasing_ops: 8
  slug: boom-ai-cdp-custom-objects-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The CDP Events API from Boom Ai — 3 operation(s) for cdp events.
  name: Boom Ai CDP Events API
  phrasing_intents:
  - id: cdp_events_list
    intent: List behavioral events
    question: Which events has a particular customer triggered recently?
  - id: cdp_events_record
    intent: Record one event in real time
    question: How do I send a checkout event so it can trigger a journey right away?
  - id: cdp_events_get
    intent: Read one event
    question: What payload was stored for a specific event?
  - id: cdp_events_batch_record
    intent: Bulk load historical events
    question: How do I backfill historical events without enrolling people in journeys?
  phrasing_ops: 4
  slug: boom-ai-cdp-events-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The CDP People API from Boom Ai — 4 operation(s) for cdp people.
  name: Boom Ai CDP People API
  phrasing_intents:
  - id: cdp_people_list
    intent: List people in the CDP
    question: Who are the most recently added people in my customer data?
  - id: cdp_people_upsert
    intent: Create or update a person
    question: How do I add a customer with their phone number so Boom can reach them?
  - id: cdp_people_delete
    intent: Delete a person
    question: Are a person's events kept when I delete their profile?
  - id: cdp_people_get
    intent: Read one person by external id
    question: What profile data do we hold for a customer with a known external id?
  - id: cdp_people_batch_upsert
    intent: Bulk upsert people
    question: How many customers can I import into the CDP in one request?
  - id: cdp_people_search
    intent: Search people by name, email or phone
    question: How do I find a customer when I only know part of their email or phone number?
  phrasing_ops: 6
  slug: boom-ai-cdp-people-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The CDP Relationships API from Boom Ai — 4 operation(s) for cdp relationships.
  name: Boom Ai CDP Relationships API
  phrasing_intents:
  - id: cdp_relationship_types_list
    intent: List relationship types
    question: Which relationship types are defined, so I know how people and objects can be linked?
  - id: cdp_relationship_types_register
    intent: Register a relationship type
    question: How do I define that a person places orders, or that an order has line items?
  - id: cdp_relationship_types_get
    intent: Read one relationship type
    question: What role and object types does a specific relationship type connect?
  - id: cdp_relationships_unlink
    intent: Unlink a relationship
    question: How do I remove the link between one person and a custom object?
  - id: cdp_relationships_list
    intent: List relationship links for a person or object
    question: Which orders or other objects is a given person linked to?
  - id: cdp_relationships_link
    intent: Link a person or object to an object
    question: How do I connect a single person to an order they placed?
  - id: cdp_relationships_batch
    intent: Bulk link or unlink relationships
    question: Can I link and unlink many relationships in one request?
  phrasing_ops: 7
  slug: boom-ai-cdp-relationships-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The CDP Sources API from Boom Ai — 1 operation(s) for cdp sources.
  name: Boom Ai CDP Sources API
  phrasing_intents:
  - id: cdp_sources_list
    intent: List connected data sources
    question: Is my Shopify store connected and active in Boom?
  phrasing_ops: 1
  slug: boom-ai-cdp-sources-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The HTTP credentials API from Boom Ai — 1 operation(s) for http credentials.
  name: Boom Ai HTTP credentials API
  phrasing_intents:
  - id: http_credentials_list
    intent: List reusable HTTP credentials
    question: Which stored credentials can an HTTP Request step authenticate with?
  phrasing_ops: 1
  slug: boom-ai-http-credentials-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The Initiatives API from Boom Ai — 14 operation(s) for initiatives.
  name: Boom Ai Initiatives API
  phrasing_intents:
  - id: initiatives_list
    intent: List my initiatives
    question: Which initiatives does my organization have running right now?
  - id: initiatives_create
    intent: Create a draft initiative
    question: How do I start a new WhatsApp outreach initiative in Boom?
  - id: initiatives_get
    intent: Get one initiative's details
    question: What is the current status and objective of a specific initiative?
  - id: initiatives_update
    intent: Edit a draft initiative
    question: Can I change the objective or guiding context of an initiative that is still a draft?
  - id: initiatives_archive
    intent: Archive a finished initiative
    question: How do I hide a completed initiative from my initiatives list?
  - id: initiatives_cancel
    intent: Cancel an initiative for good
    question: How do I permanently cancel an initiative and stop all its conversations?
  - id: initiatives_summary
    intent: Get an initiative's data summary
    question: How many participants does an initiative have, and how well is each captured variable covered?
  - id: extraction_schema_get
    intent: Read an initiative's extraction schema
    question: Which typed fields is an initiative currently pulling out of each conversation?
  phrasing_ops: 23
  slug: boom-ai-initiatives-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The Journeys API from Boom Ai — 16 operation(s) for journeys.
  name: Boom Ai Journeys API
  phrasing_intents:
  - id: journeys_list
    intent: List my journeys
    question: Which journeys has my organization built, and which ones are live?
  - id: journeys_create_draft
    intent: Create a draft journey from a full graph
    question: How do I create a brand-new journey for an initiative from a complete node graph?
  - id: journeys_get
    intent: Get a journey's trigger and steps
    question: What triggers a journey and what steps do people move through in it?
  - id: journeys_update_draft
    intent: Replace a draft journey's whole graph
    question: How do I overwrite an existing draft journey's entire graph in one call?
  - id: journeys_get_definition
    intent: Get a journey's full editable graph
    question: Where do I get every node's config and connection so I can edit a journey and save it back?
  - id: journeys_disconnect_nodes
    intent: Remove edges leaving a journey node
    question: How do I remove the connection between two steps in a journey?
  - id: journeys_connect_nodes
    intent: Connect two journey nodes
    question: How do I route a journey to the next step when someone replies?
  - id: journeys_create_draft_from_published
    intent: Fork a live journey into an editable draft
    question: How can I safely edit a journey that is already live?
  phrasing_ops: 21
  slug: boom-ai-journeys-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The Segments API from Boom Ai — 7 operation(s) for segments.
  name: Boom Ai Segments API
  phrasing_intents:
  - id: segments_list
    intent: List my audience segments
    question: Which audience segments does my organization have?
  - id: segments_create
    intent: Create an audience segment
    question: How do I save a new audience of people based on attributes and events?
  - id: segments_delete
    intent: Delete a segment
    question: What happens to journeys triggered by a segment when I delete it?
  - id: segments_get
    intent: Get a segment and its member count
    question: How many people are in a given segment right now?
  - id: segments_update
    intent: Update a segment's filter or settings
    question: If I change a segment's filter, does its membership update right away?
  - id: segments_evaluate
    intent: Re-evaluate a segment's membership now
    question: Can I refresh who is in a segment immediately instead of waiting for its schedule?
  - id: segments_members_list
    intent: List the people in a segment
    question: Who exactly is in a segment?
  - id: segments_catalog
    intent: Get the segment filter catalog
    question: What attributes, related data and computed variables can I filter a segment on?
  phrasing_ops: 10
  slug: boom-ai-segments-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The WhatsApp templates API from Boom Ai — 3 operation(s) for whatsapp templates.
  name: Boom Ai WhatsApp templates API
  phrasing_intents:
  - id: templates_list
    intent: List my WhatsApp templates
    question: Which of my WhatsApp templates have been approved?
  - id: templates_create
    intent: Create and submit a WhatsApp template
    question: How long does WhatsApp take to approve a new message template?
  - id: templates_get
    intent: Get a template's approval status
    question: Why was my WhatsApp template rejected?
  - id: whatsapp_numbers_list
    intent: List connected WhatsApp numbers
    question: Which WhatsApp phone numbers are connected to my organization?
  phrasing_ops: 4
  slug: boom-ai-whatsapp-templates-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The Environments API from Boom Ai — 1 operation(s) for environments.
  name: Boom Ai Environments API
  phrasing_intents:
  - id: environments_list
    intent: List journey environments and their variables
    question: Which environments can a journey be pinned to?
  phrasing_ops: 1
  slug: boom-ai-environments-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The CDP Sensitive fields API from Boom Ai — 1 operation(s) for cdp sensitive fields.
  name: Boom Ai CDP Sensitive fields API
  phrasing_intents:
  - id: cdp_sensitive_fields_get
    intent: List sensitive fields
    question: Which contact, People and custom object fields are marked sensitive?
  - id: cdp_sensitive_fields_set
    intent: Mark fields sensitive
    question: How do I mark a People attribute as sensitive?
  phrasing_ops: 2
  slug: boom-ai-cdp-sensitive-fields-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The Email templates API from Boom Ai — 3 operation(s) for email templates.
  name: Boom Ai Email templates API
  phrasing_intents:
  - id: email_templates_list
    intent: List email templates
    question: Which email templates are available to my journeys?
  - id: email_templates_create
    intent: Create an email template
    question: How do I create a new email template from a block document?
  - id: email_templates_get
    intent: Get an email template
    question: What does a specific email template contain?
  - id: email_templates_update
    intent: Update or publish an email template
    question: How do I publish an email template so journeys can send it?
  - id: email_templates_preview
    intent: Preview an email template
    question: What would a recipient actually see when an email template is sent?
  phrasing_ops: 5
  slug: boom-ai-email-templates-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The Lead Capture API from Boom Ai — 7 operation(s) for lead capture.
  name: Boom Ai Lead Capture API
  phrasing_intents:
  - id: lead_capture_embedded_forms_list
    intent: List embedded forms
    question: Which embedded forms have I built for my website?
  - id: lead_capture_embedded_forms_create
    intent: Create a lead-capture form
    question: Can I create a new embedded lead-capture form?
  - id: lead_capture_embedded_forms_get
    intent: Get an embedded form
    question: What does the draft of an embedded form look like?
  - id: lead_capture_embedded_forms_update
    intent: Edit an embedded form's draft
    question: How do I change the questions on an embedded form?
  - id: lead_capture_embedded_forms_publish
    intent: Publish an embedded form
    question: How do I make an embedded form live for visitors?
  - id: lead_capture_form_responses_list
    intent: List responses to an embedded form
    question: What have visitors answered on an embedded form?
  - id: lead_capture_forms_list
    intent: List Lead Capture pop-ups
    question: Which pop-up forms are live on my site?
  - id: lead_capture_forms_create
    intent: Create a Lead Capture pop-up
    question: How do I create a pop-up that asks visitors for their email?
  phrasing_ops: 11
  slug: boom-ai-lead-capture-api
- baseURL: https://dev.useboom.ai
  baseurl_source: declared
  description: The Message logs API from Boom Ai — 1 operation(s) for message logs.
  name: Boom Ai Message logs API
  phrasing_intents:
  - id: message_logs_list
    intent: List message delivery logs
    question: Did the message I sent to a contact actually get delivered?
  phrasing_ops: 1
  slug: boom-ai-message-logs-api
artifact_total: 51
asyncapis:
- description: ''
  name: Boom Ai Webhooks
  slug: boom-ai-webhooks
collections:
- collection_type: open
  name: Boom CDP Custom Objects API
  slug: open-boom-ai-cdp-custom-objects-api
- collection_type: open
  name: Boom CDP Custom Objects CDP Events API
  slug: open-boom-ai-cdp-events-api
- collection_type: open
  name: Boom CDP Custom Objects CDP People API
  slug: open-boom-ai-cdp-people-api
- collection_type: open
  name: Boom CDP Custom Objects CDP Relationships API
  slug: open-boom-ai-cdp-relationships-api
- collection_type: open
  name: Boom CDP Custom Objects CDP Sources API
  slug: open-boom-ai-cdp-sources-api
- collection_type: open
  name: Boom CDP Custom Objects HTTP credentials API
  slug: open-boom-ai-http-credentials-api
- collection_type: open
  name: Boom CDP Custom Objects Initiatives API
  slug: open-boom-ai-initiatives-api
- collection_type: open
  name: Boom CDP Custom Objects Journeys API
  slug: open-boom-ai-journeys-api
- collection_type: open
  name: Boom CDP Custom Objects Segments API
  slug: open-boom-ai-segments-api
- collection_type: open
  name: Boom CDP Custom Objects WhatsApp templates API
  slug: open-boom-ai-whatsapp-templates-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.useboom.ai/
- group: commercial
  title: MIT
  type: License
  url: https://github.com/BOOM-TML/skills/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/boom-ai/capabilities/boom-ai-capability-edges.yml
  title: Boom Ai Business Capability Map
  type: CapabilityMap
  url: capabilities/boom-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/boom-ai/agentic-access/boom-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boom-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/boom-ai/security/boom-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boom-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/boom-ai/authentication/boom-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boom-ai-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.useboom.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.useboom.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.useboom.ai/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.useboom.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://useboom.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://useboom.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://useboom.ai/demo
- group: start
  title: ''
  type: Login
  url: https://app.useboom.ai
- group: operate
  title: ''
  type: Support
  url: mailto:support@useboom.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drive.google.com/file/d/1SlTp1_QWhVASpbxncSj1NpmFqiiGBcF1/view
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drive.google.com/file/d/1ITWbsA8ZmyhinJYYr4ezRdhNe-MWQBC_/view
- group: agent
  href: https://artifacts.apis.io/boom-ai/mcp/boom-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/boom-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/boom-ai/llms/boom-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boom-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/boom-ai/overlays/boom-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/boom-ai-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/boom-ai/conformance/boom-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boom-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/boom-ai/errors/boom-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/boom-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/boom-ai/lifecycle/boom-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boom-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.useboom.ai/
- group: start
  href: https://artifacts.apis.io/boom-ai/sandbox/boom-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/boom-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/boom-ai/conventions/boom-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boom-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/boom-ai/conventions/boom-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/boom-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/boom-ai/rate-limits/boom-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boom-ai-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/boom-ai/changelog/boom-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/boom-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/boom-ai/data-model/boom-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boom-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/boom-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/boom-ai/a2a/boom-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/boom-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/boom-ai/mcp/boom-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/boom-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/boom-ai/well-known/boom-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boom-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/boom-ai/scopes/boom-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boom-ai-scopes.yml
- group: build
  href: https://artifacts.apis.io/boom-ai/packages/boom-ai-packages.yml
  title: ''
  type: Packages
  url: packages/boom-ai-packages.yml
- group: commercial
  href: https://artifacts.apis.io/boom-ai/plans/boom-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boom-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boom-ai/asyncapi/boom-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/boom-ai-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/boom-ai/security/boom-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boom-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.useboom.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BOOM-TML
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/BOOM-TML/skills
- group: commercial
  href: https://artifacts.apis.io/boom-ai/terms/boom-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boom-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boom-ai/privacy/boom-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boom-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boom-ai/compliance/boom-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/boom-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/boom-ai/eligibility/boom-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boom-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/boom-ai/data-license/boom-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boom-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/boom-tml/skills
created: '2026-07-17'
description: Boom AI (useboom.ai) is a Y Combinator-backed (Fall 2025) San Francisco company building "an AI workforce for your customers" — autonomous agents that hold real, multi-turn conversations over SMS, email, WhatsApp, and phone in 50+ languages to run collections and payment recovery, churn recovery, retention monitoring, customer onboarding, sales qualification, and market research for e-commerce and B2B brands. Boom exposes one uniform public REST API — and a hosted MCP server over the same capabilities — covering a customer data platform (people, custom objects, behavioral events, relationships, sources), segments, initiatives and participants, and journey authoring. Authentication is a Bearer organization API key (boom_org_...); the API uses cursor pagination, 1,000 requests/minute rate limits with X-RateLimit-*/Retry-After signaling, and idempotent upsert plus up-to-1000-record batch endpoints.
finops:
- has_sources: true
  method: derived
  name: Boom Ai Finops
  primary_unit: credits
  service_category: ''
  slug: boom-ai-finops
  template: false
image: https://useboom.ai/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.useboom.ai over HTTP.
  name: Boom Ai MCP Server
  slug: boom
modified: '2026-08-13'
name: Boom Ai
nav: Providers
network: true
overview: 'Boom Ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including CDP Custom Objects API, CDP Events API, CDP People API, and 12 more. Tagged areas include Company, Artificial Intelligence, Conversational AI, Customer Engagement, and Customer Data Platform.


  The Boom Ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Boom Ai''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Boom Ai Plans Pricing
  plan_count: 10
  slug: boom-ai-plans-pricing
- name: Boom Ai Price Estimates
  plan_count: 0
  slug: boom-ai-price-estimates
random_paper: 36
rate_limits:
- limit_count: 2
  name: Boom Ai Rate Limits
  slug: boom-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Boom Ai API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: boom-ai-rules
scopes:
- name: Boom Ai Scopes
  scope_count: 7
  slug: boom-ai-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: exemplar
  composite: 76.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 20.4
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 66.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.64
  coverage:
    artifact_dirs: 43
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 64.2
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 76.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/boom-ai/boom-ai-2026-07-25T203612.png
security:
- kind: authentication
  name: Boom Ai Authentication
  slug: boom-ai-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Boom Ai Domain Security
  slug: boom-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Boom Ai Trust Center
  slug: boom-ai-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2
skill_count: 14
skills:
- name: Build, validate, and evaluate a Boom segment
  slug: boom-ai-build-and-evaluate-segment
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-build-and-evaluate-segment.md
- name: Ingest people and behavioral events into Boom
  slug: boom-ai-ingest-people-and-events
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-ingest-people-and-events.md
- name: analyze-results
  slug: boom-ai-published-analyze-results
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-analyze-results.md
- name: boom-overview
  slug: boom-ai-published-boom-overview
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-boom-overview.md
- name: build-knowledge-base
  slug: boom-ai-published-build-knowledge-base
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-build-knowledge-base.md
- name: cdp-and-segments
  slug: boom-ai-published-cdp-and-segments
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-cdp-and-segments.md
- name: connect-your-data
  slug: boom-ai-published-connect-your-data
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-connect-your-data.md
- name: design-journey
  slug: boom-ai-published-design-journey
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-design-journey.md
- name: launch-initiative
  slug: boom-ai-published-launch-initiative
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-launch-initiative.md
- name: manage-participants
  slug: boom-ai-published-manage-participants
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-manage-participants.md
- name: onboarding
  slug: boom-ai-published-onboarding
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-onboarding.md
- name: Boom
  slug: boom-ai-published-skill
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-skill.md
- name: whatsapp-templates
  slug: boom-ai-published-whatsapp-templates
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-published-whatsapp-templates.md
- name: Create and launch a WhatsApp initiative
  slug: boom-ai-run-whatsapp-initiative
  url: https://artifacts.apis.io/boom-ai/skills/boom-ai-run-whatsapp-initiative.md
slug: boom-ai
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Customer Engagement
- Customer Data Platform
- Messaging
- WhatsApp
- SMS
- Marketing Automation
- E-Commerce
- Agents
- MCP
- A2A
website: https://www.useboom.ai/
---
