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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Spruce Health Agentic Access
  operation_count: 47
  slug: spruce-health-agentic-access
  summary_line: 47 operations · 21 acting
api_count: 16
apis:
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Contact Fields API from Spruce Health — 1 operation(s) for contact fields.
  name: Spruce Health Contact Fields API
  phrasing_intents:
  - id: ContactFields
    intent: List contact fields on contacts
    question: What contact fields are available on contacts in my organization?
  - id: CreateContactField
    intent: Create a contact field
    question: How do I add a custom field to contacts?
  phrasing_ops: 2
  slug: spruce-health-contact-fields-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Contact Tags API from Spruce Health — 1 operation(s) for contact tags.
  name: Spruce Health Contact Tags API
  phrasing_intents:
  - id: ContactTags
    intent: List contact tags
    question: What contact tags exist in my organization?
  - id: CreateContactTag
    intent: Create a contact tag
    question: How do I create a tag to label contacts?
  phrasing_ops: 2
  slug: spruce-health-contact-tags-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Contacts API from Spruce Health — 6 operation(s) for contacts.
  name: Spruce Health Contacts API
  phrasing_intents:
  - id: ListContacts
    intent: List contacts in the organization
    question: Which contacts are in my Spruce organization?
  - id: CreateContact
    intent: Create a contact
    question: How do I add a patient or colleague to my contacts?
  - id: DeleteContact
    intent: Delete a contact
    question: How do I remove a contact from my organization?
  - id: Contact
    intent: Get a contact by ID
    question: How do I look up one contact's details?
  - id: UpdateContact
    intent: Update a contact
    question: How do I change a contact's phone number or email?
  - id: ContactConversations
    intent: List a contact's conversations
    question: What conversations has a contact had with my organization?
  - id: DeleteContactIntegrationLink
    intent: Unlink a contact from an external system
    question: How do I unlink a contact from an external system?
  - id: ContactIntegrationLinks
    intent: List a contact's integration links
    question: Which external systems is a contact linked to?
  phrasing_ops: 11
  slug: spruce-health-contacts-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Conversation Item API from Spruce Health — 1 operation(s) for conversation item.
  name: Spruce Health Conversation Item API
  phrasing_intents:
  - id: DeleteConversationItem
    intent: Delete a conversation item
    question: How do I delete a conversation item?
  - id: ConversationItem
    intent: Get a conversation item
    question: How do I read one conversation item by its id?
  phrasing_ops: 2
  slug: spruce-health-conversation-item-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Conversation Tags API from Spruce Health — 1 operation(s) for conversation tags.
  name: Spruce Health Conversation Tags API
  phrasing_intents:
  - id: ConversationTags
    intent: List conversation tags
    question: What conversation tags are available for tagging conversations?
  - id: CreateConversationTag
    intent: Create a conversation tag
    question: How do I add a new tag to conversations?
  phrasing_ops: 2
  slug: spruce-health-conversation-tags-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Conversations API from Spruce Health — 4 operation(s) for conversations.
  name: Spruce Health Conversations API
  phrasing_intents:
  - id: ListConversations
    intent: List conversations in the organization
    question: Which conversations exist across the whole organization?
  - id: CreateConversation
    intent: Create a conversation
    question: How do I start a secure conversation with a patient?
  - id: Conversation
    intent: Get a conversation
    question: What are the details of one conversation?
  - id: UpdateConversation
    intent: Archive, assign or tag a conversation
    question: How do I archive a conversation?
  - id: ConversationItems
    intent: List the messages in a conversation
    question: What messages have been sent in a conversation?
  - id: PostConversationMessage
    intent: Send a message to a conversation
    question: How do I send a message to a patient conversation?
  phrasing_ops: 6
  slug: spruce-health-conversations-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Internal Endpoints API from Spruce Health — 3 operation(s) for internal endpoints.
  name: Spruce Health Internal Endpoints API
  phrasing_intents:
  - id: InternalEndpoints
    intent: List internal endpoints
    question: Which phone numbers, fax numbers and email addresses can my organization use to send messages?
  - id: PostCreateProxyCall
    intent: Call an external number through an internal endpoint
    question: How do I call an external phone number through one of our internal phone numbers?
  - id: PostMessageFromEndpoint
    intent: Send a message from an internal endpoint
    question: How do I send a text or email from one of our internal endpoints?
  phrasing_ops: 3
  slug: spruce-health-internal-endpoints-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Media API from Spruce Health — 1 operation(s) for media.
  name: Spruce Health Media API
  phrasing_intents:
  - id: UploadMedia
    intent: Upload an image, video or file
    question: How do I attach a photo or video to a conversation message?
  phrasing_ops: 1
  slug: spruce-health-media-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Organization API from Spruce Health — 3 operation(s) for organization.
  name: Spruce Health Organization API
  phrasing_intents:
  - id: Organization
    intent: Get my organization's information
    question: What is my organization's ID?
  - id: OrganizationMembers
    intent: List members of my organization
    question: Who are the members of my organization?
  - id: OrganizationMember
    intent: Get an organization member by id
    question: How do I look up a teammate or team in my organization by ID?
  phrasing_ops: 3
  slug: spruce-health-organization-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Phone Lines API from Spruce Health — 2 operation(s) for phone lines.
  name: Spruce Health Phone Lines API
  phrasing_intents:
  - id: PhoneLines
    intent: List the organization's phone lines
    question: Which phone lines does our organization have?
  - id: PhoneLine
    intent: Get a phone line by id
    question: How do I look up one phone line by its id?
  phrasing_ops: 2
  slug: spruce-health-phone-lines-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Saved Messages API from Spruce Health — 1 operation(s) for saved messages.
  name: Spruce Health Saved Messages API
  phrasing_intents:
  - id: ListSavedMessages
    intent: List saved messages
    question: Which saved messages exist in my organization?
  phrasing_ops: 1
  slug: spruce-health-saved-messages-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Scheduled Messages API from Spruce Health — 3 operation(s) for scheduled messages.
  name: Spruce Health Scheduled Messages API
  phrasing_intents:
  - id: ListConversationScheduledMessages
    intent: List messages scheduled in a conversation
    question: Which messages are scheduled to go out in a patient conversation?
  - id: ScheduleConversationMessage
    intent: Schedule a message to send in a conversation
    question: How do I schedule a message to go out in a patient conversation at a specific time?
  - id: ListScheduledMessages
    intent: List messages scheduled for the organization
    question: What messages has my organization scheduled to send?
  - id: DeleteScheduledMessage
    intent: Delete a scheduled message
    question: Can I cancel a message that's already scheduled to go out?
  phrasing_ops: 4
  slug: spruce-health-scheduled-messages-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Teams API from Spruce Health — 1 operation(s) for teams.
  name: Spruce Health Teams API
  phrasing_intents:
  - id: TeamMembers
    intent: List the members of a team
    question: Who are the members of a team?
  phrasing_ops: 1
  slug: spruce-health-teams-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Transcription API from Spruce Health — 1 operation(s) for transcription.
  name: Spruce Health Transcription API
  phrasing_intents:
  - id: Transcription
    intent: Get a transcription and its summary
    question: How do I get the full text of a transcription?
  phrasing_ops: 1
  slug: spruce-health-transcription-api
- baseURL: https://api.sprucehealth.com/v1
  baseurl_source: declared
  description: The Webhooks API from Spruce Health — 4 operation(s) for webhooks.
  name: Spruce Health Webhooks API
  phrasing_intents:
  - id: ListWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints has my organization registered?
  - id: CreateWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I register a new URL to receive webhook events?
  - id: DeleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop a webhook endpoint from receiving events?
  - id: WebhookEndpoint
    intent: Get a webhook endpoint
    question: What URL and status does a specific webhook endpoint have?
  - id: ListWebhookEndpointEvents
    intent: List events attempted to a webhook endpoint
    question: Which events failed to reach a webhook endpoint?
  - id: ModifyWebhookEndpointPaused
    intent: Pause or resume a webhook destination
    question: How do I temporarily stop outgoing webhooks to one endpoint?
  phrasing_ops: 6
  slug: spruce-health-webhooks-api
artifact_total: 46
asyncapis:
- description: ''
  name: Spruce Health Webhooks
  slug: spruce-health-webhooks
collections:
- collection_type: open
  name: Spruce Health API — Contact Fields
  slug: open-spruce-health-contact-fields
- collection_type: open
  name: Spruce Health API — Contact Tags
  slug: open-spruce-health-contact-tags
- collection_type: open
  name: Spruce Health API — Contacts
  slug: open-spruce-health-contacts
- collection_type: open
  name: Spruce Health API — Conversation Item
  slug: open-spruce-health-conversation-item
- collection_type: open
  name: Spruce Health API — Conversation Tags
  slug: open-spruce-health-conversation-tags
- collection_type: open
  name: Spruce Health API — Conversations
  slug: open-spruce-health-conversations
- collection_type: open
  name: Spruce Health API — Internal Endpoints
  slug: open-spruce-health-internal-endpoints
- collection_type: open
  name: Spruce Health API — Media
  slug: open-spruce-health-media
- collection_type: open
  name: Spruce Health API — Organization
  slug: open-spruce-health-organization
- collection_type: open
  name: Spruce Health API — Phone Lines
  slug: open-spruce-health-phone-lines
- collection_type: open
  name: Spruce Health API — Saved Messages
  slug: open-spruce-health-saved-messages
- collection_type: open
  name: Spruce Health API — Scheduled Messages
  slug: open-spruce-health-scheduled-messages
- collection_type: open
  name: Spruce Health API — Teams
  slug: open-spruce-health-teams
- collection_type: open
  name: Spruce Health API — Transcription
  slug: open-spruce-health-transcription
- collection_type: open
  name: Spruce Health API — Webhooks
  slug: open-spruce-health-webhooks
- collection_type: open
  name: Spruce Health API
  slug: open-spruce-health
common:
- group: other
  href: https://artifacts.apis.io/spruce-health/capabilities/spruce-health-capability-edges.yml
  title: Spruce Health Business Capability Map
  type: CapabilityMap
  url: capabilities/spruce-health-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-contact-fields-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-contact-fields-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-contact-tags-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-contact-tags-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-contacts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-contacts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-conversation-item-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-conversation-item-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-conversation-tags-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-conversation-tags-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-conversations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-conversations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-internal-endpoints-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-internal-endpoints-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-media-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-media-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-organization-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-organization-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-phone-lines-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-phone-lines-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-saved-messages-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-saved-messages-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-scheduled-messages-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-scheduled-messages-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-teams-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-teams-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-transcription-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-transcription-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spruce-health/overlays/spruce-health-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spruce-health-webhooks-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spruce-health/agentic-access/spruce-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spruce-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spruce-health/security/spruce-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spruce-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spruce-health/authentication/spruce-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spruce-health-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://sprucehealth.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spruce-health
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sprucehealth.com/docs/overview
- group: start
  title: ''
  type: SignUp
  url: https://app.sprucehealth.com/signup
- group: commercial
  href: https://artifacts.apis.io/spruce-health/plans/spruce-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spruce-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spruce-health/rate-limits/spruce-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spruce-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spruce-health/finops/spruce-health-finops.yml
  title: ''
  type: FinOps
  url: finops/spruce-health-finops.yml
- group: design
  href: https://artifacts.apis.io/spruce-health/conventions/spruce-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spruce-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/spruce-health/conventions/spruce-health-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spruce-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/spruce-health/errors/spruce-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spruce-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spruce-health/lifecycle/spruce-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spruce-health-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sprucehealth.com
- group: operate
  href: https://artifacts.apis.io/spruce-health/changelog/spruce-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spruce-health-changelog.yml
- group: design
  href: https://artifacts.apis.io/spruce-health/asyncapi/spruce-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spruce-health-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spruce-health/data-model/spruce-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spruce-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/spruce-health/conformance/spruce-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spruce-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/spruce-health/conformance/spruce-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/spruce-health-conformance.yml
- group: build
  href: https://artifacts.apis.io/spruce-health/packages/spruce-health-packages.yml
  title: ''
  type: Packages
  url: packages/spruce-health-packages.yml
- group: agent
  href: https://artifacts.apis.io/spruce-health/mcp/spruce-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spruce-health-mcp.yml
- group: build
  href: https://artifacts.apis.io/spruce-health/mcp/spruce-health-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/spruce-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spruce-health/llms/spruce-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spruce-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/spruce-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sprucehealth.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.sprucehealth.com/reference/listcontacts
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.sprucehealth.com/docs/overview
- group: operate
  title: ''
  type: Support
  url: https://help.sprucehealth.com/hc/en-us/articles/23003282513435-Spruce-Support
- group: company
  title: ''
  type: Blog
  url: https://sprucehealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sprucehealth
- group: commercial
  title: ''
  type: Pricing
  url: https://sprucehealth.com/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sprucehealth.com/terms-organizations/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprucehealth.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://sprucehealth.com/whats-new
- group: company
  title: ''
  type: BlogRSS
  url: https://sprucehealth.com/whats-new/rss.xml
- group: commercial
  href: https://artifacts.apis.io/spruce-health/terms/spruce-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spruce-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spruce-health/privacy/spruce-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spruce-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spruce-health/eligibility/spruce-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spruce-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spruce-health/ai-preferences/spruce-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spruce-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spruce-health/data-license/spruce-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spruce-health-data-license.yml
created: '2026-07-10'
description: 'Spruce Health is a HIPAA-compliant healthcare communication platform that unifies phone, SMS, secure messaging, video, e-fax, team chat, mobile payments and VoIP phone lines into one system for medical practices, with AI-enabled voicemail transcription, summarization and call routing. Every eligible organization receives a signed HIPAA Business Associate Agreement as part of the terms of service, and since July 2026 that BAA also carries formal Qualified Service Organization support for 42 CFR Part 2. Spruce is SOC 2 Type II audited annually. The Spruce Public API is a RESTful, Bearer-token interface at https://api.sprucehealth.com/v1 spanning 47 operations across contacts, conversations, conversation items, internal endpoints and phone lines, media, organization members and teams, saved and scheduled messages, AI transcriptions, and webhook endpoint management. It ships a real OpenAPI 3.0 definition, a first-class s-idempotency-key on every mutating request, four rate-limit
  response headers across a 60-second and a 24-hour window, and 15 HMAC-signed webhook event types. API access is gated twice: it is part of the Communicator plan, and an organization must additionally contact Spruce Support to have API access enabled before an administrator can generate a token.'
finops:
- has_sources: true
  method: derived
  name: Spruce Health Finops
  primary_unit: user
  service_category: ''
  slug: spruce-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spruce-health.png
layout: provider
mcp_servers:
- description: 'Spruce Health serves a remote MCP endpoint from its own developer documentation host at https://developer.sprucehealth.com/mcp. It is real and reachable - an unauthenticated GET answers "This URL can '
  name: Spruce Health MCP Server
  slug: spruce-health-mcp-yml
modified: '2026-08-15'
name: Spruce Health
nav: Providers
network: true
overview: 'Spruce Health publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Contact Fields API, Contact Tags API, Contacts API, and 12 more. Tagged areas include Healthcare, HIPAA, Communications, Secure Messaging, and Telehealth.


  The Spruce Health catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spruce Health''s developer surface includes authentication, documentation, signup flow, changelog, API reference, getting-started guide, support, and 50 more developer resources.'
plans:
- name: Spruce Health Plans Pricing
  plan_count: 3
  slug: spruce-health-plans-pricing
- name: Spruce Health Price Estimates
  plan_count: 0
  slug: spruce-health-price-estimates
random_paper: 13
rate_limits:
- limit_count: 3
  name: Spruce Health Rate Limits
  slug: spruce-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Spruce Health API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 9
  slug: spruce-health-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 61.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.98
  coverage:
    artifact_dirs: 39
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 58.7
    discoverability: 80.0
    operational_transparency: 69.0
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/spruce-health/spruce-health-2026-08-17T082049.png
security:
- kind: authentication
  name: Spruce Health Authentication
  slug: spruce-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spruce Health Domain Security
  slug: spruce-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: spruce-health-poll-for-new-conversation-activity
  slug: spruce-health-poll-for-new-conversation-activity
  url: https://artifacts.apis.io/spruce-health/skills/spruce-health-poll-for-new-conversation-activity.md
- name: spruce-health-schedule-and-manage-messages
  slug: spruce-health-schedule-and-manage-messages
  url: https://artifacts.apis.io/spruce-health/skills/spruce-health-schedule-and-manage-messages.md
- name: spruce-health-send-a-patient-message
  slug: spruce-health-send-a-patient-message
  url: https://artifacts.apis.io/spruce-health/skills/spruce-health-send-a-patient-message.md
- name: spruce-health-subscribe-to-webhook-events
  slug: spruce-health-subscribe-to-webhook-events
  url: https://artifacts.apis.io/spruce-health/skills/spruce-health-subscribe-to-webhook-events.md
- name: spruce-health-sync-contacts-from-external-system
  slug: spruce-health-sync-contacts-from-external-system
  url: https://artifacts.apis.io/spruce-health/skills/spruce-health-sync-contacts-from-external-system.md
slug: spruce-health
tags:
- Healthcare
- HIPAA
- Communications
- Secure Messaging
- Telehealth
- Patient Engagement
- Contacts
- Conversations
- Messaging
- SMS
- Voice
- VoIP
- Fax
- Video
- Webhook
- Scheduling
- Transcription
- EHR Integration
- Compliance
website: https://sprucehealth.com
---
