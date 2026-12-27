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
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 5
  name: Bluesky Agentic Access
  operation_count: 168
  slug: bluesky-agentic-access
  summary_line: 168 operations · 75 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: Jetstream is a simplified JSON event stream for the AT Protocol that converts CBOR-encoded MST blocks from the firehose into JSON objects over WebSocket connections, making it easier to consume real-t
  name: Bluesky Jetstream
  slug: bluesky-jetstream
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for managing user profiles, preferences, and actor information.
  name: Bluesky Actor Profiles API
  phrasing_intents:
  - id: actorGetPreferences
    intent: Get my private account preferences
    question: What preferences are saved on my account?
  - id: actorGetProfile
    intent: Get a profile by handle or DID
    question: How do I get a profile from a handle like @jane.bsky.social?
  - id: actorGetProfiles
    intent: Get several profiles at once
    question: Can I fetch several profiles in one request?
  - id: actorGetSuggestions
    intent: Get suggested accounts to follow
    question: Who does Bluesky suggest I follow?
  - id: actorPutPreferences
    intent: Set my private account preferences
    question: How do I change the preferences saved on my account?
  - id: actorSearchActors
    intent: Search profiles by keyword
    question: How do I find profiles by keyword?
  - id: actorSearchActorsTypeahead
    intent: Get profile suggestions for a prefix
    question: What profiles start with a given prefix as I type?
  phrasing_ops: 7
  slug: bluesky-actor-profiles-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Administrative operations for managing accounts and invites.
  name: Bluesky Administration API
  phrasing_intents:
  - id: adminDeleteAccount
    intent: Delete a user account
    question: How do I permanently delete a user's account?
  - id: adminDisableAccountInvites
    intent: Stop an account from receiving invite codes
    question: How do I stop a user from getting new invite codes?
  - id: adminDisableInviteCodes
    intent: Disable invite codes for users
    question: How do I disable specific invite codes for a set of users?
  - id: adminEnableAccountInvites
    intent: Re-enable invite codes for an account
    question: How do I let an account receive invite codes again?
  - id: adminGetAccountInfo
    intent: Get details about a user account
    question: What are the details of a particular user account?
  - id: adminGetAccountInfos
    intent: Get details about several user accounts
    question: How do I look up multiple user accounts at once?
  - id: adminGetInviteCodes
    intent: List invite codes
    question: Which invite codes are still active?
  - id: adminGetSubjectStatus
    intent: Check the admin status of an account or record
    question: Is a user account suspended or a record taken down?
  phrasing_ops: 14
  slug: bluesky-administration-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for managing chat actor settings and declarations.
  name: Bluesky Chat Actors API
  phrasing_intents:
  - id: chatActorDeleteAccount
    intent: Delete my chat account
    question: How do I delete my chat account?
  - id: chatActorExportAccountData
    intent: Export my chat account data
    question: Can I export all my chat messages?
  phrasing_ops: 2
  slug: bluesky-chat-actors-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for moderating chat content.
  name: Bluesky Chat Moderation API
  phrasing_intents:
  - id: chatModerationGetActorMetadata
    intent: Get chat access metadata for an actor
    question: Can I see who has access to a user's DMs?
  - id: chatModerationGetMessageContext
    intent: Get context around a chat message
    question: Can I see the messages before and after a flagged DM?
  - id: chatModerationUpdateActorAccess
    intent: Allow or block a user from messaging an actor
    question: How do I let someone message a user again?
  phrasing_ops: 3
  slug: bluesky-chat-moderation-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for managing content labelers and label subscriptions.
  name: Bluesky Content Labels API
  phrasing_intents:
  - id: labelerGetServices
    intent: Get information about labeler services
    question: How do I look up the labeler services behind a list of DID handles?
  phrasing_ops: 1
  slug: bluesky-content-labels-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for managing direct message conversations.
  name: Bluesky Conversations API
  phrasing_intents:
  - id: chatConvoDeleteMessageForSelf
    intent: Delete one of my own messages from a chat
    question: How do I delete a message I sent in a chat conversation?
  - id: chatConvoGetConvo
    intent: Get a chat conversation
    question: How do I fetch the full chat history of one conversation?
  - id: chatConvoGetConvoForMembers
    intent: Find a chat conversation between members
    question: Which chat conversation exists between two or more people?
  - id: chatConvoGetLog
    intent: List chat conversation history
    question: How do I get the full log of every chat conversation I'm in?
  - id: chatConvoGetMessages
    intent: Get messages in a chat conversation
    question: How do I read the messages in one chat conversation?
  - id: chatConvoLeaveConvo
    intent: Leave a chat conversation
    question: How do I leave a chat conversation I no longer want to be in?
  - id: chatConvoListConvos
    intent: List my chat conversations
    question: Which chat conversations am I in?
  - id: chatConvoMuteConvo
    intent: Mute a chat conversation
    question: How do I mute a chat conversation so I stop getting notifications?
  phrasing_ops: 12
  slug: bluesky-conversations-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for managing feeds, posts, likes, and reposts.
  name: Bluesky Feeds API
  phrasing_intents:
  - id: feedDescribeFeedGenerator
    intent: Get feed generation policies
    question: What URI does a feed generator offer for its feeds?
  - id: feedGetActorFeeds
    intent: List an actor's feed generators
    question: Which feed generators has an actor created?
  - id: feedGetActorLikes
    intent: List posts a user has liked
    question: Which posts has a given actor liked?
  - id: feedGetAuthorFeed
    intent: Get an actor's author feed
    question: What posts and reposts has an actor published?
  - id: feedGetFeed
    intent: Get a feed from a feed generator
    question: How do I read the posts from a feed generator's feed?
  - id: feedGetFeedGenerator
    intent: Get one feed generator's details
    question: What does a single feed generator record contain?
  - id: feedGetFeedGenerators
    intent: Get several feed generators
    question: Can I fetch information about multiple feed generators at once?
  - id: feedGetFeedSkeleton
    intent: Get a feed skeleton from a feed generator
    question: Can I get just the skeleton of a feed without hydrated posts?
  phrasing_ops: 18
  slug: bluesky-feeds-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for identity management and DID resolution.
  name: Bluesky Identity API
  phrasing_intents:
  - id: identityGetRecommendedDidCredentials
    intent: Describe the DID credentials a migrated account should have
    question: Which verification methods should a DID document include when migrating to a service?
  - id: identityRequestPlcOperationSignature
    intent: Request a code to sign a PLC identity operation
    question: How do I get a code to sign a PLC operation for my identity?
  - id: identityResolveHandle
    intent: Resolve a handle to a DID
    question: What DID does a handle resolve to?
  - id: identitySignPlcOperation
    intent: Sign a PLC operation for my DID
    question: How do I sign a PLC operation that updates values in my DID document?
  - id: identitySubmitPlcOperation
    intent: Submit a PLC operation to the registry
    question: How do I submit a PLC operation so it gets recorded on the registry?
  - id: identityUpdateHandle
    intent: Update the current account's handle
    question: How do I change my handle?
  phrasing_ops: 6
  slug: bluesky-identity-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for content labeling and moderation.
  name: Bluesky Labels API
  phrasing_intents:
  - id: labelQueryLabels
    intent: Find labels matching AT-URI patterns
    question: Which labels apply to a given AT-URI pattern?
  phrasing_ops: 1
  slug: bluesky-labels-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for content moderation reporting.
  name: Bluesky Moderation API
  phrasing_intents:
  - id: moderationCreateReport
    intent: Report an account or post for moderation
    question: How do I report a Bluesky account or post for violating the rules?
  phrasing_ops: 1
  slug: bluesky-moderation-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for managing user notifications.
  name: Bluesky Notifications API
  phrasing_intents:
  - id: notificationGetUnreadCount
    intent: Count unread notifications
    question: How many unread notifications do I have?
  - id: notificationListNotifications
    intent: List notifications
    question: What notifications have I received?
  - id: notificationPutPreferences
    intent: Set notification preferences
    question: How do I change which notifications I get?
  - id: notificationRegisterPush
    intent: Register a push notification service
    question: How do I get push notifications on my phone?
  - id: notificationUpdateSeen
    intent: Mark notifications as seen
    question: How do I mark all my notifications as seen?
  phrasing_ops: 5
  slug: bluesky-notifications-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Ozone moderation tool communication operations.
  name: Bluesky Ozone Communication API
  phrasing_intents:
  - id: ozoneCommunicationCreateTemplate
    intent: Create a re-usable communication template
    question: How do I create a reusable email template for Ozone moderation messages?
  - id: ozoneCommunicationDeleteTemplate
    intent: Delete a communication template
    question: How do I remove a communication template I no longer use?
  - id: ozoneCommunicationListTemplates
    intent: List all communication templates
    question: What communication templates are available for Ozone moderation?
  - id: ozoneCommunicationUpdateTemplate
    intent: Update a communication template
    question: How do I change the subject of an existing communication template?
  phrasing_ops: 4
  slug: bluesky-ozone-communication-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Ozone moderation tool operations.
  name: Bluesky Ozone Moderation API
  phrasing_intents:
  - id: ozoneModerationEmitEvent
    intent: Take a moderation action on an actor
    question: How do I take a moderation action on a user or record through Ozone?
  - id: ozoneModerationGetEvent
    intent: Get a moderation event
    question: What details are recorded for one moderation event?
  - id: ozoneModerationGetRecord
    intent: Get a record's moderation details
    question: How do I see the moderation status of a single post or record?
  - id: ozoneModerationGetRecords
    intent: Get several records' moderation details
    question: Can I fetch the moderation status of many records at once?
  - id: ozoneModerationGetRepo
    intent: Get a repository's moderation details
    question: How do I see the moderation status of one repository?
  - id: ozoneModerationGetRepos
    intent: Get details about moderation repositories
    question: How do I look up details about several moderation repositories at once?
  - id: ozoneModerationQueryEvents
    intent: List moderation events on a subject
    question: Which moderation events were recorded on a user or record?
  - id: ozoneModerationQueryStatuses
    intent: View moderation statuses of records or repos
    question: What is the moderation status of a record or repository right now?
  phrasing_ops: 9
  slug: bluesky-ozone-moderation-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Ozone server configuration operations.
  name: Bluesky Ozone Server API
  phrasing_intents:
  - id: ozoneServerGetConfig
    intent: Get Ozone server configuration
    question: What settings does the Ozone moderation server use?
  phrasing_ops: 1
  slug: bluesky-ozone-server-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Ozone set management operations.
  name: Bluesky Ozone Sets API
  phrasing_intents:
  - id: ozoneSetAddValues
    intent: Add values to an Ozone set
    question: How do I add a list of values to an Ozone moderation set?
  - id: ozoneSetDeleteSet
    intent: Delete an Ozone set
    question: How do I remove an entire Ozone set?
  - id: ozoneSetDeleteValues
    intent: Remove values from an Ozone set
    question: How do I take items out of an Ozone set?
  - id: ozoneSetGetValues
    intent: Get the values of an Ozone set
    question: What values are in a particular Ozone set?
  - id: ozoneSetQuerySets
    intent: List Ozone moderation sets
    question: Which Ozone sets exist for moderation?
  - id: ozoneSetUpsertSet
    intent: Create or update an Ozone set's metadata
    question: How do I create a new Ozone set with a description?
  phrasing_ops: 6
  slug: bluesky-ozone-sets-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Ozone settings management operations.
  name: Bluesky Ozone Settings API
  phrasing_intents:
  - id: ozoneSettingListOptions
    intent: List Ozone moderation settings
    question: Which moderation settings are configured on my Ozone instance?
  - id: ozoneSettingRemoveOptions
    intent: Delete Ozone settings
    question: How do I remove a moderation setting from Ozone?
  - id: ozoneSettingUpsertOption
    intent: Set or update an Ozone setting
    question: How do I set a moderation setting on Ozone?
  phrasing_ops: 3
  slug: bluesky-ozone-settings-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Ozone signature and threat analysis operations.
  name: Bluesky Ozone Signatures API
  phrasing_intents:
  - id: ozoneSignatureFindCorrelation
    intent: Find threat signatures shared between accounts
    question: Which threat signatures are shared between two or more accounts?
  - id: ozoneSignatureFindRelatedAccounts
    intent: Find accounts sharing threat signatures with a root
    question: Which accounts share threat signatures with a given account?
  - id: ozoneSignatureSearchAccounts
    intent: Search accounts by threat signature values
    question: How do I find accounts that match a threat signature value?
  phrasing_ops: 3
  slug: bluesky-ozone-signatures-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Ozone team member management operations.
  name: Bluesky Ozone Team API
  phrasing_intents:
  - id: ozoneTeamAddMember
    intent: Add a member to the Ozone team
    question: How do I add a new moderator to the Ozone team?
  - id: ozoneTeamDeleteMember
    intent: Remove a member from the Ozone team
    question: How do I remove someone from the Ozone moderation team?
  - id: ozoneTeamListMembers
    intent: List members with Ozone access
    question: Who has access to the Ozone moderation service?
  - id: ozoneTeamUpdateMember
    intent: Change a member's role or status in Ozone
    question: How do I change a team member's role in Ozone?
  phrasing_ops: 4
  slug: bluesky-ozone-team-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for managing AT Protocol repositories.
  name: Bluesky Repository API
  phrasing_intents:
  - id: repoApplyWrites
    intent: Apply a batch of repo creates, updates and deletes
    question: How do I create, update and delete several records in one transaction?
  - id: repoCreateRecord
    intent: Create a single record in a repository collection
    question: How do I post a new record to a collection in my Bluesky repo?
  - id: repoDeleteRecord
    intent: Delete a record from a repository
    question: How do I delete a record from my Bluesky repo?
  - id: repoDescribeRepo
    intent: Describe an account's repository and collections
    question: Which record collections exist on my Bluesky account?
  - id: repoGetRecord
    intent: Get a single record from a repository
    question: How do I read one record from my Bluesky repo?
  - id: repoImportRepo
    intent: Import a repo from a CAR file
    question: How do I import a whole Bluesky account as a CAR file?
  - id: repoListMissingBlobs
    intent: List blobs missing from my account
    question: Which blobs are missing from my Bluesky account?
  - id: repoListRecords
    intent: List records in a repository collection
    question: How do I list all posts in a collection on my Bluesky account?
  phrasing_ops: 10
  slug: bluesky-repository-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for server management and authentication.
  name: Bluesky Server API
  phrasing_intents:
  - id: serverActivateAccount
    intent: Reactivate a deactivated account
    question: How do I reactivate an account I deactivated on my own PDS?
  - id: serverCheckAccountStatus
    intent: Check an account's status during migration
    question: Is my account still being imported or recovered?
  - id: serverConfirmEmail
    intent: Confirm an email address with a token
    question: How do I confirm an email address on my account?
  - id: serverCreateAccount
    intent: Create a new account on a PDS
    question: How do I create a new account on a Bluesky PDS instance?
  - id: serverCreateAppPassword
    intent: Create an app password
    question: How do I create an app password for my account?
  - id: serverCreateInviteCode
    intent: Create one invite code
    question: How do I create a single invite code for my account?
  - id: serverCreateInviteCodes
    intent: Create several invite codes at once
    question: How do I generate a batch of invite codes?
  - id: serverCreateSession
    intent: Log in to an account
    question: How do I log in to my account with a handle and password?
  phrasing_ops: 25
  slug: bluesky-server-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for managing follows, followers, blocks, mutes, and lists.
  name: Bluesky Social Graph API
  phrasing_intents:
  - id: graphGetActorStarterPacks
    intent: List starter packs I created
    question: Which starter packs have I created?
  - id: graphGetBlocks
    intent: List accounts I am blocking
    question: Who have I blocked?
  - id: graphGetFollowers
    intent: List accounts that follow me
    question: Who follows me?
  - id: graphGetFollows
    intent: List accounts I am following
    question: Who am I following?
  - id: graphGetKnownFollowers
    intent: List followers I also follow
    question: Which of my followers also follow me back?
  - id: graphGetList
    intent: Get a list with its members
    question: Who are the members of a list?
  - id: graphGetListBlocks
    intent: See which mod lists I block
    question: Which mod lists have I blocked?
  - id: graphGetListMutes
    intent: List mod lists I have muted
    question: Which moderation lists have I muted?
  phrasing_ops: 20
  slug: bluesky-social-graph-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for repository synchronization.
  name: Bluesky Sync API
  phrasing_intents:
  - id: syncGetBlob
    intent: Get an account's uploaded blob
    question: How do I fetch an image or file a user uploaded to their Bluesky account?
  - id: syncGetBlocks
    intent: Download repo data blocks by CID
    question: Can I fetch intermediate Merkle-SQL tree nodes or records by CID?
  - id: syncGetLatestCommit
    intent: Get a repo's latest commit and revision
    question: What is the current commit CID and revision of a Bluesky repository?
  - id: syncGetRecord
    intent: Get a record's proof block for a repo
    question: Can I get the data block that proves a record exists or doesn't exist in a repo?
  - id: syncGetRepo
    intent: Download a repository export as CAR
    question: How do I download a Bluesky user's full repository as a CAR file?
  - id: syncGetRepoStatus
    intent: Check a repo's hosting status
    question: Is a particular repository hosted on this server?
  - id: syncListBlobs
    intent: List an account's blobs since a revision
    question: Which files has a user uploaded to their account since a certain revision?
  - id: syncListRepos
    intent: List hosted repositories
    question: Which repositories does this server host?
  phrasing_ops: 10
  slug: bluesky-sync-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: spec
  description: Operations for video upload and processing.
  name: Bluesky Video API
  phrasing_intents:
  - id: videoGetJobStatus
    intent: Check a video processing job
    question: Has my uploaded video finished processing?
  - id: videoGetUploadLimits
    intent: Check my video upload limits
    question: What are my video upload limits?
  - id: videoUploadVideo
    intent: Upload a video for processing
    question: How do I upload a video to Bluesky?
  phrasing_ops: 3
  slug: bluesky-video-api
artifact_total: 123
asyncapis:
- description: 'AsyncAPI definition for the public event streams of the Bluesky network and the underlying AT Protocol. Three streams are documented: * **`com.atproto.sync.subscribeRepos`** - the primary repository e'
  name: Bluesky / AT Protocol Event Streams
  slug: bluesky-asyncapi
collections:
- collection_type: open
  name: Bluesky Social Actor Profiles API
  slug: open-bluesky-actor-profiles-api
- collection_type: open
  name: Bluesky Social Actor Profiles Administration API
  slug: open-bluesky-administration-api
- collection_type: open
  name: Bluesky Social Actor Profiles Chat Actors API
  slug: open-bluesky-chat-actors-api
- collection_type: open
  name: Bluesky Social Actor Profiles Chat Moderation API
  slug: open-bluesky-chat-moderation-api
- collection_type: open
  name: Bluesky Social Actor Profiles Content Labels API
  slug: open-bluesky-content-labels-api
- collection_type: open
  name: Bluesky Social Actor Profiles Conversations API
  slug: open-bluesky-conversations-api
- collection_type: open
  name: Bluesky Social Actor Profiles Feeds API
  slug: open-bluesky-feeds-api
- collection_type: open
  name: Bluesky Social Actor Profiles Identity API
  slug: open-bluesky-identity-api
- collection_type: open
  name: Bluesky Social Actor Profiles Labels API
  slug: open-bluesky-labels-api
- collection_type: open
  name: Bluesky Social Actor Profiles Moderation API
  slug: open-bluesky-moderation-api
- collection_type: open
  name: Bluesky Social Actor Profiles Notifications API
  slug: open-bluesky-notifications-api
- collection_type: open
  name: Bluesky Social Actor Profiles Ozone Communication API
  slug: open-bluesky-ozone-communication-api
- collection_type: open
  name: Bluesky Social Actor Profiles Ozone Moderation API
  slug: open-bluesky-ozone-moderation-api
- collection_type: open
  name: Bluesky Social Actor Profiles Ozone Server API
  slug: open-bluesky-ozone-server-api
- collection_type: open
  name: Bluesky Social Actor Profiles Ozone Sets API
  slug: open-bluesky-ozone-sets-api
- collection_type: open
  name: Bluesky Social Actor Profiles Ozone Settings API
  slug: open-bluesky-ozone-settings-api
- collection_type: open
  name: Bluesky Social Actor Profiles Ozone Signatures API
  slug: open-bluesky-ozone-signatures-api
- collection_type: open
  name: Bluesky Social Actor Profiles Ozone Team API
  slug: open-bluesky-ozone-team-api
- collection_type: open
  name: Bluesky Social Actor Profiles Repository API
  slug: open-bluesky-repository-api
- collection_type: open
  name: Bluesky Social Actor Profiles Server API
  slug: open-bluesky-server-api
- collection_type: open
  name: Bluesky Social Actor Profiles Social Graph API
  slug: open-bluesky-social-graph-api
- collection_type: open
  name: Bluesky Social Actor Profiles Sync API
  slug: open-bluesky-sync-api
- collection_type: open
  name: Bluesky Social Actor Profiles Video API
  slug: open-bluesky-video-api
- collection_type: open
  name: Bluesky Social API
  slug: open-bluesky
- collection_type: bruno
  name: Bluesky Bruno Collection
  slug: bruno
common:
- group: company
  title: ''
  type: Website
  url: https://bsky.app/
- group: design
  href: https://artifacts.apis.io/bluesky/rules/bluesky-rules.yml
  title: ''
  type: Spectral
  url: rules/bluesky-rules.yml
- group: design
  href: https://artifacts.apis.io/bluesky/rules/bluesky-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bluesky-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bluesky/json-ld/bluesky-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bluesky-context.jsonld
- group: design
  href: https://artifacts.apis.io/bluesky/vocabulary/bluesky-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bluesky-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bluesky/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bluesky/data-model/bluesky-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bluesky-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bluesky/security/bluesky-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bluesky-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/bluesky/errors/bluesky-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bluesky-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bluesky/conformance/bluesky-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluesky-conformance.yml
- group: other
  href: https://artifacts.apis.io/bluesky/overlays/bluesky-actor-profiles-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bluesky-actor-profiles-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bluesky/well-known/bluesky-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluesky-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluesky/hosts/bluesky-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluesky-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluesky/vendors/bluesky-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluesky-vendors.yml
- group: build
  href: https://artifacts.apis.io/bluesky/packages/bluesky-packages.yml
  title: ''
  type: Packages
  url: packages/bluesky-packages.yml
- group: commercial
  href: https://artifacts.apis.io/bluesky/plans/bluesky-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluesky-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bluesky/rate-limits/bluesky-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bluesky-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bluesky/finops/bluesky-finops.yml
  title: ''
  type: FinOps
  url: finops/bluesky-finops.yml
- group: other
  href: https://artifacts.apis.io/bluesky/capabilities/bluesky-capability-edges.yml
  title: Bluesky Business Capability Map
  type: CapabilityMap
  url: capabilities/bluesky-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bluesky/agentic-access/bluesky-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bluesky-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bluesky/security/bluesky-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bluesky-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bluesky/security/bluesky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluesky-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bluesky/authentication/bluesky-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluesky-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bluesky-pbc
- group: other
  title: Bots | Bluesky
  type: Bots
  url: https://docs.bsky.app/docs/starter-templates/bots
- group: operate
  title: Support | Bluesky
  type: Support
  url: https://docs.bsky.app/docs/category/support
- group: company
  title: Blog | Bluesky
  type: Blog
  url: https://docs.bsky.app/blog
- group: start
  title: Get Started | Bluesky
  type: GettingStarted
  url: https://docs.bsky.app/docs/get-started
- group: other
  title: Starter Templates | Bluesky
  type: Templates
  url: https://docs.bsky.app/docs/category/starter-templates
- group: learn
  title: Tutorials | Bluesky
  type: Tutorials
  url: https://docs.bsky.app/docs/category/tutorials
- group: company
  title: Developer Mailing List | Bluesky
  type: Newsletter
  url: https://docs.bsky.app/docs/support/mailing-list
- group: build
  title: Postman Workspace
  type: PostmanWorkspace
  url: https://www.postman.com/api-evangelist/bluesky/overview
- group: docs
  title: Developer Guidelines | Bluesky
  type: Guidelines
  url: https://docs.bsky.app/docs/support/developer-guidelines
- group: other
  title: Custom Feeds | Bluesky
  type: CustomFeeds
  url: https://docs.bsky.app/docs/starter-templates/custom-feeds
- group: other
  title: AT Protocol Guide | Bluesky
  type: Protocol
  url: https://docs.bsky.app/docs/advanced-guides/atproto
- group: docs
  title: Advanced Guides | Bluesky
  type: AdvancedGuides
  url: https://docs.bsky.app/docs/category/advanced-guides
- group: commercial
  title: Terms of Service | Bluesky
  type: TermsOfService
  url: https://bsky.social/about/support/tos
- group: commercial
  title: Privacy Policy | Bluesky
  type: PrivacyPolicy
  url: https://bsky.social/about/support/privacy-policy
- group: docs
  title: Community Guidelines | Bluesky
  type: CommunityGuidelines
  url: https://bsky.social/about/support/community-guidelines
- group: build
  title: AT Protocol SDKs
  type: SDKs
  url: https://atproto.com/sdks
- group: other
  title: AT Protocol Overview
  type: ProtocolOverview
  url: https://atproto.com/guides/overview
- group: docs
  title: AT Protocol Specifications
  type: Specification
  url: https://atproto.com/
- group: build
  title: Bluesky GitHub Organization
  type: GitHubOrg
  url: https://github.com/bluesky-social
- group: build
  title: AT Protocol Reference Implementation
  type: GitHubRepository
  url: https://github.com/bluesky-social/atproto
- group: build
  title: Feed Generator Starter Kit
  type: GitHubRepository
  url: https://github.com/bluesky-social/feed-generator
- group: build
  title: Ozone Moderation Tool
  type: GitHubRepository
  url: https://github.com/bluesky-social/ozone
- group: operate
  title: GitHub Discussions | AT Protocol
  type: Forums
  url: https://github.com/bluesky-social/atproto/discussions
- group: other
  title: ''
  type: Summary
  url: ''
- group: commercial
  href: https://artifacts.apis.io/bluesky/terms/bluesky-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluesky-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluesky/privacy/bluesky-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluesky-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluesky/eligibility/bluesky-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluesky-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bluesky/data-license/bluesky-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluesky-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bluesky-social/diderot
created: '2024-11-16'
description: API for the Bluesky decentralized social network built on the AT Protocol.
finops:
- has_sources: false
  method: generated
  name: Bluesky Finops
  primary_unit: request
  service_category: API
  slug: bluesky-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluesky.png
json_schemas:
- name: AppBskyActorDefsPreferences
  property_count: 0
  slug: bluesky-app-bsky-actor-defs-preferences
- name: AppBskyActorDefsProfileViewBasic
  property_count: 8
  slug: bluesky-app-bsky-actor-defs-profile-view-basic
- name: AppBskyActorDefsProfileViewDetailed
  property_count: 16
  slug: bluesky-app-bsky-actor-defs-profile-view-detailed
- name: AppBskyActorDefsProfileView
  property_count: 10
  slug: bluesky-app-bsky-actor-defs-profile-view
- name: AppBskyFeedDefsFeedViewPost
  property_count: 4
  slug: bluesky-app-bsky-feed-defs-feed-view-post
- name: AppBskyFeedDefsGeneratorView
  property_count: 13
  slug: bluesky-app-bsky-feed-defs-generator-view
- name: AppBskyFeedDefsInteraction
  property_count: 3
  slug: bluesky-app-bsky-feed-defs-interaction
- name: AppBskyFeedDefsPostView
  property_count: 13
  slug: bluesky-app-bsky-feed-defs-post-view
- name: AppBskyFeedDefsThreadViewPost
  property_count: 3
  slug: bluesky-app-bsky-feed-defs-thread-view-post
- name: AppBskyGraphDefsListView
  property_count: 12
  slug: bluesky-app-bsky-graph-defs-list-view
- name: AppBskyGraphDefsNotFoundActor
  property_count: 2
  slug: bluesky-app-bsky-graph-defs-not-found-actor
- name: AppBskyGraphDefsRelationship
  property_count: 3
  slug: bluesky-app-bsky-graph-defs-relationship
- name: AppBskyGraphDefsStarterPackViewBasic
  property_count: 9
  slug: bluesky-app-bsky-graph-defs-starter-pack-view-basic
- name: AppBskyGraphDefsStarterPackView
  property_count: 11
  slug: bluesky-app-bsky-graph-defs-starter-pack-view
- name: AppBskyLabelerDefsLabelerViewDetailed
  property_count: 8
  slug: bluesky-app-bsky-labeler-defs-labeler-view-detailed
- name: AppBskyLabelerDefsLabelerView
  property_count: 7
  slug: bluesky-app-bsky-labeler-defs-labeler-view
- name: AppBskyNotificationListNotificationsNotification
  property_count: 9
  slug: bluesky-app-bsky-notification-list-notifications-notification
- name: AppBskyVideoDefsJobStatus
  property_count: 7
  slug: bluesky-app-bsky-video-defs-job-status
- name: ChatBskyConvoDefsConvoView
  property_count: 7
  slug: bluesky-chat-bsky-convo-defs-convo-view
- name: ChatBskyConvoDefsDeletedMessageView
  property_count: 4
  slug: bluesky-chat-bsky-convo-defs-deleted-message-view
- name: ChatBskyConvoDefsLogCreateMessage
  property_count: 3
  slug: bluesky-chat-bsky-convo-defs-log-create-message
- name: ChatBskyConvoDefsLogDeleteMessage
  property_count: 3
  slug: bluesky-chat-bsky-convo-defs-log-delete-message
- name: ChatBskyConvoDefsMessageInput
  property_count: 3
  slug: bluesky-chat-bsky-convo-defs-message-input
- name: ChatBskyConvoDefsMessageView
  property_count: 7
  slug: bluesky-chat-bsky-convo-defs-message-view
- name: ChatBskyModerationGetActorMetadataMetadata
  property_count: 4
  slug: bluesky-chat-bsky-moderation-get-actor-metadata-metadata
- name: ComAtprotoAdminDefsAccountView
  property_count: 12
  slug: bluesky-com-atproto-admin-defs-account-view
- name: ComAtprotoAdminDefsRepoBlobRef
  property_count: 3
  slug: bluesky-com-atproto-admin-defs-repo-blob-ref
- name: ComAtprotoAdminDefsRepoRef
  property_count: 1
  slug: bluesky-com-atproto-admin-defs-repo-ref
- name: ComAtprotoAdminDefsStatusAttr
  property_count: 2
  slug: bluesky-com-atproto-admin-defs-status-attr
- name: ComAtprotoLabelDefsLabel
  property_count: 9
  slug: bluesky-com-atproto-label-defs-label
- name: ComAtprotoModerationDefsReasonType
  property_count: 0
  slug: bluesky-com-atproto-moderation-defs-reason-type
- name: ComAtprotoRepoApplyWritesCreateResult
  property_count: 3
  slug: bluesky-com-atproto-repo-apply-writes-create-result
- name: ComAtprotoRepoApplyWritesCreate
  property_count: 3
  slug: bluesky-com-atproto-repo-apply-writes-create
- name: ComAtprotoRepoApplyWritesDelete
  property_count: 2
  slug: bluesky-com-atproto-repo-apply-writes-delete
- name: ComAtprotoRepoApplyWritesUpdateResult
  property_count: 3
  slug: bluesky-com-atproto-repo-apply-writes-update-result
- name: ComAtprotoRepoApplyWritesUpdate
  property_count: 3
  slug: bluesky-com-atproto-repo-apply-writes-update
- name: ComAtprotoRepoListRecordsRecord
  property_count: 3
  slug: bluesky-com-atproto-repo-list-records-record
- name: ComAtprotoRepoStrongRef
  property_count: 2
  slug: bluesky-com-atproto-repo-strong-ref
- name: ComAtprotoServerCreateAppPasswordAppPassword
  property_count: 4
  slug: bluesky-com-atproto-server-create-app-password-app-password
- name: ComAtprotoServerCreateInviteCodesAccountCodes
  property_count: 2
  slug: bluesky-com-atproto-server-create-invite-codes-account-codes
- name: ComAtprotoServerDefsInviteCode
  property_count: 7
  slug: bluesky-com-atproto-server-defs-invite-code
- name: ComAtprotoServerDescribeServerContact
  property_count: 1
  slug: bluesky-com-atproto-server-describe-server-contact
- name: ComAtprotoServerDescribeServerLinks
  property_count: 2
  slug: bluesky-com-atproto-server-describe-server-links
- name: ComAtprotoServerListAppPasswordsAppPassword
  property_count: 3
  slug: bluesky-com-atproto-server-list-app-passwords-app-password
- name: ComAtprotoSyncListReposRepo
  property_count: 5
  slug: bluesky-com-atproto-sync-list-repos-repo
- name: ToolsOzoneCommunicationDefsTemplateView
  property_count: 9
  slug: bluesky-tools-ozone-communication-defs-template-view
- name: ToolsOzoneModerationDefsModEventViewDetail
  property_count: 6
  slug: bluesky-tools-ozone-moderation-defs-mod-event-view-detail
- name: ToolsOzoneModerationDefsModEventView
  property_count: 8
  slug: bluesky-tools-ozone-moderation-defs-mod-event-view
- name: ToolsOzoneModerationDefsRecordViewDetail
  property_count: 8
  slug: bluesky-tools-ozone-moderation-defs-record-view-detail
- name: ToolsOzoneModerationDefsRepoViewDetail
  property_count: 14
  slug: bluesky-tools-ozone-moderation-defs-repo-view-detail
- name: ToolsOzoneModerationDefsRepoView
  property_count: 11
  slug: bluesky-tools-ozone-moderation-defs-repo-view
- name: ToolsOzoneModerationDefsSubjectStatusView
  property_count: 19
  slug: bluesky-tools-ozone-moderation-defs-subject-status-view
- name: ToolsOzoneServerGetConfigServiceConfig
  property_count: 1
  slug: bluesky-tools-ozone-server-get-config-service-config
- name: ToolsOzoneServerGetConfigViewerConfig
  property_count: 1
  slug: bluesky-tools-ozone-server-get-config-viewer-config
- name: ToolsOzoneSetDefsSet
  property_count: 2
  slug: bluesky-tools-ozone-set-defs-set
- name: ToolsOzoneSetDefsSetView
  property_count: 5
  slug: bluesky-tools-ozone-set-defs-set-view
- name: ToolsOzoneSettingDefsOption
  property_count: 10
  slug: bluesky-tools-ozone-setting-defs-option
- name: ToolsOzoneSignatureDefsSigDetail
  property_count: 2
  slug: bluesky-tools-ozone-signature-defs-sig-detail
- name: ToolsOzoneSignatureFindRelatedAccountsRelatedAccount
  property_count: 2
  slug: bluesky-tools-ozone-signature-find-related-accounts-related-account
- name: ToolsOzoneTeamDefsMember
  property_count: 7
  slug: bluesky-tools-ozone-team-defs-member
jsonld:
- class_count: 120
  name: Bluesky Context
  property_count: 205
  slug: bluesky-context
layout: provider
modified: '2026-05-29'
name: Bluesky
nav: Providers
network: true
overview: 'Bluesky publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Jetstream, Actor Profiles API, Administration API, and 21 more. Tagged areas include At-Protocol, Decentralized, Federated, Open Source, and Social Network.


  The Bluesky catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Bluesky''s developer surface includes authentication, support, engineering blog, getting-started guide, and 48 more developer resources.'
plans:
- name: Bluesky Plans Pricing
  plan_count: 3
  slug: bluesky-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Bluesky Rate Limits
  slug: bluesky-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Bluesky — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: bluesky-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Bluesky API Rules
  rule_count: 70
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 10
  slug: bluesky-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.85
  coverage:
    artifact_dirs: 37
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 59.9
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bluesky/bluesky-2026-06-20T173536.png
security:
- kind: authentication
  name: Bluesky Authentication
  slug: bluesky-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bluesky Domain Security
  slug: bluesky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bluesky Vulnerability Disclosure
  slug: bluesky-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: bluesky-get-feed
  slug: bluesky-get-feed
  url: https://artifacts.apis.io/bluesky/skills/bluesky-get-feed.md
- name: bluesky-mute-actor
  slug: bluesky-mute-actor
  url: https://artifacts.apis.io/bluesky/skills/bluesky-mute-actor.md
- name: bluesky-notifications-fetch-and-mark-seen
  slug: bluesky-notifications-fetch-and-mark-seen
  url: https://artifacts.apis.io/bluesky/skills/bluesky-notifications-fetch-and-mark-seen.md
slug: bluesky
tags:
- At-Protocol
- Decentralized
- Federated
- Open Source
- Social Network
- Social Media
- Real-Time
- Social
website: https://bsky.app/
---
