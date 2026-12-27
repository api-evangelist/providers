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
    delegated_identity: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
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
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Beeper Agentic Access
  operation_count: 30
  slug: beeper-agentic-access
  summary_line: 30 operations · 18 acting
api_count: 3
apis:
- baseURL: http://localhost:23373
  baseurl_source: declared
  description: Chat Accounts connected to this Beeper Desktop instance. Each Account owns a bridge and network.
  name: Beeper Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List my chat accounts
    question: Which chat accounts are connected to my Beeper Desktop instance?
  phrasing_ops: 1
  slug: beeper-accounts-api
- baseURL: http://localhost:23373
  baseurl_source: declared
  description: 'Top-level actions: focus the app window, jump to a chat, or run unified search across chats and messages.'
  name: Beeper App API
  phrasing_intents:
  - id: search
    intent: Search chats and messages
    question: How do I find a chat or message by keyword?
  - id: focusApp
    intent: Open and focus the desktop app
    question: How do I open the Beeper desktop app and jump to a chat?
  - id: downloadAsset
    intent: Download a Matrix asset to the desktop
    question: How do I download a Matrix image or file to my desktop?
  - id: serveAsset
    intent: Stream a file from a URL
    question: How do I stream a file from an mxc:// URL?
  - id: uploadAsset
    intent: Upload a file for attachments
    question: How do I upload a file so I can attach it to a message?
  - id: uploadAssetBase64
    intent: Upload a file by base64 for attachments
    question: How do I attach a file to a message using its base64 content?
  - id: get_connect_info
    intent: Get Connect server info
    question: What app, platform and server info does this Connect instance report?
  phrasing_ops: 7
  slug: beeper-app-api
- baseURL: http://localhost:23373
  baseurl_source: declared
  description: Chats, reminders, read state, archive state, priority, mute, and other conversation metadata.
  name: Beeper Chats API
  phrasing_intents:
  - id: searchChats
    intent: Search chats by title or participant
    question: How do I find a chat by its title or participant names?
  - id: listChats
    intent: List all chats sorted by last activity
    question: What does my combined chat list look like across all accounts?
  - id: createChat
    intent: Create a direct or group chat
    question: How do I start a new group chat with several people?
  - id: startChat
    intent: Open a direct chat with a contact
    question: How do I open a direct message with someone I've never messaged before?
  - id: getChat
    intent: Get a chat's details and participants
    question: Who are the participants in a chat and what is its latest message?
  - id: patchChat
    intent: Edit a chat's title, description or settings
    question: How do I rename a chat or change its description?
  - id: archiveChat
    intent: Archive or unarchive a chat
    question: How do I archive a chat so it leaves my inbox?
  - id: setChatReminder
    intent: Set a reminder for a chat
    question: How do I set a reminder to follow up on a chat later?
  phrasing_ops: 12
  slug: beeper-chats-api
- baseURL: http://localhost:23373
  baseurl_source: declared
  description: Per-account address book and network lookup. The same person can appear under multiple Accounts.
  name: Beeper Contacts API
  phrasing_intents:
  - id: searchContacts
    intent: Search contacts across the account
    question: How do I find a contact by name across my account?
  - id: listContacts
    intent: List merged contacts for an account
    question: How do I list all my merged contacts?
  phrasing_ops: 2
  slug: beeper-contacts-api
- baseURL: http://localhost:23373
  baseurl_source: declared
  description: File upload, download, and streaming helpers for message attachments and drafts.
  name: Beeper Files API
  phrasing_intents:
  - id: downloadAsset
    intent: Download a Matrix file to the device
    question: How do I save a file from a Matrix URL to my device?
  - id: serveAsset
    intent: Stream a file over HTTP
    question: How do I stream a file from a Matrix URL?
  - id: uploadAsset
    intent: Upload a file to a temporary location
    question: How do I upload a file to get an upload ID?
  - id: uploadAssetBase64
    intent: Upload a base64-encoded file
    question: How do I upload a file when I only have its base64 content?
  phrasing_ops: 4
  slug: beeper-files-api
- baseURL: http://localhost:23373
  baseurl_source: declared
  description: 'Messages inside a Chat: list, search, send, retrieve, edit, delete, and react.'
  name: Beeper Messages API
  phrasing_intents:
  - id: searchMessages
    intent: Search messages across chats
    question: How do I find messages that contain a word I typed?
  - id: listMessages
    intent: List messages in a chat
    question: Can I page backward through chat messages after a cursor?
  - id: sendMessage
    intent: Send a text message to a chat
    question: How do I send a text message to a chat?
  - id: getMessage
    intent: Retrieve a message by ID
    question: How do I read a single message by its ID?
  - id: editMessage
    intent: Edit an existing message
    question: How do I edit a message I already sent?
  - id: deleteMessage
    intent: Delete a message from a chat
    question: How do I delete a message from a chat?
  - id: addReaction
    intent: React to a message
    question: How do I react to a message with an emoji?
  - id: removeReaction
    intent: Remove my reaction from a message
    question: How do I take back my reaction on a message?
  phrasing_ops: 9
  slug: beeper-messages-api
- baseURL: http://localhost:23373
  baseurl_source: declared
  description: Server discovery and capability metadata. Use /v1/info before authentication setup.
  name: Beeper Server API
  phrasing_intents:
  - id: getInfo
    intent: Get info about the local Beeper Desktop server
    question: What app and platform versions does my local Beeper Desktop server report?
  phrasing_ops: 1
  slug: beeper-server-api
artifact_total: 48
asyncapis:
- description: Experimental WebSocket event stream exposed by the local Beeper Desktop API. Clients subscribe to chats and receive domain events as they occur.
  name: Beeper Desktop API - Live Events
  slug: beeper-events-asyncapi
collections:
- collection_type: open
  name: Beeper Desktop Accounts API
  slug: open-beeper-accounts-api
- collection_type: open
  name: Beeper Desktop Accounts App API
  slug: open-beeper-app-api
- collection_type: open
  name: Beeper Desktop Accounts Chats API
  slug: open-beeper-chats-api
- collection_type: open
  name: Beeper Desktop Accounts Contacts API
  slug: open-beeper-contacts-api
- collection_type: open
  name: Beeper Desktop Accounts Files API
  slug: open-beeper-files-api
- collection_type: open
  name: Beeper Desktop Accounts Messages API
  slug: open-beeper-messages-api
- collection_type: open
  name: Beeper Desktop Accounts Server API
  slug: open-beeper-server-api
common:
- group: design
  href: https://artifacts.apis.io/beeper/rules/beeper-rules.yml
  title: ''
  type: Spectral
  url: rules/beeper-rules.yml
- group: design
  href: https://artifacts.apis.io/beeper/json-ld/beeper-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beeper-context.jsonld
- group: design
  href: https://artifacts.apis.io/beeper/vocabulary/beeper-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beeper-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/beeper/hosts/beeper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beeper-hosts.yml
- group: build
  href: https://artifacts.apis.io/beeper/integrations/beeper-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/beeper-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/beeper/vendors/beeper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beeper-vendors.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.beeper.com/feed/
- group: other
  href: https://artifacts.apis.io/beeper/overlays/beeper-desktop-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beeper-desktop-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.beeper.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.beeper.com/desktop-api/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.beeper.com/desktop-api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.beeper.com/desktop-api/
- group: auth
  href: https://artifacts.apis.io/beeper/authentication/beeper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beeper-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beeper/scopes/beeper-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beeper-scopes.yml
- group: build
  href: https://artifacts.apis.io/beeper/packages/beeper-packages.yml
  title: ''
  type: SDKs
  url: packages/beeper-packages.yml
- group: build
  href: https://artifacts.apis.io/beeper/packages/beeper-packages.yml
  title: ''
  type: Packages
  url: packages/beeper-packages.yml
- group: agent
  href: https://artifacts.apis.io/beeper/mcp/beeper-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beeper-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beeper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/beeper/agentic-access/beeper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beeper-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/beeper/conventions/beeper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beeper-conventions.yml
- group: design
  href: https://artifacts.apis.io/beeper/errors/beeper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beeper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beeper/data-model/beeper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beeper-data-model.yml
- group: design
  href: https://artifacts.apis.io/beeper/conformance/beeper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beeper-conformance.yml
- group: docs
  href: https://artifacts.apis.io/beeper/asyncapi/beeper-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/beeper-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/beeper/asyncapi/beeper-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/beeper-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/beeper/lifecycle/beeper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beeper-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://beeperstatus.com/
- group: operate
  href: https://artifacts.apis.io/beeper/changelog/beeper-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beeper-changelog.yml
- group: agent
  href: https://artifacts.apis.io/beeper/llms/beeper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beeper-llms.txt
- group: auth
  href: https://artifacts.apis.io/beeper/security/beeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beeper-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beeper
- group: company
  title: ''
  type: Blog
  url: https://blog.beeper.com/
- group: operate
  title: ''
  type: Support
  url: https://help.beeper.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.beeper.com/download
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beeper.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beeper.com/privacy
- group: company
  title: ''
  type: Website
  url: https://www.beeper.com/
- group: commercial
  href: https://artifacts.apis.io/beeper/terms/beeper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beeper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beeper/privacy/beeper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beeper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beeper/eligibility/beeper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beeper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beeper/ai-preferences/beeper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beeper-ai-preferences.yml
created: '2026-07-17'
description: 'Beeper is a universal chat app that brings 12+ messaging networks — WhatsApp, Instagram, Telegram, Signal, Messenger, X, Google Messages, Google Chat, Google Voice, LinkedIn, Discord and Slack — into a single unified inbox across macOS, Windows, Linux, iOS and Android. Built on the Matrix protocol and owned by Automattic, Beeper connects to networks on-device for privacy. For developers Beeper ships the Beeper Desktop API: a local-first REST API and built-in Model Context Protocol (MCP) server that runs entirely on the user''s machine, letting agents and apps search chats, read and send messages, react, manage reminders and control the app. Official SDKs are published for JavaScript, Python, Go and PHP, alongside bridges for self-hosting and Android intents/content-providers.'
image: https://www.beeper.com/wp-content/themes/beeper-site/assets/img/opengraph-image.png
json_schemas:
- name: AddReactionOutput
  property_count: 5
  slug: beeper-add-reaction-output
- name: Chat
  property_count: 24
  slug: beeper-chat
- name: ConnectInfoOutput
  property_count: 4
  slug: beeper-connect-info-output
- name: CreateChatInput
  property_count: 5
  slug: beeper-create-chat-input
- name: CreateChatOutput
  property_count: 26
  slug: beeper-create-chat-output
- name: DownloadAssetInput
  property_count: 1
  slug: beeper-download-asset-input
- name: DownloadAssetOutput
  property_count: 2
  slug: beeper-download-asset-output
- name: EditMessageOutput
  property_count: 23
  slug: beeper-edit-message-output
- name: FocusAppInput
  property_count: 4
  slug: beeper-focus-app-input
- name: FocusAppOutput
  property_count: 1
  slug: beeper-focus-app-output
- name: GetAccountsOutput
  property_count: 0
  slug: beeper-get-accounts-output
- name: ListChatsOutput
  property_count: 4
  slug: beeper-list-chats-output
- name: ListContactsOutput
  property_count: 4
  slug: beeper-list-contacts-output
- name: ListMessagesOutput
  property_count: 4
  slug: beeper-list-messages-output
- name: Message
  property_count: 21
  slug: beeper-message
- name: RemoveReactionOutput
  property_count: 4
  slug: beeper-remove-reaction-output
- name: SearchChatsOutput
  property_count: 4
  slug: beeper-search-chats-output
- name: SearchContactsOutput
  property_count: 1
  slug: beeper-search-contacts-output
- name: SearchMessagesOutput
  property_count: 5
  slug: beeper-search-messages-output
- name: StartChatInput
  property_count: 4
  slug: beeper-start-chat-input
- name: UnifiedSearchOutput
  property_count: 1
  slug: beeper-unified-search-output
- name: UploadAssetInput
  property_count: 3
  slug: beeper-upload-asset-input
- name: UploadAssetMultipart
  property_count: 3
  slug: beeper-upload-asset-multipart
- name: UploadAssetOutput
  property_count: 9
  slug: beeper-upload-asset-output
jsonld:
- class_count: 43
  name: Beeper Context
  property_count: 143
  slug: beeper-context
layout: provider
mcp_servers:
- description: Beeper Desktop ships a built-in Model Context Protocol server that runs locally inside the Beeper Desktop app, exposing the user's unified chats, messages, contacts and accounts to MCP clients (Claude
  name: Beeper MCP Server
  slug: beeper
modified: '2026-10-06'
name: Beeper
nav: Providers
network: true
overview: 'Beeper publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, App API, Chats API, and 4 more. Tagged areas include Company, Consumer, Messaging, Chat, and Communications.


  The Beeper catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Beeper''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, support, and 34 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Beeper API Rules
  rule_count: 75
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 13
  slug: beeper-rules
scopes:
- name: Beeper Scopes
  scope_count: 2
  slug: beeper-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.09
  coverage:
    artifact_dirs: 44
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 64.5
    discoverability: 69.6
    operational_transparency: 31.0
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 71.4
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beeper/beeper-2026-07-25T202639.png
security:
- kind: authentication
  name: Beeper Authentication
  slug: beeper-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Beeper Domain Security
  slug: beeper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: search-messages-and-triage-a-beeper-inbox
  slug: beeper-search-and-triage
  url: https://artifacts.apis.io/beeper/skills/beeper-search-and-triage.md
- name: send-a-message-in-a-beeper-chat
  slug: beeper-send-message
  url: https://artifacts.apis.io/beeper/skills/beeper-send-message.md
slug: beeper
tags:
- Company
- Consumer
- Messaging
- Chat
- Communications
- Matrix
- MCP
- Desktop
- Aggregator
- Real-Time
website: https://www.beeper.com/
---
