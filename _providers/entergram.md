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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Connected account inventory.
  name: Entergram Accounts API
  phrasing_intents:
  - id: list-accounts
    intent: List Telegram accounts the token can access
    question: Which Telegram accounts can my API token see?
  phrasing_ops: 1
  slug: entergram-accounts-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Telegram chat creation and group/channel management commands scoped to an explicit connected account.
  name: Entergram Chat Commands API
  phrasing_intents:
  - id: run-live-chat-command
    intent: Run a Telegram chat command
    question: How do I create a Telegram group chat through Entergram?
  phrasing_ops: 1
  slug: entergram-chat-commands-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Actor-scoped chats, linked tickets, and internal chat comments keyed by Telegram chat ID.
  name: Entergram Chats API
  phrasing_intents:
  - id: list-chats
    intent: List active chats in the workspace
    question: Which Telegram chats are active in my workspace?
  - id: get-chat
    intent: Get a chat by Telegram chat id
    question: What are the invite-link and ticket counts for a Telegram chat?
  - id: list-chat-comments
    intent: List internal comments on a chat
    question: What internal notes have been left on a Telegram chat?
  - id: create-chat-comment
    intent: Add an internal note to a chat
    question: How do I leave an internal note on a Telegram chat?
  - id: delete-chat-comment
    intent: Delete an internal chat comment
    question: Can I delete an internal note from a chat?
  - id: update-chat-comment
    intent: Edit an internal chat comment
    question: Can I edit an internal note on a chat?
  - id: list-chat-linked-tickets
    intent: List tickets linked to a chat
    question: Which tickets are linked to a Telegram chat?
  phrasing_ops: 7
  slug: entergram-chats-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Workspace contacts deduplicated across connected accounts, including shared groups and attribution.
  name: Entergram Contacts API
  phrasing_intents:
  - id: list-contacts
    intent: List all contacts across accounts
    question: Which contacts exist across my connected accounts?
  - id: get-contact
    intent: Get one contact by Telegram ID
    question: How do I look up a single contact by Telegram user ID?
  - id: list-contact-shared-groups
    intent: List groups shared with a contact
    question: Which groups does a contact share with me?
  phrasing_ops: 3
  slug: entergram-contacts-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Workspace chat custom columns, ticket custom columns, selectable options, and workspace-shared chat custom field values.
  name: Entergram Custom Fields API
  phrasing_intents:
  - id: get-chat-custom-fields
    intent: Get workspace-shared custom field values for a chat
    question: How do I read the shared custom fields on a chat across all workspace copies?
  - id: patch-chat-custom-fields
    intent: Patch workspace-shared custom field values for a chat
    question: How do I update the shared custom fields on a chat?
  - id: list-custom-columns
    intent: List chat custom columns
    question: What custom columns exist for chat metadata?
  - id: create-custom-column
    intent: Create a chat custom column
    question: How do I add a new custom column to chat metadata?
  - id: delete-custom-column
    intent: Delete a chat custom column
    question: How do I delete a chat custom column?
  - id: get-custom-column
    intent: Get a chat custom column
    question: What type and options does a chat custom column have?
  - id: update-custom-column
    intent: Update a chat custom column
    question: How do I rename or change the type of a chat custom column?
  - id: list-custom-column-options
    intent: List options of a chat custom column
    question: What options are available for a chat custom column?
  phrasing_ops: 22
  slug: entergram-custom-fields-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Metadata-only, cursor-based workspace event stream for resumable integrations.
  name: Entergram Events API
  phrasing_intents:
  - id: list-events
    intent: List resumable workspace events
    question: How do I fetch message events from my workspace since a cursor?
  phrasing_ops: 1
  slug: entergram-events-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Workspace groups derived from shared-contact graph, with invite-link and member metadata when cached.
  name: Entergram Groups API
  phrasing_intents:
  - id: list-groups
    intent: List workspace groups
    question: Which groups exist in my workspace?
  - id: get-group
    intent: Get a workspace group
    question: How do I look up one group by its Telegram chat id?
  - id: list-group-members
    intent: List members of a workspace group
    question: Who are the members of a workspace group?
  phrasing_ops: 3
  slug: entergram-groups-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Actor-owned live Telegram transport view used for current chat discovery before message operations.
  name: Entergram Live Chats API
  phrasing_intents:
  - id: list-live-chats
    intent: List live Telegram chats
    question: Which Telegram chats are live on my account?
  - id: get-live-chat
    intent: Get one live Telegram chat
    question: What are the details of one live Telegram chat?
  phrasing_ops: 2
  slug: entergram-live-chats-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: The Make webhooks API from Entergram — 2 operation(s) for make webhooks.
  name: Entergram Make webhooks API
  phrasing_intents:
  - id: detachMakeWebhook
    intent: Detach a Make webhook
    question: How do I disconnect the Make webhook from my workspace?
  - id: attachMakeWebhook
    intent: Attach a Make webhook
    question: How do I connect a Make workflow to my Entergram workspace?
  - id: claimMakeWebhookEvent
    intent: Claim a Make webhook event
    question: How do I claim a Make webhook event so it stops retrying?
  phrasing_ops: 3
  slug: entergram-make-webhooks-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Safe workspace member identity, role, permissions, and seat assignment metadata.
  name: Entergram Members API
  phrasing_intents:
  - id: list-workspace-members
    intent: List workspace members
    question: Who are the members of my workspace?
  - id: get-workspace-member
    intent: Get a workspace member
    question: How do I look up one workspace member by user id?
  phrasing_ops: 2
  slug: entergram-members-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Telegram message history and message write operations scoped to an explicit account and chat.
  name: Entergram Messages API
  phrasing_intents:
  - id: list-chat-messages
    intent: List messages in a Telegram chat
    question: How do I read the Telegram message history of a chat?
  - id: create-chat-message
    intent: Send a Telegram message
    question: How do I send a text message into a Telegram chat?
  - id: forward-chat-messages
    intent: Forward Telegram messages to a chat
    question: How do I forward several messages from one chat to another?
  - id: create-chat-media-message
    intent: Send uploaded media to a chat
    question: How do I send previously uploaded images or files into a Telegram chat?
  - id: create-chat-media-upload-tickets
    intent: Reserve upload slots for media
    question: How do I reserve temporary upload slots for files before uploading them?
  - id: delete-chat-message
    intent: Delete a Telegram message
    question: How do I delete a message from a Telegram chat?
  - id: get-chat-message
    intent: Get a Telegram message
    question: How do I read one message from a Telegram chat?
  - id: update-chat-message
    intent: Edit a Telegram message
    question: How do I edit a message I already sent in a Telegram chat?
  phrasing_ops: 12
  slug: entergram-messages-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Authentication and runtime context.
  name: Entergram System API
  phrasing_intents:
  - id: get-me
    intent: Get the authenticated API key context
    question: Which user or workspace does my API key belong to?
  phrasing_ops: 1
  slug: entergram-system-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Workspace ticket inventory, ticket detail, comments, and linked chat filters.
  name: Entergram Tickets API
  phrasing_intents:
  - id: list-tickets
    intent: List workspace tickets
    question: Which tickets are open in my workspace right now?
  - id: create-ticket
    intent: Create a ticket
    question: How do I create a new support ticket through the API?
  - id: delete-ticket
    intent: Delete a ticket
    question: How do I remove a ticket from my workspace?
  - id: get-ticket
    intent: Get a ticket
    question: What status and priority does a specific ticket have?
  - id: update-ticket
    intent: Update a ticket
    question: Can I change the status of a ticket that is already closed?
  - id: list-ticket-comments
    intent: List comments on a ticket
    question: What comments have been left on a ticket?
  - id: create-ticket-comment
    intent: Comment on a ticket
    question: How do I add a plain-text comment to a ticket?
  - id: delete-ticket-comment
    intent: Delete a ticket comment
    question: Can I delete a comment I posted on a ticket?
  phrasing_ops: 9
  slug: entergram-tickets-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: API-only webhook endpoint configuration, secret rotation, tests, and sanitized delivery status.
  name: Entergram Webhooks API
  phrasing_intents:
  - id: list-webhook-deliveries
    intent: List webhook delivery status
    question: Did my webhook actually reach its destination?
  - id: list-webhooks
    intent: List webhook endpoints
    question: Which webhook endpoints do I have?
  - id: create-webhook
    intent: Create a webhook endpoint
    question: How do I receive pushed updates when tickets in my workspace change?
  - id: delete-webhook
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from sending events?
  - id: get-webhook
    intent: Get a webhook endpoint
    question: What URL and settings does a specific webhook have?
  - id: update-webhook
    intent: Replace webhook settings
    question: How do I change where a webhook posts?
  - id: rotate-webhook-secret
    intent: Rotate a webhook signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: test-webhook
    intent: Send a synthetic webhook test
    question: Can I check that a webhook endpoint is reachable before relying on it?
  phrasing_ops: 8
  slug: entergram-webhooks-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Workspace metadata and feature access.
  name: Entergram Workspace API
  phrasing_intents:
  - id: get-workspace
    intent: Get the current workspace's metadata
    question: What is the current workspace's name and settings?
  - id: check-workspace-access
    intent: Check access to the current workspace
    question: Do I still have access to the workspace I'm signed into?
  phrasing_ops: 2
  slug: entergram-workspace-api
- baseURL: https://api.entergram.com
  baseurl_source: declared
  description: Shared CRM chat view from frontend DB, deduplicated across workspace accounts and suited for metadata, custom fields, and ticket workflows.
  name: Entergram Workspace Chats API
  phrasing_intents:
  - id: list-workspace-chats
    intent: List shared CRM chats
    question: Which shared CRM chats are in my workspace?
  - id: get-workspace-chat
    intent: Get a shared CRM chat
    question: What is the CRM metadata for a Telegram chat?
  - id: update-workspace-chat
    intent: Update a shared CRM chat
    question: Can I change the priority or phone number on a workspace chat?
  - id: update-workspace-chat-assignment
    intent: Assign a workspace chat
    question: Can I assign a workspace chat to a team member?
  phrasing_ops: 4
  slug: entergram-workspace-chats-api
artifact_total: 30
asyncapis:
- description: ''
  name: Entergram Webhooks
  slug: entergram-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/entergram/rate-limits/entergram-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/entergram-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/entergram/capabilities/entergram-capability-edges.yml
  title: Entergram Business Capability Map
  type: CapabilityMap
  url: capabilities/entergram-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/entergram/mcp/entergram-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entergram-mcp.yml
- group: other
  href: https://artifacts.apis.io/entergram/overlays/entergram-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/entergram-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/entergram/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.entergram.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.entergram.com/telegram-crm/telegram-crm-api
- group: docs
  title: ''
  type: Documentation
  url: https://api.entergram.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.entergram.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.entergram.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.entergram.com
- group: operate
  title: ''
  type: Support
  url: https://www.entergram.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.entergram.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.entergram.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.entergram.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.entergram.com
- group: operate
  href: https://artifacts.apis.io/entergram/changelog/entergram-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/entergram-changelog.yml
- group: design
  href: https://artifacts.apis.io/entergram/lifecycle/entergram-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/entergram-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/entergram/plans/entergram-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entergram-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/entergram/llms/entergram-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entergram-llms.txt
- group: agent
  href: https://artifacts.apis.io/entergram/well-known/entergram-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entergram-well-known.yml
- group: auth
  href: https://artifacts.apis.io/entergram/well-known/entergram-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entergram-security.txt
- group: design
  href: https://artifacts.apis.io/entergram/conformance/entergram-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entergram-conformance.yml
- group: auth
  href: https://artifacts.apis.io/entergram/security/entergram-trust-center.yml
  title: ''
  type: Compliance
  url: security/entergram-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/entergram/security/entergram-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/entergram-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/entergram/security/entergram-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/entergram-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entergram/security/entergram-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entergram-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entergram/security/entergram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entergram-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/entergram/terms/entergram-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/entergram-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/entergram/privacy/entergram-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/entergram-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/entergram/compliance/entergram-compliance.yml
  title: ''
  type: Attestations
  url: compliance/entergram-compliance.yml
- group: other
  href: https://artifacts.apis.io/entergram/eligibility/entergram-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/entergram-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/entergram/ai-preferences/entergram-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/entergram-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/entergram/data-license/entergram-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/entergram-data-license.yml
created: '2026-09-11'
description: 'Entergram is a CRM built specifically for Telegram. It connects personal Telegram accounts (not bots) into a shared team workspace where sales, support, community and trading teams manage conversations at scale — a multi-account inbox, a CRM table and Kanban pipeline, custom columns and labels, broadcast messaging, and a ticketing system with assignment, SLA and status tracking. Its developer surface has three parts: a workspace-scoped REST API (X-API-Key) covering accounts, contacts, groups, chats, messages, custom fields, tickets, webhooks and resumable events; a hosted Model Context Protocol (MCP) server for personal Telegram accounts (OAuth2 + PKCE) that lets AI agents read chats, manage tickets and update CRM fields; and outbound webhooks for incoming/outgoing message events, plus a Make.com integration.'
finops:
- has_sources: true
  method: derived
  name: Entergram Finops
  primary_unit: seat
  service_category: ''
  slug: entergram-finops
  template: false
image: https://www.entergram.com/entergram-social-v3.png
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server for personal Telegram accounts. Connects MCP-compatible AI agents (Claude, ChatGPT, Cursor, Windsurf, Cline, n8n, Make.com) to a shared Entergram Telegram CRM work
  name: Entergram Telegram MCP Server
  slug: entergram-telegram-mcp-server
modified: '2026-09-11'
name: Entergram
nav: Providers
network: true
overview: 'Entergram publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accounts API, Chat Commands API, Chats API, and 13 more. Tagged areas include Messaging, Notification, Communications, CRM, and Telegram.


  The Entergram catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Entergram''s developer surface includes documentation, API reference, pricing, support, engineering blog, changelog, and 28 more developer resources.'
plans:
- name: Entergram Plans Pricing
  plan_count: 5
  slug: entergram-plans-pricing
- name: Entergram Price Estimates
  plan_count: 0
  slug: entergram-price-estimates
random_paper: 5
rate_limits:
- limit_count: 0
  name: Entergram Rate Limits
  slug: entergram-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Entergram API Rules
  rule_count: 62
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 10
  slug: entergram-rules
scopes:
- name: Entergram Scopes
  scope_count: 19
  slug: entergram-scopes
  summary_line: 19 scopes
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.67
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 71.7
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 68.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 16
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
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/entergram/entergram-2026-10-11T104215.png
security:
- kind: authentication
  name: Entergram Authentication
  slug: entergram-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Entergram Domain Security
  slug: entergram-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Entergram Vulnerability Disclosure
  slug: entergram-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Entergram Trust Center
  slug: entergram-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: entergram-send-telegram-message
  slug: entergram-send-telegram-message
  url: https://artifacts.apis.io/entergram/skills/entergram-send-telegram-message.md
- name: entergram-triage-chat-to-ticket
  slug: entergram-triage-chat-to-ticket
  url: https://artifacts.apis.io/entergram/skills/entergram-triage-chat-to-ticket.md
slug: entergram
tags:
- Messaging
- Notification
- Communications
- CRM
- Telegram
- Customer Service
- Ticketing
- Sales
- MCP
- Webhook
website: https://www.entergram.com
---
