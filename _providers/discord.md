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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 146
  human_in_the_loop: 2
  name: Discord Agentic Access
  operation_count: 250
  slug: discord-agentic-access
  summary_line: 250 operations · 146 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://discord.com/api/v10
  baseurl_source: spec
  description: The Discord Interactions API enables applications to create and respond to application commands (slash commands), message components, and modals. It supports both Gateway-based and webhook-based inter
  name: Discord Interactions API
  phrasing_intents:
  - id: create_interaction_response
    intent: Respond to an interaction
    question: How do I send a reply to a user's slash command?
  phrasing_ops: 1
  slug: discord-interactions-api
- baseURL: https://discord.com/api/v10
  baseurl_source: spec
  description: The Discord Webhook Events API provides HTTP-based outgoing webhook events that allow applications to receive notifications for specific events without maintaining a persistent connection. Supported e
  name: Discord Webhook Events API
  phrasing_intents:
  - id: receiveWebhookEvent
    intent: Receive Discord interaction webhook events
    question: How do I receive slash command interactions from Discord?
  phrasing_ops: 1
  slug: discord-webhook-events-api
- description: 'The Discord Embedded App SDK lets you build rich, multiplayer experiences as Activities inside Discord. It handles RPC calls between your application and Discord, enabling interactive activities like '
  name: Discord Embedded App SDK
  slug: discord-embedded-app-sdk
- description: The Discord Social SDK allows game developers to add rich social features into their games across desktop, mobile, and console platforms. It supports features like account linking, rich presence, lobb
  name: Discord Social SDK
  slug: discord-social-sdk
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Applications API from Discord — 12 operation(s) for applications.
  name: Discord Applications API
  phrasing_intents:
  - id: get_my_application
    intent: Get my own application
    question: How do I see the details of the application I own?
  - id: update_my_application
    intent: Update my own application
    question: How do I change the icon or description of the application I own?
  - id: get_application
    intent: Get another application
    question: How do I look up the details of an application I don't own?
  - id: update_application
    intent: Update another application
    question: How do I change the icon or description of an application I don't own?
  - id: applications_get_activity_instance
    intent: Get an activity instance
    question: How do I read the details of an activity instance on my application?
  - id: upload_application_attachment
    intent: Upload an attachment to an application
    question: How do I upload an image file to attach to my application?
  - id: list_application_commands
    intent: List an application's commands
    question: What slash commands does my application have?
  - id: bulk_set_application_commands
    intent: Replace an application's commands
    question: How do I replace all the slash commands on my application at once?
  phrasing_ops: 33
  slug: discord-applications-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Channels API from Discord — 26 operation(s) for channels.
  name: Discord Channels API
  phrasing_intents:
  - id: get_channel
    intent: Get a channel's details
    question: What are the settings of a particular channel?
  - id: delete_channel
    intent: Delete a channel
    question: How do I delete a channel?
  - id: update_channel
    intent: Update a channel's settings
    question: How do I rename a channel or change its topic?
  - id: follow_channel
    intent: Follow a channel to another channel
    question: How do I forward messages from one channel to another?
  - id: list_channel_invites
    intent: List a channel's invites
    question: What invites exist for a channel?
  - id: create_channel_invite
    intent: Create a channel invite
    question: How do I create an invite to a channel?
  - id: list_messages
    intent: List messages in a channel
    question: What messages are in a channel?
  - id: create_message
    intent: Send a message to a channel
    question: How do I post a message in a channel?
  phrasing_ops: 48
  slug: discord-channels-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  conformant_ops: 1
  description: The Discord Gateway API provides persistent, stateful WebSocket connections between your client and Discord servers. These connections are used for sending and receiving real-time events your client c
  name: Discord Gateway API
  phrasing_intents:
  - id: get_gateway
    intent: Get the gateway URL for the Discord API
    question: What is the gateway URL for the Discord API?
  - id: get_bot_gateway
    intent: Get the bot gateway URL
    question: What gateway URL should my bot connect to?
  phrasing_ops: 2
  slug: discord-gateway-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Guilds API from Discord — 45 operation(s) for guilds.
  name: Discord Guilds API
  phrasing_intents:
  - id: get_guild_template
    intent: Get a guild template
    question: How do I fetch a guild template by its code?
  - id: get_guild
    intent: Get a guild
    question: How do I look up a guild's settings and member counts?
  - id: update_guild
    intent: Update a guild's settings
    question: How do I rename a guild or change its region?
  - id: list_guild_audit_log_entries
    intent: List a guild's audit log
    question: Who changed what in my guild recently?
  - id: list_auto_moderation_rules
    intent: List a guild's auto moderation rules
    question: What auto moderation rules are set up in my guild?
  - id: create_auto_moderation_rule
    intent: Create an auto moderation rule
    question: How do I block messages containing offensive words in my guild?
  - id: get_auto_moderation_rule
    intent: Get an auto moderation rule
    question: How do I read one auto moderation rule on a guild?
  - id: delete_auto_moderation_rule
    intent: Delete an auto moderation rule
    question: How do I remove a moderation rule from my guild?
  phrasing_ops: 91
  slug: discord-guilds-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Invites API from Discord — 3 operation(s) for invites.
  name: Discord Invites API
  phrasing_intents:
  - id: invite_resolve
    intent: Look up a public invite
    question: How do I see which server a public invite code leads to?
  - id: invite_revoke
    intent: Revoke a public invite
    question: How do I revoke a public invite so it stops working?
  - id: get_invite_target_users
    intent: List users a targeted invite targets
    question: Which users is a targeted invite currently set to target?
  - id: update_invite_target_users
    intent: Replace the users a targeted invite targets
    question: How do I overwrite the target user list on an invite?
  - id: bulk_add_invite_target_users
    intent: Add many users to an invite's target list
    question: How do I add several users to an invite at once?
  - id: bulk_remove_invite_target_users
    intent: Remove many users from an invite's target list
    question: How do I stop targeting several users on an invite?
  - id: get_invite_target_users_job_status
    intent: Check a bulk target user job
    question: Has the bulk target user job on my invite finished?
  - id: add_invite_target_user
    intent: Target one user on an invite
    question: How do I add a single user to an invite's target list?
  phrasing_ops: 9
  slug: discord-invites-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Stage Instances API from Discord — 2 operation(s) for stage instances.
  name: Discord Stage Instances API
  phrasing_intents:
  - id: create_stage_instance
    intent: Create a stage channel instance
    question: How do I create a stage channel for a voice channel?
  - id: get_stage_instance
    intent: Get a stage instance
    question: Is there a stage instance running in a channel?
  - id: delete_stage_instance
    intent: Delete a stage instance
    question: How do I end a stage channel early?
  - id: update_stage_instance
    intent: Update a stage instance
    question: Can I change the topic of an existing stage instance?
  phrasing_ops: 4
  slug: discord-stage-instances-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  conformant_ops: 1
  description: The Sticker Packs API from Discord — 1 operation(s) for sticker packs.
  name: Discord Sticker Packs API
  phrasing_intents:
  - id: list_sticker_packs
    intent: List sticker packs
    question: Which sticker packs are available?
  - id: get_sticker_pack
    intent: Get a sticker pack
    question: How do I get the details of one sticker pack?
  phrasing_ops: 2
  slug: discord-sticker-packs-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Stickers API from Discord — 3 operation(s) for stickers.
  name: Discord Stickers API
  phrasing_intents:
  - id: get_sticker
    intent: Get a sticker
    question: How do I fetch a sticker by its ID?
  phrasing_ops: 1
  slug: discord-stickers-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Users API from Discord — 9 operation(s) for users.
  name: Discord Users API
  phrasing_intents:
  - id: get_my_user
    intent: Get my own Discord user profile
    question: What is my own Discord username and avatar?
  - id: update_my_user
    intent: Update my own user profile
    question: How do I change my own Discord username?
  - id: get_current_user_application_entitlements
    intent: List my app entitlements
    question: Which in-app purchases or subscriptions do I have?
  - id: get_application_user_role_connection
    intent: Get my role connection for an app
    question: What role connection do I have with a game or app?
  - id: update_application_user_role_connection
    intent: Update my role connection for an app
    question: How do I link my Discord account to a game account?
  - id: delete_application_user_role_connection
    intent: Remove my role connection for an app
    question: How do I unlink my Discord account from a game?
  - id: create_dm
    intent: Open a direct message with someone
    question: How do I start a DM with a friend?
  - id: list_my_connections
    intent: List my connected accounts
    question: Which social media accounts are connected to my Discord?
  phrasing_ops: 12
  slug: discord-users-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Discord Voice API provides the protocol for establishing and managing voice connections between clients and Discord voice servers. It handles UDP-based voice data transmission, encryption with XSa
  name: Discord Voice API
  phrasing_intents:
  - id: list_voice_regions
    intent: List voice regions
    question: Which voice regions can I connect to for a voice channel?
  phrasing_ops: 1
  slug: discord-voice-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Webhooks API from Discord — 8 operation(s) for webhooks.
  name: Discord Webhooks API
  phrasing_intents:
  - id: get_webhook
    intent: Get a webhook's details
    question: What name and avatar does a webhook have?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I delete a webhook I no longer need?
  - id: update_webhook
    intent: Rename or change a webhook's avatar
    question: Can I rename a webhook or change its avatar?
  - id: get_webhook_by_token
    intent: Get a webhook's details from its token
    question: Can I fetch a webhook's details using only its token?
  - id: execute_webhook
    intent: Send a message through a webhook
    question: How do I post a message into a channel using a webhook?
  - id: delete_webhook_by_token
    intent: Delete a webhook using its token
    question: Can I delete a webhook when I only have its token?
  - id: update_webhook_by_token
    intent: Rename or change a webhook's avatar using its token
    question: Can I rename a webhook or change its avatar using only its token?
  - id: execute_github_compatible_webhook
    intent: Send a GitHub-style webhook event
    question: How do I send a GitHub push or pull request event through a webhook?
  phrasing_ops: 15
  slug: discord-webhooks-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  conformant_ops: 1
  description: The Oauth2 API from Discord — 3 operation(s) for oauth2.
  name: Discord Oauth2 API
  phrasing_intents:
  - id: get_my_oauth2_authorization
    intent: Get my own OAuth2 authorization
    question: Which scopes and application did my own Discord OAuth2 token authorize?
  - id: get_my_oauth2_application
    intent: Get my own OAuth2 application
    question: What application did my current OAuth2 token come from?
  - id: get_public_keys
    intent: Get OAuth2 public keys
    question: Where do I get the public keys for verifying OAuth2 tokens?
  - id: get_openid_connect_userinfo
    intent: Get OpenID Connect user info
    question: How do I get the user's profile from an OpenID Connect token?
  - id: authorize
    intent: Start the OAuth2 authorization flow
    question: How do I send a user to Discord to log in and grant scopes?
  - id: getToken
    intent: Exchange an authorization code for a token
    question: How do I turn an authorization code into an access token?
  - id: revokeToken
    intent: Revoke an access or refresh token
    question: How do I invalidate an access token?
  phrasing_ops: 7
  slug: discord-oauth2-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Lobbies API from Discord — 10 operation(s) for lobbies.
  name: Discord Lobbies API
  phrasing_intents:
  - id: create_or_join_lobby
    intent: Create or join a lobby with a secret
    question: How do I create a new lobby or join an existing one with a secret?
  - id: create_lobby
    intent: Create a lobby with members
    question: How do I create a lobby and add members to it at the same time?
  - id: get_lobby
    intent: Get a lobby
    question: What are the details of a lobby?
  - id: delete_lobby
    intent: Delete a lobby
    question: How do I delete a lobby?
  - id: edit_lobby
    intent: Edit a lobby's members or metadata
    question: How do I change the members or metadata of an existing lobby?
  - id: edit_lobby_channel_link
    intent: Link a channel to a lobby
    question: How do I link a channel to a lobby?
  - id: leave_lobby
    intent: Leave a lobby
    question: How do I leave a lobby?
  - id: create_linked_lobby_guild_invite_for_self
    intent: Create a guild invite for myself in a lobby
    question: How do I get a guild invite to a lobby I'm in?
  phrasing_ops: 15
  slug: discord-lobbies-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Partner Sdk API from Discord — 5 operation(s) for partner sdk.
  name: Discord Partner Sdk API
  phrasing_intents:
  - id: update_user_message_external_moderation_metadata
    intent: Update moderation metadata on a DM message
    question: How do I mark a direct message as flagged for moderation?
  - id: partner_sdk_unmerge_provisional_account
    intent: Unmerge a provisional account (partner)
    question: How do I unmerge a provisional account as a partner?
  - id: bot_partner_sdk_unmerge_provisional_account
    intent: Unmerge a provisional account (bot)
    question: How do I unmerge a provisional account from a bot?
  - id: partner_sdk_token
    intent: Get a provisional account token (partner)
    question: How does a partner get a provisional account token?
  - id: bot_partner_sdk_token
    intent: Get a provisional account token (bot)
    question: How does a bot get a provisional account token?
  phrasing_ops: 5
  slug: discord-partner-sdk-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Skus API from Discord — 2 operation(s) for skus.
  name: Discord Skus API
  phrasing_intents:
  - id: get_sku_subscriptions
    intent: List subscriptions to a SKU
    question: Which subscriptions include a particular subscription SKU?
  - id: get_sku_subscription
    intent: Get one subscription to a SKU
    question: How do I look up a single subscription to a subscription SKU?
  phrasing_ops: 2
  slug: discord-skus-api
- baseURL: https://discord.com/api/v10
  baseurl_source: declared
  description: The Soundboard Default Sounds API from Discord — 1 operation(s) for soundboard default sounds.
  name: Discord Soundboard Default Sounds API
  phrasing_intents:
  - id: get_soundboard_default_sounds
    intent: List default soundboard sounds
    question: What default sounds come with Discord soundboards?
  phrasing_ops: 1
  slug: discord-soundboard-default-sounds-api
artifact_total: 606
asyncapis:
- description: The Discord Gateway API provides persistent, stateful WebSocket connections between your client and Discord servers. These connections are used for sending and receiving real-time events your client c
  name: Discord Gateway API
  slug: discord-gateway-api-asyncapi
- description: The Discord Voice API provides the protocol for establishing and managing voice connections between clients and Discord voice servers. It handles UDP-based voice data transmission, encryption with XSa
  name: Discord Voice API
  slug: discord-voice-api-asyncapi
collections:
- collection_type: postman
  name: Discord Interactions Application Commands API
  slug: postman-discord-application-commands-api
- collection_type: postman
  name: Discord Interactions Application Commands Applications API
  slug: postman-discord-applications-api
- collection_type: postman
  name: Discord Interactions Application Commands Audit Log API
  slug: postman-discord-audit-log-api
- collection_type: postman
  name: Discord Interactions Application Commands Auto Moderation API
  slug: postman-discord-auto-moderation-api
- collection_type: postman
  name: Discord Interactions Application Commands Channels API
  slug: postman-discord-channels-api
- collection_type: postman
  name: Discord Interactions Application Commands Emojis API
  slug: postman-discord-emojis-api
- collection_type: postman
  name: Discord Interactions Application Commands Gateway API
  slug: postman-discord-gateway-api
- collection_type: postman
  name: Discord Interactions Application Commands Guilds API
  slug: postman-discord-guilds-api
- collection_type: postman
  name: Discord Interactions Application Commands Interaction Responses API
  slug: postman-discord-interaction-responses-api
- collection_type: postman
  name: Discord Application Commands Interactions API
  slug: postman-discord-interactions-api
- collection_type: postman
  name: Discord Interactions Application Commands Invites API
  slug: postman-discord-invites-api
- collection_type: postman
  name: Discord Interactions Application Commands Members API
  slug: postman-discord-members-api
- collection_type: postman
  name: Discord Interactions Application Commands Messages API
  slug: postman-discord-messages-api
- collection_type: postman
  name: Discord Interactions Application Commands OAuth2 API
  slug: postman-discord-oauth2-api
- collection_type: postman
  name: Discord Interactions Application Commands Role Connections API
  slug: postman-discord-role-connections-api
- collection_type: postman
  name: Discord Interactions Application Commands Roles API
  slug: postman-discord-roles-api
- collection_type: postman
  name: Discord Interactions Application Commands Scheduled Events API
  slug: postman-discord-scheduled-events-api
- collection_type: postman
  name: Discord Interactions Application Commands Stage Instances API
  slug: postman-discord-stage-instances-api
- collection_type: postman
  name: Discord Interactions Application Commands Sticker Packs API
  slug: postman-discord-sticker-packs-api
- collection_type: postman
  name: Discord Interactions Application Commands Stickers API
  slug: postman-discord-stickers-api
- collection_type: postman
  name: Discord Interactions Application Commands User Identity API
  slug: postman-discord-user-identity-api
- collection_type: postman
  name: Discord Interactions Application Commands Users API
  slug: postman-discord-users-api
- collection_type: postman
  name: Discord Interactions Application Commands Voice API
  slug: postman-discord-voice-api
- collection_type: postman
  name: Discord Interactions Application Commands Webhook Events API
  slug: postman-discord-webhook-events-api
- collection_type: postman
  name: Discord Interactions Application Commands Webhooks API
  slug: postman-discord-webhooks-api
- collection_type: open
  name: Discord Interactions Application Commands API
  slug: open-discord-application-commands-api
- collection_type: open
  name: Discord Interactions Application Commands Applications API
  slug: open-discord-applications-api
- collection_type: open
  name: Discord Interactions Application Commands Audit Log API
  slug: open-discord-audit-log-api
- collection_type: open
  name: Discord Interactions Application Commands Auto Moderation API
  slug: open-discord-auto-moderation-api
- collection_type: open
  name: Discord Interactions Application Commands Channels API
  slug: open-discord-channels-api
- collection_type: open
  name: Discord Interactions Application Commands Emojis API
  slug: open-discord-emojis-api
- collection_type: open
  name: Discord Interactions Application Commands Gateway API
  slug: open-discord-gateway-api
- collection_type: open
  name: Discord Interactions Application Commands Guilds API
  slug: open-discord-guilds-api
- collection_type: open
  name: Discord Interactions Application Commands Interaction Responses API
  slug: open-discord-interaction-responses-api
- collection_type: open
  name: Discord Application Commands Interactions API
  slug: open-discord-interactions-api
- collection_type: open
  name: Discord Interactions Application Commands Invites API
  slug: open-discord-invites-api
- collection_type: open
  name: Discord Linked Roles API
  slug: open-discord-linked-roles-api
- collection_type: open
  name: Discord Interactions Application Commands Members API
  slug: open-discord-members-api
- collection_type: open
  name: Discord Interactions Application Commands Messages API
  slug: open-discord-messages-api
- collection_type: open
  name: Discord Interactions Application Commands OAuth2 API
  slug: open-discord-oauth2-api
- collection_type: open
  name: Discord REST API
  slug: open-discord-rest-api
- collection_type: open
  name: Discord Interactions Application Commands Role Connections API
  slug: open-discord-role-connections-api
- collection_type: open
  name: Discord Interactions Application Commands Roles API
  slug: open-discord-roles-api
- collection_type: open
  name: Discord Interactions Application Commands Scheduled Events API
  slug: open-discord-scheduled-events-api
- collection_type: open
  name: Discord Interactions Application Commands Stage Instances API
  slug: open-discord-stage-instances-api
- collection_type: open
  name: Discord Interactions Application Commands Sticker Packs API
  slug: open-discord-sticker-packs-api
- collection_type: open
  name: Discord Interactions Application Commands Stickers API
  slug: open-discord-stickers-api
- collection_type: open
  name: Discord Interactions Application Commands User Identity API
  slug: open-discord-user-identity-api
- collection_type: open
  name: Discord Interactions Application Commands Users API
  slug: open-discord-users-api
- collection_type: open
  name: Discord Interactions Application Commands Voice API
  slug: open-discord-voice-api
- collection_type: open
  name: Discord Interactions Application Commands Webhook Events API
  slug: open-discord-webhook-events-api
- collection_type: open
  name: Discord Interactions Application Commands Webhooks API
  slug: open-discord-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/discord/rate-limits/discord-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/discord-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/discord/rules/discord-rules.yml
  title: ''
  type: Spectral
  url: rules/discord-rules.yml
- group: design
  href: https://artifacts.apis.io/discord/rules/discord-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/discord-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/discord/rules/discord-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/discord-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/discord/vocabulary/discord-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/discord-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/discord/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/discord/data-model/discord-data-model.yml
  title: ''
  type: DataModel
  url: data-model/discord-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://discord.com/security
- group: design
  href: https://artifacts.apis.io/discord/errors/discord-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/discord-problem-types.yml
- group: design
  href: https://artifacts.apis.io/discord/conformance/discord-conformance.yml
  title: ''
  type: Conformance
  url: conformance/discord-conformance.yml
- group: other
  href: https://artifacts.apis.io/discord/overlays/discord-applications-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/discord-applications-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/discord/hosts/discord-hosts.yml
  title: ''
  type: Hosts
  url: hosts/discord-hosts.yml
- group: build
  href: https://artifacts.apis.io/discord/integrations/discord-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/discord-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/discord/vendors/discord-vendors.yml
  title: ''
  type: Vendors
  url: vendors/discord-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/discord/plans/discord-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/discord-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/discord/finops/discord-finops.yml
  title: ''
  type: FinOps
  url: finops/discord-finops.yml
- group: other
  href: https://artifacts.apis.io/discord/vendor-facets/discord-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/discord-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://www.discord.com/
- group: other
  href: https://artifacts.apis.io/discord/capabilities/discord-capability-edges.yml
  title: Discord Business Capability Map
  type: CapabilityMap
  url: capabilities/discord-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/discord/embedded-app-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/discord/embedded-app-sdk/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/discord/embedded-app-sdk/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/discord/overview
- group: agent
  href: https://artifacts.apis.io/discord/agentic-access/discord-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/discord-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/discord/security/discord-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/discord-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/discord/security/discord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/discord-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/discord/authentication/discord-authentication.yml
  title: ''
  type: Authentication
  url: authentication/discord-authentication.yml
- group: auth
  href: https://artifacts.apis.io/discord/scopes/discord-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/discord-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/discord
- group: start
  title: ''
  type: Portal
  url: https://discord.com/developers/applications
- group: commercial
  title: ''
  type: TermsOfService
  url: https://discord.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://discord.com/privacy
- group: commercial
  title: ''
  type: Developer Terms
  url: https://discord.com/developers/docs/policies-and-agreements/developer-terms-of-service
- group: docs
  title: ''
  type: Community Guidelines
  url: https://discord.com/guidelines
- group: company
  title: ''
  type: Blog
  url: https://discord.com/blog
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/discord
- group: docs
  title: ''
  type: Documentation
  url: https://discord.com/developers/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://discord.com/developers/docs/quick-start/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://discord.com/developers/docs/change-log
- group: operate
  title: ''
  type: StatusPage
  url: https://discordstatus.com/
- group: operate
  title: ''
  type: Support
  url: https://support-dev.discord.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/discord
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/discord/discord-api-docs
- group: docs
  title: ''
  type: OpenAPI
  url: https://github.com/discord/discord-api-spec
- group: operate
  title: ''
  type: RateLimits
  url: https://discord.com/developers/docs/topics/rate-limits
- group: other
  title: ''
  type: Permissions
  url: https://discord.com/developers/docs/topics/permissions
- group: auth
  title: ''
  type: Authentication
  url: https://discord.com/developers/docs/topics/oauth2
- group: design
  title: ''
  type: ErrorCodes
  url: https://discord.com/developers/docs/topics/opcodes-and-status-codes
- group: operate
  title: ''
  type: CommunityResources
  url: https://discord.com/developers/docs/developer-tools/community-resources
- group: docs
  title: ''
  type: Documentation
  url: https://discord.com/developers/docs/topics/threads
- group: docs
  title: ''
  type: Documentation
  url: https://discord.com/developers/docs/topics/teams
- group: docs
  title: ''
  type: Documentation
  url: https://discord.com/developers/docs/topics/voice-connections
- group: other
  title: ''
  type: Monetization
  url: https://discord.com/developers/docs/monetization/overview
- group: other
  title: ''
  type: Discovery
  url: https://discord.com/developers/docs/discovery/overview
- group: other
  title: ''
  type: RichPresence
  url: https://discord.com/developers/docs/rich-presence/overview
- group: other
  title: ''
  type: Branding
  url: https://discord.com/branding
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/discord-developers
- group: other
  title: ''
  type: DeveloperPolicy
  url: https://discord.com/developers/docs/policies/developer-policy
- group: commercial
  title: ''
  type: DeveloperTermsOfService
  url: https://discord.com/developers/docs/policies/developer-terms-of-service
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/discord-api
- group: build
  title: ''
  type: Game SDK
  url: https://discord.com/developers/docs/game-sdk/sdk-starter-guide
- group: learn
  title: ''
  type: Tutorials
  url: https://discord.com/developers/docs/tutorials/hosting-on-cloudflare-workers
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/discord
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Discord
- group: other
  title: ''
  type: Safety
  url: https://discord.com/safety
- group: other
  title: ''
  type: Developer Policy
  url: https://discord.com/developers/docs/policies-and-agreements/developer-policy
- group: docs
  href: https://artifacts.apis.io/discord/json-schema/discord-guild-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/discord-guild-schema.json
- group: docs
  href: https://artifacts.apis.io/discord/json-schema/discord-channel-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/discord-channel-schema.json
- group: docs
  href: https://artifacts.apis.io/discord/json-schema/discord-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/discord-message-schema.json
- group: docs
  href: https://artifacts.apis.io/discord/json-schema/discord-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/discord-user-schema.json
- group: docs
  href: https://artifacts.apis.io/discord/json-schema/discord-role-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/discord-role-schema.json
- group: docs
  href: https://artifacts.apis.io/discord/json-schema/discord-emoji-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/discord-emoji-schema.json
- group: docs
  href: https://artifacts.apis.io/discord/json-schema/discord-webhook-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/discord-webhook-schema.json
- group: design
  href: https://artifacts.apis.io/discord/json-ld/discord-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/discord-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/discord/terms/discord-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/discord-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/discord/privacy/discord-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/discord-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/discord/eligibility/discord-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/discord-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/discord/ai-preferences/discord-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/discord-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/discord/data-license/discord-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/discord-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/discord/claude-code-tutorial
created: '2024-04-14'
description: Discord is a voice, video and text communication service used by hundreds of millions of people to hang out and talk with their communities and friends.
features:
- Free Discord with 25 MB upload limit and unlimited servers
- Nitro Basic at $2.99/mo or $29.99/yr with 50 MB uploads
- Nitro at $9.99/mo or $99.99/yr with 500 MB uploads and 2 server boosts
- Discord Bot API free for developers
- 'Global bot rate limit: 50 req/sec'
- Per-route bucket-based rate limits with X-RateLimit-Bucket headers
- 'Webhook execute: 5 req per 2 seconds'
- 'Identify (gateway): 1 per 5 seconds, 1,000 per day'
- 'Invalid request limit: 10,000 per 10 minutes per IP'
- REST API at discord.com/api/v10
- Gateway WebSocket for realtime events
- Voice gateway for voice/video
- Slash commands and interactions API
- Application commands (chat, user, message)
- OAuth 2.0 with bot/identify/guilds scopes
- Custom embeds, components, modals
finops:
- has_sources: true
  method: generated
  name: Discord Finops
  primary_unit: ''
  service_category: Communities
  slug: discord-finops
  template: false
image: https://discord.com/assets/fc0b01fe10a0b8c602fb0106d8189d9b.png
json_schemas:
- name: AccessTokenResponse
  property_count: 7
  slug: discord-access-token-response
- name: AccessTokenResponse
  property_count: 7
  slug: discord-accesstokenresponse
- name: AccountResponse
  property_count: 2
  slug: discord-accountresponse
- name: ActionRow
  property_count: 2
  slug: discord-actionrow
- name: AfkTimeouts
  property_count: 0
  slug: discord-afktimeouts
- name: AllowedMentionTypes
  property_count: 0
  slug: discord-allowedmentiontypes
- name: ApplicationCommandAutocompleteCallbackRequest
  property_count: 2
  slug: discord-application-command-autocomplete-callback-request
- name: ApplicationCommandCreateRequest
  property_count: 11
  slug: discord-application-command-create-request
- name: ApplicationCommandPatchRequestPartial
  property_count: 10
  slug: discord-application-command-patch-request-partial
- name: ApplicationCommandResponse
  property_count: 18
  slug: discord-application-command-response
- name: ApplicationCommandUpdateRequest
  property_count: 12
  slug: discord-application-command-update-request
- name: ApplicationFormPartial
  property_count: 17
  slug: discord-application-form-partial
- name: ApplicationIdentityProviderAuthType
  property_count: 0
  slug: discord-application-identity-provider-auth-type
- name: Application
  property_count: 8
  slug: discord-application
- name: ApplicationAuthorizedData
  property_count: 4
  slug: discord-applicationauthorizeddata
- name: ApplicationCommand
  property_count: 14
  slug: discord-applicationcommand
- name: ApplicationCommandAttachmentOption
  property_count: 6
  slug: discord-applicationcommandattachmentoption
- name: ApplicationCommandAttachmentOptionResponse
  property_count: 8
  slug: discord-applicationcommandattachmentoptionresponse
- name: ApplicationCommandAutocompleteCallbackRequest
  property_count: 2
  slug: discord-applicationcommandautocompletecallbackrequest
- name: ApplicationCommandBooleanOption
  property_count: 6
  slug: discord-applicationcommandbooleanoption
- name: ApplicationCommandBooleanOptionResponse
  property_count: 8
  slug: discord-applicationcommandbooleanoptionresponse
- name: ApplicationCommandChannelOption
  property_count: 7
  slug: discord-applicationcommandchanneloption
- name: ApplicationCommandChannelOptionResponse
  property_count: 9
  slug: discord-applicationcommandchanneloptionresponse
- name: ApplicationCommandCreateRequest
  property_count: 8
  slug: discord-applicationcommandcreaterequest
- name: ApplicationCommandIntegerOption
  property_count: 10
  slug: discord-applicationcommandintegeroption
- name: ApplicationCommandIntegerOptionResponse
  property_count: 12
  slug: discord-applicationcommandintegeroptionresponse
- name: ApplicationCommandMentionableOption
  property_count: 6
  slug: discord-applicationcommandmentionableoption
- name: ApplicationCommandMentionableOptionResponse
  property_count: 8
  slug: discord-applicationcommandmentionableoptionresponse
- name: ApplicationCommandNumberOption
  property_count: 10
  slug: discord-applicationcommandnumberoption
- name: ApplicationCommandNumberOptionResponse
  property_count: 12
  slug: discord-applicationcommandnumberoptionresponse
- name: ApplicationCommandOption
  property_count: 14
  slug: discord-applicationcommandoption
- name: ApplicationCommandOptionChoice
  property_count: 3
  slug: discord-applicationcommandoptionchoice
- name: ApplicationCommandOptionIntegerChoice
  property_count: 3
  slug: discord-applicationcommandoptionintegerchoice
- name: ApplicationCommandOptionIntegerChoiceResponse
  property_count: 4
  slug: discord-applicationcommandoptionintegerchoiceresponse
- name: ApplicationCommandOptionNumberChoice
  property_count: 3
  slug: discord-applicationcommandoptionnumberchoice
- name: ApplicationCommandOptionNumberChoiceResponse
  property_count: 4
  slug: discord-applicationcommandoptionnumberchoiceresponse
- name: ApplicationCommandOptionStringChoice
  property_count: 3
  slug: discord-applicationcommandoptionstringchoice
- name: ApplicationCommandOptionStringChoiceResponse
  property_count: 4
  slug: discord-applicationcommandoptionstringchoiceresponse
- name: ApplicationCommandOptionType
  property_count: 0
  slug: discord-applicationcommandoptiontype
- name: ApplicationCommandPatchRequestPartial
  property_count: 7
  slug: discord-applicationcommandpatchrequestpartial
- name: ApplicationCommandPermission
  property_count: 3
  slug: discord-applicationcommandpermission
- name: ApplicationCommandPermissionType
  property_count: 0
  slug: discord-applicationcommandpermissiontype
- name: ApplicationCommandResponse
  property_count: 15
  slug: discord-applicationcommandresponse
- name: ApplicationCommandRoleOption
  property_count: 6
  slug: discord-applicationcommandroleoption
- name: ApplicationCommandRoleOptionResponse
  property_count: 8
  slug: discord-applicationcommandroleoptionresponse
- name: ApplicationCommandStringOption
  property_count: 10
  slug: discord-applicationcommandstringoption
- name: ApplicationCommandStringOptionResponse
  property_count: 12
  slug: discord-applicationcommandstringoptionresponse
- name: ApplicationCommandSubcommandGroupOption
  property_count: 7
  slug: discord-applicationcommandsubcommandgroupoption
- name: ApplicationCommandSubcommandGroupOptionResponse
  property_count: 9
  slug: discord-applicationcommandsubcommandgroupoptionresponse
- name: ApplicationCommandSubcommandOption
  property_count: 7
  slug: discord-applicationcommandsubcommandoption
- name: ApplicationCommandSubcommandOptionResponse
  property_count: 9
  slug: discord-applicationcommandsubcommandoptionresponse
- name: ApplicationCommandType
  property_count: 0
  slug: discord-applicationcommandtype
- name: ApplicationCommandUpdateRequest
  property_count: 9
  slug: discord-applicationcommandupdaterequest
- name: ApplicationCommandUserOption
  property_count: 6
  slug: discord-applicationcommanduseroption
- name: ApplicationCommandUserOptionResponse
  property_count: 8
  slug: discord-applicationcommanduseroptionresponse
- name: ApplicationFormPartial
  property_count: 12
  slug: discord-applicationformpartial
- name: ApplicationIncomingWebhookResponse
  property_count: 8
  slug: discord-applicationincomingwebhookresponse
- name: ApplicationOAuth2InstallParams
  property_count: 2
  slug: discord-applicationoauth2installparams
- name: ApplicationOAuth2InstallParamsResponse
  property_count: 2
  slug: discord-applicationoauth2installparamsresponse
- name: ApplicationResponse
  property_count: 21
  slug: discord-applicationresponse
- name: ApplicationRoleConnection
  property_count: 3
  slug: discord-applicationroleconnection
- name: ApplicationRoleConnectionMetadata
  property_count: 6
  slug: discord-applicationroleconnectionmetadata
- name: ApplicationRoleConnectionsMetadataItemRequest
  property_count: 6
  slug: discord-applicationroleconnectionsmetadataitemrequest
- name: ApplicationRoleConnectionsMetadataItemResponse
  property_count: 6
  slug: discord-applicationroleconnectionsmetadataitemresponse
- name: ApplicationTypes
  property_count: 0
  slug: discord-applicationtypes
- name: ApplicationUserRoleConnectionResponse
  property_count: 3
  slug: discord-applicationuserroleconnectionresponse
- name: Attachment
  property_count: 10
  slug: discord-attachment
- name: AuditLog
  property_count: 6
  slug: discord-auditlog
- name: AuditLogActionTypes
  property_count: 0
  slug: discord-auditlogactiontypes
- name: AuditLogEntryResponse
  property_count: 7
  slug: discord-auditlogentryresponse
- name: AuditLogObjectChangeResponse
  property_count: 3
  slug: discord-auditlogobjectchangeresponse
- name: AuthorizationInformation
  property_count: 4
  slug: discord-authorizationinformation
- name: AutomodActionType
  property_count: 0
  slug: discord-automodactiontype
- name: AutoModerationRule
  property_count: 11
  slug: discord-automoderationrule
- name: AutomodEventType
  property_count: 0
  slug: discord-automodeventtype
- name: AutomodKeywordPresetType
  property_count: 0
  slug: discord-automodkeywordpresettype
- name: AutomodTriggerType
  property_count: 0
  slug: discord-automodtriggertype
- name: AvailableLocalesEnum
  property_count: 0
  slug: discord-availablelocalesenum
- name: Ban
  property_count: 2
  slug: discord-ban
- name: BaseCreateMessageCreateRequest
  property_count: 7
  slug: discord-basecreatemessagecreaterequest
- name: BasicApplicationResponse
  property_count: 8
  slug: discord-basicapplicationresponse
- name: BasicMessageResponse
  property_count: 32
  slug: discord-basicmessageresponse
- name: BlockMessageAction
  property_count: 2
  slug: discord-blockmessageaction
- name: BlockMessageActionMetadata
  property_count: 1
  slug: discord-blockmessageactionmetadata
- name: BlockMessageActionMetadataResponse
  property_count: 1
  slug: discord-blockmessageactionmetadataresponse
- name: BlockMessageActionResponse
  property_count: 2
  slug: discord-blockmessageactionresponse
- name: BotAccountPatchRequest
  property_count: 3
  slug: discord-botaccountpatchrequest
- name: BulkLobbyMemberRequest
  property_count: 5
  slug: discord-bulk-lobby-member-request
- name: BulkBanUsersResponse
  property_count: 2
  slug: discord-bulkbanusersresponse
- name: Button
  property_count: 8
  slug: discord-button
- name: ButtonStyleTypes
  property_count: 0
  slug: discord-buttonstyletypes
- name: ChannelFollowerWebhookResponse
  property_count: 10
  slug: discord-channel-follower-webhook-response
- name: Discord Channel
  property_count: 28
  slug: discord-channel
- name: ChannelFollowerResponse
  property_count: 2
  slug: discord-channelfollowerresponse
- name: ChannelFollowerWebhookResponse
  property_count: 10
  slug: discord-channelfollowerwebhookresponse
- name: ChannelPermissionOverwriteRequest
  property_count: 4
  slug: discord-channelpermissionoverwriterequest
- name: ChannelPermissionOverwriteResponse
  property_count: 4
  slug: discord-channelpermissionoverwriteresponse
- name: ChannelPermissionOverwrites
  property_count: 0
  slug: discord-channelpermissionoverwrites
- name: ChannelSelect
  property_count: 8
  slug: discord-channelselect
- name: ChannelSelectDefaultValue
  property_count: 2
  slug: discord-channelselectdefaultvalue
- name: ChannelTypes
  property_count: 0
  slug: discord-channeltypes
- name: CommandPermissionResponse
  property_count: 3
  slug: discord-commandpermissionresponse
- name: CommandPermissionsResponse
  property_count: 4
  slug: discord-commandpermissionsresponse
- name: Component
  property_count: 12
  slug: discord-component
- name: ConnectedAccountResponse
  property_count: 10
  slug: discord-connected-account-response
- name: ConnectedAccountGuildResponse
  property_count: 3
  slug: discord-connectedaccountguildresponse
- name: ConnectedAccountIntegrationResponse
  property_count: 4
  slug: discord-connectedaccountintegrationresponse
- name: ConnectedAccountProviders
  property_count: 0
  slug: discord-connectedaccountproviders
- name: ConnectedAccountResponse
  property_count: 10
  slug: discord-connectedaccountresponse
- name: ConnectedAccountVisibility
  property_count: 0
  slug: discord-connectedaccountvisibility
- name: Connection
  property_count: 9
  slug: discord-connection
- name: CreateMessageInteractionCallbackRequest
  property_count: 2
  slug: discord-create-message-interaction-callback-request
- name: CreateApplicationCommandRequest
  property_count: 9
  slug: discord-createapplicationcommandrequest
- name: CreateAutoModerationRuleRequest
  property_count: 8
  slug: discord-createautomoderationrulerequest
- name: CreateChannelRequest
  property_count: 13
  slug: discord-createchannelrequest
- name: CreatedThreadResponse
  property_count: 21
  slug: discord-createdthreadresponse
- name: CreateEntitlementRequestData
  property_count: 3
  slug: discord-createentitlementrequestdata
- name: CreateForumThreadRequest
  property_count: 5
  slug: discord-createforumthreadrequest
- name: CreateGroupDMInviteRequest
  property_count: 1
  slug: discord-creategroupdminviterequest
- name: CreateGuildChannelRequest
  property_count: 18
  slug: discord-createguildchannelrequest
- name: CreateGuildInviteRequest
  property_count: 7
  slug: discord-createguildinviterequest
- name: CreateGuildRequest
  property_count: 11
  slug: discord-createguildrequest
- name: CreateGuildRequestChannelItem
  property_count: 19
  slug: discord-createguildrequestchannelitem
- name: CreateGuildRequestRoleItem
  property_count: 7
  slug: discord-createguildrequestroleitem
- name: CreateInviteRequest
  property_count: 7
  slug: discord-createinviterequest
- name: CreateMessageInteractionCallbackRequest
  property_count: 2
  slug: discord-createmessageinteractioncallbackrequest
- name: CreateMessageRequest
  property_count: 4
  slug: discord-createmessagerequest
- name: CreateOrUpdateThreadTagRequest
  property_count: 4
  slug: discord-createorupdatethreadtagrequest
- name: CreatePrivateChannelRequest
  property_count: 3
  slug: discord-createprivatechannelrequest
- name: CreateRoleRequest
  property_count: 7
  slug: discord-createrolerequest
- name: CreateScheduledEventRequest
  property_count: 9
  slug: discord-createscheduledeventrequest
- name: CreateTextThreadWithMessageRequest
  property_count: 3
  slug: discord-createtextthreadwithmessagerequest
- name: CreateTextThreadWithoutMessageRequest
  property_count: 5
  slug: discord-createtextthreadwithoutmessagerequest
- name: DefaultKeywordListTriggerMetadata
  property_count: 2
  slug: discord-defaultkeywordlisttriggermetadata
- name: DefaultKeywordListTriggerMetadataResponse
  property_count: 2
  slug: discord-defaultkeywordlisttriggermetadataresponse
- name: DefaultKeywordListUpsertRequest
  property_count: 8
  slug: discord-defaultkeywordlistupsertrequest
- name: DefaultKeywordListUpsertRequestPartial
  property_count: 8
  slug: discord-defaultkeywordlistupsertrequestpartial
- name: DefaultKeywordRuleResponse
  property_count: 11
  slug: discord-defaultkeywordruleresponse
- name: DefaultReactionEmojiResponse
  property_count: 2
  slug: discord-defaultreactionemojiresponse
- name: DiscordIntegrationResponse
  property_count: 8
  slug: discord-discordintegrationresponse
- name: EditApplicationCommandRequest
  property_count: 6
  slug: discord-editapplicationcommandrequest
- name: EditMessageRequest
  property_count: 3
  slug: discord-editmessagerequest
- name: Embed
  property_count: 5
  slug: discord-embed
- name: Discord Emoji
  property_count: 8
  slug: discord-emoji
- name: EmojiResponse
  property_count: 8
  slug: discord-emojiresponse
- name: EntitlementResponse
  property_count: 14
  slug: discord-entitlement-response
- name: Entitlement
  property_count: 9
  slug: discord-entitlement
- name: EntitlementCreateData
  property_count: 9
  slug: discord-entitlementcreatedata
- name: EntitlementOwnerTypes
  property_count: 0
  slug: discord-entitlementownertypes
- name: EntitlementResponse
  property_count: 12
  slug: discord-entitlementresponse
- name: EntitlementTenantFulfillmentStatusResponse
  property_count: 0
  slug: discord-entitlementtenantfulfillmentstatusresponse
- name: EntitlementTypes
  property_count: 0
  slug: discord-entitlementtypes
- name: EntityMetadataExternal
  property_count: 1
  slug: discord-entitymetadataexternal
- name: EntityMetadataExternalResponse
  property_count: 1
  slug: discord-entitymetadataexternalresponse
- name: EntityMetadataStageInstance
  property_count: 0
  slug: discord-entitymetadatastageinstance
- name: EntityMetadataStageInstanceResponse
  property_count: 0
  slug: discord-entitymetadatastageinstanceresponse
- name: EntityMetadataVoice
  property_count: 0
  slug: discord-entitymetadatavoice
- name: EntityMetadataVoiceResponse
  property_count: 0
  slug: discord-entitymetadatavoiceresponse
- name: Error
  property_count: 2
  slug: discord-error
- name: ErrorDetails
  property_count: 0
  slug: discord-errordetails
- name: ErrorResponse
  property_count: 1
  slug: discord-errorresponse
- name: ExecuteWebhookRequest
  property_count: 9
  slug: discord-executewebhookrequest
- name: ExternalScheduledEventResponse
  property_count: 19
  slug: discord-external-scheduled-event-response
- name: ExternalConnectionIntegrationResponse
  property_count: 14
  slug: discord-externalconnectionintegrationresponse
- name: ExternalScheduledEventCreateRequest
  property_count: 9
  slug: discord-externalscheduledeventcreaterequest
- name: ExternalScheduledEventPatchRequestPartial
  property_count: 10
  slug: discord-externalscheduledeventpatchrequestpartial
- name: ExternalScheduledEventResponse
  property_count: 17
  slug: discord-externalscheduledeventresponse
- name: FlagToChannelAction
  property_count: 2
  slug: discord-flagtochannelaction
- name: FlagToChannelActionMetadata
  property_count: 1
  slug: discord-flagtochannelactionmetadata
- name: FlagToChannelActionMetadataResponse
  property_count: 1
  slug: discord-flagtochannelactionmetadataresponse
- name: FlagToChannelActionResponse
  property_count: 2
  slug: discord-flagtochannelactionresponse
- name: ForumLayout
  property_count: 0
  slug: discord-forumlayout
- name: ForumTagResponse
  property_count: 5
  slug: discord-forumtagresponse
- name: FriendInviteResponse
  property_count: 12
  slug: discord-friend-invite-response
- name: FriendInviteResponse
  property_count: 12
  slug: discord-friendinviteresponse
- name: GatewayBotResponse
  property_count: 3
  slug: discord-gateway-bot-response
- name: GatewayResponse
  property_count: 1
  slug: discord-gateway-response
- name: GatewayBotResponse
  property_count: 3
  slug: discord-gatewaybotresponse
- name: GatewayBotSessionStartLimitResponse
  property_count: 4
  slug: discord-gatewaybotsessionstartlimitresponse
- name: GatewayResponse
  property_count: 1
  slug: discord-gatewayresponse
- name: GithubWebhook
  property_count: 20
  slug: discord-github-webhook
- name: GithubAuthor
  property_count: 2
  slug: discord-githubauthor
- name: GithubCheckApp
  property_count: 1
  slug: discord-githubcheckapp
- name: GithubCheckPullRequest
  property_count: 1
  slug: discord-githubcheckpullrequest
- name: GithubCheckRun
  property_count: 7
  slug: discord-githubcheckrun
- name: GithubCheckRunOutput
  property_count: 2
  slug: discord-githubcheckrunoutput
- name: GithubCheckSuite
  property_count: 5
  slug: discord-githubchecksuite
- name: GithubComment
  property_count: 5
  slug: discord-githubcomment
- name: GithubCommit
  property_count: 4
  slug: discord-githubcommit
- name: GithubDiscussion
  property_count: 6
  slug: discord-githubdiscussion
- name: GithubIssue
  property_count: 7
  slug: discord-githubissue
- name: GithubRelease
  property_count: 4
  slug: discord-githubrelease
- name: GithubRepository
  property_count: 4
  slug: discord-githubrepository
- name: GithubReview
  property_count: 4
  slug: discord-githubreview
- name: GithubUser
  property_count: 4
  slug: discord-githubuser
- name: GithubWebhook
  property_count: 20
  slug: discord-githubwebhook
- name: GroupDMInviteResponse
  property_count: 8
  slug: discord-group-dminvite-response
- name: GroupDMInviteResponse
  property_count: 8
  slug: discord-groupdminviteresponse
- name: GuildChannelResponse
  property_count: 25
  slug: discord-guild-channel-response
- name: GuildIncomingWebhookResponse
  property_count: 10
  slug: discord-guild-incoming-webhook-response
- name: GuildInviteResponse
  property_count: 24
  slug: discord-guild-invite-response
- name: GuildResponse
  property_count: 41
  slug: discord-guild-response
- name: Discord Guild
  property_count: 39
  slug: discord-guild
- name: GuildStickerResponse
  property_count: 9
  slug: discord-guild-sticker-response
- name: GuildWithCountsResponse
  property_count: 43
  slug: discord-guild-with-counts-response
- name: GuildApplicationCommandPermissions
  property_count: 4
  slug: discord-guildapplicationcommandpermissions
- name: GuildAuditLogResponse
  property_count: 8
  slug: discord-guildauditlogresponse
- name: GuildBanResponse
  property_count: 2
  slug: discord-guildbanresponse
- name: GuildChannelResponse
  property_count: 24
  slug: discord-guildchannelresponse
- name: GuildCreateRequest
  property_count: 14
  slug: discord-guildcreaterequest
- name: GuildExplicitContentFilterTypes
  property_count: 0
  slug: discord-guildexplicitcontentfiltertypes
- name: GuildFeatures
  property_count: 0
  slug: discord-guildfeatures
- name: GuildHomeSettingsResponse
  property_count: 5
  slug: discord-guildhomesettingsresponse
- name: GuildIncomingWebhookResponse
  property_count: 10
  slug: discord-guildincomingwebhookresponse
- name: GuildInviteResponse
  property_count: 21
  slug: discord-guildinviteresponse
- name: GuildMember
  property_count: 11
  slug: discord-guildmember
- name: GuildMemberResponse
  property_count: 12
  slug: discord-guildmemberresponse
- name: GuildMFALevel
  property_count: 0
  slug: discord-guildmfalevel
- name: GuildMFALevelResponse
  property_count: 1
  slug: discord-guildmfalevelresponse
- name: GuildNSFWContentLevel
  property_count: 0
  slug: discord-guildnsfwcontentlevel
- name: GuildOnboardingMode
  property_count: 0
  slug: discord-guildonboardingmode
- name: GuildOnboardingResponse
  property_count: 4
  slug: discord-guildonboardingresponse
- name: GuildPatchRequestPartial
  property_count: 22
  slug: discord-guildpatchrequestpartial
- name: GuildPreview
  property_count: 11
  slug: discord-guildpreview
- name: GuildPreviewResponse
  property_count: 12
  slug: discord-guildpreviewresponse
- name: GuildProductPurchaseResponse
  property_count: 2
  slug: discord-guildproductpurchaseresponse
- name: GuildPruneResponse
  property_count: 1
  slug: discord-guildpruneresponse
- name: GuildResponse
  property_count: 39
  slug: discord-guildresponse
- name: GuildRoleResponse
  property_count: 12
  slug: discord-guildroleresponse
- name: GuildRoleTagsResponse
  property_count: 6
  slug: discord-guildroletagsresponse
- name: GuildScheduledEvent
  property_count: 16
  slug: discord-guildscheduledevent
- name: GuildScheduledEventEntityTypes
  property_count: 0
  slug: discord-guildscheduledevententitytypes
- name: GuildScheduledEventPrivacyLevels
  property_count: 0
  slug: discord-guildscheduledeventprivacylevels
- name: GuildScheduledEventStatuses
  property_count: 0
  slug: discord-guildscheduledeventstatuses
- name: GuildStickerResponse
  property_count: 9
  slug: discord-guildstickerresponse
- name: GuildSubscriptionIntegrationResponse
  property_count: 5
  slug: discord-guildsubscriptionintegrationresponse
- name: GuildTemplateChannelResponse
  property_count: 20
  slug: discord-guildtemplatechannelresponse
- name: GuildTemplateChannelTags
  property_count: 4
  slug: discord-guildtemplatechanneltags
- name: GuildTemplateResponse
  property_count: 11
  slug: discord-guildtemplateresponse
- name: GuildTemplateRoleResponse
  property_count: 8
  slug: discord-guildtemplateroleresponse
- name: GuildTemplateSnapshotResponse
  property_count: 13
  slug: discord-guildtemplatesnapshotresponse
- name: GuildWelcomeChannel
  property_count: 4
  slug: discord-guildwelcomechannel
- name: GuildWelcomeScreenChannelResponse
  property_count: 4
  slug: discord-guildwelcomescreenchannelresponse
- name: GuildWelcomeScreenResponse
  property_count: 2
  slug: discord-guildwelcomescreenresponse
- name: GuildWithCountsResponse
  property_count: 41
  slug: discord-guildwithcountsresponse
- name: IconEmojiResponse
  property_count: 0
  slug: discord-iconemojiresponse
- name: IncomingWebhookRequestPartial
  property_count: 12
  slug: discord-incoming-webhook-request-partial
- name: IncomingWebhookUpdateRequestPartial
  property_count: 7
  slug: discord-incoming-webhook-update-request-partial
- name: IncomingWebhookInteractionRequest
  property_count: 7
  slug: discord-incomingwebhookinteractionrequest
- name: IncomingWebhookRequestPartial
  property_count: 11
  slug: discord-incomingwebhookrequestpartial
- name: IncomingWebhookUpdateForInteractionCallbackRequestPartial
  property_count: 6
  slug: discord-incomingwebhookupdateforinteractioncallbackrequestpartial
- name: IncomingWebhookUpdateRequestPartial
  property_count: 6
  slug: discord-incomingwebhookupdaterequestpartial
- name: InnerErrors
  property_count: 1
  slug: discord-innererrors
- name: InputText
  property_count: 9
  slug: discord-inputtext
- name: Int53Type
  property_count: 0
  slug: discord-int53type
- name: IntegrationApplicationResponse
  property_count: 8
  slug: discord-integrationapplicationresponse
- name: IntegrationExpireBehaviorTypes
  property_count: 0
  slug: discord-integrationexpirebehaviortypes
- name: IntegrationExpireGracePeriodTypes
  property_count: 0
  slug: discord-integrationexpiregraceperiodtypes
- name: IntegrationTypes
  property_count: 0
  slug: discord-integrationtypes
- name: InteractionCallbackResponse
  property_count: 2
  slug: discord-interaction-callback-response
- name: InteractionApplicationCommandAutocompleteCallbackIntegerData
  property_count: 1
  slug: discord-interactionapplicationcommandautocompletecallbackintegerdata
- name: InteractionApplicationCommandAutocompleteCallbackNumberData
  property_count: 1
  slug: discord-interactionapplicationcommandautocompletecallbacknumberdata
- name: InteractionApplicationCommandAutocompleteCallbackStringData
  property_count: 1
  slug: discord-interactionapplicationcommandautocompletecallbackstringdata
- name: InteractionCallbackData
  property_count: 9
  slug: discord-interactioncallbackdata
- name: InteractionCallbackResponse
  property_count: 2
  slug: discord-interactioncallbackresponse
- name: InteractionCallbackTypes
  property_count: 0
  slug: discord-interactioncallbacktypes
- name: InteractionResponse
  property_count: 2
  slug: discord-interactionresponse
- name: InteractionTypes
  property_count: 0
  slug: discord-interactiontypes
- name: Invite
  property_count: 14
  slug: discord-invite
- name: InviteApplicationResponse
  property_count: 21
  slug: discord-inviteapplicationresponse
- name: InviteChannelRecipientResponse
  property_count: 1
  slug: discord-invitechannelrecipientresponse
- name: InviteChannelResponse
  property_count: 5
  slug: discord-invitechannelresponse
- name: InviteGuildResponse
  property_count: 12
  slug: discord-inviteguildresponse
- name: InviteStageInstanceResponse
  property_count: 4
  slug: discord-invitestageinstanceresponse
- name: InviteTargetTypes
  property_count: 0
  slug: discord-invitetargettypes
- name: InviteTypes
  property_count: 0
  slug: discord-invitetypes
- name: KeywordRuleResponse
  property_count: 11
  slug: discord-keywordruleresponse
- name: KeywordTriggerMetadata
  property_count: 3
  slug: discord-keywordtriggermetadata
- name: KeywordTriggerMetadataResponse
  property_count: 3
  slug: discord-keywordtriggermetadataresponse
- name: KeywordUpsertRequest
  property_count: 8
  slug: discord-keywordupsertrequest
- name: KeywordUpsertRequestPartial
  property_count: 8
  slug: discord-keywordupsertrequestpartial
- name: LobbyMemberRequest
  property_count: 4
  slug: discord-lobby-member-request
- name: LobbyMemberResponse
  property_count: 4
  slug: discord-lobby-member-response
- name: LobbyMessageResponse
  property_count: 11
  slug: discord-lobby-message-response
- name: LobbyResponse
  property_count: 7
  slug: discord-lobby-response
- name: MentionableSelect
  property_count: 7
  slug: discord-mentionableselect
- name: MentionSpamRuleResponse
  property_count: 11
  slug: discord-mentionspamruleresponse
- name: MentionSpamTriggerMetadata
  property_count: 2
  slug: discord-mentionspamtriggermetadata
- name: MentionSpamTriggerMetadataResponse
  property_count: 1
  slug: discord-mentionspamtriggermetadataresponse
- name: MentionSpamUpsertRequest
  property_count: 8
  slug: discord-mentionspamupsertrequest
- name: MentionSpamUpsertRequestPartial
  property_count: 8
  slug: discord-mentionspamupsertrequestpartial
- name: MessageCreateRequest
  property_count: 13
  slug: discord-message-create-request
- name: MessageResponse
  property_count: 40
  slug: discord-message-response
- name: Discord Message
  property_count: 24
  slug: discord-message
- name: MessageActivityResponse
  property_count: 0
  slug: discord-messageactivityresponse
- name: MessageAllowedMentionsRequest
  property_count: 4
  slug: discord-messageallowedmentionsrequest
- name: MessageAttachmentRequest
  property_count: 4
  slug: discord-messageattachmentrequest
- name: MessageAttachmentResponse
  property_count: 16
  slug: discord-messageattachmentresponse
- name: MessageCallResponse
  property_count: 2
  slug: discord-messagecallresponse
- name: MessageComponentActionRowResponse
  property_count: 3
  slug: discord-messagecomponentactionrowresponse
- name: MessageComponentButtonResponse
  property_count: 8
  slug: discord-messagecomponentbuttonresponse
- name: MessageComponentChannelSelectResponse
  property_count: 8
  slug: discord-messagecomponentchannelselectresponse
- name: MessageComponentEmojiResponse
  property_count: 3
  slug: discord-messagecomponentemojiresponse
- name: MessageComponentInputTextResponse
  property_count: 10
  slug: discord-messagecomponentinputtextresponse
- name: MessageComponentMentionableSelectResponse
  property_count: 7
  slug: discord-messagecomponentmentionableselectresponse
- name: MessageComponentRoleSelectResponse
  property_count: 7
  slug: discord-messagecomponentroleselectresponse
- name: MessageComponentStringSelectResponse
  property_count: 8
  slug: discord-messagecomponentstringselectresponse
- name: MessageComponentTypes
  property_count: 0
  slug: discord-messagecomponenttypes
- name: MessageComponentUserSelectResponse
  property_count: 7
  slug: discord-messagecomponentuserselectresponse
- name: MessageCreateRequest
  property_count: 10
  slug: discord-messagecreaterequest
- name: MessageEditRequestPartial
  property_count: 7
  slug: discord-messageeditrequestpartial
- name: MessageEmbedAuthorResponse
  property_count: 4
  slug: discord-messageembedauthorresponse
- name: MessageEmbedFieldResponse
  property_count: 3
  slug: discord-messageembedfieldresponse
- name: MessageEmbedFooterResponse
  property_count: 3
  slug: discord-messageembedfooterresponse
- name: MessageEmbedImageResponse
  property_count: 6
  slug: discord-messageembedimageresponse
- name: MessageEmbedProviderResponse
  property_count: 2
  slug: discord-messageembedproviderresponse
- name: MessageEmbedResponse
  property_count: 13
  slug: discord-messageembedresponse
- name: MessageEmbedVideoResponse
  property_count: 6
  slug: discord-messageembedvideoresponse
- name: MessageInteractionResponse
  property_count: 5
  slug: discord-messageinteractionresponse
- name: MessageMentionChannelResponse
  property_count: 4
  slug: discord-messagementionchannelresponse
- name: MessageReactionCountDetailsResponse
  property_count: 2
  slug: discord-messagereactioncountdetailsresponse
- name: MessageReactionEmojiResponse
  property_count: 3
  slug: discord-messagereactionemojiresponse
- name: MessageReactionResponse
  property_count: 6
  slug: discord-messagereactionresponse
- name: MessageReferenceRequest
  property_count: 5
  slug: discord-messagereferencerequest
- name: MessageReferenceResponse
  property_count: 4
  slug: discord-messagereferenceresponse
- name: MessageReferenceType
  property_count: 0
  slug: discord-messagereferencetype
- name: MessageResponse
  property_count: 34
  slug: discord-messageresponse
- name: MessageRoleSubscriptionDataResponse
  property_count: 4
  slug: discord-messagerolesubscriptiondataresponse
- name: MessageStickerItemResponse
  property_count: 3
  slug: discord-messagestickeritemresponse
- name: MessageType
  property_count: 0
  slug: discord-messagetype
- name: MetadataItemTypes
  property_count: 0
  slug: discord-metadataitemtypes
- name: MLSpamRuleResponse
  property_count: 11
  slug: discord-mlspamruleresponse
- name: MLSpamTriggerMetadata
  property_count: 0
  slug: discord-mlspamtriggermetadata
- name: MLSpamTriggerMetadataResponse
  property_count: 0
  slug: discord-mlspamtriggermetadataresponse
- name: MLSpamUpsertRequest
  property_count: 8
  slug: discord-mlspamupsertrequest
- name: MLSpamUpsertRequestPartial
  property_count: 8
  slug: discord-mlspamupsertrequestpartial
- name: ModalInteractionCallbackRequest
  property_count: 2
  slug: discord-modal-interaction-callback-request
- name: ModalInteractionCallbackData
  property_count: 3
  slug: discord-modalinteractioncallbackdata
- name: ModalInteractionCallbackRequest
  property_count: 2
  slug: discord-modalinteractioncallbackrequest
- name: ModifyChannelRequest
  property_count: 13
  slug: discord-modifychannelrequest
- name: ModifyGuildRequest
  property_count: 19
  slug: discord-modifyguildrequest
- name: MyGuildResponse
  property_count: 8
  slug: discord-myguildresponse
- name: NewMemberActionResponse
  property_count: 6
  slug: discord-newmemberactionresponse
- name: NewMemberActionType
  property_count: 0
  slug: discord-newmemberactiontype
- name: OAuth2GetAuthorizationResponse
  property_count: 4
  slug: discord-oauth2-get-authorization-response
- name: OAuth2GetKeys
  property_count: 1
  slug: discord-oauth2-get-keys
- name: OAuth2GetOpenIDConnectUserInfoResponse
  property_count: 7
  slug: discord-oauth2-get-open-idconnect-user-info-response
- name: OAuth2GetAuthorizationResponse
  property_count: 4
  slug: discord-oauth2getauthorizationresponse
- name: OAuth2GetKeys
  property_count: 1
  slug: discord-oauth2getkeys
- name: OAuth2Key
  property_count: 6
  slug: discord-oauth2key
- name: OAuth2Scopes
  property_count: 0
  slug: discord-oauth2scopes
- name: OnboardingPromptOptionRequest
  property_count: 8
  slug: discord-onboardingpromptoptionrequest
- name: OnboardingPromptOptionResponse
  property_count: 6
  slug: discord-onboardingpromptoptionresponse
- name: OnboardingPromptResponse
  property_count: 7
  slug: discord-onboardingpromptresponse
- name: OnboardingPromptType
  property_count: 0
  slug: discord-onboardingprompttype
- name: Overwrite
  property_count: 4
  slug: discord-overwrite
- name: PartialDiscordIntegrationResponse
  property_count: 5
  slug: discord-partialdiscordintegrationresponse
- name: PartialExternalConnectionIntegrationResponse
  property_count: 4
  slug: discord-partialexternalconnectionintegrationresponse
- name: PartialGuild
  property_count: 6
  slug: discord-partialguild
- name: PartialGuildSubscriptionIntegrationResponse
  property_count: 4
  slug: discord-partialguildsubscriptionintegrationresponse
- name: PongInteractionCallbackRequest
  property_count: 1
  slug: discord-ponginteractioncallbackrequest
- name: PremiumGuildTiers
  property_count: 0
  slug: discord-premiumguildtiers
- name: PremiumTypes
  property_count: 0
  slug: discord-premiumtypes
- name: PrivateApplicationResponse
  property_count: 38
  slug: discord-private-application-response
- name: PrivateGroupChannelResponse
  property_count: 11
  slug: discord-private-group-channel-response
- name: PrivateGuildMemberResponse
  property_count: 15
  slug: discord-private-guild-member-response
- name: PrivateApplicationResponse
  property_count: 27
  slug: discord-privateapplicationresponse
- name: PrivateChannelRequestPartial
  property_count: 2
  slug: discord-privatechannelrequestpartial
- name: PrivateChannelResponse
  property_count: 6
  slug: discord-privatechannelresponse
- name: PrivateGroupChannelResponse
  property_count: 11
  slug: discord-privategroupchannelresponse
- name: PrivateGuildMemberResponse
  property_count: 13
  slug: discord-privateguildmemberresponse
- name: ProvisionalTokenResponse
  property_count: 8
  slug: discord-provisional-token-response
- name: PurchaseNotificationResponse
  property_count: 2
  slug: discord-purchasenotificationresponse
- name: PurchaseType
  property_count: 0
  slug: discord-purchasetype
- name: QuarantineUserAction
  property_count: 2
  slug: discord-quarantineuseraction
- name: QuarantineUserActionMetadata
  property_count: 0
  slug: discord-quarantineuseractionmetadata
- name: QuarantineUserActionMetadataResponse
  property_count: 0
  slug: discord-quarantineuseractionmetadataresponse
- name: QuarantineUserActionResponse
  property_count: 2
  slug: discord-quarantineuseractionresponse
- name: QuestUserEnrollmentData
  property_count: 3
  slug: discord-questuserenrollmentdata
- name: Reaction
  property_count: 5
  slug: discord-reaction
- name: ResolvedObjectsResponse
  property_count: 4
  slug: discord-resolvedobjectsresponse
- name: ResourceChannelResponse
  property_count: 5
  slug: discord-resourcechannelresponse
- name: RichEmbed
  property_count: 13
  slug: discord-richembed
- name: RichEmbedAuthor
  property_count: 3
  slug: discord-richembedauthor
- name: RichEmbedField
  property_count: 3
  slug: discord-richembedfield
- name: RichEmbedFooter
  property_count: 2
  slug: discord-richembedfooter
- name: RichEmbedImage
  property_count: 5
  slug: discord-richembedimage
- name: RichEmbedProvider
  property_count: 2
  slug: discord-richembedprovider
- name: RichEmbedThumbnail
  property_count: 5
  slug: discord-richembedthumbnail
- name: RichEmbedVideo
  property_count: 5
  slug: discord-richembedvideo
- name: Discord Role
  property_count: 12
  slug: discord-role
- name: RoleSelect
  property_count: 7
  slug: discord-roleselect
- name: RoleSelectDefaultValue
  property_count: 2
  slug: discord-roleselectdefaultvalue
- name: RoleTags
  property_count: 6
  slug: discord-roletags
- name: ScheduledEventResponse
  property_count: 16
  slug: discord-scheduledeventresponse
- name: ScheduledEventUserResponse
  property_count: 4
  slug: discord-scheduledeventuserresponse
- name: SDKMessageRequest
  property_count: 13
  slug: discord-sdkmessage-request
- name: SelectOption
  property_count: 5
  slug: discord-selectoption
- name: SelectOptionResponse
  property_count: 5
  slug: discord-selectoptionresponse
- name: SettingsEmojiResponse
  property_count: 3
  slug: discord-settingsemojiresponse
- name: SlackWebhook
  property_count: 4
  slug: discord-slackwebhook
- name: Snowflake
  property_count: 0
  slug: discord-snowflake
- name: SnowflakeType
  property_count: 0
  slug: discord-snowflake-type
- name: SnowflakeSelectDefaultValueTypes
  property_count: 0
  slug: discord-snowflakeselectdefaultvaluetypes
- name: SnowflakeType
  property_count: 0
  slug: discord-snowflaketype
- name: SocialLayerSKUPurchaseEligibilityInteractionCallbackRequest
  property_count: 2
  slug: discord-social-layer-skupurchase-eligibility-interaction-callback-request
- name: SoundboardSoundResponse
  property_count: 8
  slug: discord-soundboard-sound-response
- name: SpamLinkRuleResponse
  property_count: 11
  slug: discord-spamlinkruleresponse
- name: SpamLinkTriggerMetadataResponse
  property_count: 0
  slug: discord-spamlinktriggermetadataresponse
- name: StageInstanceResponse
  property_count: 7
  slug: discord-stage-instance-response
- name: StageInstancesPrivacyLevels
  property_count: 0
  slug: discord-stage-instances-privacy-levels
- name: StageScheduledEventResponse
  property_count: 19
  slug: discord-stage-scheduled-event-response
- name: StageInstance
  property_count: 7
  slug: discord-stageinstance
- name: StageInstanceResponse
  property_count: 7
  slug: discord-stageinstanceresponse
- name: StageInstancesPrivacyLevels
  property_count: 0
  slug: discord-stageinstancesprivacylevels
- name: StageScheduledEventCreateRequest
  property_count: 9
  slug: discord-stagescheduledeventcreaterequest
- name: StageScheduledEventPatchRequestPartial
  property_count: 10
  slug: discord-stagescheduledeventpatchrequestpartial
- name: StageScheduledEventResponse
  property_count: 17
  slug: discord-stagescheduledeventresponse
- name: StandardStickerResponse
  property_count: 8
  slug: discord-standard-sticker-response
- name: StandardStickerResponse
  property_count: 8
  slug: discord-standardstickerresponse
- name: StartThreadRequest
  property_count: 5
  slug: discord-startthreadrequest
- name: StickerPackCollectionResponse
  property_count: 1
  slug: discord-sticker-pack-collection-response
- name: StickerPackResponse
  property_count: 7
  slug: discord-sticker-pack-response
- name: Sticker
  property_count: 11
  slug: discord-sticker
- name: StickerFormatTypes
  property_count: 0
  slug: discord-stickerformattypes
- name: StickerPack
  property_count: 7
  slug: discord-stickerpack
- name: StickerPackCollectionResponse
  property_count: 1
  slug: discord-stickerpackcollectionresponse
- name: StickerPackResponse
  property_count: 7
  slug: discord-stickerpackresponse
- name: StickerTypes
  property_count: 0
  slug: discord-stickertypes
- name: StringSelect
  property_count: 7
  slug: discord-stringselect
- name: SubscriptionResponse
  property_count: 10
  slug: discord-subscription-response
- name: TargetUsersJobStatusResponse
  property_count: 6
  slug: discord-target-users-job-status-response
- name: TeamMemberResponse
  property_count: 3
  slug: discord-teammemberresponse
- name: TeamMembershipStates
  property_count: 0
  slug: discord-teammembershipstates
- name: TeamResponse
  property_count: 5
  slug: discord-teamresponse
- name: TextStyleTypes
  property_count: 0
  slug: discord-textstyletypes
- name: ThreadAutoArchiveDuration
  property_count: 0
  slug: discord-threadautoarchiveduration
- name: ThreadMemberResponse
  property_count: 5
  slug: discord-threadmemberresponse
- name: ThreadMetadata
  property_count: 6
  slug: discord-threadmetadata
- name: ThreadMetadataResponse
  property_count: 6
  slug: discord-threadmetadataresponse
- name: ThreadResponse
  property_count: 21
  slug: discord-threadresponse
- name: ThreadSortOrder
  property_count: 0
  slug: discord-threadsortorder
- name: ThreadsResponse
  property_count: 3
  slug: discord-threadsresponse
- name: TypingIndicatorResponse
  property_count: 0
  slug: discord-typingindicatorresponse
- name: UInt32Type
  property_count: 0
  slug: discord-uint32type
- name: UpdateGuildChannelRequestPartial
  property_count: 20
  slug: discord-update-guild-channel-request-partial
- name: UpdateMessageInteractionCallbackRequest
  property_count: 2
  slug: discord-update-message-interaction-callback-request
- name: UpdateApplicationRoleConnectionRequest
  property_count: 3
  slug: discord-updateapplicationroleconnectionrequest
- name: UpdateDefaultReactionEmojiRequest
  property_count: 2
  slug: discord-updatedefaultreactionemojirequest
- name: UpdateGuildChannelRequestPartial
  property_count: 19
  slug: discord-updateguildchannelrequestpartial
- name: UpdateGuildOnboardingRequest
  property_count: 4
  slug: discord-updateguildonboardingrequest
- name: UpdateMessageInteractionCallbackRequest
  property_count: 2
  slug: discord-updatemessageinteractioncallbackrequest
- name: UpdateOnboardingPromptRequest
  property_count: 7
  slug: discord-updateonboardingpromptrequest
- name: UpdateThreadRequestPartial
  property_count: 12
  slug: discord-updatethreadrequestpartial
- name: UpdateThreadTagRequest
  property_count: 5
  slug: discord-updatethreadtagrequest
- name: UserPIIResponse
  property_count: 18
  slug: discord-user-piiresponse
- name: UserResponse
  property_count: 13
  slug: discord-user-response
- name: Discord User
  property_count: 17
  slug: discord-user
- name: UserAvatarDecorationResponse
  property_count: 0
  slug: discord-useravatardecorationresponse
- name: UserCommunicationDisabledAction
  property_count: 2
  slug: discord-usercommunicationdisabledaction
- name: UserCommunicationDisabledActionMetadata
  property_count: 1
  slug: discord-usercommunicationdisabledactionmetadata
- name: UserCommunicationDisabledActionMetadataResponse
  property_count: 1
  slug: discord-usercommunicationdisabledactionmetadataresponse
- name: UserCommunicationDisabledActionResponse
  property_count: 2
  slug: discord-usercommunicationdisabledactionresponse
- name: UserGuildOnboardingResponse
  property_count: 4
  slug: discord-userguildonboardingresponse
- name: UserNotificationSettings
  property_count: 0
  slug: discord-usernotificationsettings
- name: UserPIIResponse
  property_count: 16
  slug: discord-userpiiresponse
- name: UserResponse
  property_count: 11
  slug: discord-userresponse
- name: UserSelect
  property_count: 7
  slug: discord-userselect
- name: UserSelectDefaultValue
  property_count: 2
  slug: discord-userselectdefaultvalue
- name: VanityURLErrorResponse
  property_count: 2
  slug: discord-vanityurlerrorresponse
- name: VanityURLResponse
  property_count: 3
  slug: discord-vanityurlresponse
- name: VerificationLevels
  property_count: 0
  slug: discord-verificationlevels
- name: VideoQualityModes
  property_count: 0
  slug: discord-videoqualitymodes
- name: VoiceRegionResponse
  property_count: 5
  slug: discord-voice-region-response
- name: VoiceScheduledEventResponse
  property_count: 19
  slug: discord-voice-scheduled-event-response
- name: VoiceRegion
  property_count: 5
  slug: discord-voiceregion
- name: VoiceRegionResponse
  property_count: 5
  slug: discord-voiceregionresponse
- name: VoiceScheduledEventCreateRequest
  property_count: 9
  slug: discord-voicescheduledeventcreaterequest
- name: VoiceScheduledEventPatchRequestPartial
  property_count: 10
  slug: discord-voicescheduledeventpatchrequestpartial
- name: VoiceScheduledEventResponse
  property_count: 17
  slug: discord-voicescheduledeventresponse
- name: WebhookEvent
  property_count: 4
  slug: discord-webhook-event
- name: Discord Webhook
  property_count: 12
  slug: discord-webhook
- name: WebhookEvent
  property_count: 4
  slug: discord-webhookevent
- name: WebhookEventBody
  property_count: 3
  slug: discord-webhookeventbody
- name: WebhookSlackEmbed
  property_count: 14
  slug: discord-webhookslackembed
- name: WebhookSlackEmbedField
  property_count: 3
  slug: discord-webhookslackembedfield
- name: WebhookSourceChannelResponse
  property_count: 2
  slug: discord-webhooksourcechannelresponse
- name: WebhookSourceGuildResponse
  property_count: 3
  slug: discord-webhooksourceguildresponse
- name: WebhookTypes
  property_count: 0
  slug: discord-webhooktypes
- name: WelcomeMessageResponse
  property_count: 2
  slug: discord-welcomemessageresponse
- name: WelcomeScreenPatchRequestPartial
  property_count: 3
  slug: discord-welcomescreenpatchrequestpartial
- name: WidgetActivity
  property_count: 1
  slug: discord-widgetactivity
- name: WidgetChannel
  property_count: 3
  slug: discord-widgetchannel
- name: WidgetImageStyles
  property_count: 0
  slug: discord-widgetimagestyles
- name: WidgetMember
  property_count: 13
  slug: discord-widgetmember
- name: WidgetResponse
  property_count: 6
  slug: discord-widgetresponse
- name: WidgetSettingsResponse
  property_count: 2
  slug: discord-widgetsettingsresponse
- name: WidgetUserDiscriminator
  property_count: 0
  slug: discord-widgetuserdiscriminator
json_structures:
- name: Discord Structure
  property_count: 0
  slug: discord-structure
jsonld:
- class_count: 0
  name: Discord Context
  property_count: 12
  slug: discord-context
layout: provider
modified: '2026-05-19'
name: Discord
nav: Providers
network: true
overview: 'Discord publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Interactions API, Webhook Events API, Applications API, and 17 more. Tagged areas include Discord, Chat, Communications, Gaming, and Messaging.


  The Discord catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Discord''s developer surface includes authentication, developer portal, engineering blog, documentation, getting-started guide, changelog, support, and 73 more developer resources.'
plans:
- name: Discord Plans Pricing
  plan_count: 3
  slug: discord-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Discord Rate Limits
  slug: discord-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Discord — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: discord-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Discord — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: discord-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Discord API Rules
  rule_count: 65
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 17
  slug: discord-rules
scopes:
- name: Discord Scopes
  scope_count: 33
  slug: discord-scopes
  summary_line: 33 scopes · implicit/clientCredentials/authorizationCode
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: base
      contribution: -2.7
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.65
  coverage:
    artifact_dirs: 45
    catalog_earned: 59.0
    catalog_earned_first_party: 0.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 72.5
    developer_ergonomics: 55.2
    discoverability: 48.2
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/discord/discord-2026-06-20T180039.png
security:
- kind: authentication
  name: Discord Authentication
  slug: discord-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Discord Domain Security
  slug: discord-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Discord Vulnerability Disclosure
  slug: discord-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: discord-get-my-user-and-list-my-guilds
  slug: discord-get-my-user-and-list-my-guilds
  url: https://artifacts.apis.io/discord/skills/discord-get-my-user-and-list-my-guilds.md
- name: discord-guild-ban-management
  slug: discord-guild-ban-management
  url: https://artifacts.apis.io/discord/skills/discord-guild-ban-management.md
- name: discord-invite-revoke
  slug: discord-invite-revoke
  url: https://artifacts.apis.io/discord/skills/discord-invite-revoke.md
- name: discord-send-and-pin-message
  slug: discord-send-and-pin-message
  url: https://artifacts.apis.io/discord/skills/discord-send-and-pin-message.md
- name: discord-webhooks-send-message
  slug: discord-webhooks-send-message
  url: https://artifacts.apis.io/discord/skills/discord-webhooks-send-message.md
slug: discord
tags:
- Discord
- Chat
- Communications
- Gaming
- Messaging
- Social
- Video
- Voice
- Real-Time
website: https://www.discord.com/
---
