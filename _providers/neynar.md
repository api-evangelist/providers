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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 1
  name: Neynar Agentic Access
  operation_count: 203
  slug: neynar-agentic-access
  summary_line: 203 operations · 70 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations for building AI agents
  name: Neynar Agents API
  phrasing_intents:
  - id: lookup-cast-conversation-summary
    intent: Summarize a cast conversation
    question: Can I get an LLM summary of all casts in a conversation?
  - id: create-transaction-pay-frame
    intent: Create a mini app for payments
    question: How do I collect payments through a mini app?
  - id: fetch-user-interactions
    intent: List interactions between two users
    question: What has one user done to another?
  phrasing_ops: 3
  slug: neynar-agents-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to mini app host notifications
  name: Neynar App Host API
  phrasing_intents:
  - id: app-host-get-event
    intent: Generate an app host event
    question: How do I get the event object for a mini app event?
  - id: app-host-post-event
    intent: Send an app_host event to the webhook
    question: Can my app send events to the domain's webhook for a user?
  - id: app-host-get-user-state
    intent: Check notification state across mini app domains
    question: Which of my mini app domains have notifications enabled for a user?
  phrasing_ops: 3
  slug: neynar-app-host-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: The AuthAddress API from Neynar — 2 operation(s) for authaddress.
  name: Neynar AuthAddress API
  phrasing_intents:
  - id: lookup-developer-managed-auth-address
    intent: Check a developer-managed auth address
    question: Is a developer-managed auth address still valid?
  - id: register-signed-key-for-developer-managed-auth-address
    intent: Register a signed key for an auth address
    question: How do I let an app register a user's auth address?
  phrasing_ops: 2
  slug: neynar-authaddress-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to a ban
  name: Neynar Ban API
  phrasing_intents:
  - id: delete-bans
    intent: Unban FIDs from my app
    question: How do I unban FIDs I previously banned?
  - id: publish-bans
    intent: Ban FIDs from my app
    question: How do I ban a list of FIDs from my Farcaster app?
  - id: fetch-ban-list
    intent: List banned FIDs
    question: Which FIDs has my app banned?
  phrasing_ops: 3
  slug: neynar-ban-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to a block
  name: Neynar Block API
  phrasing_intents:
  - id: delete-block
    intent: Unblock a Farcaster user
    question: How do I unblock a user I blocked?
  - id: publish-block
    intent: Block a Farcaster user
    question: How do I block a Farcaster user?
  - id: fetch-block-list
    intent: List blocked and blocking FIDs
    question: Who has blocked me on Farcaster?
  phrasing_ops: 3
  slug: neynar-block-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to cast
  name: Neynar Cast API
  phrasing_intents:
  - id: delete-cast
    intent: Delete a cast
    question: Can I delete a cast I posted on Farcaster?
  - id: lookup-cast-by-hash-or-url
    intent: Look up a cast by URL or hash
    question: Can I fetch one Farcaster cast from its URL?
  - id: publish-cast
    intent: Post a cast or reply
    question: How do I post a new cast on Farcaster?
  - id: lookup-cast-conversation
    intent: Get a cast's conversation
    question: How do I see all replies and ancestors of a cast?
  - id: fetch-embedded-url-metadata
    intent: Crawl URL metadata for embedding
    question: What metadata does a URL need before I can embed it in a cast?
  - id: fetch-cast-quotes
    intent: Find casts quoting a cast
    question: Which casts quote a particular Farcaster cast?
  - id: search-casts
    intent: Search Farcaster casts
    question: How do I search Farcaster casts for a keyword?
  - id: fetch-bulk-casts
    intent: Fetch several casts by hash
    question: Can I fetch multiple Farcaster casts at once by their hashes?
  phrasing_ops: 8
  slug: neynar-cast-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to casts.
  name: Neynar Casts API
  phrasing_intents:
  - id: lookup-cast-by-hash-and-fid
    intent: Look up a cast by FID and hash
    question: How do I fetch a single cast when I know both the creator's FID and the cast hash?
  - id: fetch-users-casts
    intent: List a user's casts
    question: How do I see all the casts a particular user has posted?
  - id: fetch-casts-mentioning-user
    intent: List casts mentioning a user
    question: Which casts mention a particular Farcaster user?
  - id: fetch-casts-by-parent
    intent: List replies to a parent cast
    question: How do I see all the replies in a conversation thread?
  phrasing_ops: 4
  slug: neynar-casts-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to channels
  name: Neynar Channel API
  phrasing_intents:
  - id: lookup-channel
    intent: Look up a Farcaster channel
    question: How do I get the details of a Farcaster channel by its ID?
  - id: fetch-bulk-channels
    intent: Look up several Farcaster channels at once
    question: Can I fetch details for a batch of Farcaster channels in one call?
  - id: unfollow-channel
    intent: Unfollow a Farcaster channel
    question: How do I stop following a Farcaster channel?
  - id: follow-channel
    intent: Follow a Farcaster channel
    question: How do I follow a Farcaster channel?
  - id: fetch-followers-for-a-channel
    intent: List followers of a channel
    question: Who follows a particular Farcaster channel?
  - id: fetch-relevant-followers-for-a-channel
    intent: List followers a viewer might care about
    question: Which of a channel's followers are most relevant to me?
  - id: fetch-all-channels
    intent: List all Farcaster channels
    question: Can I get a list of every Farcaster channel?
  - id: remove-channel-member
    intent: Remove a user from a channel
    question: How do I kick a member out of a Farcaster channel?
  phrasing_ops: 17
  slug: neynar-channel-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to feed
  name: Neynar Feed API
  phrasing_intents:
  - id: fetch-feed
    intent: Build a feed from filters
    question: How do I build a feed from a list of FIDs?
  - id: fetch-feed-by-channel-ids
    intent: Get casts from channels
    question: How do I see casts from specific Farcaster channels?
  - id: fetch-user-following-feed
    intent: Build a following feed
    question: How do I build a feed of who a user is following?
  - id: fetch-feed-for-you
    intent: Build a For You feed
    question: How do I build a personalized For You feed?
  - id: fetch-feed-by-parent-urls
    intent: Build a feed from parent URLs
    question: How do I build a feed from a list of parent URLs?
  - id: fetch-feed-by-topic
    intent: Build a feed for a topic
    question: How do I build a feed for a topic slug?
  - id: fetch-trending-feed
    intent: Build a trending feed
    question: How do I build a trending feed for a channel?
  - id: fetch-casts-for-user
    intent: List a user's recent casts
    question: How do I list the recent casts of a user?
  phrasing_ops: 10
  slug: neynar-feed-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to fname
  name: Neynar Fname API
  phrasing_intents:
  - id: is-fname-available
    intent: Check whether a Farcaster name is available
    question: Is a particular Farcaster name still available to claim?
  phrasing_ops: 1
  slug: neynar-fname-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to follows
  name: Neynar Follows API
  phrasing_intents:
  - id: fetch-user-followers
    intent: List who follows a user
    question: Who is following a particular Farcaster user?
  - id: fetch-user-reciprocal-followers
    intent: List mutual followers
    question: Which of a user's followers also follow them back?
  - id: fetch-relevant-followers
    intent: List users who follow a profile
    question: Which users follow a profile, as shown on the profile page?
  - id: fetch-user-following
    intent: List who a user is following
    question: Who is a given Farcaster user following?
  - id: fetch-follow-suggestions
    intent: Suggest users to follow
    question: What users should a Farcaster user follow?
  phrasing_ops: 5
  slug: neynar-follows-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to mini apps
  name: Neynar Frame API
  phrasing_intents:
  - id: fetch-frame-catalog
    intent: Browse featured mini apps
    question: Which mini apps are featured on Farcaster right now?
  - id: fetch-notification-tokens
    intent: List mini app notification tokens
    question: What notification tokens are registered for my mini app?
  - id: get-notification-campaign-stats
    intent: Get notification campaign stats
    question: How many notifications were delivered and opened for a campaign?
  - id: publish-frame-notifications
    intent: Send notifications to mini app interactors
    question: How do I send a notification to everyone who interacted with my mini app?
  - id: fetch-relevant-frames
    intent: Find mini apps a user is likely to like
    question: Which mini apps are relevant to a particular user?
  - id: search-frames
    intent: Search mini apps
    question: How do I find a mini app by name?
  - id: get-transaction-pay-frame
    intent: Get a transaction pay mini app
    question: What are the details of a transaction pay mini app?
  phrasing_ops: 7
  slug: neynar-frame-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to hub events.
  name: Neynar HubEvents API
  phrasing_intents:
  - id: fetch-events
    intent: List Farcaster hub events
    question: How do I page through all events from a Farcaster hub?
  - id: lookup-event
    intent: Look up a Farcaster hub event
    question: How do I fetch one event by its ID?
  phrasing_ops: 2
  slug: neynar-hubevents-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to hub information.
  name: Neynar Info API
  phrasing_intents:
  - id: lookup-hub-info
    intent: Get hub information and database stats
    question: What is the current state of the Farcaster hub?
  phrasing_ops: 1
  slug: neynar-info-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to links.
  name: Neynar Links API
  phrasing_intents:
  - id: lookup-user-relation
    intent: Look up a single follow link
    question: How do I check whether FID 2 follows FID 3?
  - id: fetch-user-following
    intent: List who a user follows
    question: Who is FID 2 following?
  - id: fetch-user-followers
    intent: List who follows a user
    question: Who is following FID 3?
  phrasing_ops: 3
  slug: neynar-links-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to login
  name: Neynar Login API
  phrasing_intents:
  - id: fetch-nonce
    intent: Get a login nonce
    question: What nonce do I need to sign a message to log in to Farcaster?
  phrasing_ops: 1
  slug: neynar-login-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to messages.
  name: Neynar Message API
  phrasing_intents:
  - id: publish-message
    intent: Submit a signed message to Farcaster
    question: How do I post a signed message to the Farcaster network?
  - id: validate-message
    intent: Validate a signed message on Farcaster
    question: Can I check whether a signed message is valid before submitting it?
  phrasing_ops: 2
  slug: neynar-message-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to retrieving metrics
  name: Neynar Metrics API
  phrasing_intents:
  - id: fetch-cast-metrics
    intent: Get engagement metrics for casts
    question: How many likes and recasts did a particular cast get?
  phrasing_ops: 1
  slug: neynar-metrics-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to a mute
  name: Neynar Mute API
  phrasing_intents:
  - id: delete-mute
    intent: Unmute a Farcaster user
    question: How do I unmute someone I blocked?
  - id: publish-mute
    intent: Mute a Farcaster user
    question: How do I mute someone on Farcaster?
  - id: fetch-mute-list
    intent: List muted FIDs
    question: Which FIDs have I muted?
  phrasing_ops: 3
  slug: neynar-mute-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to notifications
  name: Neynar Notifications API
  phrasing_intents:
  - id: fetch-all-notifications
    intent: List a user's Farcaster notifications
    question: What notifications has a Farcaster user received?
  - id: fetch-channel-notifications-for-user
    intent: List a user's notifications in channels
    question: How do I see only the notifications a user got in specific channels?
  - id: fetch-notifications-by-parent-url-for-user
    intent: List a user's notifications on parent URLs
    question: Which notifications did a user get on a particular post or URL?
  - id: mark-notifications-as-seen
    intent: Mark Farcaster notifications as seen
    question: How do I clear my Farcaster unread notifications?
  phrasing_ops: 4
  slug: neynar-notifications-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to on-chain events.
  name: Neynar OnChainEvents API
  phrasing_intents:
  - id: lookup-on-chain-id-registry-event-by-address
    intent: Look up an address's ID registry event
    question: Which on-chain ID registry event belongs to a given Ethereum address?
  - id: fetch-user-on-chain-events
    intent: List a user's on-chain events
    question: What on-chain events has a Farcaster user published?
  - id: fetch-user-on-chain-signers-events
    intent: List or look up a user's signers
    question: Which signing keys has a Farcaster user added?
  phrasing_ops: 3
  slug: neynar-onchainevents-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: The organization API from Neynar — 1 operation(s) for organization.
  name: Neynar Organization API
  phrasing_intents:
  - id: billing
    intent: Get my organization's billing details
    question: Which plan is my organization on and when does it renew?
  phrasing_ops: 1
  slug: neynar-organization-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: The portal API from Neynar — 3 operation(s) for portal.
  name: Neynar Portal API
  phrasing_intents:
  - id: billing
    intent: Get my organization's billing and plan
    question: What plan is my organization on and when does it renew?
  - id: upgrade
    intent: Upgrade my organization's subscription
    question: How do I upgrade my organization's plan and apply a credit?
  - id: upgrade-preview
    intent: Preview a subscription upgrade
    question: How much would it cost to upgrade to a new plan?
  phrasing_ops: 3
  slug: neynar-portal-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to reaction
  name: Neynar Reaction API
  phrasing_intents:
  - id: delete-reaction
    intent: Remove a like or recast
    question: How do I undo a like I already posted on a cast?
  - id: publish-reaction
    intent: Like or recast a cast
    question: How do I like a Farcaster cast with my signer?
  - id: fetch-cast-reactions
    intent: List likes and recasts on a cast
    question: How many likes and recasts has a Farcaster cast received?
  - id: fetch-user-reactions
    intent: List a user's likes and recasts
    question: What has a Farcaster user liked or recast?
  phrasing_ops: 4
  slug: neynar-reaction-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to reactions.
  name: Neynar Reactions API
  phrasing_intents:
  - id: lookup-reaction-by-id
    intent: Look up a reaction by its FID and target
    question: How do I find a specific reaction on a cast by its FID?
  - id: fetch-cast-reactions
    intent: List reactions on a cast
    question: How many likes and recasts has a particular cast received?
  - id: fetch-user-reactions
    intent: List a user's reactions
    question: What has a user liked or recast?
  - id: fetch-reactions-by-target
    intent: List reactions targeting a URL
    question: Which casts have been liked or recast because of a given URL?
  phrasing_ops: 4
  slug: neynar-reactions-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to signer
  name: Neynar Signer API
  phrasing_intents:
  - id: fetch-authorization-url
    intent: Get the Farcaster login authorization URL
    question: How do I get a link for a user to sign in to Farcaster with my app?
  - id: publish-message-to-farcaster
    intent: Publish a signed message to Farcaster
    question: How do I post a message to Farcaster from my app?
  - id: lookup-signer
    intent: Check a signer's status by UUID
    question: Is my signer approved yet?
  - id: create-signer
    intent: Create a signer for Farcaster
    question: How do I create a new signer for my app?
  - id: lookup-developer-managed-signer
    intent: Get the status of a developer managed signer
    question: Is a particular developer managed Farcaster signer enabled?
  - id: register-signed-key-for-developer-managed-signer
    intent: Register a signed key for a developer-managed signer
    question: How do I register a signed key for a developer-managed signer?
  - id: fetch-signers
    intent: List signers for a custody address
    question: Which signers are linked to a custody address?
  - id: register-signed-key
    intent: Register a signed key for a signer
    question: How do I register a signed key for an existing signer?
  phrasing_ops: 8
  slug: neynar-signer-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to storage
  name: Neynar Storage API
  phrasing_intents:
  - id: lookup-user-storage-allocations
    intent: Check a user's storage allocation
    question: How much storage has been allocated to a Farcaster user?
  - id: buy-storage
    intent: Buy storage for a user
    question: How do I rent storage for a Farcaster user?
  - id: lookup-user-storage-usage
    intent: Check a user's storage usage
    question: How much storage is a user actually using?
  - id: lookup-user-storage-limit
    intent: Get a user's storage limits
    question: What is the maximum storage a Farcaster user is allowed?
  phrasing_ops: 4
  slug: neynar-storage-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: The studio API from Neynar — 32 operation(s) for studio.
  name: Neynar Studio API
  phrasing_intents:
  - id: get-credit-drop
    intent: Get my credit drop
    question: What credit drop did I get last?
  - id: claim-credit-drop
    intent: Claim my credit drop
    question: How do I claim the credit drop I was given?
  - id: delete-deployment
    intent: Delete a miniapp generator deployment
    question: How do I delete a miniapp generator deployment?
  - id: list-deployments
    intent: List my miniapp generator deployments
    question: Which miniapp generator deployments do I have?
  - id: create-deployment
    intent: Create a miniapp generator deployment
    question: How do I deploy a miniapp generator for my Farcaster ID?
  - id: get-account-association
    intent: Get a miniapp's account association
    question: Where do I find the account-association.json file for my miniapp?
  - id: associate-deployment
    intent: Associate a miniapp with a Farcaster account
    question: How do I link my generated miniapp to my Farcaster account?
  - id: build
    intent: Build a generated miniapp
    question: How do I build my generated miniapp with automatic error fixing?
  phrasing_ops: 39
  slug: neynar-studio-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to a subscriptions
  name: Neynar Subscribers API
  phrasing_intents:
  - id: fetch-subscribed-to-for-fid
    intent: List what a user is subscribed to
    question: Which FIDs and contracts is a given FID subscribed to?
  - id: fetch-subscribers-for-fid
    intent: List a user's subscribers
    question: Who is following a Farcaster user?
  - id: fetch-subscriptions-for-fid
    intent: List subscriptions a user created
    question: Which subscriptions has a user created?
  - id: fetch-subscription-check
    intent: Check if addresses subscribe to an STP contract
    question: Is a wallet address subscribed to a Hypersub contract?
  phrasing_ops: 4
  slug: neynar-subscribers-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: The subscription API from Neynar — 2 operation(s) for subscription.
  name: Neynar Subscription API
  phrasing_intents:
  - id: upgrade
    intent: Upgrade the organization's subscription plan
    question: How do I upgrade my organization's subscription to a new plan?
  - id: upgrade-preview
    intent: Preview a subscription plan change
    question: What would my bill look like if I upgraded to a new plan?
  phrasing_ops: 2
  slug: neynar-subscription-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: The Topic API from Neynar — 1 operation(s) for topic.
  name: Neynar Topic API
  phrasing_intents:
  - id: list-trending-topics
    intent: List trending Farcaster topics
    question: What topics are trending on Farcaster right now?
  phrasing_ops: 1
  slug: neynar-topic-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to user
  name: Neynar User API
  phrasing_intents:
  - id: update-user
    intent: Update a Farcaster user profile
    question: How do I change my Farcaster bio or profile picture?
  - id: register-account
    intent: Register a new Farcaster account
    question: How do I create a Farcaster account from a wallet address?
  - id: get-user-best-friends
    intent: List a user's best friends
    question: Who are the users I interact with most on Farcaster?
  - id: fetch-bulk-users-by-eth-or-sol-address
    intent: Find Farcaster users by Ethereum or Solana address
    question: Which Farcaster users hold a particular Ethereum address?
  - id: fetch-bulk-users
    intent: Look up several Farcaster users by FID
    question: How do I fetch profile data for many Farcaster users at once?
  - id: fetch-users-by-location
    intent: Find Farcaster users near a location
    question: Who are the Farcaster users near a given latitude and longitude?
  - id: lookup-user-by-username
    intent: Look up a Farcaster user by username
    question: How do I find a Farcaster user from their username?
  - id: lookup-users-by-x-username
    intent: Find Farcaster users who verified an X username
    question: Which Farcaster users have verified a given X (Twitter) handle?
  phrasing_ops: 16
  slug: neynar-user-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to usernames.
  name: Neynar Usernames API
  phrasing_intents:
  - id: fetch-username-proofs-by-fid
    intent: Get the proof of a username claim
    question: What proof did a user publish to claim a username?
  - id: fetch-username-proof-by-name
    intent: Get a username proof by name
    question: Can I fetch the proof for a username?
  phrasing_ops: 2
  slug: neynar-usernames-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to verifications.
  name: Neynar Verifications API
  phrasing_intents:
  - id: fetch-verifications-by-fid
    intent: List verifications provided by a user
    question: Which social accounts has a Farcaster user verified?
  phrasing_ops: 1
  slug: neynar-verifications-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to a webhook
  name: Neynar Webhook API
  phrasing_intents:
  - id: delete-webhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events by deleting it?
  - id: lookup-webhook
    intent: Get a webhook
    question: How do I look up one webhook by its ID?
  - id: update-webhook-active-status
    intent: Turn a webhook on or off
    question: How do I pause a webhook without deleting it?
  - id: publish-webhook
    intent: Create a webhook
    question: How do I subscribe my server to Farcaster events with a new webhook?
  - id: update-webhook
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: fetch-webhooks
    intent: List a user's webhooks
    question: Which webhooks are attached to my Farcaster user?
  phrasing_ops: 6
  slug: neynar-webhook-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: contract
  description: Operations related to FIDs.
  name: Neynar Fids API
  phrasing_intents:
  - id: fetch-fids
    intent: List all Farcaster user IDs
    question: What user IDs exist on the Farcaster network?
  phrasing_ops: 1
  slug: neynar-fids-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Securely communicate and perform actions on behalf of users across different apps
  name: Neynar Action API
  phrasing_intents:
  - id: publish-farcaster-action
    intent: Send a signed action on behalf of a user
    question: How do I send a signed action on behalf of a user from another app?
  phrasing_ops: 1
  slug: neynar-action-api
- baseURL: https://api.neynar.com
  baseurl_source: declared
  description: Operations related to onchain data
  name: Neynar On Chain API
  phrasing_intents:
  - id: fetch-relevant-fungible-owners
    intent: List holders of a fungible asset
    question: Who holds a particular ERC-20 token on Farcaster?
  - id: fetch-bulk-relevant-fungible-owners
    intent: Find token holders for several contracts
    question: Who holds each of these token contracts onchain right now?
  - id: send-fungibles-to-users
    intent: Send fungibles to Farcaster users
    question: How do I send a token to several Farcaster users at once?
  - id: fetch-fungible-trades
    intent: List recent trades of a fungible
    question: What trades have happened in a fungible token recently?
  - id: fetch-trending-fungibles
    intent: List trending fungibles
    question: Which fungible tokens are trending right now?
  - id: fetch-fungibles
    intent: Get details for fungible assets
    question: What are the details of several fungible assets?
  - id: deploy-erc721
    intent: Deploy an ERC-721 NFT collection
    question: How do I deploy a new ERC-721 NFT collection?
  - id: generate-image
    intent: Generate an NFT image with AI
    question: Can I generate an NFT image from a text prompt?
  phrasing_ops: 19
  slug: neynar-on-chain-api
- baseURL: https://snapchain-api.neynar.com
  baseurl_source: declared
  description: Operations related to user data.
  name: Neynar User Data API
  phrasing_intents:
  - id: fetch-user-data
    intent: Get a user's profile data
    question: How do I fetch a Farcaster user's profile data by FID?
  phrasing_ops: 1
  slug: neynar-user-data-api
artifact_total: 704
asyncapis:
- description: ''
  name: Neynar Webhooks
  slug: neynar-webhooks
collections:
- collection_type: open
  name: Neynar Action API
  slug: open-neynar-action-api
- collection_type: open
  name: Neynar Action Agents API
  slug: open-neynar-agents-api
- collection_type: open
  name: Neynar Action App Host API
  slug: open-neynar-app-host-api
- collection_type: open
  name: Neynar Action AuthAddress API
  slug: open-neynar-authaddress-api
- collection_type: open
  name: Neynar Action Ban API
  slug: open-neynar-ban-api
- collection_type: open
  name: Neynar Action Block API
  slug: open-neynar-block-api
- collection_type: open
  name: Neynar Action Cast API
  slug: open-neynar-cast-api
- collection_type: open
  name: Neynar Action Casts API
  slug: open-neynar-casts-api
- collection_type: open
  name: Neynar Action Channel API
  slug: open-neynar-channel-api
- collection_type: open
  name: Neynar Action Feed API
  slug: open-neynar-feed-api
- collection_type: open
  name: Neynar Action Fids API
  slug: open-neynar-fids-api
- collection_type: open
  name: Neynar Action fname API
  slug: open-neynar-fname-api
- collection_type: open
  name: Neynar Action Follows API
  slug: open-neynar-follows-api
- collection_type: open
  name: Neynar Action Frame API
  slug: open-neynar-frame-api
- collection_type: open
  name: Neynar Action HubEvents API
  slug: open-neynar-hubevents-api
- collection_type: open
  name: Neynar Action Info API
  slug: open-neynar-info-api
- collection_type: open
  name: Neynar Action Links API
  slug: open-neynar-links-api
- collection_type: open
  name: Neynar Action Login API
  slug: open-neynar-login-api
- collection_type: open
  name: Neynar Action Message API
  slug: open-neynar-message-api
- collection_type: open
  name: Neynar Action Metrics API
  slug: open-neynar-metrics-api
- collection_type: open
  name: Neynar Action Mute API
  slug: open-neynar-mute-api
- collection_type: open
  name: Neynar Action Notifications API
  slug: open-neynar-notifications-api
- collection_type: open
  name: Neynar Action Onchain API
  slug: open-neynar-onchain-api
- collection_type: open
  name: Neynar Action OnChainEvents API
  slug: open-neynar-onchainevents-api
- collection_type: open
  name: Neynar Action organization API
  slug: open-neynar-organization-api
- collection_type: open
  name: Neynar Action portal API
  slug: open-neynar-portal-api
- collection_type: open
  name: Neynar Action Reaction API
  slug: open-neynar-reaction-api
- collection_type: open
  name: Neynar Action Reactions API
  slug: open-neynar-reactions-api
- collection_type: open
  name: Neynar Action Signer API
  slug: open-neynar-signer-api
- collection_type: open
  name: Neynar Action Storage API
  slug: open-neynar-storage-api
- collection_type: open
  name: Neynar Action studio API
  slug: open-neynar-studio-api
- collection_type: open
  name: Neynar Action Subscribers API
  slug: open-neynar-subscribers-api
- collection_type: open
  name: Neynar Action subscription API
  slug: open-neynar-subscription-api
- collection_type: open
  name: Neynar Action Topic API
  slug: open-neynar-topic-api
- collection_type: open
  name: Neynar Action User API
  slug: open-neynar-user-api
- collection_type: open
  name: Neynar Action UserData API
  slug: open-neynar-userdata-api
- collection_type: open
  name: Neynar Action Usernames API
  slug: open-neynar-usernames-api
- collection_type: open
  name: Neynar Action Verifications API
  slug: open-neynar-verifications-api
- collection_type: open
  name: Neynar Action Webhook API
  slug: open-neynar-webhook-api
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neynarxyz/neynar-deploy
- group: agent
  href: https://artifacts.apis.io/neynar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/neynar/changelog/neynar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neynar-changelog.yml
- group: agent
  href: https://artifacts.apis.io/neynar/mcp/neynar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neynar-mcp.yml
- group: build
  href: https://artifacts.apis.io/neynar/packages/neynar-packages.yml
  title: ''
  type: SDKs
  url: packages/neynar-packages.yml
- group: build
  href: https://artifacts.apis.io/neynar/packages/neynar-packages.yml
  title: ''
  type: Packages
  url: packages/neynar-packages.yml
- group: other
  href: https://artifacts.apis.io/neynar/vendors/neynar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neynar-vendors.yml
- group: operate
  href: https://artifacts.apis.io/neynar/rate-limits/neynar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neynar-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/neynar/rules/neynar-oas-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/neynar-oas-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/neynar/rules/neynar-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/neynar-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/neynar/json-ld/neynar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neynar-context.jsonld
- group: design
  href: https://artifacts.apis.io/neynar/json-ld/hub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hub-context.jsonld
- group: design
  href: https://artifacts.apis.io/neynar/vocabulary/neynar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neynar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neynar/asyncapi/neynar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/neynar-webhooks.yml
- group: design
  href: https://artifacts.apis.io/neynar/data-model/neynar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neynar-data-model.yml
- group: design
  href: https://artifacts.apis.io/neynar/conventions/neynar-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/neynar-conventions.yml
- group: design
  href: https://artifacts.apis.io/neynar/conventions/neynar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neynar-conventions.yml
- group: design
  href: https://artifacts.apis.io/neynar/errors/neynar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neynar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neynar/conformance/neynar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neynar-conformance.yml
- group: other
  href: https://artifacts.apis.io/neynar/overlays/neynar-action-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/neynar-action-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/neynar/llms/neynar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neynar-llms.txt
- group: other
  href: https://artifacts.apis.io/neynar/a2a/neynar-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/neynar-a2a.yml
- group: auth
  href: https://artifacts.apis.io/neynar/well-known/neynar-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neynar-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/neynar/well-known/neynar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neynar-well-known.yml
- group: other
  href: https://artifacts.apis.io/neynar/hosts/neynar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neynar-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neynarxyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://neynar.com/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.neynar.com/docs/getting-started-with-neynar
- group: docs
  title: ''
  type: Documentation
  url: https://dev.neynar.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.neynar.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/neynar/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/neynar/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neynar/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://dev.neynar.com/pricing
- group: company
  title: ''
  type: Website
  url: https://neynar.com
- group: other
  href: https://artifacts.apis.io/neynar/capabilities/neynar-capability-edges.yml
  title: Neynar Business Capability Map
  type: CapabilityMap
  url: capabilities/neynar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/neynar/agentic-access/neynar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neynar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/neynar/security/neynar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neynar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/neynar/authentication/neynar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neynar-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://neynar.com/blog
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/neynarxyz/OAS/blob/6c6307dbdbc26ee81647588ea0c385ea7a8efc88/.spectral.yaml
created: '2026-06-13'
description: Neynar is the complete Farcaster developer platform providing infrastructure REST APIs for querying casts, channels, user profiles, feeds, reactions, and building applications on the Farcaster decentralized social protocol. As of January 2026, Neynar acquired Farcaster from Merkle Manufactures, taking operational responsibility for the protocol, client, and related infrastructure.
examples:
- key_count: 9
  name: App Host Get Event
  slug: app-host-get-event
- key_count: 9
  name: App Host Get User State
  slug: app-host-get-user-state
- key_count: 9
  name: App Host Post Event
  slug: app-host-post-event
- key_count: 9
  name: Assign Custom Domain
  slug: assign-custom-domain
- key_count: 9
  name: Associate Deployment
  slug: associate-deployment
- key_count: 9
  name: Batch Get Token Metadata
  slug: batch-get-token-metadata
- key_count: 9
  name: Billing
  slug: billing
- key_count: 9
  name: Build
  slug: build
- key_count: 9
  name: Buy Storage
  slug: buy-storage
- key_count: 9
  name: Cancel Session
  slug: cancel-session
- key_count: 9
  name: Check Domain Availability
  slug: check-domain-availability
- key_count: 9
  name: Claim Credit Drop
  slug: claim-credit-drop
- key_count: 9
  name: Create Deployment
  slug: create-deployment
- key_count: 9
  name: Create Signer
  slug: create-signer
- key_count: 9
  name: Create Transaction Pay Frame
  slug: create-transaction-pay-frame
- key_count: 9
  name: Create X402 Signature
  slug: create-x402-signature
- key_count: 9
  name: Create X402 Siwx
  slug: create-x402-siwx
- key_count: 9
  name: Delete Bans
  slug: delete-bans
- key_count: 9
  name: Delete Block
  slug: delete-block
- key_count: 9
  name: Delete Cast
  slug: delete-cast
- key_count: 9
  name: Delete Deployment
  slug: delete-deployment
- key_count: 9
  name: Delete Mute
  slug: delete-mute
- key_count: 9
  name: Delete Reaction
  slug: delete-reaction
- key_count: 9
  name: Delete Rows
  slug: delete-rows
- key_count: 9
  name: Delete Secrets
  slug: delete-secrets
- key_count: 9
  name: Delete Verification
  slug: delete-verification
- key_count: 9
  name: Delete Webhook
  slug: delete-webhook
- key_count: 9
  name: Deploy Erc721
  slug: deploy-erc721
- key_count: 9
  name: Deploy Fungible
  slug: deploy-fungible
- key_count: 9
  name: Deploy To Vercel
  slug: deploy-to-vercel
- key_count: 9
  name: Execute Sql
  slug: execute-sql
- key_count: 9
  name: Export Zip
  slug: export-zip
- key_count: 9
  name: Fetch All Channels
  slug: fetch-all-channels
- key_count: 9
  name: Fetch All Notifications
  slug: fetch-all-notifications
- key_count: 9
  name: Fetch Authorization Url
  slug: fetch-authorization-url
- key_count: 9
  name: Fetch Ban List
  slug: fetch-ban-list
- key_count: 9
  name: Fetch Block List
  slug: fetch-block-list
- key_count: 9
  name: Fetch Bulk Casts
  slug: fetch-bulk-casts
- key_count: 9
  name: Fetch Bulk Channels
  slug: fetch-bulk-channels
- key_count: 9
  name: Fetch Bulk Relevant Fungible Owners
  slug: fetch-bulk-relevant-fungible-owners
- key_count: 9
  name: Fetch Bulk Users By Eth Or Sol Address
  slug: fetch-bulk-users-by-eth-or-sol-address
- key_count: 9
  name: Fetch Bulk Users
  slug: fetch-bulk-users
- key_count: 9
  name: Fetch Cast Metrics
  slug: fetch-cast-metrics
- key_count: 9
  name: Fetch Cast Quotes
  slug: fetch-cast-quotes
- key_count: 9
  name: Fetch Cast Reactions
  slug: fetch-cast-reactions
- key_count: 9
  name: Fetch Casts For User
  slug: fetch-casts-for-user
- key_count: 9
  name: Fetch Channel Invites
  slug: fetch-channel-invites
- key_count: 9
  name: Fetch Channel Members
  slug: fetch-channel-members
- key_count: 9
  name: Fetch Channel Notifications For User
  slug: fetch-channel-notifications-for-user
- key_count: 9
  name: Fetch Embedded Url Metadata
  slug: fetch-embedded-url-metadata
- key_count: 9
  name: Fetch Feed By Channel Ids
  slug: fetch-feed-by-channel-ids
- key_count: 9
  name: Fetch Feed By Parent Urls
  slug: fetch-feed-by-parent-urls
- key_count: 9
  name: Fetch Feed By Topic
  slug: fetch-feed-by-topic
- key_count: 9
  name: Fetch Feed For You
  slug: fetch-feed-for-you
- key_count: 9
  name: Fetch Feed
  slug: fetch-feed
- key_count: 9
  name: Fetch Follow Suggestions
  slug: fetch-follow-suggestions
- key_count: 9
  name: Fetch Followers For A Channel
  slug: fetch-followers-for-a-channel
- key_count: 9
  name: Fetch Frame Catalog
  slug: fetch-frame-catalog
- key_count: 9
  name: Fetch Fungible Trades
  slug: fetch-fungible-trades
- key_count: 9
  name: Fetch Fungibles
  slug: fetch-fungibles
- key_count: 9
  name: Fetch Mute List
  slug: fetch-mute-list
- key_count: 9
  name: Fetch Nonce
  slug: fetch-nonce
- key_count: 9
  name: Fetch Notification Tokens
  slug: fetch-notification-tokens
- key_count: 9
  name: Fetch Notifications By Parent Url For User
  slug: fetch-notifications-by-parent-url-for-user
- key_count: 9
  name: Fetch Popular Casts By User
  slug: fetch-popular-casts-by-user
- key_count: 9
  name: Fetch Relevant Followers For A Channel
  slug: fetch-relevant-followers-for-a-channel
- key_count: 9
  name: Fetch Relevant Followers
  slug: fetch-relevant-followers
- key_count: 9
  name: Fetch Relevant Frames
  slug: fetch-relevant-frames
- key_count: 9
  name: Fetch Relevant Fungible Owners
  slug: fetch-relevant-fungible-owners
- key_count: 9
  name: Fetch Replies And Recasts For User
  slug: fetch-replies-and-recasts-for-user
- key_count: 9
  name: Fetch Signers
  slug: fetch-signers
- key_count: 9
  name: Fetch Subscribed To For Fid
  slug: fetch-subscribed-to-for-fid
- key_count: 9
  name: Fetch Subscribers For Fid
  slug: fetch-subscribers-for-fid
- key_count: 9
  name: Fetch Subscription Check
  slug: fetch-subscription-check
- key_count: 9
  name: Fetch Subscriptions For Fid
  slug: fetch-subscriptions-for-fid
- key_count: 9
  name: Fetch Trending Channels
  slug: fetch-trending-channels
- key_count: 9
  name: Fetch Trending Feed
  slug: fetch-trending-feed
- key_count: 9
  name: Fetch Trending Fungibles
  slug: fetch-trending-fungibles
- key_count: 9
  name: Fetch User Balance
  slug: fetch-user-balance
- key_count: 9
  name: Fetch User Channel Memberships
  slug: fetch-user-channel-memberships
- key_count: 9
  name: Fetch User Channels
  slug: fetch-user-channels
- key_count: 9
  name: Fetch User Followers
  slug: fetch-user-followers
- key_count: 9
  name: Fetch User Following Feed
  slug: fetch-user-following-feed
- key_count: 9
  name: Fetch User Following
  slug: fetch-user-following
- key_count: 9
  name: Fetch User Interactions
  slug: fetch-user-interactions
- key_count: 9
  name: Fetch User Reactions
  slug: fetch-user-reactions
- key_count: 9
  name: Fetch User Reciprocal Followers
  slug: fetch-user-reciprocal-followers
- key_count: 9
  name: Fetch Users Active Channels
  slug: fetch-users-active-channels
- key_count: 9
  name: Fetch Users By Location
  slug: fetch-users-by-location
- key_count: 9
  name: Fetch Verifications
  slug: fetch-verifications
- key_count: 9
  name: Fetch Webhooks
  slug: fetch-webhooks
- key_count: 9
  name: Follow Channel
  slug: follow-channel
- key_count: 9
  name: Follow User
  slug: follow-user
- key_count: 9
  name: Generate Image
  slug: generate-image
- key_count: 9
  name: Get Account Association
  slug: get-account-association
- key_count: 9
  name: Get Conversation Messages
  slug: get-conversation-messages
- key_count: 9
  name: Get Credit Drop
  slug: get-credit-drop
- key_count: 9
  name: Get Deployment File
  slug: get-deployment-file
- key_count: 9
  name: Get Deployment
  slug: get-deployment
- key_count: 9
  name: Get Dev Status
  slug: get-dev-status
- key_count: 9
  name: Get Fresh Account Fid
  slug: get-fresh-account-fid
- key_count: 9
  name: Get Notification Campaign Stats
  slug: get-notification-campaign-stats
- key_count: 9
  name: Get Table Schema
  slug: get-table-schema
- key_count: 9
  name: Get Token Metadata
  slug: get-token-metadata
- key_count: 9
  name: Get Transaction Pay Frame
  slug: get-transaction-pay-frame
- key_count: 9
  name: Get User Best Friends
  slug: get-user-best-friends
- key_count: 9
  name: Get Wallet Balances
  slug: get-wallet-balances
- key_count: 9
  name: Hub Fetch Cast Reactions
  slug: hub-fetch-cast-reactions
- key_count: 9
  name: Hub Fetch Casts By Parent
  slug: hub-fetch-casts-by-parent
- key_count: 9
  name: Hub Fetch Casts Mentioning User
  slug: hub-fetch-casts-mentioning-user
- key_count: 9
  name: Hub Fetch Events
  slug: hub-fetch-events
- key_count: 9
  name: Hub Fetch Fids
  slug: hub-fetch-fids
- key_count: 9
  name: Hub Fetch Reactions By Target
  slug: hub-fetch-reactions-by-target
- key_count: 9
  name: Hub Fetch User Data
  slug: hub-fetch-user-data
- key_count: 9
  name: Hub Fetch User Followers
  slug: hub-fetch-user-followers
- key_count: 9
  name: Hub Fetch User Following
  slug: hub-fetch-user-following
- key_count: 9
  name: Hub Fetch User On Chain Events
  slug: hub-fetch-user-on-chain-events
- key_count: 9
  name: Hub Fetch User On Chain Signers Events
  slug: hub-fetch-user-on-chain-signers-events
- key_count: 9
  name: Hub Fetch User Reactions
  slug: hub-fetch-user-reactions
- key_count: 9
  name: Hub Fetch Username Proof By Name
  slug: hub-fetch-username-proof-by-name
- key_count: 9
  name: Hub Fetch Username Proofs By Fid
  slug: hub-fetch-username-proofs-by-fid
- key_count: 9
  name: Hub Fetch Users Casts
  slug: hub-fetch-users-casts
- key_count: 9
  name: Hub Fetch Verifications By Fid
  slug: hub-fetch-verifications-by-fid
- key_count: 9
  name: Hub Lookup Cast By Hash And Fid
  slug: hub-lookup-cast-by-hash-and-fid
- key_count: 9
  name: Hub Lookup Event
  slug: hub-lookup-event
- key_count: 9
  name: Hub Lookup Hub Info
  slug: hub-lookup-hub-info
- key_count: 9
  name: Hub Lookup On Chain Id Registry Event By Address
  slug: hub-lookup-on-chain-id-registry-event-by-address
- key_count: 9
  name: Hub Lookup Reaction By Id
  slug: hub-lookup-reaction-by-id
- key_count: 9
  name: Hub Lookup User Relation
  slug: hub-lookup-user-relation
- key_count: 9
  name: Hub Lookup User Storage Limit
  slug: hub-lookup-user-storage-limit
- key_count: 9
  name: Hub Publish Message
  slug: hub-publish-message
- key_count: 9
  name: Hub Validate Message
  slug: hub-validate-message
- key_count: 9
  name: Insert Rows
  slug: insert-rows
- key_count: 9
  name: Invite Channel Member
  slug: invite-channel-member
- key_count: 9
  name: Is Fname Available
  slug: is-fname-available
- key_count: 9
  name: List Conversations
  slug: list-conversations
- key_count: 9
  name: List Deployment Files
  slug: list-deployment-files
- key_count: 9
  name: List Deployments
  slug: list-deployments
- key_count: 9
  name: List Secrets
  slug: list-secrets
- key_count: 9
  name: List Tables
  slug: list-tables
- key_count: 9
  name: List Trending Topics
  slug: list-trending-topics
- key_count: 9
  name: Lookup Cast By Hash Or Url
  slug: lookup-cast-by-hash-or-url
- key_count: 9
  name: Lookup Cast Conversation Summary
  slug: lookup-cast-conversation-summary
- key_count: 9
  name: Lookup Cast Conversation
  slug: lookup-cast-conversation
- key_count: 9
  name: Lookup Channel
  slug: lookup-channel
- key_count: 9
  name: Lookup Developer Managed Auth Address
  slug: lookup-developer-managed-auth-address
- key_count: 9
  name: Lookup Developer Managed Signer
  slug: lookup-developer-managed-signer
- key_count: 9
  name: Lookup Signer
  slug: lookup-signer
- key_count: 9
  name: Lookup User By Custody Address
  slug: lookup-user-by-custody-address
- key_count: 9
  name: Lookup User By Username
  slug: lookup-user-by-username
- key_count: 9
  name: Lookup User Storage Allocations
  slug: lookup-user-storage-allocations
- key_count: 9
  name: Lookup User Storage Usage
  slug: lookup-user-storage-usage
- key_count: 9
  name: Lookup Users By X Username
  slug: lookup-users-by-x-username
- key_count: 9
  name: Lookup Webhook
  slug: lookup-webhook
- key_count: 9
  name: Mark Notifications As Seen
  slug: mark-notifications-as-seen
- key_count: 9
  name: Mint Nft
  slug: mint-nft
- key_count: 9
  name: Prompt Deployment Stream
  slug: prompt-deployment-stream
- key_count: 9
  name: Provision
  slug: provision
- key_count: 9
  name: Publish Bans
  slug: publish-bans
- key_count: 9
  name: Publish Block
  slug: publish-block
- key_count: 9
  name: Publish Cast
  slug: publish-cast
- key_count: 9
  name: Publish Farcaster Action
  slug: publish-farcaster-action
- key_count: 9
  name: Publish Frame Notifications
  slug: publish-frame-notifications
- key_count: 9
  name: Publish Message To Farcaster
  slug: publish-message-to-farcaster
- key_count: 9
  name: Publish Mute
  slug: publish-mute
- key_count: 9
  name: Publish Reaction
  slug: publish-reaction
- key_count: 9
  name: Publish Verification
  slug: publish-verification
- key_count: 9
  name: Publish Webhook
  slug: publish-webhook
- key_count: 9
  name: Query Table
  slug: query-table
- key_count: 9
  name: Recover
  slug: recover
- key_count: 9
  name: Register Account Onchain
  slug: register-account-onchain
- key_count: 9
  name: Register Account
  slug: register-account
- key_count: 9
  name: Register Signed Key For Developer Managed Auth Address
  slug: register-signed-key-for-developer-managed-auth-address
- key_count: 9
  name: Register Signed Key For Developer Managed Signer
  slug: register-signed-key-for-developer-managed-signer
- key_count: 9
  name: Register Signed Key
  slug: register-signed-key
- key_count: 9
  name: Remove Channel Member
  slug: remove-channel-member
- key_count: 9
  name: Report Studio Usage
  slug: report-studio-usage
- key_count: 9
  name: Respond Channel Invite
  slug: respond-channel-invite
- key_count: 9
  name: Search Casts
  slug: search-casts
- key_count: 9
  name: Search Channels
  slug: search-channels
- key_count: 9
  name: Search Frames
  slug: search-frames
- key_count: 9
  name: Search User
  slug: search-user
- key_count: 9
  name: Send Fungibles To Users
  slug: send-fungibles-to-users
- key_count: 9
  name: Simulate Nft Mint
  slug: simulate-nft-mint
- key_count: 9
  name: Start App
  slug: start-app
- key_count: 9
  name: Stop App
  slug: stop-app
- key_count: 9
  name: Unfollow Channel
  slug: unfollow-channel
- key_count: 9
  name: Unfollow User
  slug: unfollow-user
- key_count: 9
  name: Update Rows
  slug: update-rows
- key_count: 9
  name: Update User
  slug: update-user
- key_count: 9
  name: Update Webhook Active Status
  slug: update-webhook-active-status
- key_count: 9
  name: Update Webhook
  slug: update-webhook
- key_count: 9
  name: Upgrade Preview
  slug: upgrade-preview
- key_count: 9
  name: Upgrade
  slug: upgrade
- key_count: 9
  name: Upload Image Url
  slug: upload-image-url
- key_count: 9
  name: Upload Image
  slug: upload-image
- key_count: 9
  name: Upload Token Metadata
  slug: upload-token-metadata
- key_count: 9
  name: Upsert Secrets
  slug: upsert-secrets
- key_count: 9
  name: Vercel Deployment Logs
  slug: vercel-deployment-logs
- key_count: 9
  name: Vercel Deployment Status
  slug: vercel-deployment-status
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://neynar.com/favicon.ico
json_schemas:
- name: AddressBalance
  property_count: 3
  slug: addressbalance
- name: AddVerificationReqBody
  property_count: 6
  slug: addverificationreqbody
- name: AppHostGetEventResponse
  property_count: 2
  slug: apphostgeteventresponse
- name: AppHostPostEventReqBody
  property_count: 0
  slug: apphostposteventreqbody
- name: AppHostPostEventResponse
  property_count: 2
  slug: apphostposteventresponse
- name: AppHostUserStateResponse
  property_count: 1
  slug: apphostuserstateresponse
- name: AuthorizationUrlResponse
  property_count: 1
  slug: authorizationurlresponse
- name: BalanceResponse
  property_count: 1
  slug: balanceresponse
- name: BanListResponse
  property_count: 2
  slug: banlistresponse
- name: BanRecord
  property_count: 3
  slug: banrecord
- name: BanReqBody
  property_count: 1
  slug: banreqbody
- name: BanResponse
  property_count: 2
  slug: banresponse
- name: BestFriendsResponse
  property_count: 2
  slug: bestfriendsresponse
- name: BlockListResponse
  property_count: 2
  slug: blocklistresponse
- name: BlockRecord
  property_count: 4
  slug: blockrecord
- name: BlockReqBody
  property_count: 2
  slug: blockreqbody
- name: BulkCastsResponse
  property_count: 1
  slug: bulkcastsresponse
- name: BulkFollowResponse
  property_count: 2
  slug: bulkfollowresponse
- name: BulkRelevantFungibleOwnersResponse
  property_count: 0
  slug: bulkrelevantfungibleownersresponse
- name: BulkUsersByAddressResponse
  property_count: 0
  slug: bulkusersbyaddressresponse
- name: BulkUsersResponse
  property_count: 1
  slug: bulkusersresponse
- name: BuyStorageReqBody
  property_count: 3
  slug: buystoragereqbody
- name: Cast
  property_count: 22
  slug: cast
- name: CastAndConversations
  property_count: 23
  slug: castandconversations
- name: CastAndConversationsRef
  property_count: 23
  slug: castandconversationsref
- name: CastDehydrated
  property_count: 4
  slug: castdehydrated
- name: CastEmbedCrawlResponse
  property_count: 1
  slug: castembedcrawlresponse
- name: CastEmbedded
  property_count: 11
  slug: castembedded
- name: CastId
  property_count: 2
  slug: castid
- name: CastNotificationType
  property_count: 0
  slug: castnotificationtype
- name: CastParent
  property_count: 0
  slug: castparent
- name: CastReactions
  property_count: 4
  slug: castreactions
- name: CastReplies
  property_count: 1
  slug: castreplies
- name: CastResponse
  property_count: 1
  slug: castresponse
- name: CastsMetrics
  property_count: 3
  slug: castsmetrics
- name: CastsMetricsResponse
  property_count: 1
  slug: castsmetricsresponse
- name: CastsResponse
  property_count: 1
  slug: castsresponse
- name: CastsSearchResponse
  property_count: 1
  slug: castssearchresponse
- name: CastViewerContext
  property_count: 2
  slug: castviewercontext
- name: Channel
  property_count: 19
  slug: channel
- name: ChannelActivity
  property_count: 5
  slug: channelactivity
- name: ChannelDehydrated
  property_count: 5
  slug: channeldehydrated
- name: ChannelFollowReqBody
  property_count: 2
  slug: channelfollowreqbody
- name: ChannelId
  property_count: 0
  slug: channelid
- name: ChannelListResponse
  property_count: 2
  slug: channellistresponse
- name: ChannelMember
  property_count: 4
  slug: channelmember
- name: ChannelMemberInvite
  property_count: 4
  slug: channelmemberinvite
- name: ChannelMemberInviteListResponse
  property_count: 2
  slug: channelmemberinvitelistresponse
- name: ChannelMemberListResponse
  property_count: 2
  slug: channelmemberlistresponse
- name: ChannelMemberRole
  property_count: 0
  slug: channelmemberrole
- name: ChannelOrChannelDehydrated
  property_count: 0
  slug: channelorchanneldehydrated
- name: ChannelResponse
  property_count: 1
  slug: channelresponse
- name: ChannelResponseBulk
  property_count: 1
  slug: channelresponsebulk
- name: ChannelSearchResponse
  property_count: 2
  slug: channelsearchresponse
- name: ChannelUserContext
  property_count: 2
  slug: channelusercontext
- name: ConflictErrorRes
  property_count: 4
  slug: conflicterrorres
- name: Conversation
  property_count: 2
  slug: conversation
- name: ConversationSummary
  property_count: 1
  slug: conversationsummary
- name: DeleteCastReqBody
  property_count: 2
  slug: deletecastreqbody
- name: DeployFungibleReqBody
  property_count: 12
  slug: deployfungiblereqbody
- name: DeployFungibleResponse
  property_count: 1
  slug: deployfungibleresponse
- name: DeveloperManagedSigner
  property_count: 4
  slug: developermanagedsigner
- name: Ed25519PublicKey
  property_count: 0
  slug: ed25519publickey
- name: Embed
  property_count: 0
  slug: embed
- name: EmbedCast
  property_count: 2
  slug: embedcast
- name: EmbedCastDeep
  property_count: 2
  slug: embedcastdeep
- name: EmbedDeep
  property_count: 0
  slug: embeddeep
- name: EmbedUrl
  property_count: 2
  slug: embedurl
- name: EmbedUrlMetadata
  property_count: 7
  slug: embedurlmetadata
- name: EncodedJsonFarcasterSignature
  property_count: 3
  slug: encodedjsonfarcastersignature
- name: ErrorRes
  property_count: 4
  slug: errorres
- name: EthAddress
  property_count: 0
  slug: ethaddress
- name: FarcasterActionReqBody
  property_count: 3
  slug: farcasteractionreqbody
- name: FarcasterFungible
  property_count: 3
  slug: farcasterfungible
- name: FarcasterManifest
  property_count: 3
  slug: farcastermanifest
- name: FeedResponse
  property_count: 2
  slug: feedresponse
- name: Fid
  property_count: 0
  slug: fid
- name: FnameAvailabilityResponse
  property_count: 1
  slug: fnameavailabilityresponse
- name: Follower
  property_count: 3
  slug: follower
- name: FollowerDehydrated
  property_count: 2
  slug: followerdehydrated
- name: FollowersResponse
  property_count: 2
  slug: followersresponse
- name: FollowReqBody
  property_count: 2
  slug: followreqbody
- name: FollowResponse
  property_count: 3
  slug: followresponse
- name: Frame
  property_count: 0
  slug: frame
- name: FrameActionButton
  property_count: 5
  slug: frameactionbutton
- name: FrameButtonActionType
  property_count: 0
  slug: framebuttonactiontype
- name: FrameCatalogResponse
  property_count: 2
  slug: framecatalogresponse
- name: FrameNotificationTokens
  property_count: 2
  slug: framenotificationtokens
- name: FramePayTransactionReqBody
  property_count: 3
  slug: framepaytransactionreqbody
- name: FrameV1
  property_count: 9
  slug: framev1
- name: FrameV2
  property_count: 7
  slug: framev2
- name: FrameV2WithFullAuthor
  property_count: 7
  slug: framev2withfullauthor
- name: Fungible
  property_count: 8
  slug: fungible
- name: FungibleBalance
  property_count: 3
  slug: fungiblebalance
- name: FungiblesResponseSchema
  property_count: 1
  slug: fungiblesresponseschema
- name: HtmlMetadata
  property_count: 50
  slug: htmlmetadata
- name: Hub CastAdd
  property_count: 1
  slug: hub-castadd
- name: Hub CastAddBody
  property_count: 7
  slug: hub-castaddbody
- name: Hub CastEmbed
  property_count: 1
  slug: hub-castembed
- name: Hub CastHash
  property_count: 0
  slug: hub-casthash
- name: Hub CastId
  property_count: 2
  slug: hub-castid
- name: Hub DbStats
  property_count: 3
  slug: hub-dbstats
- name: Hub Embed
  property_count: 0
  slug: hub-embed
- name: Hub ErrorResponse
  property_count: 6
  slug: hub-errorresponse
- name: Hub FarcasterNetwork
  property_count: 0
  slug: hub-farcasternetwork
- name: Hub FidSchema
  property_count: 0
  slug: hub-fidschema
- name: Hub FidsResponse
  property_count: 1
  slug: hub-fidsresponse
- name: Hub FrameActionBody
  property_count: 3
  slug: hub-frameactionbody
- name: Hub HashScheme
  property_count: 0
  slug: hub-hashscheme
- name: Hub HubEvent
  property_count: 0
  slug: hub-hubevent
- name: Hub HubEventMergeMessage
  property_count: 3
  slug: hub-hubeventmergemessage
- name: Hub HubEventMergeOnChainEvent
  property_count: 3
  slug: hub-hubeventmergeonchainevent
- name: Hub HubEventMergeUsernameProof
  property_count: 3
  slug: hub-hubeventmergeusernameproof
- name: Hub HubEventPruneMessage
  property_count: 3
  slug: hub-hubeventprunemessage
- name: Hub HubEventRevokeMessage
  property_count: 3
  slug: hub-hubeventrevokemessage
- name: Response Types for the Sync RPC Methods
  property_count: 7
  slug: hub-hubinforesponse
- name: Hub IdRegisterEventBody
  property_count: 4
  slug: hub-idregistereventbody
- name: Hub IdRegisterEventType
  property_count: 0
  slug: hub-idregistereventtype
- name: Hub LinkAdd
  property_count: 1
  slug: hub-linkadd
- name: Hub LinkBody
  property_count: 3
  slug: hub-linkbody
- name: Hub LinkType
  property_count: 0
  slug: hub-linktype
- name: Hub MergeMessageBody
  property_count: 2
  slug: hub-mergemessagebody
- name: Hub MergeOnChainEventBody
  property_count: 1
  slug: hub-mergeonchaineventbody
- name: Hub MergeUserNameProofBody
  property_count: 4
  slug: hub-mergeusernameproofbody
- name: Hub Message
  property_count: 1
  slug: hub-message
- name: Hub MessageCommon
  property_count: 5
  slug: hub-messagecommon
- name: Hub MessageDataCastAdd
  property_count: 1
  slug: hub-messagedatacastadd
- name: Hub MessageDataCastRemove
  property_count: 1
  slug: hub-messagedatacastremove
- name: Hub MessageDataCommon
  property_count: 4
  slug: hub-messagedatacommon
- name: Hub MessageDataFrameAction
  property_count: 1
  slug: hub-messagedataframeaction
- name: Hub MessageDataLink
  property_count: 1
  slug: hub-messagedatalink
- name: Hub MessageDataReaction
  property_count: 1
  slug: hub-messagedatareaction
- name: Hub MessageDataUserDataAdd
  property_count: 1
  slug: hub-messagedatauserdataadd
- name: Hub MessageDataUsernameProof
  property_count: 1
  slug: hub-messagedatausernameproof
- name: Hub MessageDataVerificationAdd
  property_count: 1
  slug: hub-messagedataverificationadd
- name: Hub MessageDataVerificationRemove
  property_count: 1
  slug: hub-messagedataverificationremove
- name: Hub MessageType
  property_count: 0
  slug: hub-messagetype
- name: Hub OnChainEvent
  property_count: 0
  slug: hub-onchainevent
- name: Hub OnChainEventCommon
  property_count: 9
  slug: hub-onchaineventcommon
- name: Hub OnChainEventIdRegister
  property_count: 1
  slug: hub-onchaineventidregister
- name: Hub OnChainEventSigner
  property_count: 1
  slug: hub-onchaineventsigner
- name: Hub OnChainEventSignerMigrated
  property_count: 1
  slug: hub-onchaineventsignermigrated
- name: Hub OnChainEventStorageRent
  property_count: 1
  slug: hub-onchaineventstoragerent
- name: Hub OnChainEventType
  property_count: 0
  slug: hub-onchaineventtype
- name: Hub PaginationResponse
  property_count: 1
  slug: hub-paginationresponse
- name: Hub PruneMessageBody
  property_count: 1
  slug: hub-prunemessagebody
- name: Hub Reaction
  property_count: 1
  slug: hub-reaction
- name: Hub ReactionBody
  property_count: 3
  slug: hub-reactionbody
- name: Hub ReactionType
  property_count: 0
  slug: hub-reactiontype
- name: Hub RevokeMessageBody
  property_count: 1
  slug: hub-revokemessagebody
- name: Hub SignatureScheme
  property_count: 0
  slug: hub-signaturescheme
- name: Hub SignerEventBody
  property_count: 5
  slug: hub-signereventbody
- name: Hub SignerEventType
  property_count: 0
  slug: hub-signereventtype
- name: Hub SignerMigratedEventBody
  property_count: 1
  slug: hub-signermigratedeventbody
- name: Hub StorageLimit
  property_count: 2
  slug: hub-storagelimit
- name: Hub StorageLimitsResponse
  property_count: 4
  slug: hub-storagelimitsresponse
- name: Hub StorageRentEventBody
  property_count: 3
  slug: hub-storagerenteventbody
- name: Hub StoreType
  property_count: 0
  slug: hub-storetype
- name: Hub UrlEmbed
  property_count: 1
  slug: hub-urlembed
- name: Hub UserDataAdd
  property_count: 1
  slug: hub-userdataadd
- name: Hub UserDataBody
  property_count: 2
  slug: hub-userdatabody
- name: Hub UserDataType
  property_count: 0
  slug: hub-userdatatype
- name: Hub UserNameProof
  property_count: 6
  slug: hub-usernameproof
- name: Hub UsernameProofsResponse
  property_count: 1
  slug: hub-usernameproofsresponse
- name: Hub UserNameType
  property_count: 0
  slug: hub-usernametype
- name: Hub ValidateMessageResponse
  property_count: 2
  slug: hub-validatemessageresponse
- name: Hub Verification
  property_count: 1
  slug: hub-verification
- name: Hub VerificationAddEthAddressBody
  property_count: 3
  slug: hub-verificationaddethaddressbody
- name: Hub VerificationRemoveBody
  property_count: 1
  slug: hub-verificationremovebody
- name: Idem
  property_count: 0
  slug: idem
- name: ImageObject
  property_count: 5
  slug: imageobject
- name: InviteChannelMemberReqBody
  property_count: 4
  slug: invitechannelmemberreqbody
- name: Location
  property_count: 4
  slug: location
- name: LocationAddress
  property_count: 5
  slug: locationaddress
- name: MarkNotificationsAsSeenReqBody
  property_count: 2
  slug: marknotificationsasseenreqbody
- name: MiniappDomainResponse
  property_count: 10
  slug: miniappdomainresponse
- name: MuteListResponse
  property_count: 2
  slug: mutelistresponse
- name: MuteRecord
  property_count: 3
  slug: muterecord
- name: MuteReqBody
  property_count: 2
  slug: mutereqbody
- name: MuteResponse
  property_count: 2
  slug: muteresponse
- name: Network
  property_count: 0
  slug: network
- name: NextCursor
  property_count: 1
  slug: nextcursor
- name: AddVerificationReqBody
  property_count: 6
  slug: neynar-add-verification-req-body
- name: AppHostGetEventResponse
  property_count: 2
  slug: neynar-app-host-get-event-response
- name: AppHostPostEventReqBody
  property_count: 0
  slug: neynar-app-host-post-event-req-body
- name: AppHostPostEventResponse
  property_count: 2
  slug: neynar-app-host-post-event-response
- name: AppHostUserStateResponse
  property_count: 1
  slug: neynar-app-host-user-state-response
- name: AuthorizationUrlResponse
  property_count: 1
  slug: neynar-authorization-url-response
- name: BanListResponse
  property_count: 2
  slug: neynar-ban-list-response
- name: BanReqBody
  property_count: 1
  slug: neynar-ban-req-body
- name: BanResponse
  property_count: 2
  slug: neynar-ban-response
- name: BlockListResponse
  property_count: 2
  slug: neynar-block-list-response
- name: BlockReqBody
  property_count: 2
  slug: neynar-block-req-body
- name: BulkCastsResponse
  property_count: 1
  slug: neynar-bulk-casts-response
- name: BulkRelevantFungibleOwnersResponse
  property_count: 0
  slug: neynar-bulk-relevant-fungible-owners-response
- name: BuyStorageReqBody
  property_count: 3
  slug: neynar-buy-storage-req-body
- name: CastAdd
  property_count: 6
  slug: neynar-cast-add
- name: Cast
  property_count: 22
  slug: neynar-cast
- name: CastsMetricsResponse
  property_count: 1
  slug: neynar-casts-metrics-response
- name: CastsSearchResponse
  property_count: 1
  slug: neynar-casts-search-response
- name: ChannelMemberInviteListResponse
  property_count: 2
  slug: neynar-channel-member-invite-list-response
- name: Conversation
  property_count: 2
  slug: neynar-conversation
- name: ConversationSummary
  property_count: 1
  slug: neynar-conversation-summary
- name: DeleteCastReqBody
  property_count: 2
  slug: neynar-delete-cast-req-body
- name: DeployFungibleReqBody
  property_count: 12
  slug: neynar-deploy-fungible-req-body
- name: DeployFungibleResponse
  property_count: 1
  slug: neynar-deploy-fungible-response
- name: DeveloperManagedSigner
  property_count: 4
  slug: neynar-developer-managed-signer
- name: EthAddress
  property_count: 0
  slug: neynar-eth-address
- name: FarcasterActionReqBody
  property_count: 3
  slug: neynar-farcaster-action-req-body
- name: FarcasterManifest
  property_count: 3
  slug: neynar-farcaster-manifest
- name: FeedResponse
  property_count: 2
  slug: neynar-feed-response
- name: Fid
  property_count: 0
  slug: neynar-fid
- name: FidsResponse
  property_count: 2
  slug: neynar-fids-response
- name: FnameAvailabilityResponse
  property_count: 1
  slug: neynar-fname-availability-response
- name: FollowersResponse
  property_count: 2
  slug: neynar-followers-response
- name: FramePayTransactionReqBody
  property_count: 3
  slug: neynar-frame-pay-transaction-req-body
- name: HtmlMetadata
  property_count: 50
  slug: neynar-html-metadata
- name: HubEvent
  property_count: 0
  slug: neynar-hub-event
- name: Response Types for the Sync RPC Methods
  property_count: 7
  slug: neynar-hub-info-response
- name: InviteChannelMemberReqBody
  property_count: 4
  slug: neynar-invite-channel-member-req-body
- name: LinkAdd
  property_count: 6
  slug: neynar-link-add
- name: MarkNotificationsAsSeenReqBody
  property_count: 2
  slug: neynar-mark-notifications-as-seen-req-body
- name: Message
  property_count: 6
  slug: neynar-message
- name: MuteListResponse
  property_count: 2
  slug: neynar-mute-list-response
- name: MuteReqBody
  property_count: 2
  slug: neynar-mute-req-body
- name: MuteResponse
  property_count: 2
  slug: neynar-mute-response
- name: NextCursor
  property_count: 1
  slug: neynar-next-cursor
- name: NonceResponse
  property_count: 1
  slug: neynar-nonce-response
- name: NotificationCampaign
  property_count: 8
  slug: neynar-notification-campaign
- name: Notification
  property_count: 8
  slug: neynar-notification
- name: NotificationsResponse
  property_count: 3
  slug: neynar-notifications-response
- name: OnChainEventIdRegister
  property_count: 10
  slug: neynar-on-chain-event-id-register
- name: OnChainEvent
  property_count: 0
  slug: neynar-on-chain-event
- name: OnChainEventSigner
  property_count: 10
  slug: neynar-on-chain-event-signer
- name: OperationResponse
  property_count: 2
  slug: neynar-operation-response
- name: PaginationResponse
  property_count: 1
  slug: neynar-pagination-response
- name: PostCastReqBody
  property_count: 7
  slug: neynar-post-cast-req-body
- name: PostCastResponse
  property_count: 2
  slug: neynar-post-cast-response
- name: ReactionReqBody
  property_count: 5
  slug: neynar-reaction-req-body
- name: Reaction
  property_count: 6
  slug: neynar-reaction
- name: ReactionsCastResponse
  property_count: 2
  slug: neynar-reactions-cast-response
- name: ReactionsResponse
  property_count: 2
  slug: neynar-reactions-response
- name: ReciprocalFollower
  property_count: 3
  slug: neynar-reciprocal-follower
- name: RegisterAuthAddressDeveloperManagedSignedKeyReqBody
  property_count: 6
  slug: neynar-register-auth-address-developer-managed-signed-key-req-body
- name: RegisterDeveloperManagedSignedKeyReqBody
  property_count: 6
  slug: neynar-register-developer-managed-signed-key-req-body
- name: RegisterSignerKeyReqBody
  property_count: 6
  slug: neynar-register-signer-key-req-body
- name: RegisterUserOnChainReqBody
  property_count: 5
  slug: neynar-register-user-on-chain-req-body
- name: RegisterUserReqBody
  property_count: 7
  slug: neynar-register-user-req-body
- name: RegisterUserResponse
  property_count: 5
  slug: neynar-register-user-response
- name: RelevantFollowersResponse
  property_count: 2
  slug: neynar-relevant-followers-response
- name: RemoveChannelMemberReqBody
  property_count: 4
  slug: neynar-remove-channel-member-req-body
- name: RemoveVerificationReqBody
  property_count: 4
  slug: neynar-remove-verification-req-body
- name: RespondChannelInviteReqBody
  property_count: 4
  slug: neynar-respond-channel-invite-req-body
- name: SendFrameNotificationsReqBody
  property_count: 3
  slug: neynar-send-frame-notifications-req-body
- name: SendFrameNotificationsResponse
  property_count: 5
  slug: neynar-send-frame-notifications-response
- name: SignerListResponse
  property_count: 1
  slug: neynar-signer-list-response
- name: Signer
  property_count: 7
  slug: neynar-signer
- name: SimulateNftMintResponse
  property_count: 0
  slug: neynar-simulate-nft-mint-response
- name: StorageAllocationsResponse
  property_count: 2
  slug: neynar-storage-allocations-response
- name: StorageLimitsResponse
  property_count: 4
  slug: neynar-storage-limits-response
- name: StorageUsageResponse
  property_count: 9
  slug: neynar-storage-usage-response
- name: SubscribedToResponse
  property_count: 1
  slug: neynar-subscribed-to-response
- name: SubscribersResponse
  property_count: 1
  slug: neynar-subscribers-response
- name: SubscriptionCheckResponse
  property_count: 0
  slug: neynar-subscription-check-response
- name: SubscriptionsResponse
  property_count: 1
  slug: neynar-subscriptions-response
- name: TransactionFrameResponse
  property_count: 1
  slug: neynar-transaction-frame-response
- name: TransactionSendFungiblesReqBody
  property_count: 3
  slug: neynar-transaction-send-fungibles-req-body
- name: TrendingChannelResponse
  property_count: 2
  slug: neynar-trending-channel-response
- name: TrendingTopicsResponse
  property_count: 2
  slug: neynar-trending-topics-response
- name: UpdateUserReqBody
  property_count: 11
  slug: neynar-update-user-req-body
- name: UserDataAdd
  property_count: 6
  slug: neynar-user-data-add
- name: UserNameProof
  property_count: 6
  slug: neynar-user-name-proof
- name: User
  property_count: 18
  slug: neynar-user
- name: UsernameProofsResponse
  property_count: 1
  slug: neynar-username-proofs-response
- name: UsersResponse
  property_count: 2
  slug: neynar-users-response
- name: ValidateMessageResponse
  property_count: 2
  slug: neynar-validate-message-response
- name: Verification
  property_count: 5
  slug: neynar-verification
- name: WebhookDeleteReqBody
  property_count: 1
  slug: neynar-webhook-delete-req-body
- name: WebhookListResponse
  property_count: 1
  slug: neynar-webhook-list-response
- name: WebhookPatchReqBody
  property_count: 2
  slug: neynar-webhook-patch-req-body
- name: WebhookPostReqBody
  property_count: 3
  slug: neynar-webhook-post-req-body
- name: WebhookPutReqBody
  property_count: 4
  slug: neynar-webhook-put-req-body
- name: WebhookResponse
  property_count: 3
  slug: neynar-webhook-response
- name: NonceResponse
  property_count: 1
  slug: nonceresponse
- name: Notification
  property_count: 8
  slug: notification
- name: NotificationCampaign
  property_count: 8
  slug: notificationcampaign
- name: NotificationCampaignStats
  property_count: 9
  slug: notificationcampaignstats
- name: NotificationCampaignStatus
  property_count: 0
  slug: notificationcampaignstatus
- name: NotificationsResponse
  property_count: 3
  slug: notificationsresponse
- name: NotificationType
  property_count: 0
  slug: notificationtype
- name: OembedLinkData
  property_count: 11
  slug: oembedlinkdata
- name: OembedPhotoData
  property_count: 14
  slug: oembedphotodata
- name: OembedRichData
  property_count: 14
  slug: oembedrichdata
- name: OembedVideoData
  property_count: 14
  slug: oembedvideodata
- name: OperationResponse
  property_count: 2
  slug: operationresponse
- name: PostCastReqBody
  property_count: 7
  slug: postcastreqbody
- name: PostCastReqBodyEmbeds
  property_count: 0
  slug: postcastreqbodyembeds
- name: PostCastReqBodyEmbedsCastIdProperties
  property_count: 2
  slug: postcastreqbodyembedscastidproperties
- name: PostCastResponse
  property_count: 2
  slug: postcastresponse
- name: PrefixedHexString
  property_count: 0
  slug: prefixedhexstring
- name: Protocol
  property_count: 0
  slug: protocol
- name: PublishMessageReqBody
  property_count: 0
  slug: publishmessagereqbody
- name: PublishMessageResponse
  property_count: 0
  slug: publishmessageresponse
- name: QueuedFrameNotificationsResponse
  property_count: 2
  slug: queuedframenotificationsresponse
- name: ReactionForCast
  property_count: 5
  slug: reactionforcast
- name: ReactionLike
  property_count: 2
  slug: reactionlike
- name: ReactionRecast
  property_count: 2
  slug: reactionrecast
- name: ReactionReqBody
  property_count: 5
  slug: reactionreqbody
- name: ReactionsCastResponse
  property_count: 2
  slug: reactionscastresponse
- name: ReactionsResponse
  property_count: 2
  slug: reactionsresponse
- name: ReactionType
  property_count: 0
  slug: reactiontype
- name: ReactionWithCastInfo
  property_count: 6
  slug: reactionwithcastinfo
- name: ReactionWithUserInfo
  property_count: 3
  slug: reactionwithuserinfo
- name: ReciprocalFollower
  property_count: 3
  slug: reciprocalfollower
- name: RegisterAuthAddressDeveloperManagedSignedKeyReqBody
  property_count: 6
  slug: registerauthaddressdevelopermanagedsignedkeyreqbody
- name: RegisterDeveloperManagedSignedKeyReqBody
  property_count: 6
  slug: registerdevelopermanagedsignedkeyreqbody
- name: RegisterSignerKeyReqBody
  property_count: 6
  slug: registersignerkeyreqbody
- name: RegisterUserOnChainReqBody
  property_count: 5
  slug: registeruseronchainreqbody
- name: RegisterUserOnChainResponse
  property_count: 3
  slug: registeruseronchainresponse
- name: RegisterUserReqBody
  property_count: 7
  slug: registeruserreqbody
- name: RegisterUserResponse
  property_count: 5
  slug: registeruserresponse
- name: RelevantFollowersResponse
  property_count: 2
  slug: relevantfollowersresponse
- name: RelevantFungibleOwnersResponse
  property_count: 2
  slug: relevantfungibleownersresponse
- name: RemoveChannelMemberReqBody
  property_count: 4
  slug: removechannelmemberreqbody
- name: RemoveVerificationReqBody
  property_count: 4
  slug: removeverificationreqbody
- name: RespondChannelInviteReqBody
  property_count: 4
  slug: respondchannelinvitereqbody
- name: SendFrameNotificationsReqBody
  property_count: 3
  slug: sendframenotificationsreqbody
- name: SendFrameNotificationsResponse
  property_count: 5
  slug: sendframenotificationsresponse
- name: SharedSignerPermission
  property_count: 0
  slug: sharedsignerpermission
- name: SignedKeyRequestSponsor
  property_count: 3
  slug: signedkeyrequestsponsor
- name: SignedMessageBody
  property_count: 2
  slug: signedmessagebody
- name: Signer
  property_count: 7
  slug: signer
- name: SignerListResponse
  property_count: 1
  slug: signerlistresponse
- name: SignerUUID
  property_count: 0
  slug: signeruuid
- name: SignerUuidBody
  property_count: 4
  slug: signeruuidbody
- name: SimulateNftMintResponse
  property_count: 0
  slug: simulatenftmintresponse
- name: SolAddress
  property_count: 0
  slug: soladdress
- name: StorageAllocation
  property_count: 5
  slug: storageallocation
- name: StorageAllocationsResponse
  property_count: 2
  slug: storageallocationsresponse
- name: StorageObject
  property_count: 3
  slug: storageobject
- name: StorageUsageResponse
  property_count: 9
  slug: storageusageresponse
- name: SubscribedTo
  property_count: 14
  slug: subscribedto
- name: SubscribedToObject
  property_count: 8
  slug: subscribedtoobject
- name: SubscribedToResponse
  property_count: 1
  slug: subscribedtoresponse
- name: Subscriber
  property_count: 3
  slug: subscriber
- name: SubscribersResponse
  property_count: 1
  slug: subscribersresponse
- name: Subscription
  property_count: 10
  slug: subscription
- name: SubscriptionCheckResponse
  property_count: 0
  slug: subscriptioncheckresponse
- name: Subscriptions
  property_count: 1
  slug: subscriptions
- name: SubscriptionsResponse
  property_count: 1
  slug: subscriptionsresponse
- name: SubscriptionTier
  property_count: 2
  slug: subscriptiontier
- name: TextRange
  property_count: 2
  slug: textrange
- name: TokenBalance
  property_count: 3
  slug: tokenbalance
- name: TopLevelTopic
  property_count: 0
  slug: topleveltopic
- name: TransactionFrame
  property_count: 0
  slug: transactionframe
- name: TransactionFrameAction
  property_count: 3
  slug: transactionframeaction
- name: TransactionFrameConfig
  property_count: 3
  slug: transactionframeconfig
- name: TransactionFrameDestination
  property_count: 4
  slug: transactionframedestination
- name: TransactionFrameLineItem
  property_count: 3
  slug: transactionframelineitem
- name: TransactionFramePay
  property_count: 6
  slug: transactionframepay
- name: TransactionFrameResponse
  property_count: 1
  slug: transactionframeresponse
- name: TransactionFrameStatus
  property_count: 0
  slug: transactionframestatus
- name: TransactionFrameType
  property_count: 0
  slug: transactionframetype
- name: TransactionSendFungiblesReceipt
  property_count: 4
  slug: transactionsendfungiblesreceipt
- name: TransactionSendFungiblesRecipient
  property_count: 2
  slug: transactionsendfungiblesrecipient
- name: TransactionSendFungiblesReqBody
  property_count: 3
  slug: transactionsendfungiblesreqbody
- name: TransactionSendFungiblesResponse
  property_count: 2
  slug: transactionsendfungiblesresponse
- name: TransactionSendTxInfo
  property_count: 4
  slug: transactionsendtxinfo
- name: TrendingChannelResponse
  property_count: 2
  slug: trendingchannelresponse
- name: TrendingTopic
  property_count: 5
  slug: trendingtopic
- name: TrendingTopicsResponse
  property_count: 2
  slug: trendingtopicsresponse
- name: UpdateUserReqBody
  property_count: 11
  slug: updateuserreqbody
- name: User
  property_count: 18
  slug: user
- name: UserDehydrated
  property_count: 7
  slug: userdehydrated
- name: UserFIDResponse
  property_count: 1
  slug: userfidresponse
- name: UserPowerLiteResponse
  property_count: 1
  slug: userpowerliteresponse
- name: UserResponse
  property_count: 1
  slug: userresponse
- name: UsersActiveChannelsResponse
  property_count: 2
  slug: usersactivechannelsresponse
- name: UserSearchResponse
  property_count: 1
  slug: usersearchresponse
- name: UsersResponse
  property_count: 2
  slug: usersresponse
- name: UserViewerContext
  property_count: 4
  slug: userviewercontext
- name: Verification
  property_count: 5
  slug: verification
- name: VerificationChainId
  property_count: 0
  slug: verificationchainid
- name: VerificationType
  property_count: 0
  slug: verificationtype
- name: VideoObject
  property_count: 4
  slug: videoobject
- name: Webhook
  property_count: 15
  slug: webhook
- name: WebhookDeleteReqBody
  property_count: 1
  slug: webhookdeletereqbody
- name: WebhookListResponse
  property_count: 1
  slug: webhooklistresponse
- name: WebhookPatchReqBody
  property_count: 2
  slug: webhookpatchreqbody
- name: WebhookPostReqBody
  property_count: 3
  slug: webhookpostreqbody
- name: WebhookPutReqBody
  property_count: 4
  slug: webhookputreqbody
- name: WebhookResponse
  property_count: 3
  slug: webhookresponse
- name: WebhookSecret
  property_count: 6
  slug: webhooksecret
- name: WebhookSubscription
  property_count: 5
  slug: webhooksubscription
- name: WebhookSubscriptionFilters
  property_count: 9
  slug: webhooksubscriptionfilters
- name: WebhookSubscriptionFiltersCast
  property_count: 12
  slug: webhooksubscriptionfilterscast
- name: WebhookSubscriptionFiltersFollow
  property_count: 2
  slug: webhooksubscriptionfiltersfollow
- name: WebhookSubscriptionFiltersReaction
  property_count: 3
  slug: webhooksubscriptionfiltersreaction
- name: WebhookSubscriptionFiltersTrade
  property_count: 3
  slug: webhooksubscriptionfilterstrade
- name: ZodError
  property_count: 3
  slug: zoderror
jsonld:
- class_count: 0
  name: Cast Context
  property_count: 0
  slug: cast
- class_count: 0
  name: Channel Context
  property_count: 0
  slug: channel
- class_count: 0
  name: context Context
  property_count: 29
  slug: context
- class_count: 0
  name: Frame Context
  property_count: 0
  slug: frame
- class_count: 0
  name: Hub Context
  property_count: 5
  slug: hub-context
- class_count: 120
  name: Neynar Context
  property_count: 266
  slug: neynar-context
- class_count: 0
  name: Notification Context
  property_count: 0
  slug: notification
- class_count: 0
  name: Signer Context
  property_count: 0
  slug: signer
- class_count: 0
  name: User Context
  property_count: 0
  slug: user
- class_count: 0
  name: Webhook Context
  property_count: 0
  slug: webhook
layout: provider
mcp_servers:
- description: Remote MCP server at docs.neynar.com.
  name: Neynar MCP Server
  slug: neynar-mcp-yml
modified: '2026-09-16'
name: Neynar
nav: Providers
network: true
overview: 'Neynar publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Agents API, App Host API, AuthAddress API, and 36 more. Tagged areas include Farcaster, Social, Decentralized, Web3, and Blockchain.


  The Neynar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 10 JSON-LD contexts, and 2 Spectral governance rulesets.


  Neynar''s developer surface includes changelog, getting-started guide, documentation, API reference, pricing, authentication, engineering blog, and 34 more developer resources.'
plans:
- name: Plans
  plan_count: 0
  slug: plans
random_paper: 13
rate_limits:
- limit_count: 1
  name: Neynar Rate Limits
  slug: neynar-rate-limits
- limit_count: 19
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Neynar — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: neynar-jsonschema-spectral-rules
- authorship: provider
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: Neynar — oas rules
  rule_count: 3
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 1
  slug: neynar-oas-spectral-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.88
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 59.9
    discoverability: 90.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 64.1
      total: 39
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/neynar/neynar-2026-06-20T190304.png
security:
- kind: authentication
  name: Neynar Authentication
  slug: neynar-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Neynar Domain Security
  slug: neynar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: neynar-manage-webhook
  slug: neynar-manage-webhook
  url: https://artifacts.apis.io/neynar/skills/neynar-manage-webhook.md
- name: neynar-publish-and-retrieve-cast
  slug: neynar-publish-and-retrieve-cast
  url: https://artifacts.apis.io/neynar/skills/neynar-publish-and-retrieve-cast.md
- name: neynar-send-fungibles
  slug: neynar-send-fungibles
  url: https://artifacts.apis.io/neynar/skills/neynar-send-fungibles.md
- name: neynar-signer-publish-workflow
  slug: neynar-signer-publish-workflow
  url: https://artifacts.apis.io/neynar/skills/neynar-signer-publish-workflow.md
- name: neynar-upgrade-subscription
  slug: neynar-upgrade-subscription
  url: https://artifacts.apis.io/neynar/skills/neynar-upgrade-subscription.md
slug: neynar
tags:
- Farcaster
- Social
- Decentralized
- Web3
- Blockchain
- Social Graph
- Casts
- Channels
- Feed
- Reactions
- Notification
- Webhook
- Onchain
website: https://neynar.com
---
