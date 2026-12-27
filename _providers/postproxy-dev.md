---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 91
  human_in_the_loop: 6
  name: postproxy-dev Agentic Access
  operation_count: 157
  slug: postproxy-dev-agentic-access
  summary_line: 157 operations · 91 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Provision and revoke profile-group-scoped API keys. All endpoints require an account-wide API key.
  name: postproxy-dev API Keys API
  phrasing_intents:
  - id: api_keys_list
    intent: List API keys
    question: Which API keys have I created for my profile groups?
  - id: api_keys_create
    intent: Create an API key for a profile group
    question: How do I get a new API key for a profile group?
  - id: api_keys_revoke
    intent: Revoke an API key
    question: How do I immediately disable an API key?
  phrasing_ops: 3
  slug: postproxy-dev-api-keys-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Public scheduled-posts calendar
  name: postproxy-dev Calendar API
  phrasing_intents:
  - id: calendar_list
    intent: List social media calendar events
    question: What public holidays and awareness days are scheduled for my marketing calendar in 2026?
  phrasing_ops: 1
  slug: postproxy-dev-calendar-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Read and reply to comments on published posts
  name: postproxy-dev Comments API
  phrasing_intents:
  - id: comments_list_across_posts
    intent: List comments across posts
    question: How do I see every comment on several posts across my profiles?
  - id: comments_list
    intent: List comments on a post
    question: What comments have been left on a specific post?
  - id: comments_create
    intent: Comment on or reply to a post
    question: How do I reply to a comment on a post?
  - id: comments_get
    intent: Get a comment with its replies
    question: Can I see a single comment and all of its replies?
  - id: comments_edit
    intent: Edit a comment I posted
    question: Can I fix a typo in a comment I already posted?
  - id: comments_delete
    intent: Delete a comment
    question: How do I remove a comment from a post?
  - id: comments_hide
    intent: Hide a comment on a post
    question: How do I hide a comment so the public can't see it?
  - id: comments_unhide
    intent: Unhide a hidden comment
    question: How do I bring back a comment I hid earlier?
  phrasing_ops: 12
  slug: postproxy-dev-comments-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: 1:1 chats and messages
  name: postproxy-dev Direct Messages API
  phrasing_intents:
  - id: dm_comment_private_reply
    intent: Send a private reply to a comment author
    question: How do I DM the person who left a comment on my post?
  - id: dm_chats_list
    intent: List a profile's direct message chats
    question: Which DM chats does a profile have open?
  - id: dm_chat_create
    intent: Open or find a chat with a participant
    question: How do I open a new chat with a follower or customer?
  - id: dm_chat_get
    intent: Get a direct message chat
    question: What are the details of a specific DM chat?
  - id: dm_messages_list
    intent: List messages in a chat
    question: What messages have been exchanged in a chat?
  - id: dm_message_send
    intent: Send a message to a chat
    question: How do I send a text message to a DM chat?
  - id: dm_message_get
    intent: Get a message in a chat
    question: What did a specific message in a chat say?
  - id: dm_message_edit
    intent: Edit a sent Telegram message
    question: Can I edit a message I already sent on Telegram?
  phrasing_ops: 23
  slug: postproxy-dev-direct-messages-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: 'Read and update a Facebook Page''s profile: about, description, website, phone, emails'
  name: postproxy-dev Facebook Page API
  phrasing_intents:
  - id: fb_page_get
    intent: Get a Facebook Page's profile
    question: What is the mission statement and products listed on a Facebook Page?
  - id: fb_page_update
    intent: Update a Facebook Page's profile
    question: How do I change a Facebook Page's mission statement?
  phrasing_ops: 2
  slug: postproxy-dev-facebook-page-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: 'Read and update a Business Profile location: hours, attributes, services, food menus, action links, profile media'
  name: postproxy-dev Google Business API
  phrasing_intents:
  - id: gb_location_get
    intent: Get a Google Business location
    question: What are the hours, website and phone numbers of my Google Business location?
  - id: gb_location_update
    intent: Update a Google Business location
    question: How do I change the address or phone numbers on a Google Business location?
  - id: gb_location_categories
    intent: List valid Google Business location categories
    question: Which categories can I set on a Google Business location?
  - id: gb_hours_update
    intent: Update a Google Business location's hours
    question: How do I set a location's regular opening hours?
  - id: gb_attributes_get
    intent: Get a Google Business location's attributes
    question: What amenities, accessibility features and payments accepted does my location have?
  - id: gb_attributes_available
    intent: List attributes a Google Business location can set
    question: Which attributes can I set on a location with a given primary category?
  - id: gb_attributes_update
    intent: Update a Google Business location's attributes
    question: How do I mark a Google Business location as wheelchair accessible?
  - id: gb_service_list_get
    intent: Get a Google Business location's service list
    question: What services does my Google Business location offer?
  phrasing_ops: 20
  slug: postproxy-dev-google-business-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Search Instagram's audio library for music and original sounds to attach to reels, and list, accept or decline incoming collaboration invites (Facebook-login profiles)
  name: postproxy-dev Instagram API
  phrasing_intents:
  - id: ig_available_audio
    intent: Search Instagram audio for reels
    question: Which songs and sounds can I use as a soundtrack for an Instagram reel?
  - id: ig_collaboration_invites_list
    intent: List posts that invited me as a collaborator
    question: Which posts have invited me to collaborate on Instagram?
  - id: ig_collaboration_invite_accept
    intent: Accept an Instagram collaboration invite
    question: How do I accept an invite to collaborate on a post?
  - id: ig_collaboration_invite_decline
    intent: Decline an Instagram collaboration invite
    question: How do I turn down a collaboration invite on Instagram?
  phrasing_ops: 4
  slug: postproxy-dev-instagram-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Create and delete Pinterest boards
  name: postproxy-dev Pinterest API
  phrasing_intents:
  - id: pinterest_board_create
    intent: Create a Pinterest board
    question: How do I create a new board on a Pinterest profile?
  - id: pinterest_board_delete
    intent: Delete a Pinterest board
    question: How do I delete a Pinterest board and all its Pins?
  phrasing_ops: 2
  slug: postproxy-dev-pinterest-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Account-wide placements and the profile serving each one
  name: postproxy-dev Placements API
  phrasing_intents:
  - id: placements_list
    intent: List all placements on the account
    question: Which connected profile serves each of my placements across all platforms?
  - id: placements_set_active_profile
    intent: Switch which profile serves a placement
    question: How do I make a different connected profile serve a placement?
  phrasing_ops: 2
  slug: postproxy-dev-placements-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Create, list, publish, and delete posts
  name: postproxy-dev Posts API
  phrasing_intents:
  - id: posts_list
    intent: List social media posts
    question: Which social media posts have I scheduled across my profiles?
  - id: posts_create
    intent: Create and publish a social media post
    question: How do I post a message to all my connected profiles at once?
  - id: posts_stats
    intent: Get stats snapshots for posts
    question: What are the engagement stats for a batch of posts over time?
  - id: posts_get
    intent: Get a social media post
    question: What did a specific post say on each platform, and did it publish?
  - id: posts_update
    intent: Update a social media post
    question: Can I change the text of a post that's already published?
  - id: posts_delete
    intent: Delete a social media post
    question: How do I remove a post from my database?
  - id: posts_publish
    intent: Publish a draft social media post
    question: How do I publish a post that's still in draft?
  - id: posts_delete_on_platform
    intent: Delete a post from social media platforms
    question: How do I take a published post down from one platform without deleting it from the database?
  phrasing_ops: 8
  slug: postproxy-dev-posts-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Profile-scoped comments (Google Business reviews, Facebook Page recommendations)
  name: postproxy-dev Profile Comments API
  phrasing_intents:
  - id: profile_comments_list
    intent: List Google Business and Facebook reviews
    question: How do I read the reviews left on my Google Business profile?
  - id: profile_comments_create
    intent: Reply to a review
    question: How do I reply to a customer review on Google Business?
  - id: profile_comments_get
    intent: Get a review with its replies
    question: What does a specific Google review say and what replies has it received?
  - id: profile_comments_delete
    intent: Delete my reply to a review
    question: How do I delete a reply I posted to a Google review?
  phrasing_ops: 4
  slug: postproxy-dev-profile-comments-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Workspaces for profiles, credentials, and access scope
  name: postproxy-dev Profile Groups API
  phrasing_intents:
  - id: profile_groups_list
    intent: List my profile groups
    question: Which profile groups can I access with my API key?
  - id: profile_groups_create
    intent: Create a profile group
    question: How do I create a new group of social profiles?
  - id: profile_groups_get
    intent: Get a profile group
    question: What are the details of one profile group?
  - id: profile_groups_delete
    intent: Delete a profile group
    question: How do I delete a profile group and all its profiles?
  - id: profile_groups_initialize_connection
    intent: Connect a social profile to a group
    question: How do I connect a new Instagram or Facebook profile to a group?
  phrasing_ops: 5
  slug: postproxy-dev-profile-groups-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Connected social media profiles
  name: postproxy-dev Profiles API
  phrasing_intents:
  - id: profiles_list
    intent: List social media profiles
    question: Which social media profiles are connected to my account?
  - id: profiles_get
    intent: Get a social media profile
    question: What are the details of one connected social media profile?
  - id: profiles_delete
    intent: Disconnect and remove a social media profile
    question: How do I disconnect a social media profile from my account?
  - id: profiles_placements_list
    intent: List placements available to a profile
    question: Which Facebook pages, LinkedIn organizations or Google Business locations can a profile post to?
  - id: profiles_assign_placement_to_group
    intent: Move a placement into a different profile group
    question: Can I move a Facebook Page into a different profile group without touching the connection?
  - id: profiles_assign_to_group
    intent: Move a profile into a different profile group
    question: Can I move a whole social media connection into another profile group?
  - id: profiles_stats
    intent: Get a profile's stats over time
    question: How has a profile's engagement changed over time?
  - id: profiles_follower_history
    intent: Get a profile's follower count history
    question: How has a profile's follower count changed day by day?
  phrasing_ops: 17
  slug: postproxy-dev-profiles-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Posting queues with recurring timeslots and priority
  name: postproxy-dev Queues API
  phrasing_intents:
  - id: queues_list
    intent: List posting queues
    question: Which posting queues do I have set up?
  - id: queues_create
    intent: Create a posting queue
    question: How do I create a new queue to schedule posts across my accounts?
  - id: queues_get
    intent: Get a posting queue
    question: What settings and timeslots does one of my queues have?
  - id: queues_update
    intent: Update a posting queue
    question: Can I change the timeslots or enabled state of an existing queue?
  - id: queues_delete
    intent: Delete a posting queue
    question: How do I delete a queue I no longer use?
  - id: queues_next_slot
    intent: Find the next available timeslot for a queue
    question: When is the next available slot for a queue?
  phrasing_ops: 6
  slug: postproxy-dev-queues-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: Subscribe to post lifecycle and engagement events
  name: postproxy-dev Webhooks API
  phrasing_intents:
  - id: webhooks_list
    intent: List my webhook subscriptions
    question: Which webhook subscriptions are configured on my account?
  - id: webhooks_create
    intent: Subscribe a URL to webhook events
    question: How do I get webhook events delivered to my server?
  - id: webhooks_get
    intent: Get a webhook subscription
    question: What URL and events does a specific webhook subscription use?
  - id: webhooks_update
    intent: Change a webhook's URL, events or enabled state
    question: Can I point an existing webhook at a different URL?
  - id: webhooks_delete
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending events to my server?
  - id: webhooks_deliveries_list
    intent: List delivery attempts for a webhook
    question: Did my webhook actually deliver events to my server?
  phrasing_ops: 6
  slug: postproxy-dev-webhooks-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: List, create, update and delete YouTube playlists
  name: postproxy-dev YouTube API
  phrasing_intents:
  - id: youtube_playlists_list
    intent: List a YouTube channel's playlists
    question: What playlists exist on my connected YouTube channel?
  - id: youtube_playlist_create
    intent: Create a playlist on a YouTube channel
    question: How do I create a new playlist on my YouTube channel?
  - id: youtube_playlist_update
    intent: Update a YouTube playlist
    question: Can I change a playlist's privacy or description?
  - id: youtube_playlist_delete
    intent: Delete a YouTube playlist
    question: How do I delete a playlist from my YouTube channel?
  phrasing_ops: 4
  slug: postproxy-dev-youtube-api
- baseURL: https://api.postproxy.dev
  baseurl_source: declared
  description: 'WhatsApp Business: message templates, phone number administration, business profile, blocked users, groups, and Click-to-WhatsApp conversions. Conversations themselves use the Direct Messages endpoint'
  name: postproxy-dev Whats App API
  phrasing_intents:
  - id: whatsapp_templates_list
    intent: List WhatsApp message templates
    question: Which WhatsApp message templates are on my WhatsApp Business Account?
  - id: whatsapp_template_create
    intent: Create a WhatsApp message template
    question: How do I send a WhatsApp message with variables like name and date?
  - id: whatsapp_template_library_lookup
    intent: Look up a template in Meta's library
    question: What does a pre-approved Meta template look like before I copy it?
  - id: whatsapp_template_get
    intent: Get a WhatsApp message template
    question: What are the components of one WhatsApp template?
  - id: whatsapp_template_update
    intent: Update a WhatsApp message template
    question: Can I change the components of a WhatsApp template?
  - id: whatsapp_template_delete
    intent: Delete a WhatsApp message template
    question: How do I delete a WhatsApp template I no longer use?
  - id: whatsapp_number_info
    intent: Get a WhatsApp number's live state
    question: Is my WhatsApp number connected and live?
  - id: whatsapp_register_phone_number
    intent: Register a WhatsApp number for Cloud API
    question: How do I register a WhatsApp number that left a registration warning?
  phrasing_ops: 38
  slug: postproxy-dev-whats-app-api
artifact_total: 55
asyncapis:
- description: ''
  name: Postproxy Dev Webhooks
  slug: postproxy-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/postproxy-dev/capabilities/postproxy-dev-capability-edges.yml
  title: postproxy-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/postproxy-dev-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/postproxy-dev/well-known/postproxy-dev-postproxy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postproxy-dev-postproxy-security.txt
- group: agent
  href: https://artifacts.apis.io/postproxy-dev/agentic-access/postproxy-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postproxy-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postproxy-dev/plans/postproxy-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postproxy-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postproxy-dev/rules/postproxy-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/postproxy-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/postproxy-dev/json-ld/postproxy-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postproxy-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/postproxy-dev/vocabulary/postproxy-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postproxy-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postproxy-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postproxy-dev/asyncapi/postproxy-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postproxy-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/postproxy-dev/data-model/postproxy-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postproxy-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/postproxy-dev/changelog/postproxy-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postproxy-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/postproxy-dev/conventions/postproxy-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postproxy-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/postproxy-dev/conventions/postproxy-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postproxy-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postproxy-dev/authentication/postproxy-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postproxy-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/postproxy-dev/lifecycle/postproxy-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postproxy-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postproxy-dev/errors/postproxy-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postproxy-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postproxy-dev/conformance/postproxy-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postproxy-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postproxy-dev/llms/postproxy-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postproxy-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/postproxy-dev/well-known/postproxy-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postproxy-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/postproxy-dev/hosts/postproxy-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postproxy-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/postproxy-dev/vendors/postproxy-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postproxy-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/postproxy-dev/packages/postproxy-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/postproxy-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/postproxy-dev/packages/postproxy-dev-packages.yml
  title: ''
  type: Packages
  url: packages/postproxy-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postproxy.dev/terms-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://postproxy.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postproxy.dev/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.postproxy.dev\n```\n\n
- group: auth
  href: https://artifacts.apis.io/postproxy-dev/security/postproxy-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postproxy-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postproxy.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://postproxy.dev/getting-started/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://postproxy.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://postproxy.dev/getting-started/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://postproxy.dev/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postproxy
- group: commercial
  title: ''
  type: Pricing
  url: https://postproxy.dev/pricing/
- group: commercial
  href: https://artifacts.apis.io/postproxy-dev/terms/postproxy-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/postproxy-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/postproxy-dev/privacy/postproxy-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/postproxy-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/postproxy-dev/eligibility/postproxy-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/postproxy-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/postproxy-dev/ai-preferences/postproxy-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/postproxy-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/postproxy-dev/data-license/postproxy-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/postproxy-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postproxy/awesome-marketing-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postproxy/postproxy-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/postproxy/postproxy-claude-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://postproxy.dev/.well-known/agent-skills/index.json
created: '2026-10-31'
description: Postproxy provides a unified social media API for agencies, SaaS products, and AI agents, enabling publishing, managing comments, direct messages, and reviews across platforms such as Instagram, TikTok, LinkedIn, X, YouTube, Facebook, Threads, Bluesky, Pinterest, Telegram, and Google Business. The service offers analytics and scheduling capabilities, targeting developers who need a single integration point for multi‑platform social media interactions.
finops:
- has_sources: true
  method: derived
  name: postproxy-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: postproxy-dev-finops
  template: false
image: https://postproxy.dev/og-image.png
json_schemas:
- name: ApiKey
  property_count: 6
  slug: postproxy-dev-api-key
- name: CalendarEvent
  property_count: 7
  slug: postproxy-dev-calendar-event
- name: Comment
  property_count: 20
  slug: postproxy-dev-comment
- name: DmChat
  property_count: 17
  slug: postproxy-dev-dm-chat
- name: DmMessage
  property_count: 31
  slug: postproxy-dev-dm-message
- name: DmMessageSendRequest
  property_count: 17
  slug: postproxy-dev-dm-message-send-request
- name: PaginatedCollection
  property_count: 4
  slug: postproxy-dev-paginated-collection
- name: Placement
  property_count: 8
  slug: postproxy-dev-placement
- name: PostCreateRequest
  property_count: 8
  slug: postproxy-dev-post-create-request
- name: Post
  property_count: 12
  slug: postproxy-dev-post
- name: PostStatsResponse
  property_count: 1
  slug: postproxy-dev-post-stats-response
- name: PostUpdateRequest
  property_count: 8
  slug: postproxy-dev-post-update-request
- name: ProfileComment
  property_count: 15
  slug: postproxy-dev-profile-comment
- name: ProfileGroup
  property_count: 3
  slug: postproxy-dev-profile-group
- name: ProfilePlacement
  property_count: 4
  slug: postproxy-dev-profile-placement
- name: Profile
  property_count: 13
  slug: postproxy-dev-profile
- name: QueueCreateRequest
  property_count: 2
  slug: postproxy-dev-queue-create-request
- name: Queue
  property_count: 9
  slug: postproxy-dev-queue
- name: QueueUpdateRequest
  property_count: 1
  slug: postproxy-dev-queue-update-request
- name: WebhookDelivery
  property_count: 8
  slug: postproxy-dev-webhook-delivery
- name: WebhookSubscription
  property_count: 8
  slug: postproxy-dev-webhook-subscription
- name: WhatsAppBusinessProfileUpdateRequest
  property_count: 7
  slug: postproxy-dev-whats-app-business-profile-update-request
- name: WhatsAppConversionEventRequest
  property_count: 12
  slug: postproxy-dev-whats-app-conversion-event-request
- name: WhatsAppNumberInfoResponse
  property_count: 3
  slug: postproxy-dev-whats-app-number-info-response
- name: WhatsAppTemplateCreateRequest
  property_count: 9
  slug: postproxy-dev-whats-app-template-create-request
- name: WhatsAppTemplate
  property_count: 15
  slug: postproxy-dev-whats-app-template
- name: WhatsAppTemplateUpdateRequest
  property_count: 2
  slug: postproxy-dev-whats-app-template-update-request
- name: YouTubePlaylist
  property_count: 7
  slug: postproxy-dev-you-tube-playlist
jsonld:
- class_count: 83
  name: Postproxy Dev Context
  property_count: 218
  slug: postproxy-dev-context
layout: provider
modified: '2026-10-31'
name: postproxy-dev
nav: Providers
network: true
overview: 'postproxy-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including API Keys API, Calendar API, Comments API, and 14 more. Tagged areas include Social Media, Software-as-a-Service, Marketing, and Automation.


  The postproxy-dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  postproxy-dev''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: postproxy-dev Plans Pricing
  plan_count: 4
  slug: postproxy-dev-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: postproxy-dev Rate Limits
  slug: postproxy-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: postproxy-dev API Rules
  rule_count: 73
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 11
  slug: postproxy-dev-rules
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.88
  coverage:
    artifact_dirs: 47
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 80.3
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/postproxy-dev/postproxy-dev-2026-11-03T141426.png
security:
- kind: authentication
  name: postproxy-dev Authentication
  slug: postproxy-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: postproxy-dev Domain Security
  slug: postproxy-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: comments
  slug: postproxy-dev-comments-skill
  url: https://artifacts.apis.io/postproxy-dev/skills/postproxy-dev-comments-skill.md
slug: postproxy-dev
tags:
- Social Media
- Software-as-a-Service
- Marketing
- Automation
website: https://postproxy.dev/
---
