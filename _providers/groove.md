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
  - '{''url'': ''https://www.groovehq.com'', ''status'': 308, ''note'': ''declared website redirects to https://helply.com/ — a different registrable domain (groovehq.com -> helply.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Groove Agentic Access
  operation_count: 24
  slug: groove-agentic-access
  summary_line: 24 operations · 11 acting
api_count: 1
apis:
- description: GraphQL API exposing conversations, messages, agents, contacts, mailboxes, tags, and knowledge base data through a single endpoint. Authentication uses a Bearer API key retrieved from Groove account s
  name: Groove GraphQL API v2
  slug: graphql-api
- description: Legacy REST API for managing customers, conversations, messages, mailboxes, agents, tags, and webhooks in Groove. Authentication uses a Bearer API key. The REST API is no longer actively developed; ne
  name: Groove REST API v1
  slug: rest-api-v1
- description: Groove's webhook surface delivered through the legacy REST API webhook subscription endpoint. Customers register destination URLs and event types via POST /v1/webhooks; Groove then POSTs JSON payloads
  name: Groove Webhooks
  slug: webhooks
- baseURL: https://api.groovehq.com/graphql
  baseurl_source: declared
  description: The Agents API from Groove — 2 operation(s) for agents.
  name: Groove Agents API
  phrasing_intents:
  - id: listAgents
    intent: List help desk agents
    question: Which agents are set up in our help desk?
  - id: findAgent
    intent: Look up one help desk agent
    question: What are the details of a specific agent?
  phrasing_ops: 2
  slug: groove-agents-api
- baseURL: https://api.groovehq.com/graphql
  baseurl_source: declared
  description: The Attachments API from Groove — 1 operation(s) for attachments.
  name: Groove Attachments API
  phrasing_intents:
  - id: listAttachments
    intent: List ticket attachments
    question: Which attachments have been uploaded to my tickets?
  - id: uploadAttachment
    intent: Upload an attachment to a ticket
    question: How do I attach a file to a ticket?
  phrasing_ops: 2
  slug: groove-attachments-api
- baseURL: https://api.groovehq.com/graphql
  baseurl_source: declared
  description: The Customers API from Groove — 2 operation(s) for customers.
  name: Groove Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Who are all my customers?
  - id: findCustomer
    intent: Get a customer
    question: How do I look up one customer by ID?
  - id: updateCustomer
    intent: Update a customer
    question: Can I change a customer's details?
  phrasing_ops: 3
  slug: groove-customers-api
- baseURL: https://api.groovehq.com/graphql
  baseurl_source: declared
  description: The Folders API from Groove — 1 operation(s) for folders.
  name: Groove Folders API
  phrasing_intents:
  - id: listFolders
    intent: List help desk folders
    question: What folders are set up in our help desk?
  phrasing_ops: 1
  slug: groove-folders-api
- baseURL: https://api.groovehq.com/graphql
  baseurl_source: declared
  description: The Groups API from Groove — 2 operation(s) for groups.
  name: Groove Groups API
  phrasing_intents:
  - id: listGroups
    intent: List support groups
    question: Which support groups exist in our help desk?
  - id: createGroup
    intent: Create a support group
    question: How do I create a new support group?
  - id: findGroup
    intent: Get a support group
    question: How do I look up one support group by ID?
  - id: updateGroup
    intent: Update a support group
    question: How do I rename or reassign an existing support group?
  - id: deleteGroup
    intent: Delete a support group
    question: How do I delete a support group?
  phrasing_ops: 5
  slug: groove-groups-api
- baseURL: https://api.groovehq.com/graphql
  baseurl_source: declared
  description: The Mailboxes API from Groove — 1 operation(s) for mailboxes.
  name: Groove Mailboxes API
  phrasing_intents:
  - id: listMailboxes
    intent: List mailboxes
    question: Which mailboxes are set up in my Groove account?
  phrasing_ops: 1
  slug: groove-mailboxes-api
- baseURL: https://api.groovehq.com/graphql
  baseurl_source: declared
  description: The Messages API from Groove — 2 operation(s) for messages.
  name: Groove Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages in a ticket
    question: What messages have been sent in a ticket?
  - id: createMessage
    intent: Send a message to a ticket
    question: How do I reply to a customer's ticket?
  - id: findMessage
    intent: Get a ticket message
    question: Can I fetch one message from a ticket?
  phrasing_ops: 3
  slug: groove-messages-api
- baseURL: https://api.groovehq.com/graphql
  baseurl_source: declared
  description: The Tickets API from Groove — 4 operation(s) for tickets.
  name: Groove Tickets API
  phrasing_intents:
  - id: listTickets
    intent: List support tickets
    question: What tickets are open in our help desk?
  - id: createTicket
    intent: Open a support ticket
    question: How do I open a new support ticket from my app?
  - id: findTicket
    intent: Look up a support ticket
    question: What is the status of ticket 123?
  - id: updateTicketState
    intent: Change a ticket's state
    question: How do I close a support ticket?
  - id: updateTicketAssignee
    intent: Assign a ticket to an agent
    question: How do I assign a ticket to a specific agent?
  phrasing_ops: 5
  slug: groove-tickets-api
- baseURL: https://api.groovehq.com/graphql
  baseurl_source: declared
  description: The Webhooks API from Groove — 2 operation(s) for webhooks.
  name: Groove Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I send ticket events to my own server with a webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 2
  slug: groove-webhooks-api
artifact_total: 29
asyncapis:
- description: AsyncAPI 2.6 description of Groove's webhook surface as documented for the legacy Groove REST API v1. Groove enables customers to register webhook subscriptions through `POST https://api.groovehq.com/
  name: Groove Webhooks
  slug: groove-webhooks-asyncapi
collections:
- collection_type: open
  name: Groove REST API v1 Agents API
  slug: open-groove-agents-api
- collection_type: open
  name: Groove REST API v1 Agents Attachments API
  slug: open-groove-attachments-api
- collection_type: open
  name: Groove REST API v1 Agents Customers API
  slug: open-groove-customers-api
- collection_type: open
  name: Groove REST API v1 Agents Folders API
  slug: open-groove-folders-api
- collection_type: open
  name: Groove REST API v1 Agents Groups API
  slug: open-groove-groups-api
- collection_type: open
  name: Groove REST API v1 Agents Mailboxes API
  slug: open-groove-mailboxes-api
- collection_type: open
  name: Groove REST API v1 Agents Messages API
  slug: open-groove-messages-api
- collection_type: open
  name: Groove REST API v1 Agents Tickets API
  slug: open-groove-tickets-api
- collection_type: open
  name: Groove REST API v1 Agents Webhooks API
  slug: open-groove-webhooks-api
- collection_type: open
  name: Groove REST API v1
  slug: open-groove
common:
- group: other
  href: https://artifacts.apis.io/groove/capabilities/groove-capability-edges.yml
  title: Groove Business Capability Map
  type: CapabilityMap
  url: capabilities/groove-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/groove/agentic-access/groove-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groove-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/groove/security/groove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groove-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/groove/authentication/groove-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groove-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.groovehq.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.groovehq.com
- group: docs
  title: ''
  type: Documentation
  url: https://doc.groovehq.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.groovehq.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.groovehq.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.groovehq.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/GrooveHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/groovehq
created: '2026-05-11'
description: Groove is a customer support helpdesk and shared inbox platform for small and midsize businesses that consolidates email, live chat, social, and knowledge base content into a single agent workspace with automations, collision detection, reporting, and SLAs. Groove also provides customer- facing knowledge bases and self-service portals. Developers can integrate via the v2 GraphQL API or the legacy v1 REST API, both authenticated with an API key obtained from account settings.
graphqls:
- description: GraphQL API exposing conversations, messages, agents, contacts, mailboxes, tags, and knowledge base data through a single endpoint. Authentication uses a Bearer API key retrieved from Groove account s
  name: Groove GraphQL API
  slug: groove-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/groove.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.groovehq.com over HTTP.
  name: Groove MCP Server
  slug: groove
modified: '2026-05-30'
name: Groove
nav: Providers
network: true
overview: 'Groove publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Webhooks, Agents API, Attachments API, and 9 more. Tagged areas include Customer Service, Help Desk, Shared Inbox, Knowledge Base, and Conversations.


  The Groove catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Groove''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, GitHub presence, and 6 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Groove — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: groove-asyncapi-spectral-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.34
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 11.4
    contract_quality: 53.9
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/groove/groove-2026-06-20T182412.png
security:
- kind: authentication
  name: Groove Authentication
  slug: groove-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Groove Domain Security
  slug: groove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: groove
tags:
- Customer Service
- Help Desk
- Shared Inbox
- Knowledge Base
- Conversations
- Live Chat
website: https://www.groovehq.com
---
