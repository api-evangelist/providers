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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Account API from Kumospace — 6 operation(s) for account.
  name: Kumospace Account API
  phrasing_intents:
  - id: DeleteAccount
    intent: Permanently delete my account
    question: How do I permanently delete my kumospace account and all its data?
  - id: CreateAccount
    intent: Create an access token from an identity provider
    question: How do I sign in to kumospace with my Google or Microsoft account?
  - id: CreateDesktopToken
    intent: Create a desktop app access token
    question: How do I get a token to use kumospace on the desktop app?
  - id: CreateIntegrationToken
    intent: Create an OAuth redirect token
    question: How do I get a token to pass back to an OAuth provider after redirecting a user?
  - id: ResetPassword
    intent: Send a password reset email
    question: How do I reset my password if I forgot it?
  - id: OnCreate
    intent: Accept all invites for a new user
    question: How do I accept all pending invites when a new user account is created?
  phrasing_ops: 6
  slug: kumospace-account-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Analytics API from Kumospace — 2 operation(s) for analytics.
  name: Kumospace Analytics API
  phrasing_intents:
  - id: GetAnalytics
    intent: Get attendance analytics for a space
    question: How many people attended a space over a date range?
  - id: GetStatusAnalytics
    intent: Get status analytics for a user in a space
    question: How active was a particular user in a space over a period?
  phrasing_ops: 2
  slug: kumospace-analytics-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Calendar API from Kumospace — 7 operation(s) for calendar.
  name: Kumospace Calendar API
  phrasing_intents:
  - id: IntegrateGcal
    intent: Connect Google Calendar
    question: How do I connect my Google Calendar to kumospace?
  - id: GetEventsForDate
    intent: Get my Google Calendar events for a day
    question: What meetings do I have on a given day in Google Calendar?
  - id: GetEventsForRange
    intent: Get my Google Calendar events for a date range
    question: What meetings are on my Google Calendar between two dates?
  - id: UpdateAttendance
    intent: Reply to a Google Calendar event
    question: How do I accept, decline or tentatively accept a meeting invite?
  - id: UpdateConnectedCalendars
    intent: Update which calendars are connected
    question: How do I turn off the sync for certain calendars?
  - id: SyncCalendars
    intent: Sync my subscribed calendars
    question: How do I sync my subscribed Google Calendar or Outlook calendars?
  - id: DisconnectCalendarIntegration1
    intent: Disconnect my calendar integration
    question: How do I disconnect my Google Calendar integration?
  phrasing_ops: 7
  slug: kumospace-calendar-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Chat API from Kumospace — 8 operation(s) for chat.
  name: Kumospace Chat API
  phrasing_intents:
  - id: CreateChatChannel
    intent: Create a chat channel
    question: How do I create a new chat channel for a team or project?
  - id: SetChannelPreferences
    intent: Mute or hide a chat channel
    question: How do I mute a chat channel so I stop getting notifications?
  - id: UpdateCustomChannel
    intent: Rename a custom chat channel
    question: How do I rename a custom chat channel?
  - id: DeleteCustomChannel
    intent: Delete a custom chat channel
    question: How do I delete a custom chat channel I no longer need?
  - id: UnarchiveChannel
    intent: Unarchive a chat channel
    question: How do I bring an archived chat channel back?
  - id: SoftDeleteFileMessage
    intent: Delete a file message from a channel
    question: How do I delete a file message from a chat channel?
  - id: GetChatMessage
    intent: Get a chat message
    question: How do I read a single chat message in a channel?
  - id: DeleteMessages
    intent: Hard delete a soft-deleted message
    question: How do I permanently delete a message that was already soft deleted?
  phrasing_ops: 10
  slug: kumospace-chat-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Daily (Webhook) API from Kumospace — 1 operation(s) for daily (webhook).
  name: Kumospace Daily (Webhook) API
  phrasing_intents:
  - id: HandleDailyWebhook
    intent: Receive a Daily webhook
    question: How does a Daily integration send a webhook to my app?
  phrasing_ops: 1
  slug: kumospace-daily-webhook-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Demo API from Kumospace — 2 operation(s) for demo.
  name: Kumospace Demo API
  phrasing_intents:
  - id: Create
    intent: Create a demo space
    question: How do I spin up a demo space for a use case?
  - id: ClaimDemoSpace
    intent: Claim a demo space
    question: How do I claim a demo space I don't own?
  phrasing_ops: 2
  slug: kumospace-demo-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Flooring API from Kumospace — 1 operation(s) for flooring.
  name: Kumospace Flooring API
  phrasing_intents:
  - id: GetStockRoomBackgrounds
    intent: List stock room backgrounds
    question: What flooring textures are available for stock rooms?
  - id: CreateStockBackground
    intent: Add a stock room background
    question: Can I add a new flooring texture to stock rooms?
  phrasing_ops: 2
  slug: kumospace-flooring-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Furniture API from Kumospace — 2 operation(s) for furniture.
  name: Kumospace Furniture API
  phrasing_intents:
  - id: CreateFurniture
    intent: Place a piece of furniture in a room
    question: How do I put a chair or table in a room?
  - id: UpdateFurniture
    intent: Move or rotate furniture in a room
    question: Can I move a piece of furniture to a new position?
  - id: DeleteFurniture
    intent: Remove furniture from a room
    question: How do I take a piece of furniture out of a room?
  phrasing_ops: 3
  slug: kumospace-furniture-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Integrations API from Kumospace — 8 operation(s) for integrations.
  name: Kumospace Integrations API
  phrasing_intents:
  - id: GetSelfIntegrations
    intent: List my connected integrations
    question: Which integrations are connected to my Kumo account?
  - id: DisconnectOwnIntegration
    intent: Disconnect an integration
    question: How do I disconnect an integration I connected?
  - id: HandleConnectOutlookIntegration
    intent: Connect my Outlook calendar
    question: How do I connect my Outlook calendar to Kumo?
  - id: HandleConnectTeamsInCallStatus
    intent: Connect my Teams call status
    question: How do I connect my Microsoft Teams call status?
  - id: Handle
    intent: Handle a Teams presence subscription
    question: How do I handle the Teams presence subscription webhook?
  - id: HandleConnectZoomInCallStatus
    intent: Connect my Zoom call status
    question: How do I connect my Zoom call status?
  - id: HandleParticipantUpdate
    intent: Handle Zoom participant updates
    question: How does Kumo know when a user joins a Zoom call?
  - id: DeauthorizeZoomIntegration
    intent: Deauthorize the Zoom integration
    question: How do I deauthorize the Zoom integration?
  phrasing_ops: 8
  slug: kumospace-integrations-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The MusicTrack API from Kumospace — 2 operation(s) for musictrack.
  name: Kumospace MusicTrack API
  phrasing_intents:
  - id: CreateMusicTrack
    intent: Add a music track to the collection
    question: How do I add a new song to the music tracks collection?
  - id: UpdateMusicTrack
    intent: Update a music track
    question: Can I change the URL of an existing music track?
  phrasing_ops: 2
  slug: kumospace-musictrack-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Payments API from Kumospace — 7 operation(s) for payments.
  name: Kumospace Payments API
  phrasing_intents:
  - id: CreateCheckoutSession
    intent: Start a checkout to upgrade a space
    question: How do I start a payment checkout to upgrade my space to the Pro plan?
  - id: CreatePortalSession
    intent: Open the billing portal for a space
    question: How does a space owner manage their subscription and payment method?
  - id: SetPaymentSetupCompleted
    intent: Mark reverse trial payment setup as done
    question: How do I confirm the payment method was added during a reverse trial?
  - id: CancelSubscription
    intent: Cancel a space's subscription at the end of the period
    question: How do I cancel a space's subscription so it stops at the end of the billing period?
  - id: RenewlSubscription
    intent: Renew a space's subscription at the end of the period
    question: How do I make sure a space's subscription renews automatically?
  - id: SetupSubscription
    intent: Set up a reverse trial subscription
    question: How do I set up a reverse trial subscription for a space?
  - id: GetSubscriptionConfig
    intent: Get Stripe config values for free limits
    question: What are the free member limits for Stripe billing?
  phrasing_ops: 7
  slug: kumospace-payments-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Recordings API from Kumospace — 6 operation(s) for recordings.
  name: Kumospace Recordings API
  phrasing_intents:
  - id: CreateRecording
    intent: Create a recording metadata record
    question: How do I register a recording with its room and space?
  - id: ShareRecording
    intent: Share a recording with users
    question: How do I share a recording with specific users?
  - id: HandleRecordingStop
    intent: Handle a recording once it stops
    question: What happens to a recording after the recording event ends?
  - id: GetRecordingsByUser
    intent: List my recordings in a space
    question: Which recordings have I made in a particular space?
  - id: GetRecordingById
    intent: Get a recording's metadata
    question: What room and space was a recording made in?
  - id: GetRecordingAccessLink
    intent: Get a download link for a recording
    question: How do I download a recording once it's ready?
  phrasing_ops: 6
  slug: kumospace-recordings-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Redirects API from Kumospace — 1 operation(s) for redirects.
  name: Kumospace Redirects API
  phrasing_intents:
  - id: GetJstrisRedirect
    intent: Redirect to the jstris puzzle game
    question: How do I send an authenticated user to the jstris puzzle game?
  phrasing_ops: 1
  slug: kumospace-redirects-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Room Templates API from Kumospace — 2 operation(s) for room templates.
  name: Kumospace Room Templates API
  phrasing_intents:
  - id: GetRoomTemplates
    intent: List room templates
    question: Which room templates are available to create new rooms from?
  - id: CreateRoomTemplate
    intent: Create a room template from a room
    question: How do I save a room as a reusable template?
  - id: GetRoomTemplate
    intent: Get a room template
    question: What are the details of a specific room template?
  - id: UpdateRoomTemplate
    intent: Update a room template
    question: How do I change the title or tags of an existing room template?
  phrasing_ops: 4
  slug: kumospace-room-templates-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Rooms API from Kumospace — 2 operation(s) for rooms.
  name: Kumospace Rooms API
  phrasing_intents:
  - id: CreateRoom
    intent: Create a room in a space
    question: How do I create a new room in a kumospace space?
  - id: UpdateRoom
    intent: Update an existing room
    question: How do I change the capacity of a room I already created?
  - id: DeleteRoom
    intent: Delete a room from a space
    question: How do I delete a room from my kumospace space?
  phrasing_ops: 3
  slug: kumospace-rooms-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Spaces API from Kumospace — 13 operation(s) for spaces.
  name: Kumospace Spaces API
  phrasing_intents:
  - id: GetSpacesByOwner
    intent: List the spaces I own
    question: Which spaces do I own?
  - id: CreateSpace
    intent: Create a new space
    question: How do I create a new space?
  - id: GetSpaceByName
    intent: Open a space by name
    question: How do I open a space by its name?
  - id: UpdateSpace
    intent: Update a space's settings
    question: How do I change a space's display name or privacy settings?
  - id: DeleteSpace
    intent: Delete a space
    question: How do I delete a space?
  - id: GetSpacePublicInfoByName
    intent: Get public information about a space
    question: What public information is available about a space?
  - id: GetSpaceChatConfigByName
    intent: Get a space's chat settings
    question: What chat settings does a space have?
  - id: GetSpaceUserChannels
    intent: List a space's chat channels
    question: Which chat channels exist in my space?
  phrasing_ops: 18
  slug: kumospace-spaces-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Stock Furniture API from Kumospace — 2 operation(s) for stock furniture.
  name: Kumospace Stock Furniture API
  phrasing_intents:
  - id: GetStockFurniture
    intent: List stock furniture assets
    question: What stock furniture assets can be placed in a room?
  - id: CreateStockFurniture
    intent: Create a stock furniture asset
    question: How do I add a new stock furniture asset for the room builder?
  - id: GetStockFurnitureVariantGroups
    intent: List furniture variation groups
    question: What furniture variation groups exist for a category?
  phrasing_ops: 3
  slug: kumospace-stock-furniture-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Stock Walls API from Kumospace — 1 operation(s) for stock walls.
  name: Kumospace Stock Walls API
  phrasing_intents:
  - id: GetStockWalls
    intent: List stock wall types
    question: What stock wall types are available for rooms?
  - id: CreateStockWall
    intent: Create a stock wall type
    question: How do I add a new stock wall type for rooms?
  phrasing_ops: 2
  slug: kumospace-stock-walls-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Transcription API from Kumospace — 5 operation(s) for transcription.
  name: Kumospace Transcription API
  phrasing_intents:
  - id: HandleTranscriptionStarted
    intent: Notify that transcription started
    question: How do I tell the transcription service a recording has started?
  - id: HandleTranscriptionStopped
    intent: Notify that transcription stopped
    question: How do I tell the transcription service a recording has stopped?
  - id: GetTranscription
    intent: Get a transcription by recording group
    question: Can I fetch the transcription for a recording group?
  - id: GetSummary
    intent: Get a transcription summary
    question: Can I get a summary of a transcription?
  - id: GetVtt
    intent: Get a transcription as WebVTT
    question: Can I download a transcription as WebVTT?
  phrasing_ops: 5
  slug: kumospace-transcription-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Users API from Kumospace — 26 operation(s) for users.
  name: Kumospace Users API
  phrasing_intents:
  - id: SetUserRole
    intent: Change one user's role in a space
    question: How do I promote a single user to admin in a space?
  - id: GetUserRoles
    intent: List users by role in a space
    question: Which users have a given role in a space?
  - id: SetUserRoleBulk
    intent: Change many users' roles in a space
    question: Can I update several users' roles at once in a space?
  - id: SetFloorRoles
    intent: Update a user's floor roles
    question: How do I give a user roles on specific floors?
  - id: GetUserRoleById
    intent: Look up a user's role by Firebase ID
    question: What role does a user have in a space, given their Firebase UID?
  - id: GetUserRecentSpaces
    intent: List my recently visited spaces
    question: Which rooms have I been in most recently?
  - id: GetUserRecentSpace
    intent: Get a recently visited space
    question: What is the most recent space I visited?
  - id: GetUserDefaultSpace
    intent: Get my default space
    question: Which room does my desktop app join automatically?
  phrasing_ops: 29
  slug: kumospace-users-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Walls API from Kumospace — 1 operation(s) for walls.
  name: Kumospace Walls API
  phrasing_intents:
  - id: UpdateZone
    intent: Update a wall segment
    question: How do I change the stock wall a wall segment uses?
  phrasing_ops: 1
  slug: kumospace-walls-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Zone Templates API from Kumospace — 2 operation(s) for zone templates.
  name: Kumospace Zone Templates API
  phrasing_intents:
  - id: GetZoneTemplates
    intent: List zone templates
    question: Which room templates are available for my spaces?
  - id: CreateTemplateFromZone
    intent: Create a zone template from a room
    question: How do I save a room and its furniture as a reusable template?
  - id: UpdateTemplateFromZone
    intent: Update a zone template
    question: Can I change the title or description of an existing zone template?
  phrasing_ops: 3
  slug: kumospace-zone-templates-api
- baseURL: https://api.kumospace.com
  baseurl_source: declared
  description: The Zones API from Kumospace — 5 operation(s) for zones.
  name: Kumospace Zones API
  phrasing_intents:
  - id: CreateRoom
    intent: Create a zone in a room
    question: How do I add a zone to a room in a space?
  - id: UpdateZone
    intent: Update a zone's position or settings
    question: How do I move a zone to a new position in a room?
  - id: DeleteZone
    intent: Delete a zone from a room
    question: How do I remove a zone from a room?
  - id: GetConferenceRooms
    intent: List a space's conference rooms
    question: Which conference rooms exist in a space?
  - id: GetCalendarResource
    intent: Get a calendar resource
    question: How do I look up a calendar resource by ID?
  - id: DeleteCalendarResource
    intent: Delete a calendar resource
    question: How do I remove a calendar resource?
  - id: CreateCalendarResources
    intent: Create calendar resources in bulk
    question: How do I add several calendar resources to a space at once?
  phrasing_ops: 7
  slug: kumospace-zones-api
artifact_total: 58
collections:
- collection_type: open
  name: '@kumo/api Account API'
  slug: open-kumospace-account-api
- collection_type: open
  name: '@kumo/api Account Analytics API'
  slug: open-kumospace-analytics-api
- collection_type: open
  name: '@kumo/api Account Calendar API'
  slug: open-kumospace-calendar-api
- collection_type: open
  name: '@kumo/api Account Chat API'
  slug: open-kumospace-chat-api
- collection_type: open
  name: '@kumo/api Account Daily (Webhook) API'
  slug: open-kumospace-daily-webhook-api
- collection_type: open
  name: '@kumo/api Account Demo API'
  slug: open-kumospace-demo-api
- collection_type: open
  name: '@kumo/api Account Flooring API'
  slug: open-kumospace-flooring-api
- collection_type: open
  name: '@kumo/api Account Furniture API'
  slug: open-kumospace-furniture-api
- collection_type: open
  name: '@kumo/api Account Integrations API'
  slug: open-kumospace-integrations-api
- collection_type: open
  name: '@kumo/api Account MusicTrack API'
  slug: open-kumospace-musictrack-api
- collection_type: open
  name: '@kumo/api Account Payments API'
  slug: open-kumospace-payments-api
- collection_type: open
  name: '@kumo/api Account Recordings API'
  slug: open-kumospace-recordings-api
- collection_type: open
  name: '@kumo/api Account Redirects API'
  slug: open-kumospace-redirects-api
- collection_type: open
  name: '@kumo/api Account Room Templates API'
  slug: open-kumospace-room-templates-api
- collection_type: open
  name: '@kumo/api Account Rooms API'
  slug: open-kumospace-rooms-api
- collection_type: open
  name: '@kumo/api Account Spaces API'
  slug: open-kumospace-spaces-api
- collection_type: open
  name: '@kumo/api Account Stock Furniture API'
  slug: open-kumospace-stock-furniture-api
- collection_type: open
  name: '@kumo/api Account Stock Walls API'
  slug: open-kumospace-stock-walls-api
- collection_type: open
  name: '@kumo/api Account Transcription API'
  slug: open-kumospace-transcription-api
- collection_type: open
  name: '@kumo/api Account Users API'
  slug: open-kumospace-users-api
- collection_type: open
  name: '@kumo/api Account Walls API'
  slug: open-kumospace-walls-api
- collection_type: open
  name: '@kumo/api Account Zone Templates API'
  slug: open-kumospace-zone-templates-api
- collection_type: open
  name: '@kumo/api Account Zones API'
  slug: open-kumospace-zones-api
common:
- group: commercial
  href: https://artifacts.apis.io/kumospace/plans/kumospace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kumospace-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kumospace/capabilities/kumospace-capability-edges.yml
  title: Kumospace Business Capability Map
  type: CapabilityMap
  url: capabilities/kumospace-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kumospace/skills/kumospace-capture-meeting.md
  title: ''
  type: AgentSkill
  url: skills/kumospace-capture-meeting.md
- group: agent
  href: https://artifacts.apis.io/kumospace/mcp/kumospace-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kumospace-mcp.yml
- group: other
  href: https://artifacts.apis.io/kumospace/overlays/kumospace-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kumospace-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/kumospace/security/kumospace-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kumospace-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.kumospace.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.kumospace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kumospace.com/help
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kumospace.com/virtual-office-guide/getting-started-guide
- group: operate
  title: ''
  type: Support
  url: https://www.kumospace.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.kumospace.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.kumospace.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kumospace
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kumospace.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.kumospace.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kumospace.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kumospace.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kumospace.com/
- group: auth
  href: https://artifacts.apis.io/kumospace/conformance/kumospace-conformance.yml
  title: ''
  type: Compliance
  url: conformance/kumospace-conformance.yml
- group: design
  href: https://artifacts.apis.io/kumospace/conformance/kumospace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kumospace-conformance.yml
- group: design
  href: https://artifacts.apis.io/kumospace/lifecycle/kumospace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kumospace-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kumospace/security/kumospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kumospace-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kumospace/llms/kumospace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kumospace-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kumospace/terms/kumospace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kumospace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kumospace/privacy/kumospace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kumospace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kumospace/compliance/kumospace-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kumospace-compliance.yml
- group: other
  href: https://artifacts.apis.io/kumospace/eligibility/kumospace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kumospace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kumospace/ai-preferences/kumospace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kumospace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kumospace/data-license/kumospace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kumospace-data-license.yml
created: '2026-07-17'
description: Kumospace is a virtual office platform for remote and distributed teams, providing a persistent spatial workspace where colleagues move between rooms and floors, with proximity-based spatial audio and video, team chat channels, scheduled and ad-hoc meetings, recordings, transcription and meeting summaries, and calendar integrations with Google Calendar and Microsoft Outlook. Spaces are visually customizable through rooms, zones, floors, walls, furniture and music tracks, and the platform integrates presence status with Zoom and Microsoft Teams. Kumospace operates a publicly reachable REST API at api.kumospace.com, documented with a Swagger UI and an OpenAPI 3.0 description covering spaces, rooms, zones, users, invitations, chat, calendar, recordings, transcription, analytics and payments. The company is headquartered in New York and is backed by Lightspeed Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Kumospace Finops
  primary_unit: user
  service_category: ''
  slug: kumospace-finops
  template: false
image: https://content.kumospace.com/hubfs/LinkPreviewImage@2x-1.png
layout: provider
modified: '2026-07-19'
name: Kumospace
nav: Providers
network: true
overview: 'Kumospace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Account API, Analytics API, Calendar API, and 20 more. Tagged areas include Company, Virtual Office, Remote Work, Collaboration, and Video Conferencing.


  The Kumospace catalog on APIs.io includes 1 Spectral governance ruleset.


  Kumospace''s developer surface includes API reference, documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 23 more developer resources.'
plans:
- name: Kumospace Plans Pricing
  plan_count: 3
  slug: kumospace-plans-pricing
- name: Kumospace Price Estimates
  plan_count: 0
  slug: kumospace-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Kumospace API Rules
  rule_count: 46
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 11
  slug: kumospace-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.44
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 48.9
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 55.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kumospace/kumospace-2026-07-25T224329.png
security:
- kind: authentication
  name: Kumospace Authentication
  slug: kumospace-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kumospace Domain Security
  slug: kumospace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kumospace Trust Center
  slug: kumospace-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 5
skills:
- name: kumospace-capture-meeting
  slug: kumospace-capture-meeting
  url: https://artifacts.apis.io/kumospace/skills/kumospace-capture-meeting.md
- name: kumospace-manage-subscription
  slug: kumospace-manage-subscription
  url: https://artifacts.apis.io/kumospace/skills/kumospace-manage-subscription.md
- name: kumospace-onboard-members
  slug: kumospace-onboard-members
  url: https://artifacts.apis.io/kumospace/skills/kumospace-onboard-members.md
- name: kumospace-provision-space
  slug: kumospace-provision-space
  url: https://artifacts.apis.io/kumospace/skills/kumospace-provision-space.md
- name: kumospace-workspace-analytics
  slug: kumospace-workspace-analytics
  url: https://artifacts.apis.io/kumospace/skills/kumospace-workspace-analytics.md
slug: kumospace
tags:
- Company
- Virtual Office
- Remote Work
- Collaboration
- Video Conferencing
- Communications
- Real-Time
- Productivity
- Meetings
- Spatial Audio
website: https://www.kumospace.com/
---
