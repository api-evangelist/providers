---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: postzen-dev Agentic Access
  operation_count: 72
  slug: postzen-dev-agentic-access
  summary_line: 72 operations · 39 acting
api_count: 1
apis:
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: List and disconnect connected social accounts.
  name: postzen-dev Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List connected social accounts
    question: Which social media accounts are connected to my PostZen profile?
  - id: disconnectAccount
    intent: Disconnect a social account
    question: How do I disconnect a social account from my profile?
  - id: getPinterestBoards
    intent: List boards on a Pinterest account
    question: What boards does my Pinterest account own?
  - id: createPinterestBoard
    intent: Create a board on a connected Pinterest account
    question: How do I create a new board on a Pinterest account I've connected?
  - id: updatePinterestBoards
    intent: Set the default Pinterest board
    question: How do I choose which board pins go to by default?
  phrasing_ops: 5
  slug: postzen-dev-accounts-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Read post, engagement, follower, and posting-time analytics, and synchronize external posts.
  name: postzen-dev Analytics API
  phrasing_intents:
  - id: getAnalytics
    intent: Get aggregate post analytics
    question: How engaged were my posts across all platforms last month?
  - id: getPostTimeline
    intent: Get daily post analytics per platform
    question: How did one post perform day by day on each platform?
  - id: getDailyMetrics
    intent: Get daily aggregate analytics metrics
    question: What are the daily aggregate metrics for a profile's posts?
  - id: getBestTimeToPost
    intent: Find the best times to post
    question: When is the best time of day to post on a given platform?
  - id: getFollowerStats
    intent: Get follower history and growth
    question: How have my followers grown over time?
  - id: syncExternalPosts
    intent: Sync an account's platform posts
    question: How do I fetch an account's latest posts published directly on its platform?
  phrasing_ops: 6
  slug: postzen-dev-analytics-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Manage PostZen API keys programmatically. Creating and deleting keys requires a read-write key with full profile access.
  name: postzen-dev API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my account's API keys
    question: Which API keys have been issued for my account?
  - id: createApiKey
    intent: Create a new API key
    question: How do I generate a new API key for my account?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I permanently revoke an API key?
  phrasing_ops: 3
  slug: postzen-dev-api-keys-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Instagram comment and story reply automations with private replies and delivery logs.
  name: postzen-dev Comment Automations API
  phrasing_intents:
  - id: listCommentAutomations
    intent: List comment automations
    question: Which Instagram comment automations are set up for my account?
  - id: createCommentAutomation
    intent: Create a comment automation
    question: How do I reply automatically to comments on a specific Instagram post?
  - id: getCommentAutomation
    intent: Get a comment automation
    question: What trigger and message does a specific comment automation use?
  - id: updateCommentAutomation
    intent: Update a comment automation
    question: Can I change the trigger of an existing comment automation?
  - id: deleteCommentAutomation
    intent: Delete a comment automation
    question: How do I stop a comment automation from replying to comments?
  - id: listCommentAutomationLogs
    intent: List a comment automation's logs
    question: Did my comment automation actually send replies to comments?
  phrasing_ops: 6
  slug: postzen-dev-comment-automations-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Start and complete OAuth account connection flows.
  name: postzen-dev Connect API
  phrasing_intents:
  - id: listPinterestBoardsForSelection
    intent: List Pinterest boards for the connect flow
    question: After a Pinterest OAuth completes, how do I show the user a board picker?
  - id: selectPinterestBoard
    intent: Set the default Pinterest board
    question: How do I pick a default board for a Pinterest account?
  - id: createConnectUrl
    intent: Start an OAuth connection flow
    question: How do I get a user to connect their account to PostZen?
  - id: completeConnect
    intent: Complete a social media connection with an OAuth code
    question: How do I turn an OAuth authorization code into a connected social account?
  phrasing_ops: 4
  slug: postzen-dev-connect-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Profile-owned people from the API, inbox, and comment automations. Maximum 5000 contacts per user and 20 channels per contact. Message counters start when Contacts ships; historical messages are not b
  name: postzen-dev Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Which contacts are on my profile?
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to a profile?
  - id: bulkCreateContacts
    intent: Bulk create contacts
    question: Can I import many contacts in one request?
  - id: getContact
    intent: Get a contact
    question: What are the details of a contact?
  - id: updateContact
    intent: Update a contact
    question: Can I change a contact's email or company?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact and all their channels?
  - id: getContactChannels
    intent: List a contact's channels
    question: Which social channels does a contact have?
  phrasing_ops: 7
  slug: postzen-dev-contacts-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Read and moderate comments on Instagram, Facebook, and Threads posts. Every endpoint takes the connected account as `accountId` and identifies the post either by its PostZen post id or by the platform
  name: postzen-dev Inbox API
  phrasing_intents:
  - id: listInboxPostComments
    intent: List comments on a post
    question: How do I see the comments on an Instagram post?
  - id: replyToInboxPost
    intent: Comment on a post or reply to a comment
    question: How do I reply to a comment on a Facebook post?
  - id: deleteInboxComment
    intent: Delete a comment
    question: How do I delete a comment I posted?
  - id: hideInboxComment
    intent: Hide a comment so only the author sees it
    question: How do I hide a comment so only its author can see it?
  - id: unhideInboxComment
    intent: Restore a hidden comment
    question: How do I unhide a comment and its replies?
  - id: listInboxConversations
    intent: List direct message conversations
    question: How do I see my Instagram direct message threads?
  - id: searchInboxConversations
    intent: Search direct message conversations
    question: How do I find a DM thread by participant name?
  - id: getInboxConversation
    intent: Get a direct message conversation
    question: How do I read one DM thread?
  phrasing_ops: 12
  slug: postzen-dev-inbox-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Create presigned upload URLs for PostZen-hosted media, or upload a small file directly.
  name: postzen-dev Media API
  phrasing_intents:
  - id: createMediaPresign
    intent: Get a presigned URL to upload media
    question: How do I upload an image or video to PostZen for a post?
  - id: uploadMediaDirect
    intent: Upload a small file directly
    question: Can I send a small image or video attachment in a direct message by uploading it in the request?
  phrasing_ops: 2
  slug: postzen-dev-media-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Create drafts, scheduled posts, or immediate posts, and read LinkedIn comments and reactions on published organization posts. The LinkedIn reads arrive with company-page posting, which is not availabl
  name: postzen-dev Posts API
  phrasing_intents:
  - id: bulkUploadPosts
    intent: Bulk upload posts from a CSV file
    question: How do I create up to 500 posts from a CSV file?
  - id: listPosts
    intent: List posts
    question: Which posts have I scheduled or published?
  - id: createPost
    intent: Create a post
    question: How do I schedule a post to go out later?
  - id: getPost
    intent: Get a post
    question: What content and status does a specific post have?
  - id: updatePost
    intent: Update a post
    question: How do I change the content of a post I already created?
  - id: deletePost
    intent: Delete a draft or scheduled post
    question: Can I delete a post that hasn't been published yet?
  - id: listPostComments
    intent: List comments on a LinkedIn post
    question: How do I read the comments on a LinkedIn post I published?
  - id: listPostReactions
    intent: List reactions on a LinkedIn post
    question: Which reactions has a LinkedIn post received?
  phrasing_ops: 8
  slug: postzen-dev-posts-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: List, create, update, and delete PostZen profiles.
  name: postzen-dev Profiles API
  phrasing_intents:
  - id: listProfiles
    intent: List my profiles
    question: Which profiles are available to my API key?
  - id: createProfile
    intent: Create a profile
    question: How do I create a new profile?
  - id: getProfile
    intent: Get a profile
    question: What are the details of one profile?
  - id: updateProfile
    intent: Update a profile
    question: How do I rename or recolor a profile?
  - id: deleteProfile
    intent: Delete a profile
    question: How do I delete a profile?
  phrasing_ops: 5
  slug: postzen-dev-profiles-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Manage per-profile posting queues. A queue is a named weekly schedule (`slots` of `{ dayOfWeek, time }`) evaluated in the queue's own timezone. A profile may hold several queues and exactly one is the
  name: postzen-dev Queues API
  phrasing_intents:
  - id: listQueueSlots
    intent: Get a posting queue's schedule
    question: What slots are scheduled on my posting queue?
  - id: createQueueSlot
    intent: Create a posting queue
    question: How do I create a new posting queue for a profile?
  - id: updateQueueSlot
    intent: Update a posting queue's slots
    question: How do I change a queue's timezone and slots?
  - id: deleteQueueSlot
    intent: Delete a posting queue
    question: How do I delete a posting queue?
  - id: getNextQueueSlot
    intent: Preview the next free queue slot
    question: When would the next post go out on my queue?
  - id: previewQueue
    intent: Preview upcoming queue slots
    question: What times will my queue hand out posts over the next few days?
  phrasing_ops: 6
  slug: postzen-dev-queues-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Payloads PostZen sends to your webhook endpoints, grouped by event family. Every delivery is the JSON envelope `{ id, type, apiVersion, createdAt, data }`; `type` names the event and `data` has the sh
  name: postzen-dev Webhook Events API
  slug: postzen-dev-webhook-events-api
- baseURL: https://api.postzen.dev
  baseurl_source: declared
  description: Manage outbound webhook endpoints and retained delivery logs. PostZen sends an at-least-once JSON envelope `{ id, type, apiVersion, createdAt, data }` using `POST`; automatic retries and manual redeli
  name: postzen-dev Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhook endpoints
    question: Which webhook endpoints have I created?
  - id: createWebhook
    intent: Create a webhook endpoint
    question: How do I send events to my own HTTPS endpoint?
  - id: getWebhook
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook endpoint use?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: How do I change the URL or events of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop events being sent to an endpoint?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: How do I check that my webhook endpoint is receiving events?
  - id: listWebhookDeliveries
    intent: List webhook delivery logs
    question: Which webhook deliveries failed recently?
  - id: redeliverWebhookDelivery
    intent: Redeliver a webhook delivery
    question: How do I retry a webhook delivery that failed?
  phrasing_ops: 8
  slug: postzen-dev-webhooks-api
artifact_total: 83
asyncapis:
- description: ''
  name: Postzen Dev Webhooks
  slug: postzen-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/postzen-dev/capabilities/postzen-dev-capability-edges.yml
  title: postzen-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/postzen-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postzen-dev/agentic-access/postzen-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postzen-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/postzen-dev/rate-limits/postzen-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postzen-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postzen-dev/plans/postzen-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postzen-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postzen-dev/rules/postzen-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/postzen-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/postzen-dev/json-ld/postzen-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postzen-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/postzen-dev/vocabulary/postzen-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postzen-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postzen-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postzen-dev/asyncapi/postzen-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postzen-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/postzen-dev/data-model/postzen-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postzen-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/postzen-dev/cli/postzen-dev-cli.yml
  title: ''
  type: CLI
  url: cli/postzen-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/postzen-dev/conventions/postzen-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postzen-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/postzen-dev/conventions/postzen-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postzen-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postzen-dev/authentication/postzen-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postzen-dev-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.postzen.dev
- group: design
  href: https://artifacts.apis.io/postzen-dev/lifecycle/postzen-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postzen-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postzen-dev/errors/postzen-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postzen-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postzen-dev/conformance/postzen-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postzen-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postzen-dev/llms/postzen-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postzen-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/postzen-dev/mcp/postzen-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/postzen-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/postzen-dev/mcp/postzen-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postzen-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postzen-dev/well-known/postzen-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postzen-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/postzen-dev/hosts/postzen-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postzen-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/postzen-dev/vendors/postzen-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postzen-dev-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.postzen.dev/api-reference
- group: auth
  href: https://artifacts.apis.io/postzen-dev/security/postzen-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postzen-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postzen.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.postzen.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.postzen.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.postzen.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.postzen.dev/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.postzen.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.postzen.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/postzen-dev/terms/postzen-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/postzen-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/postzen-dev/privacy/postzen-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/postzen-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/postzen-dev/eligibility/postzen-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/postzen-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/postzen-dev/ai-preferences/postzen-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/postzen-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/postzen-dev/data-license/postzen-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/postzen-dev-data-license.yml
created: '2026-10-31'
description: PostZen provides a unified social media API for developers and AI agents, enabling posting, scheduling, analytics, comment and direct message management across ten major platforms. Features include media uploads, managed OAuth, analytics dashboards, inbox handling, webhooks, an MCP server, CLI tools, and SDKs. Two free accounts are available with no credit card required.
finops:
- has_sources: true
  method: derived
  name: postzen-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: postzen-dev-finops
  template: false
image: https://www.postzen.dev/opengraph-image.png
json_schemas:
- name: AccountsListResponse
  property_count: 2
  slug: postzen-dev-accounts-list-response
- name: AnalyticsListResponse
  property_count: 4
  slug: postzen-dev-analytics-list-response
- name: AnalyticsPost
  property_count: 16
  slug: postzen-dev-analytics-post
- name: ApiKeyCreateRequest
  property_count: 4
  slug: postzen-dev-api-key-create-request
- name: ApiKeyCreateResponse
  property_count: 2
  slug: postzen-dev-api-key-create-response
- name: ApiKeysListResponse
  property_count: 1
  slug: postzen-dev-api-keys-list-response
- name: ApiPost
  property_count: 9
  slug: postzen-dev-api-post
- name: BestTimeResponse
  property_count: 2
  slug: postzen-dev-best-time-response
- name: BulkUploadResult
  property_count: 5
  slug: postzen-dev-bulk-upload-result
- name: CommentAutomationCreateRequest
  property_count: 24
  slug: postzen-dev-comment-automation-create-request
- name: CommentAutomationUpdateRequest
  property_count: 23
  slug: postzen-dev-comment-automation-update-request
- name: ConnectCompleteRequest
  property_count: 3
  slug: postzen-dev-connect-complete-request
- name: ConnectCompleteResponse
  property_count: 7
  slug: postzen-dev-connect-complete-response
- name: ConnectStartResponse
  property_count: 3
  slug: postzen-dev-connect-start-response
- name: ContactChannel
  property_count: 11
  slug: postzen-dev-contact-channel
- name: ContactCreateRequest
  property_count: 12
  slug: postzen-dev-contact-create-request
- name: Contact
  property_count: 18
  slug: postzen-dev-contact
- name: ContactUpdateRequest
  property_count: 9
  slug: postzen-dev-contact-update-request
- name: CreatePostRequest
  property_count: 11
  slug: postzen-dev-create-post-request
- name: CreatePostResponse
  property_count: 4
  slug: postzen-dev-create-post-response
- name: DailyMetricsResponse
  property_count: 2
  slug: postzen-dev-daily-metrics-response
- name: FollowerStatsResponse
  property_count: 4
  slug: postzen-dev-follower-stats-response
- name: InboxCommentsResponse
  property_count: 4
  slug: postzen-dev-inbox-comments-response
- name: InboxConversationUpdateResponse
  property_count: 2
  slug: postzen-dev-inbox-conversation-update-response
- name: InboxHideResponse
  property_count: 4
  slug: postzen-dev-inbox-hide-response
- name: InboxMessageSendRequest
  property_count: 4
  slug: postzen-dev-inbox-message-send-request
- name: InboxReplyRequest
  property_count: 4
  slug: postzen-dev-inbox-reply-request
- name: InboxReplyResponse
  property_count: 2
  slug: postzen-dev-inbox-reply-response
- name: LinkedInReactionsResponse
  property_count: 3
  slug: postzen-dev-linked-in-reactions-response
- name: MediaDirectUploadResponse
  property_count: 4
  slug: postzen-dev-media-direct-upload-response
- name: MediaPresignRequest
  property_count: 4
  slug: postzen-dev-media-presign-request
- name: MediaPresignResponse
  property_count: 4
  slug: postzen-dev-media-presign-response
- name: MessageResponse
  property_count: 1
  slug: postzen-dev-message-response
- name: PinterestBoardResponse
  property_count: 1
  slug: postzen-dev-pinterest-board-response
- name: PinterestBoardsResponse
  property_count: 1
  slug: postzen-dev-pinterest-boards-response
- name: PinterestCreateBoardRequest
  property_count: 3
  slug: postzen-dev-pinterest-create-board-request
- name: PinterestDefaultBoardRequest
  property_count: 2
  slug: postzen-dev-pinterest-default-board-request
- name: PinterestDefaultBoardResponse
  property_count: 2
  slug: postzen-dev-pinterest-default-board-response
- name: PinterestSelectBoardRequest
  property_count: 4
  slug: postzen-dev-pinterest-select-board-request
- name: PinterestSelectBoardResponse
  property_count: 3
  slug: postzen-dev-pinterest-select-board-response
- name: PostTimelineResponse
  property_count: 2
  slug: postzen-dev-post-timeline-response
- name: ProfileCreateRequest
  property_count: 3
  slug: postzen-dev-profile-create-request
- name: ProfileResponse
  property_count: 1
  slug: postzen-dev-profile-response
- name: ProfileUpdateRequest
  property_count: 4
  slug: postzen-dev-profile-update-request
- name: ProfileWriteResponse
  property_count: 2
  slug: postzen-dev-profile-write-response
- name: ProfilesListResponse
  property_count: 1
  slug: postzen-dev-profiles-list-response
- name: QueueCreateRequest
  property_count: 7
  slug: postzen-dev-queue-create-request
- name: QueueDeleteResponse
  property_count: 3
  slug: postzen-dev-queue-delete-response
- name: QueueNextSlotResponse
  property_count: 5
  slug: postzen-dev-queue-next-slot-response
- name: QueuePreviewResponse
  property_count: 3
  slug: postzen-dev-queue-preview-response
- name: QueueUpdateRequest
  property_count: 9
  slug: postzen-dev-queue-update-request
- name: QueueUpdateResponse
  property_count: 4
  slug: postzen-dev-queue-update-response
- name: UpdatePostResponse
  property_count: 3
  slug: postzen-dev-update-post-response
- name: WebhookCreateRequest
  property_count: 8
  slug: postzen-dev-webhook-create-request
- name: WebhookDeliveriesListResponse
  property_count: 2
  slug: postzen-dev-webhook-deliveries-list-response
- name: WebhookRedeliveryResponse
  property_count: 2
  slug: postzen-dev-webhook-redelivery-response
- name: WebhookTestResponse
  property_count: 3
  slug: postzen-dev-webhook-test-response
- name: WebhookUpdateRequest
  property_count: 8
  slug: postzen-dev-webhook-update-request
- name: WebhookWriteResponse
  property_count: 2
  slug: postzen-dev-webhook-write-response
jsonld:
- class_count: 120
  name: Postzen Dev Context
  property_count: 272
  slug: postzen-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.postzen.dev.
  name: postzen-dev MCP Server
  slug: postzen-dev-mcp-yml
modified: '2026-10-31'
name: postzen-dev
nav: Providers
network: true
overview: 'postzen-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Analytics API, API Keys API, and 10 more. Tagged areas include Social Media, Developer Tools, AI Agents, and Automation.


  The postzen-dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  postzen-dev''s developer surface includes CLI, authentication, API reference, documentation, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: postzen-dev Plans Pricing
  plan_count: 4
  slug: postzen-dev-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: postzen-dev Rate Limits
  slug: postzen-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: postzen-dev API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: postzen-dev-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.59
  coverage:
    artifact_dirs: 45
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 55.1
    discoverability: 76.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/postzen-dev/postzen-dev-2026-11-03T141427.png
security:
- kind: authentication
  name: postzen-dev Authentication
  slug: postzen-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: postzen-dev Domain Security
  slug: postzen-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-post
  slug: postzen-dev-create-post
  url: https://artifacts.apis.io/postzen-dev/skills/postzen-dev-create-post.md
slug: postzen-dev
tags:
- Social Media
- Developer Tools
- AI Agents
- Automation
website: https://postzen.dev/
---
