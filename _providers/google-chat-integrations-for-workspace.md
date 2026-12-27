---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Google Chat Integrations for Workspace Agentic Access
  operation_count: 55
  slug: google-chat-integrations-for-workspace-agentic-access
  summary_line: 55 operations · 31 acting
api_count: 1
apis:
- description: REST API for sending and managing messages, spaces, members, reactions, attachments, custom emoji, user notification settings, and read states in Google Chat. Authentication uses OAuth 2.0 user creden
  name: Google Chat API
  slug: chat-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Spaces API from Google Chat Integrations for Workspace — 1 operation(s) for spaces.
  name: Google Chat Integrations for Workspace Spaces API
  slug: google-chat-integrations-for-workspace-spaces-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Chat Integrations For Workspace Media API from Google Chat Integrations for Workspace — 2 operation(s) for chat integrations for workspace media.
  name: Google Chat Integrations for Workspace Chat Integrations For Workspace Media API
  slug: google-chat-integrations-for-workspace-media-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Chat Integrations For Workspace Users API from Google Chat Integrations for Workspace — 12 operation(s) for chat integrations for workspace users.
  name: Google Chat Integrations for Workspace Chat Integrations For Workspace Users API
  slug: google-chat-integrations-for-workspace-users-api
- description: Google's remote Model Context Protocol server for Google Chat, exposing tools such as list_messages, search_messages, search_conversations and send_message to MCP hosts using OAuth 2.0 bearer tokens.
  name: Google Chat MCP Server
  slug: chat-mcp-server
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Custom Emojis API from Google Chat Integrations for Workspace — 2 operation(s) for custom emojis.
  name: Google Chat Integrations for Workspace Custom Emojis API
  slug: google-chat-integrations-for-workspace-custom-emojis-api
artifact_total: 41
collections:
- collection_type: open
  name: Google Chat CustomEmojis API
  slug: open-google-chat-integrations-for-workspace-customemojis-api
- collection_type: open
  name: Google Chat CustomEmojis Google Chat API API
  slug: open-google-chat-integrations-for-workspace-google-chat-api-api
- collection_type: open
  name: Google Chat CustomEmojis Members API
  slug: open-google-chat-integrations-for-workspace-members-api
- collection_type: open
  name: Google Chat CustomEmojis Message API
  slug: open-google-chat-integrations-for-workspace-message-api
- collection_type: open
  name: Google Chat CustomEmojis Messages API
  slug: open-google-chat-integrations-for-workspace-messages-api
- collection_type: open
  name: Google Chat CustomEmojis Reactions API
  slug: open-google-chat-integrations-for-workspace-reactions-api
- collection_type: open
  name: Google Chat CustomEmojis Spaces API
  slug: open-google-chat-integrations-for-workspace-spaces-api
- collection_type: open
  name: Google Chat API
  slug: open-google-chat-integrations-for-workspace
common:
- group: operate
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/rate-limits/google-chat-integrations-for-workspace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-chat-integrations-for-workspace-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/rules/google-chat-integrations-for-workspace-rules.yml
  title: ''
  type: Spectral
  url: rules/google-chat-integrations-for-workspace-rules.yml
- group: design
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/json-ld/google-chat-integrations-for-workspace-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-chat-integrations-for-workspace-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/vocabulary/google-chat-integrations-for-workspace-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-chat-integrations-for-workspace-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/data-model/google-chat-integrations-for-workspace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-chat-integrations-for-workspace-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/changelog/google-chat-integrations-for-workspace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-chat-integrations-for-workspace-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/conventions/google-chat-integrations-for-workspace-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-chat-integrations-for-workspace-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/conventions/google-chat-integrations-for-workspace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-chat-integrations-for-workspace-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/errors/google-chat-integrations-for-workspace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-chat-integrations-for-workspace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/conformance/google-chat-integrations-for-workspace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-chat-integrations-for-workspace-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/llms/google-chat-integrations-for-workspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-chat-integrations-for-workspace-llms.txt
- group: build
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/mcp/google-chat-integrations-for-workspace-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-chat-integrations-for-workspace-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/well-known/google-chat-integrations-for-workspace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-chat-integrations-for-workspace-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/hosts/google-chat-integrations-for-workspace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-chat-integrations-for-workspace-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/packages/google-chat-integrations-for-workspace-packages.yml
  title: ''
  type: SDKs
  url: packages/google-chat-integrations-for-workspace-packages.yml
- group: build
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/packages/google-chat-integrations-for-workspace-packages.yml
  title: ''
  type: Packages
  url: packages/google-chat-integrations-for-workspace-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://workspace.google.com/security/
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: company
  title: ''
  type: Newsroom
  url: https://cloud.google.com/press/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-452358027:1794455789892845
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/discovery/v1/reference/apis
- group: agent
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/agentic-access/google-chat-integrations-for-workspace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-chat-integrations-for-workspace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/security/google-chat-integrations-for-workspace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-chat-integrations-for-workspace-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/security/google-chat-integrations-for-workspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-chat-integrations-for-workspace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/authentication/google-chat-integrations-for-workspace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-chat-integrations-for-workspace-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-chat-integrations-for-workspace/scopes/google-chat-integrations-for-workspace-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-chat-integrations-for-workspace-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: company
  title: ''
  type: Website
  url: https://workspace.google.com/products/chat/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/workspace/chat
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/workspace
- group: start
  title: ''
  type: Cloud Console
  url: https://console.cloud.google.com
- group: commercial
  title: ''
  type: Pricing
  url: https://workspace.google.com/pricing.html
- group: start
  title: ''
  type: Signup
  url: https://workspace.google.com/signup
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/chat
- group: company
  title: ''
  type: Blog
  url: https://developers.google.com/feeds/chat-release-notes.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/workspace/chat/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/guides/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/workspace/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
created: '2026-05-11'
description: Google Chat is the messaging and collaboration platform built into Google Workspace, allowing teams to chat in direct messages, group conversations, and spaces with threaded discussions, file sharing, tasks, and Chat app integrations. The Google Chat REST API lets developers build Chat apps that send messages, manage spaces and members, post cards, handle slash commands, react to events, and integrate external services into Workspace conversations. Authentication uses OAuth 2.0 (user credentials for user-impersonating calls) or service-account credentials for app-bot calls.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-chat-integrations-for-workspace.png
json_schemas:
- name: Availability
  property_count: 4
  slug: google-chat-integrations-for-workspace-availability
- name: CustomEmoji
  property_count: 5
  slug: google-chat-integrations-for-workspace-custom-emoji
- name: Empty
  property_count: 0
  slug: google-chat-integrations-for-workspace-empty
- name: GoogleChatV1Section
  property_count: 4
  slug: google-chat-integrations-for-workspace-google-chat-v1-section
- name: ListCustomEmojisResponse
  property_count: 2
  slug: google-chat-integrations-for-workspace-list-custom-emojis-response
- name: Media
  property_count: 1
  slug: google-chat-integrations-for-workspace-media
- name: Membership
  property_count: 8
  slug: google-chat-integrations-for-workspace-membership
- name: Message
  property_count: 29
  slug: google-chat-integrations-for-workspace-message
- name: PositionSectionRequest
  property_count: 2
  slug: google-chat-integrations-for-workspace-position-section-request
- name: SearchMessagesRequest
  property_count: 6
  slug: google-chat-integrations-for-workspace-search-messages-request
- name: SetUpSpaceRequest
  property_count: 3
  slug: google-chat-integrations-for-workspace-set-up-space-request
- name: SpaceEvent
  property_count: 21
  slug: google-chat-integrations-for-workspace-space-event
- name: SpaceNotificationSetting
  property_count: 3
  slug: google-chat-integrations-for-workspace-space-notification-setting
- name: SpaceReadState
  property_count: 2
  slug: google-chat-integrations-for-workspace-space-read-state
- name: Space
  property_count: 21
  slug: google-chat-integrations-for-workspace-space
- name: ThreadReadState
  property_count: 2
  slug: google-chat-integrations-for-workspace-thread-read-state
- name: UploadAttachmentRequest
  property_count: 1
  slug: google-chat-integrations-for-workspace-upload-attachment-request
- name: UploadAttachmentResponse
  property_count: 1
  slug: google-chat-integrations-for-workspace-upload-attachment-response
jsonld:
- class_count: 120
  name: Google Chat Integrations For Workspace Context
  property_count: 242
  slug: google-chat-integrations-for-workspace-context
layout: provider
mcp_servers:
- description: Remote MCP server at chatmcp.googleapis.com requiring OAuth; 9 tools listed.
  name: Google Chat MCP Server
  slug: google-chat-mcp-server
modified: '2026-09-16'
name: Google Chat Integrations for Workspace
nav: Providers
network: true
overview: 'Google Chat Integrations for Workspace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Spaces API, Chat Integrations For Workspace Media API, Chat Integrations For Workspace Users API, and 3 more. Tagged areas include Google Workspace, Team Chat, Messaging, Collaboration, and Chat Apps.


  The Google Chat Integrations for Workspace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Chat Integrations for Workspace''s developer surface includes changelog, sandbox, API reference, authentication, documentation, pricing, signup flow, and 32 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 18
  name: Google Chat Integrations for Workspace Rate Limits
  slug: google-chat-integrations-for-workspace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Chat Integrations for Workspace API Rules
  rule_count: 64
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 6
  slug: google-chat-integrations-for-workspace-rules
scopes:
- name: Google Chat Integrations for Workspace Scopes
  scope_count: 41
  slug: google-chat-integrations-for-workspace-scopes
  summary_line: 41 scopes · authorizationCode
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.97
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 83.0
    developer_ergonomics: 65.1
    discoverability: 76.7
    operational_transparency: 57.1
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-chat-integrations-for-workspace/google-chat-integrations-for-workspace-2026-06-20T182041.png
security:
- kind: authentication
  name: Google Chat Integrations for Workspace Authentication
  slug: google-chat-integrations-for-workspace-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Chat Integrations for Workspace Domain Security
  slug: google-chat-integrations-for-workspace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Chat Integrations for Workspace Vulnerability Disclosure
  slug: google-chat-integrations-for-workspace-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-chat-integrations-for-workspace
tags:
- Google Workspace
- Team Chat
- Messaging
- Collaboration
- Chat Apps
- Spaces
- Slash Commands
- Bots
website: https://workspace.google.com/products/chat/
---
