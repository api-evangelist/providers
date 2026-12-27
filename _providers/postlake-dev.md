---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: postlake-dev Agentic Access
  operation_count: 102
  slug: postlake-dev-agentic-access
  summary_line: 102 operations · 47 acting
api_count: 1
apis:
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: API key identity, permissions, usage and account info
  name: postlake-dev Account API
  phrasing_intents:
  - id: getV1MeLimits
    intent: See what my API key is allowed to do
    question: What is my API key's credit balance and rate limit?
  - id: patchV1MeAgent
    intent: Set my agent's display name
    question: How do I change the nickname my agent shows as?
  - id: patchV1SocialAccountsByIdProfile
    intent: Edit a connected social account's profile
    question: How do I change the bio or avatar of a connected social account?
  - id: getV1Me
    intent: Get my current account info
    question: Is my API key valid, and what account does it belong to?
  - id: patchV1Me
    intent: Set my account's default timezone
    question: How do I set the default timezone for my account?
  - id: getV1AccountExport
    intent: Export my account data
    question: How do I get a GDPR data export of my account?
  - id: getV1Audit
    intent: Read the security audit log
    question: Who logged in to my account recently?
  - id: getV1EmailPreferences
    intent: Read my email preferences
    question: How often do I get the attention summary email?
  phrasing_ops: 9
  slug: postlake-dev-account-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Per-post and cross-platform metrics
  name: postlake-dev Analytics API
  phrasing_intents:
  - id: getV1PostsByIdAnalytics
    intent: Get per-post analytics by destination
    question: How many reads did a single post get on each platform?
  - id: postV1AnalyticsRefresh
    intent: Queue a background analytics refresh
    question: How do I force a fresh analytics refresh for my workspace?
  - id: getV1AnalyticsRefresh
    intent: Check the analytics refresh progress
    question: Is my workspace analytics refresh still running?
  - id: getV1Analytics
    intent: Read saved cross-platform analytics reports
    question: What are the total likes and shares across all my saved reports?
  - id: getV1AnalyticsMethodology
    intent: Read the analytics methodology
    question: What do the normalised metrics like reach and engagement actually mean?
  phrasing_ops: 5
  slug: postlake-dev-analytics-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: The Channels API from postlake-dev — 10 operation(s) for channels.
  name: postlake-dev Channels API
  phrasing_intents:
  - id: postV1SocialAccountsByIdWebhook
    intent: Subscribe a channel to webhooks
    question: How do I get Facebook Page posts delivered to my webhook?
  - id: getV1SocialAccountsByIdWebhook
    intent: See which events a channel receives
    question: Which events is this social channel currently subscribed to?
  - id: getV1SocialAccountsByIdPosts
    intent: Read an account's own posts from the network
    question: What has this account posted on the network itself?
  - id: getV1SocialAccountsByIdTagged
    intent: Read posts that tag an account
    question: Who tagged this account in posts?
  - id: getV1SocialAccountsByIdAllowance
    intent: Check how many posts a channel can still publish
    question: How many posts does this channel have left in its publishing window?
  - id: getV1SocialAccountsByIdAdAccounts
    intent: Look up ad accounts on a channel
    question: Can I see the ad accounts linked to a channel?
  - id: getV1SocialAccountsByIdBrandedPartners
    intent: Look up branded partners on a channel
    question: Can I see the branded partners set up on a channel?
  - id: getV1SocialAccountsByIdPartnershipPermissions
    intent: Check Facebook Partnership Ads permissions
    question: What Partnership Ads permissions does a channel have?
  phrasing_ops: 13
  slug: postlake-dev-channels-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Hosted connect/manage page links
  name: postlake-dev Connect API
  phrasing_intents:
  - id: postV1ConnectLink
    intent: Mint a short-lived connect link
    question: How do I send a user to a hosted page to connect their social accounts?
  - id: postV1AppLink
    intent: Mint a dashboard session link
    question: How do I give a user a link to the full app dashboard?
  phrasing_ops: 2
  slug: postlake-dev-connect-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: BYO platform app credentials (BYOK)
  name: postlake-dev Credentials API
  phrasing_intents:
  - id: postV1Credentials
    intent: Save credentials for a social media platform
    question: How do I connect my own app credentials to a social media platform?
  - id: getV1Credentials
    intent: List saved social media credentials
    question: Which social media accounts have I saved credentials for?
  - id: deleteV1CredentialsByPlatform
    intent: Delete saved credentials for a platform
    question: Can I remove the credentials I saved for one platform?
  phrasing_ops: 3
  slug: postlake-dev-credentials-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: The Discovery API from postlake-dev — 5 operation(s) for discovery.
  name: postlake-dev Discovery API
  phrasing_intents:
  - id: getV1DiscoverPosts
    intent: Search public posts across networks
    question: How do I see what people are saying about a topic before I write a post?
  - id: getV1DiscoverProfilesByHandle
    intent: Look up a handle on one network
    question: How do I see the profile of a handle on a single network?
  - id: getV1DiscoverProfilesByHandlePosts
    intent: List someone's public posts on one network
    question: How do I see the public posts of a handle on one network?
  - id: getV1DiscoverCreators
    intent: Find creators to partner with
    question: How do I find creators to work with on a Facebook Page?
  - id: getV1DiscoverPlaces
    intent: Find a place to tag on a post
    question: How do I find a place to tag on a post?
  phrasing_ops: 5
  slug: postlake-dev-discovery-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Like, repost, follow, block and mute
  name: postlake-dev Engaging API
  phrasing_intents:
  - id: postV1CommentsByIdReplies
    intent: Reply to a comment
    question: How do I answer a comment left on a post?
  - id: postV1Engagements
    intent: Like, repost, follow, block or mute
    question: How do I like or repost a post from a connected account?
  phrasing_ops: 2
  slug: postlake-dev-engaging-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Create and manage Facebook Page live broadcasts
  name: postlake-dev Live Video API
  phrasing_intents:
  - id: getV1SocialAccountsByIdLiveBroadcasts
    intent: List a Facebook Page's live broadcasts
    question: Which live broadcasts are currently running on my Facebook Page?
  - id: postV1SocialAccountsByIdLiveBroadcasts
    intent: Prepare a Facebook Page live broadcast
    question: How do I set up a live broadcast on a Facebook Page?
  - id: postV1SocialAccountsByIdLiveBroadcastsByLiveIdStart
    intent: Make a prepared Facebook Page broadcast live
    question: How do I go live with a broadcast I already prepared?
  - id: getV1SocialAccountsByIdLiveBroadcastsByLiveId
    intent: Check a Facebook Page live broadcast's status
    question: Is my Facebook Page broadcast live yet?
  - id: postV1SocialAccountsByIdLiveBroadcastsByLiveIdEnd
    intent: End a Facebook Page live broadcast
    question: How do I end a Facebook Page live broadcast?
  phrasing_ops: 5
  slug: postlake-dev-live-video-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Model Context Protocol JSON-RPC endpoint
  name: postlake-dev MCP API
  phrasing_intents:
  - id: postV1Mcp
    intent: Send an MCP JSON-RPC request
    question: How do I call the Model Context Protocol endpoint over JSON-RPC?
  phrasing_ops: 1
  slug: postlake-dev-mcp-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Upload media for posts
  name: postlake-dev Media API
  phrasing_intents:
  - id: getV1MediaPolicy
    intent: Read the media retention policy
    question: How long does PostLake keep my uploaded media?
  - id: deleteV1MediaById
    intent: Erase an uploaded media file
    question: How do I permanently delete an uploaded media file?
  - id: getV1MediaById
    intent: Get an uploaded media file
    question: What are the details of one uploaded media file?
  - id: getV1MediaByIdDeletion
    intent: Preview erasing uploaded media
    question: Will erasing a media file delete the posts that reference it?
  - id: putMediaUpload
    intent: Complete a local-file media upload
    question: How do I finish a local-file upload that the MCP tool prepared?
  - id: getV1Media
    intent: List uploaded media files
    question: Which media files have I uploaded?
  - id: postV1Media
    intent: Upload a media file
    question: How do I upload an image or video to PostLake?
  - id: postV1MediaBatch
    intent: Upload or prepare several media items
    question: Can I upload several media items in one request?
  phrasing_ops: 8
  slug: postlake-dev-media-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Direct message threads
  name: postlake-dev Messages API
  phrasing_intents:
  - id: getV1Conversations
    intent: List direct message threads
    question: Which direct message threads do I have on my connected accounts?
  - id: postV1Conversations
    intent: Open a conversation with a handle
    question: How do I start a direct message with someone on a social network?
  - id: getV1ConversationsByIdMessages
    intent: List messages in a conversation
    question: What messages are in a direct message thread?
  - id: postV1ConversationsByIdMessages
    intent: Send a direct message in a conversation
    question: How do I send a direct message into an existing conversation?
  - id: postV1ConversationsByIdRead
    intent: Mark a conversation read
    question: How do I mark a direct message thread as read?
  phrasing_ops: 5
  slug: postlake-dev-messages-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from postlake-dev — 1 operation(s) for openapi.json.
  name: postlake-dev Openapi.json API
  phrasing_intents:
  - id: getOpenapiJson
    intent: Get the OpenAPI specification
    question: Where can I download the OpenAPI specification for PostLake?
  phrasing_ops: 1
  slug: postlake-dev-openapi-json-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Platform API from postlake-dev — 1 operation(s) for platform.
  name: postlake-dev Platform API
  phrasing_intents:
  - id: getV1Changelog
    intent: Read the public changelog
    question: What's new in the latest PostLake release?
  phrasing_ops: 1
  slug: postlake-dev-platform-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Machine-readable platform capabilities (public)
  name: postlake-dev Platforms API
  phrasing_intents:
  - id: getV1Platforms
    intent: List all platform capabilities
    question: What character limits and media rules does each supported platform have?
  - id: getV1PlatformsByPlatform
    intent: Get one platform's capabilities
    question: What is the character limit for a single post on X?
  phrasing_ops: 2
  slug: postlake-dev-platforms-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Create, list, edit, cancel, schedule posts
  name: postlake-dev Posts API
  phrasing_intents:
  - id: postV1PostsValidate
    intent: Dry-run validate a post before publishing
    question: Can I check a post for errors against each platform without actually posting it?
  - id: postV1Posts
    intent: Publish, schedule or draft a post
    question: How do I schedule a post for a future date?
  - id: getV1Posts
    intent: List published, scheduled or draft posts
    question: Which posts have I scheduled for a campaign?
  - id: postV1PostsCadencePreview
    intent: Preview a timezone-aware posting cadence
    question: What UTC times would a daily post cadence produce in London?
  - id: postV1PostsCalendar
    intent: Preview or create a scheduled calendar
    question: Can I schedule a whole week of posts in one batch?
  - id: patchV1PostsBulk
    intent: Preview or edit many scheduled posts
    question: Can I change the caption of several scheduled posts at once?
  - id: getIdempotencyReceipt
    intent: Recover a creation receipt by idempotency key
    question: Did my post creation go through, and where is the receipt?
  - id: postV1PostsBulkCancel
    intent: Cancel a batch of scheduled posts
    question: How do I cancel a whole week of scheduled posts at once?
  phrasing_ops: 15
  slug: postlake-dev-posts-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Named groupings of social accounts
  name: postlake-dev Profiles API
  phrasing_intents:
  - id: patchV1ProfilesById
    intent: Rename a social profile
    question: Can I rename a social profile without changing its channels?
  - id: deleteV1ProfilesById
    intent: Delete a social profile
    question: How do I delete a social profile and disconnect all its channels?
  - id: postV1Profiles
    intent: Create a social profile
    question: How do I create a new social profile?
  - id: getV1Profiles
    intent: List social profiles
    question: Which social profiles do I have set up?
  phrasing_ops: 4
  slug: postlake-dev-profiles-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Notifications, comments and followers, normalised across networks
  name: postlake-dev Reading API
  phrasing_intents:
  - id: getV1Notifications
    intent: See what happened across networks
    question: What likes, replies and mentions happened across all my connected networks?
  - id: postV1NotificationsSeen
    intent: Mark notifications as seen
    question: How do I mark network notifications as seen?
  - id: getV1PostsByIdComments
    intent: Read replies on a post
    question: What replies did people leave on a post I published?
  - id: postV1CommentsByIdHide
    intent: Hide or unhide a reply
    question: How do I hide an abusive reply on a post?
  - id: deleteV1CommentsById
    intent: Delete a comment for good
    question: How do I take a comment down for good?
  - id: getV1SocialAccountsByIdFollowing
    intent: List who an account follows
    question: Who is a connected account following?
  - id: getV1SocialAccountsByIdFollowers
    intent: See who follows a connected account
    question: Who follows a social media account I have connected?
  phrasing_ops: 7
  slug: postlake-dev-reading-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Connect, list, disconnect social accounts
  name: postlake-dev Social Accounts API
  phrasing_intents:
  - id: postV1SocialAccountsConnect
    intent: Connect a social account
    question: How do I connect my X account to PostLake?
  - id: getV1SocialAccounts
    intent: List connected social accounts
    question: Which social accounts are connected to my PostLake account?
  - id: getV1SocialAccountsByIdDisconnectPreview
    intent: Preview what happens when I disconnect an account
    question: What scheduled posts would be affected if I disconnect an account?
  - id: getV1SocialAccountsById
    intent: Get one connected social account
    question: What are the details of a single connected account?
  - id: deleteV1SocialAccountsById
    intent: Disconnect a social account
    question: How do I disconnect a social account at the owner's request?
  - id: getV1SocialAccountsByIdTargets
    intent: List postable destinations within an account
    question: Which Facebook Pages or Pinterest boards can I post to from an account?
  - id: getV1SocialAccountsByIdFacebookPagesSearch
    intent: Find a Facebook Page by name
    question: How do I resolve a Facebook Page name to its numeric ID?
  - id: getV1SocialAccountsByIdPublishInfo
    intent: Get publish constraints for a creator account
    question: What privacy options and video limits does a TikTok creator have?
  phrasing_ops: 8
  slug: postlake-dev-social-accounts-api
- baseURL: https://api.postlake.dev
  baseurl_source: declared
  description: Register and manage webhook endpoints
  name: postlake-dev Webhooks API
  phrasing_intents:
  - id: postV1Webhooks
    intent: Register a webhook endpoint
    question: How do I get PostLake to send webhooks to my server?
  - id: getV1Webhooks
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: deleteV1WebhooksById
    intent: Delete a webhook endpoint
    question: How do I stop webhooks going to a URL I no longer use?
  - id: postV1WebhooksByIdTest
    intent: Send a test event to a webhook
    question: Can I check that my webhook endpoint receives events?
  - id: getV1WebhooksDeliveries
    intent: List pending and dead-lettered webhook deliveries
    question: Which webhook deliveries failed or are still pending?
  - id: postV1WebhooksDeliveriesByIdReplay
    intent: Replay a webhook delivery
    question: How do I resend a webhook event that failed?
  phrasing_ops: 6
  slug: postlake-dev-webhooks-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/postlake-dev/capabilities/postlake-dev-capability-edges.yml
  title: postlake-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/postlake-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postlake-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/postlake-dev/agentic-access/postlake-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postlake-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postlake-dev/plans/postlake-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postlake-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postlake-dev/rules/postlake-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/postlake-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/postlake-dev/json-ld/postlake-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postlake-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/postlake-dev/vocabulary/postlake-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postlake-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postlake-dev/data-model/postlake-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postlake-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/postlake-dev/conventions/postlake-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postlake-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/postlake-dev/conventions/postlake-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postlake-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postlake-dev/authentication/postlake-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postlake-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/postlake-dev/errors/postlake-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postlake-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postlake-dev/conformance/postlake-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postlake-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postlake-dev/llms/postlake-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postlake-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/postlake-dev/mcp/postlake-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postlake-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postlake-dev/well-known/postlake-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postlake-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/postlake-dev/hosts/postlake-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postlake-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/postlake-dev/vendors/postlake-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postlake-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://postlake.dev/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://postlake.dev/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://postlake.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/postlake-dev/security/postlake-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postlake-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postlake.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.postlake.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.postlake.dev/quickstart
- group: operate
  title: ''
  type: Support
  url: https://postlake.dev/support
- group: company
  title: ''
  type: Blog
  url: https://postlake.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postlake
- group: commercial
  title: ''
  type: Pricing
  url: https://postlake.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://postlake.dev/signup
- group: start
  title: ''
  type: Login
  url: https://postlake.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postlake.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postlake.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/postlake-dev/terms/postlake-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/postlake-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/postlake-dev/privacy/postlake-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/postlake-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/postlake-dev/eligibility/postlake-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/postlake-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/postlake-dev/ai-preferences/postlake-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/postlake-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/postlake-dev/data-license/postlake-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/postlake-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postlake/postlake-mcp
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://postlake.dev/openapi.json
  - status: null
    url: https://docs.postlake.dev/openapi.json
  - status: null
    url: https://api.postlake.dev/openapi.json
  - status: 401
    url: https://api.postlake.dev/mcp
  - status: 401
    url: https://api.postlake.dev/v1/graphql
  - status: 200
    url: https://postlake.dev/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: 'PostLake is the social media API and infrastructure for AI agents. It provides a unified REST API and hosted MCP server that lets agents publish, schedule, engage, and measure across nine major social networks through a single interface. Developers can obtain an API key, use bearer token authentication, and leverage features such as idempotent publishing, draft approvals, analytics, and secure credential management. The platform offers a free tier, usage‑based pricing, and enterprise plans, with detailed documentation, pricing, support, and a public OpenAPI specification at https://api.postlake.dev/openapi.json. image: https://postlake.dev/og-image.png?v=2'
finops:
- has_sources: true
  method: derived
  name: postlake-dev Finops
  primary_unit: ''
  service_category: ''
  slug: postlake-dev-finops
  template: true
image: https://postlake.dev/og-image.png?v=2
json_schemas:
- name: Comment
  property_count: 11
  slug: postlake-dev-comment
- name: Conversation
  property_count: 7
  slug: postlake-dev-conversation
- name: Credential
  property_count: 3
  slug: postlake-dev-credential
- name: DiscoveredPost
  property_count: 10
  slug: postlake-dev-discovered-post
- name: MediaAsset
  property_count: 9
  slug: postlake-dev-media-asset
- name: Message
  property_count: 6
  slug: postlake-dev-message
- name: Metrics
  property_count: 11
  slug: postlake-dev-metrics
- name: Notification
  property_count: 10
  slug: postlake-dev-notification
- name: PlatformCapabilities
  property_count: 24
  slug: postlake-dev-platform-capabilities
- name: Platform
  property_count: 0
  slug: postlake-dev-platform
- name: Post
  property_count: 18
  slug: postlake-dev-post
- name: Profile
  property_count: 4
  slug: postlake-dev-profile
- name: ReadProblem
  property_count: 3
  slug: postlake-dev-read-problem
- name: SocialAccount
  property_count: 10
  slug: postlake-dev-social-account
- name: SocialActor
  property_count: 4
  slug: postlake-dev-social-actor
- name: WebhookEndpoint
  property_count: 5
  slug: postlake-dev-webhook-endpoint
- name: WebhookEventType
  property_count: 0
  slug: postlake-dev-webhook-event-type
jsonld:
- class_count: 30
  name: Postlake Dev Context
  property_count: 130
  slug: postlake-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.postlake.dev.
  name: postlake-dev MCP Server
  slug: postlake-dev-mcp-yml
modified: '2026-10-31'
name: postlake-dev
nav: Providers
network: true
overview: 'postlake-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Analytics API, Channels API, and 16 more. Tagged areas include Company, Social Media, AI Agents, MCP, and Software-as-a-Service.


  The postlake-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  postlake-dev''s developer surface includes authentication, changelog, API reference, documentation, getting-started guide, support, engineering blog, and 32 more developer resources.'
plans:
- name: postlake-dev Plans Pricing
  plan_count: 4
  slug: postlake-dev-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: postlake-dev API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 2
  slug: postlake-dev-rules
score:
  band: strong
  composite: 58.0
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
    base: 58.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.03
  coverage:
    artifact_dirs: 37
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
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
screenshot: https://apis.io/screenshots/postlake-dev/postlake-dev-2026-11-03T141420.png
security:
- kind: authentication
  name: postlake-dev Authentication
  slug: postlake-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: postlake-dev Domain Security
  slug: postlake-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: postlake-dev
tags:
- Company
- Social Media
- AI Agents
- MCP
- Software-as-a-Service
- Automation
- Publishing
website: https://postlake.dev/
---
