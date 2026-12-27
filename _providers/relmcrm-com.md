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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party hosted Model Context Protocol server (Streamable HTTP) at https://api.relmcrm.com/mcp. 41 typed tools covering every REST capability — schema discovery, search, list/get/create/update/dele
  name: Relm MCP Server
  slug: relm-mcp-server
- description: Agent2Agent (A2A 0.3.0) JSON-RPC endpoint at https://api.relmcrm.com/a2a. A message/send whose data part is {tool, arguments} runs one of the same 41 MCP tools synchronously and returns a terminal Tas
  name: Relm A2A Agent
  slug: relm-a2a-agent
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Activities API from Relm — 3 operation(s) for activities.
  name: Relm Activities API
  phrasing_intents:
  - id: listActivities
    intent: List activities
    question: What did I log for a contact or deal?
  - id: createActivity
    intent: Log an activity on a contact or deal
    question: How do I log a phone call or email on a contact?
  - id: getActivity
    intent: Fetch an activity
    question: What did I log in a particular activity?
  - id: updateActivity
    intent: Update an activity
    question: Can I change the type or body of an existing activity?
  - id: deleteActivity
    intent: Soft-delete an activity
    question: How do I remove an activity I logged by mistake?
  - id: restoreActivity
    intent: Restore a soft-deleted activity
    question: How do I bring back an activity I deleted?
  phrasing_ops: 6
  slug: relmcrm-com-activities-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Automations API from Relm — 3 operation(s) for automations.
  name: Relm Automations API
  phrasing_intents:
  - id: listAutomations
    intent: List automations
    question: Which automations are set up in my CRM?
  - id: createAutomation
    intent: Create a single-step automation
    question: How do I create a simple when-this-then-that automation?
  - id: getAutomation
    intent: Fetch an automation
    question: What conditions and actions does a specific automation have?
  - id: setAutomationEnabled
    intent: Enable or disable an automation
    question: How do I pause an automation without deleting it?
  - id: deleteAutomation
    intent: Delete an automation
    question: How do I remove an automation I no longer need?
  - id: automationsCapabilities
    intent: List automation trigger events and actions
    question: Which trigger events and action types can I use in automations?
  phrasing_ops: 6
  slug: relmcrm-com-automations-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Batch API from Relm — 1 operation(s) for batch.
  name: Relm Batch API
  phrasing_intents:
  - id: batch
    intent: Run up to 100 record writes in one call
    question: How do I create or update up to 100 records in a single call?
  phrasing_ops: 1
  slug: relmcrm-com-batch-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Companies API from Relm — 3 operation(s) for companies.
  name: Relm Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies are in my Relm CRM account?
  - id: createCompany
    intent: Create a company
    question: How do I add a new company to CRM?
  - id: getCompany
    intent: Fetch a company
    question: What are the details of one company?
  - id: updateCompany
    intent: Update a company
    question: How do I change a company's name or domain?
  - id: deleteCompany
    intent: Soft-delete a company
    question: How do I remove a company from CRM without deleting it?
  - id: restoreCompany
    intent: Restore a soft-deleted company
    question: How do I bring back a company I soft-deleted?
  phrasing_ops: 6
  slug: relmcrm-com-companies-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Connections API from Relm — 2 operation(s) for connections.
  name: Relm Connections API
  phrasing_intents:
  - id: listConnections
    intent: List connected messaging channels
    question: Which messaging channels are connected to my account?
  - id: createConnection
    intent: Connect a messaging channel
    question: How do I connect my own email or SMS channel?
  - id: deleteConnection
    intent: Delete a messaging connection
    question: How do I disconnect a messaging channel?
  phrasing_ops: 3
  slug: relmcrm-com-connections-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Contacts API from Relm — 3 operation(s) for contacts.
  name: Relm Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: How do I find a contact by email address?
  - id: createContact
    intent: Create a contact
    question: How do I add a new person to my contact list?
  - id: getContact
    intent: Fetch a contact
    question: How do I look up one contact by ID?
  - id: updateContact
    intent: Update a contact
    question: How do I change a contact's phone number?
  - id: deleteContact
    intent: Soft-delete a contact
    question: How do I remove a contact without losing the record?
  - id: restoreContact
    intent: Restore a soft-deleted contact
    question: How do I bring back a contact I deleted?
  phrasing_ops: 6
  slug: relmcrm-com-contacts-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Deals API from Relm — 3 operation(s) for deals.
  name: Relm Deals API
  phrasing_intents:
  - id: listDeals
    intent: List deals
    question: Which deals are in a particular pipeline?
  - id: createDeal
    intent: Create a deal
    question: How do I create a new deal with a title?
  - id: getDeal
    intent: Fetch a deal
    question: What are the details of a specific deal?
  - id: updateDeal
    intent: Update a deal
    question: How do I change a deal's stage or move it to another pipeline?
  - id: deleteDeal
    intent: Soft-delete a deal
    question: How do I delete a deal?
  - id: restoreDeal
    intent: Restore a deleted deal
    question: How do I bring back a deal I deleted?
  phrasing_ops: 6
  slug: relmcrm-com-deals-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: Self-describing schema, usage, settings.
  name: Relm Discovery API
  phrasing_intents:
  - id: getSchema
    intent: Browse the object and field registry
    question: What objects, fields and enums does Relm support?
  - id: getUsage
    intent: Check current billing period usage
    question: How much have we used this billing period?
  - id: getSettings
    intent: View workspace spend settings
    question: What is my monthly spend cap?
  - id: setSettings
    intent: Set the monthly overage spend cap
    question: How do I cap overage charges to a dollar amount?
  phrasing_ops: 4
  slug: relmcrm-com-discovery-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Pipelines API from Relm — 6 operation(s) for pipelines.
  name: Relm Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List pipelines with their stages
    question: What pipelines exist in my workspace?
  - id: createPipeline
    intent: Create a pipeline
    question: How do I create a new pipeline?
  - id: getPipeline
    intent: Fetch a pipeline
    question: What stages does a pipeline have?
  - id: updatePipeline
    intent: Rename, re-key or set default a pipeline
    question: How do I rename a pipeline?
  - id: deletePipeline
    intent: Delete a pipeline
    question: How do I delete a pipeline?
  - id: setDefaultPipeline
    intent: Make a pipeline the workspace default
    question: How do I set the default pipeline for my workspace?
  - id: addStage
    intent: Add a stage to a pipeline
    question: How do I add a new stage to a pipeline?
  - id: reorderStages
    intent: Reorder a pipeline's stages
    question: How do I change the order of a pipeline's stages?
  phrasing_ops: 10
  slug: relmcrm-com-pipelines-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: Custom fields, enums, object types.
  name: Relm Registry API
  phrasing_intents:
  - id: listEnums
    intent: List all enum groups and values
    question: What enum groups and values are registered in the registry?
  - id: createEnumValue
    intent: Add a value to an enum group
    question: How do I add a new value to an existing enum group?
  - id: createField
    intent: Register a custom field on an object
    question: How do I add a custom field to an object?
  - id: createType
    intent: Register a custom object type
    question: How do I define a new custom object type?
  phrasing_ops: 4
  slug: relmcrm-com-registry-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Search API from Relm — 1 operation(s) for search.
  name: Relm Search API
  phrasing_intents:
  - id: search
    intent: Search contacts, companies and deals
    question: Can I search all my contacts, companies and deals at once?
  phrasing_ops: 1
  slug: relmcrm-com-search-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Sequences API from Relm — 5 operation(s) for sequences.
  name: Relm Sequences API
  phrasing_intents:
  - id: listSequences
    intent: List drip sequences with enrollment counts
    question: Which drip sequences exist and how many contacts are enrolled in each?
  - id: createSequence
    intent: Create a multi-step drip sequence
    question: How do I set up a multi-step drip sequence for my contacts?
  - id: getSequence
    intent: Fetch a drip sequence
    question: What steps and trigger does a specific sequence have?
  - id: setSequenceEnabled
    intent: Enable or disable a sequence
    question: How do I pause a sequence without deleting it?
  - id: deleteSequence
    intent: Delete a drip sequence
    question: How do I permanently remove a sequence?
  - id: previewSequence
    intent: Dry-run a sequence's enrollment and send schedule
    question: Who would enroll in a sequence right now and when would messages go out?
  - id: listEnrollments
    intent: List contacts enrolled in a sequence
    question: Which contacts are enrolled in a sequence and what state are they in?
  - id: enroll
    intent: Manually enroll a contact in a sequence
    question: How do I add a contact to a sequence manually?
  phrasing_ops: 8
  slug: relmcrm-com-sequences-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Templates API from Relm — 2 operation(s) for templates.
  name: Relm Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List email templates
    question: Which email templates are available for my account?
  - id: createTemplate
    intent: Create a reusable email template
    question: How do I create a reusable email template with a subject?
  - id: getTemplate
    intent: Fetch a reusable email template
    question: How do I view the HTML and subject of one email template?
  - id: updateTemplate
    intent: Update a template
    question: How do I change a template's fields?
  - id: deleteTemplate
    intent: Delete a reusable email template
    question: How do I delete a reusable email template?
  phrasing_ops: 5
  slug: relmcrm-com-templates-api
- baseURL: https://api.relmcrm.com/v1
  baseurl_source: declared
  description: The Webhooks API from Relm — 3 operation(s) for webhooks.
  name: Relm Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which endpoints am I currently subscribed to for webhooks?
  - id: createWebhook
    intent: Subscribe an endpoint to events
    question: How do I send webhook events to my own https endpoint?
  - id: getWebhook
    intent: Fetch a webhook subscription
    question: What events and status does a specific webhook have?
  - id: updateWebhook
    intent: Update a webhook subscription
    question: How do I point an existing webhook at a new endpoint?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop an endpoint receiving webhooks?
  - id: listDeliveries
    intent: List a webhook's delivery attempts
    question: Did my webhook endpoint receive recent events?
  phrasing_ops: 6
  slug: relmcrm-com-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Relmcrm Com Webhooks
  slug: relmcrm-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/relmcrm-com/capabilities/relmcrm-com-capability-edges.yml
  title: Relm Business Capability Map
  type: CapabilityMap
  url: capabilities/relmcrm-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/relmcrm-com/security/relmcrm-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/relmcrm-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/relmcrm-com/security/relmcrm-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/relmcrm-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/relmcrm-com/security/relmcrm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relmcrm-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/relmcrm-com/authentication/relmcrm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relmcrm-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/relmcrm-com/scopes/relmcrm-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/relmcrm-com-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://relmcrm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://relmcrm.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://relmcrm.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://relmcrm.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://relmcrm.com/docs
- group: operate
  title: ''
  type: Support
  url: https://relmcrm.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://relmcrm.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.relmcrm.com/
- group: start
  title: ''
  type: Login
  url: https://app.relmcrm.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relmcrm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relmcrm.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://relmcrm.com/changelog
- group: operate
  href: https://artifacts.apis.io/relmcrm-com/changelog/relmcrm-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/relmcrm-com-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://relmcrm.com/status
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://relmcrm.com/security
- group: agent
  href: https://artifacts.apis.io/relmcrm-com/llms/relmcrm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relmcrm-com-llms.txt
- group: agent
  title: Provider-hosted llms.txt
  type: LLMsTxt
  url: https://relmcrm.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/relmcrm-com/well-known/relmcrm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relmcrm-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/relmcrm-com/well-known/relmcrm-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/relmcrm-com-security.txt
- group: other
  href: https://artifacts.apis.io/relmcrm-com/a2a/relmcrm-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/relmcrm-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/relmcrm-com/mcp/relmcrm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/relmcrm-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/relmcrm-com/mcp/relmcrm-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/relmcrm-com-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/relmcrm-com/packages/relmcrm-com-packages.yml
  title: ''
  type: Packages
  url: packages/relmcrm-com-packages.yml
- group: build
  href: https://artifacts.apis.io/relmcrm-com/packages/relmcrm-com-packages.yml
  title: ''
  type: SDKs
  url: packages/relmcrm-com-packages.yml
- group: commercial
  href: https://artifacts.apis.io/relmcrm-com/plans/relmcrm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relmcrm-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/relmcrm-com/rate-limits/relmcrm-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/relmcrm-com-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/relmcrm-com/sandbox/relmcrm-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/relmcrm-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/relmcrm-com/conventions/relmcrm-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/relmcrm-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/relmcrm-com/conventions/relmcrm-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/relmcrm-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/relmcrm-com/errors/relmcrm-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/relmcrm-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/relmcrm-com/data-model/relmcrm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relmcrm-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/relmcrm-com/lifecycle/relmcrm-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/relmcrm-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/relmcrm-com/conformance/relmcrm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relmcrm-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/relmcrm-com/asyncapi/relmcrm-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/relmcrm-com-webhooks.yml
- group: other
  href: https://artifacts.apis.io/relmcrm-com/overlays/relmcrm-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/relmcrm-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/relmcrm-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://relmcrm.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://relmcrm.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://relmcrm.com/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://relmcrm.com/terms
- group: other
  href: https://artifacts.apis.io/relmcrm-com/regulatory/relmcrm-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/relmcrm-com-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/relmcrm-com/terms/relmcrm-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/relmcrm-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/relmcrm-com/privacy/relmcrm-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/relmcrm-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/relmcrm-com/eligibility/relmcrm-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/relmcrm-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/relmcrm-com/ai-preferences/relmcrm-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/relmcrm-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/relmcrm-com/data-license/relmcrm-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/relmcrm-com-data-license.yml
created: '2026-09-19'
description: 'Relm is an API-first CRM built for LLMs and AI agents, operated by ASP FZE LLC (Sharjah, UAE) with data hosted in Helsinki, Finland. Contacts, companies, deals, activities, pipelines, automations, drip sequences, templates and webhooks are exposed three ways over one workspace key: a 72-operation OpenAPI 3.1 REST API at https://api.relmcrm.com/v1, a hosted Streamable-HTTP MCP server at https://api.relmcrm.com/mcp whose 41 typed tools answer an anonymous tools/list, and an A2A 0.3.0 agent card at https://relmcrm.com/.well-known/agent-card.json backed by a JSON-RPC endpoint at https://api.relmcrm.com/a2a. Auth is a workspace bearer key (relm_live_ / free isolated relm_test_) or OAuth 2.1 with PKCE and RFC 7591 dynamic client registration; errors are RFC 9457 problem+json carrying valid_options and a suggestion so an agent self-corrects; writes carry Idempotency-Key on the core creates and If-Match optimistic concurrency on updates. Priced per API request (Free 1,000/mo, Pro $29
  for 100,000, Scale $249 for 2,000,000) rather than per seat. The web dashboard is described by the provider as "the thin part".'
finops:
- has_sources: true
  method: derived
  name: Relm Finops
  primary_unit: requests
  service_category: ''
  slug: relmcrm-com-finops
  template: false
image: https://relmcrm.com/og.png
layout: provider
mcp_servers:
- description: 'Relm ships a first-party hosted MCP server at https://api.relmcrm.com/mcp (Streamable HTTP). The tool catalog is deliberately public: an anonymous initialize and tools/list both answer HTTP 200 with t'
  name: Relm MCP Server
  slug: relm
modified: '2026-09-19'
name: Relm
nav: Providers
network: true
overview: 'Relm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Activities API, Automations API, Batch API, and 13 more. Tagged areas include CRM, Sales, Contacts, Deals, and Sales Pipeline.


  The Relm catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Relm''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 45 more developer resources.'
plans:
- name: Relm Plans Pricing
  plan_count: 3
  slug: relmcrm-com-plans-pricing
- name: Relm Price Estimates
  plan_count: 0
  slug: relmcrm-com-price-estimates
random_paper: 38
rate_limits:
- limit_count: 0
  name: Relm Rate Limits
  slug: relmcrm-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Relm API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: relmcrm-com-rules
scopes:
- name: Relm Scopes
  scope_count: 1
  slug: relmcrm-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.82
      facet: regulatory
      mean: 15.1
      score: 53.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.81
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 68.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/relmcrm-com/relmcrm-com-2026-10-11T125109.png
security:
- kind: authentication
  name: Relm Authentication
  slug: relmcrm-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Relm Domain Security
  slug: relmcrm-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Relm Vulnerability Disclosure
  slug: relmcrm-com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Create a contact and open a deal
  slug: relmcrm-com-create-contact-and-open-deal
  url: https://artifacts.apis.io/relmcrm-com/skills/relmcrm-com-create-contact-and-open-deal.md
- name: Import leads in batch
  slug: relmcrm-com-import-leads-in-batch
  url: https://artifacts.apis.io/relmcrm-com/skills/relmcrm-com-import-leads-in-batch.md
- name: Move a deal and log the activity
  slug: relmcrm-com-move-deal-and-log-activity
  url: https://artifacts.apis.io/relmcrm-com/skills/relmcrm-com-move-deal-and-log-activity.md
- name: Subscribe to and verify webhooks
  slug: relmcrm-com-subscribe-and-verify-webhooks
  url: https://artifacts.apis.io/relmcrm-com/skills/relmcrm-com-subscribe-and-verify-webhooks.md
slug: relmcrm-com
tags:
- CRM
- Sales
- Contacts
- Deals
- Sales Pipeline
- Automation
- Webhook
- MCP
- A2A
- AI Agents
- Agent-Native
- United Arab Emirates
website: https://relmcrm.com/
---
