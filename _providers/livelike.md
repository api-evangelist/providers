---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 239
  human_in_the_loop: 3
  name: LiveLike Agentic Access
  operation_count: 387
  slug: livelike-agentic-access
  summary_line: 387 operations · 239 acting · 3 human-in-the-loop
api_count: 49
apis:
- description: REST API for managing LiveLike applications, user profiles, programs, interactive widgets (polls, quizzes, predictions, alerts), chat rooms, gamification, and rewards. OAuth 2.0 Bearer authentication;
  name: LiveLike REST API
  slug: livelike-rest-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Ab Test Quest API from LiveLike — 1 operation(s) for ab test quest.
  name: LiveLike Ab Test Quest API
  phrasing_intents:
  - id: get_client-id-ab-test-quest-ab-test-id
    intent: Get an AB test quest
    question: How do I read the quest used for an AB test?
  phrasing_ops: 1
  slug: livelike-ab-test-quest-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: The Ab Test Quests API from LiveLike — 1 operation(s) for ab test quests.
  name: LiveLike Ab Test Quests API
  phrasing_intents:
  - id: post_client-id-ab-test-quests
    intent: Create an AB test quest
    question: How do I create an A/B test quest for my client?
  - id: get_client-id-ab-test-quests
    intent: List AB test quests for a client
    question: Which AB test quests are running for my client?
  phrasing_ops: 2
  slug: livelike-ab-test-quests-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Alerts API from LiveLike — 2 operation(s) for alerts.
  name: LiveLike Alerts API
  phrasing_intents:
  - id: create-an-alert
    intent: Create a program alert
    question: How do I push a banner alert to a program?
  - id: get-an-alert-1
    intent: Get a program alert
    question: What text and timeout does a particular alert have?
  phrasing_ops: 2
  slug: livelike-alerts-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Applications API from LiveLike — 14 operation(s) for applications.
  name: LiveLike Applications API
  phrasing_intents:
  - id: post_dsfds
    intent: Create an application
    question: How do I create a new application with a default chat room filter?
  - id: update-an-application
    intent: Update an application
    question: How do I rename an application or change its block policy?
  - id: delete-an-application
    intent: Delete an application
    question: How do I delete an application by its client ID?
  - id: get-user-reaction-count
    intent: Count reactions in a reaction space
    question: How many reactions has a reaction space received?
  - id: list-available-badges
    intent: List badges in an application
    question: What badges are available in my application?
  - id: post_applications-client-id-comment-quality-rules
    intent: Create comment quality rules
    question: How do I set a minimum character count for comments to be scored as quality?
  - id: post_applications-client-id-comment-quality-rules-1
    intent: Update comment quality rules
    question: How do I raise the emoji ratio threshold on an existing comment quality rule?
  - id: create-a-group
    intent: Create a profile group
    question: How do I create a group of profiles in my application?
  phrasing_ops: 18
  slug: livelike-applications-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Automation Partners API from LiveLike — 2 operation(s) for automation partners.
  name: LiveLike Automation Partners API
  phrasing_intents:
  - id: post_automation-partners
    intent: Create an automation partner
    question: How do I add a new automation partner to a program?
  - id: get_automation-partners
    intent: List automation partners
    question: Which automation partners are set up for a program?
  - id: put_automation-partners-id
    intent: Update an automation partner
    question: Can I change the automated actions on an existing partner?
  phrasing_ops: 3
  slug: livelike-automation-partners-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Badge Profiles API from LiveLike — 1 operation(s) for badge profiles.
  name: LiveLike Badge Profiles API
  phrasing_intents:
  - id: list-profiles-who-have-earned-a-specific-badge
    intent: List profiles who earned a badge
    question: Which profiles have earned a particular badge?
  phrasing_ops: 1
  slug: livelike-badge-profiles-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Badges API from LiveLike — 2 operation(s) for badges.
  name: LiveLike Badges API
  phrasing_intents:
  - id: create-badge-1
    intent: Create a badge for users to earn
    question: How do I add a new badge to an app that users can earn?
  - id: get-a-badge
    intent: Get a badge's details
    question: What image and description does a given badge have?
  phrasing_ops: 2
  slug: livelike-badges-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Base Roles API from LiveLike — 3 operation(s) for base roles.
  name: LiveLike Base Roles API
  phrasing_intents:
  - id: create-a-base-role
    intent: Create a base role
    question: How do I create a base role with a set of permissions?
  - id: get-list-of-base-roles
    intent: List base roles
    question: What base roles exist in my application?
  - id: delete-a-base-role
    intent: Delete a base role
    question: How do I delete a base role?
  - id: patch-update-a-base-role
    intent: Add permissions to a base role
    question: How do I add a permission to an existing base role?
  - id: put-update-a-base-role
    intent: Replace the permissions of a base role
    question: How do I replace all the permissions on a base role?
  phrasing_ops: 5
  slug: livelike-base-roles-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Batch Invoked Actions API from LiveLike — 1 operation(s) for batch invoked actions.
  name: LiveLike Batch Invoked Actions API
  phrasing_intents:
  - id: batch-invoke-reward-action
    intent: Batch invoke reward actions
    question: Can I trigger many reward actions in one request?
  phrasing_ops: 1
  slug: livelike-batch-invoked-actions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Blocked Profile Ids API from LiveLike — 1 operation(s) for blocked profile ids.
  name: LiveLike Blocked Profile Ids API
  phrasing_intents:
  - id: get-blocked-profile-ids
    intent: List blocked profile IDs
    question: Which profile IDs are currently blocked?
  phrasing_ops: 1
  slug: livelike-blocked-profile-ids-api
- baseURL: https://metabase.livelikecdn.com
  baseurl_source: contract
  description: A Card is a single report. Use the metadata endpoint to see what data it returns and whether any filters are required, then use the download endpoint to get the data.
  name: LiveLike Cards API
  phrasing_intents:
  - id: get_card
    intent: Get a report card's metadata
    question: What columns does a report card return and which filters does it need?
  - id: post_card_query_export
    intent: Download report card data
    question: How do I download the data behind a report card?
  phrasing_ops: 2
  slug: livelike-cards-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Chat Room Access Rules API from LiveLike — 2 operation(s) for chat room access rules.
  name: LiveLike Chat Room Access Rules API
  phrasing_intents:
  - id: create-an-access-rule-for-muteglobally-mute
    intent: Mute a profile in a chatroom
    question: How do I mute a user in a chatroom so they can't read?
  - id: remove-a-chatroom-access-rule
    intent: Remove a chatroom access rule
    question: How do I lift a mute on a user in a chatroom?
  phrasing_ops: 2
  slug: livelike-chat-room-access-rules-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Chat Room Invitations API from LiveLike — 2 operation(s) for chat room invitations.
  name: LiveLike Chat Room Invitations API
  phrasing_intents:
  - id: list-chat-room-invitations
    intent: List chat room invitations
    question: Who has been invited to a chat room?
  - id: create-a-chat-room-invitation
    intent: Invite a user to a chat room
    question: How do I invite someone to a chat room?
  - id: update-a-chat-room-invitation
    intent: Accept or reject a chat room invitation
    question: How does a user accept a chat room invitation?
  - id: delete-a-chat-room-invitation
    intent: Withdraw a chat room invitation
    question: Can I withdraw an invitation I sent to a chat room?
  phrasing_ops: 4
  slug: livelike-chat-room-invitations-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Chat Room Memberships API from LiveLike — 2 operation(s) for chat room memberships.
  name: LiveLike Chat Room Memberships API
  phrasing_intents:
  - id: delete-a-chat-room-membership
    intent: Leave a chat room
    question: How do I leave a chat room?
  - id: list-a-users-chat-room-memberships
    intent: List a user's chat room memberships
    question: Which chat rooms is a user a member of?
  phrasing_ops: 2
  slug: livelike-chat-room-memberships-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Chat Rooms API from LiveLike — 7 operation(s) for chat rooms.
  name: LiveLike Chat Rooms API
  phrasing_intents:
  - id: get-list-of-chat-rooms
    intent: List chat rooms
    question: Which chat rooms exist in my client?
  - id: create-chat-room
    intent: Create a chat room
    question: How do I create a chat room with a title and sticker packs?
  - id: update-a-chat-room
    intent: Update a chat room
    question: How do I change the title of an existing chat room?
  - id: delete-a-chat-room
    intent: Delete a chat room
    question: How do I delete a chat room?
  - id: get-chat-room
    intent: Get a chat room
    question: What are the details of one chat room?
  - id: get_new-endpoint-1
    intent: Add members to a chat room in bulk
    question: How do I add many profiles to a chat room at once?
  - id: get_new-endpoint-1-1
    intent: Remove members from a chat room in bulk
    question: How do I remove several profiles from a chat room at once?
  - id: get-chatroom-message-count
    intent: Count messages in a chat room
    question: How many messages have been sent in a chat room?
  phrasing_ops: 10
  slug: livelike-chat-rooms-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Chatroom Messages API from LiveLike — 1 operation(s) for chatroom messages.
  name: LiveLike Chatroom Messages API
  phrasing_intents:
  - id: send-chat-message
    intent: Send a chat message
    question: How do I post a message in a chatroom?
  - id: get-chatroom-messages
    intent: List chat messages in a room
    question: How do I read the chat history of a chatroom?
  phrasing_ops: 2
  slug: livelike-chatroom-messages-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Cheer Meters API from LiveLike — 1 operation(s) for cheer meters.
  name: LiveLike Cheer Meters API
  phrasing_intents:
  - id: create-a-cheer-meter
    intent: Create a cheer meter for a program
    question: How do I add a cheer meter to a program?
  phrasing_ops: 1
  slug: livelike-cheer-meters-api
- baseURL: https://metabase.livelikecdn.com
  baseurl_source: contract
  description: Your collection is the folder LiveLike has set up for you. It contains all your reports and dashboards.
  name: LiveLike Collections API
  phrasing_intents:
  - id: get_collections
    intent: List collections
    question: Which collections does my API key have access to?
  - id: get_collection_items
    intent: List items in a collection
    question: What reports and dashboards are in a collection?
  phrasing_ops: 2
  slug: livelike-collections-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Comment Boadrs API from LiveLike — 1 operation(s) for comment boadrs.
  name: LiveLike Comment Boadrs API
  phrasing_intents:
  - id: delete-comment-board
    intent: Delete a comment board
    question: How do I delete a comment board?
  phrasing_ops: 1
  slug: livelike-comment-boadrs-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Comment Board Bans API from LiveLike — 3 operation(s) for comment board bans.
  name: LiveLike Comment Board Bans API
  phrasing_intents:
  - id: comment-board-ban-detail
    intent: Get a comment board ban
    question: How long is a comment board ban in effect?
  - id: create-comments-ban
    intent: Ban a profile from a comment board
    question: How do I ban a profile from a comment board?
  - id: get-list-of-comment-board-bans
    intent: List comment board bans
    question: Which comment board bans exist for a given profile?
  - id: delete-comments-ban
    intent: Remove a comment board ban
    question: How do I lift a comment board ban?
  phrasing_ops: 4
  slug: livelike-comment-board-bans-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Comment Board By Custom Id API from LiveLike — 1 operation(s) for comment board by custom id.
  name: LiveLike Comment Board By Custom Id API
  phrasing_intents:
  - id: get-comment-board-by-custom_id
    intent: Get a comment board by custom ID
    question: Can I fetch a comment board using my own custom ID?
  - id: update-comment-board-by-custom-id
    intent: Update a comment board by custom ID
    question: Can I change the title or description of a comment board?
  - id: delete-comment-board-by-custom-id
    intent: Delete a comment board by custom ID
    question: How do I delete a comment board I no longer need?
  phrasing_ops: 3
  slug: livelike-comment-board-by-custom-id-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Comment Boards API from LiveLike — 2 operation(s) for comment boards.
  name: LiveLike Comment Boards API
  phrasing_intents:
  - id: create-a-comment-board
    intent: Create a comment board
    question: How do I set up a comment board where users can reply to replies?
  - id: get-the-list-of-comment-boards
    intent: List comment boards
    question: Which comment boards exist for my client?
  - id: update-a-comment-board
    intent: Update a comment board
    question: How do I rename an existing comment board?
  phrasing_ops: 3
  slug: livelike-comment-boards-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Comment Counts API from LiveLike — 1 operation(s) for comment counts.
  name: LiveLike Comment Counts API
  phrasing_intents:
  - id: get-comment-counts
    intent: Count comments on comment boards
    question: How many comments are on a comment board?
  phrasing_ops: 1
  slug: livelike-comment-counts-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Comment Quality Rules API from LiveLike — 1 operation(s) for comment quality rules.
  name: LiveLike Comment Quality Rules API
  phrasing_intents:
  - id: delete_client-id-comment-quality-rules-uuid
    intent: Delete a comment quality rule
    question: How do I remove a comment quality rule from my client?
  phrasing_ops: 1
  slug: livelike-comment-quality-rules-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Comment Reports API from LiveLike — 3 operation(s) for comment reports.
  name: LiveLike Comment Reports API
  phrasing_intents:
  - id: cancel-a-comment-report
    intent: Cancel a comment report
    question: How do I withdraw a report I filed on a comment?
  - id: dismiss-a-comment-report
    intent: Dismiss a comment report
    question: How do I mark a comment report as dismissed?
  - id: create-comment-report
    intent: Report a comment
    question: How do I report a comment as inappropriate?
  - id: get-list-of-comment-reports
    intent: List comment reports
    question: Which comments have been reported on a comment board?
  phrasing_ops: 4
  slug: livelike-comment-reports-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Comments API from LiveLike — 3 operation(s) for comments.
  name: LiveLike Comments API
  phrasing_intents:
  - id: create-a-comment
    intent: Post a comment on a board
    question: How do I post a comment on a comment board?
  - id: list-comments
    intent: List comments on a comment board
    question: How do I list comments on a comment board?
  - id: dismiss-all-reports-for-a-reported-comment
    intent: Dismiss all reports on a comment
    question: How do I clear all reports on a comment?
  - id: update-a-comment
    intent: Edit a comment
    question: How do I edit a comment?
  - id: delete-a-comment
    intent: Delete a comment
    question: How do I delete a comment?
  phrasing_ops: 5
  slug: livelike-comments-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Consecutive Action Streaks API from LiveLike — 5 operation(s) for consecutive action streaks.
  name: LiveLike Consecutive Action Streaks API
  phrasing_intents:
  - id: get_client-id-consecutive-action-streaks
    intent: List a client's streaks
    question: Which streaks are set up for my client?
  - id: create-a-periodic-streak-1
    intent: Create a consecutive action streak
    question: How do I start a new streak that resets when a user misses an action?
  - id: post_client-id-consecutive-action-streaks-consecutive-action-id-unarchive
    intent: Unarchive a streak
    question: How do I bring back a streak I archived?
  - id: get_client-id-consecutive-action-streaks-consecutive-action-streak-id
    intent: Get a streak
    question: What are the settings of one streak?
  - id: delete_client-id-consecutive-action-streaks-consecutive-streak-id
    intent: Delete a streak
    question: How do I delete a streak?
  - id: patch_client-id-consecutive-action-streaks-consecutive-streak-id-1
    intent: Update a streak
    question: How do I rename a streak?
  phrasing_ops: 6
  slug: livelike-consecutive-action-streaks-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Consecutive Actions API from LiveLike — 1 operation(s) for consecutive actions.
  name: LiveLike Consecutive Actions API
  phrasing_intents:
  - id: post_client-id-consecutive-actions-consecutive-action-id-archive
    intent: Archive a consecutive action
    question: How do I archive a consecutive action in a client's flow?
  phrasing_ops: 1
  slug: livelike-consecutive-actions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Consecutive Streaks API from LiveLike — 1 operation(s) for consecutive streaks.
  name: LiveLike Consecutive Streaks API
  phrasing_intents:
  - id: publish-periodic-streak-1
    intent: Publish a consecutive streak
    question: How do I publish a consecutive streak for a client?
  phrasing_ops: 1
  slug: livelike-consecutive-streaks-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Custom Messages API from LiveLike — 1 operation(s) for custom messages.
  name: LiveLike Custom Messages API
  phrasing_intents:
  - id: send-a-custom-chat-message
    intent: Send a custom message to a chat room
    question: How do I send rich data as a chat message to a chat room?
  phrasing_ops: 1
  slug: livelike-custom-messages-api
- baseURL: https://metabase.livelikecdn.com
  baseurl_source: contract
  description: A Dashboard groups multiple reports together. Use this if you want to download data from a specific report that lives inside a dashboard.
  name: LiveLike Dashboards API
  phrasing_intents:
  - id: get_dashboard
    intent: Get a dashboard and its reports
    question: What reports are on a dashboard and where are they placed?
  - id: post_dashboard_card_query_export
    intent: Download a dashboard report's data
    question: How do I export the data behind one report on a dashboard?
  phrasing_ops: 2
  slug: livelike-dashboards-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Delete Chat Message API from LiveLike — 1 operation(s) for delete chat message.
  name: LiveLike Delete Chat Message API
  phrasing_intents:
  - id: delete-a-chat-room-message
    intent: Delete a chat message
    question: How do I remove a message from a chat room?
  phrasing_ops: 1
  slug: livelike-delete-chat-message-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Earned Badges API from LiveLike — 2 operation(s) for earned badges.
  name: LiveLike Earned Badges API
  phrasing_intents:
  - id: get-list-of-earned-badges
    intent: List badges a user has earned
    question: Which badges has a player earned in my application?
  - id: revoke-earned-badge
    intent: Revoke a player's earned badge
    question: How do I take back a badge a player earned?
  phrasing_ops: 2
  slug: livelike-earned-badges-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Emoji Sliders API from LiveLike — 2 operation(s) for emoji sliders.
  name: LiveLike Emoji Sliders API
  phrasing_intents:
  - id: create-an-image-slider
    intent: Create an emoji slider for a question
    question: How do I build an emoji slider for a question on my program?
  - id: get-an-emoji-slider
    intent: Get an emoji slider
    question: How do I fetch an emoji slider by ID?
  phrasing_ops: 2
  slug: livelike-emoji-sliders-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Engagement Suite API from LiveLike — 1 operation(s) for engagement suite.
  name: LiveLike Engagement Suite API
  phrasing_intents:
  - id: delete-widget
    intent: Delete a widget
    question: How do I remove a widget from my engagement suite?
  phrasing_ops: 1
  slug: livelike-engagement-suite-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Entries API from LiveLike — 2 operation(s) for entries.
  name: LiveLike Entries API
  phrasing_intents:
  - id: getting-leaderboard-entries
    intent: List leaderboard entries
    question: What is a user's rank and score on a leaderboard?
  - id: get-leaderboard-entry-detail
    intent: Get a leaderboard entry
    question: How do I get one player's leaderboard rank and score?
  phrasing_ops: 2
  slug: livelike-entries-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Flair Assignments API from LiveLike — 2 operation(s) for flair assignments.
  name: LiveLike Flair Assignments API
  phrasing_intents:
  - id: post_flair-assignments
    intent: Assign a flair to a profile
    question: How do I give a profile a flair?
  - id: get_flair-assignments
    intent: List flair assignments
    question: Which flair assignments have been given to a profile?
  - id: get_flair-assignments{flair_assignment_id}
    intent: Get a flair assignment
    question: What flair was assigned in a specific assignment?
  - id: patch_flair-assignments{flair_assignment_id}
    intent: Change a flair assignment
    question: Can I change the flair on an existing assignment?
  - id: delete_flair-assignments{flair_assignment_id}
    intent: Revoke a flair assignment
    question: How do I take back a flair I assigned?
  phrasing_ops: 5
  slug: livelike-flair-assignments-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Flair Scopes API from LiveLike — 2 operation(s) for flair scopes.
  name: LiveLike Flair Scopes API
  phrasing_intents:
  - id: post_flair-scopes
    intent: Create a flair scope
    question: How do I grant a flair to a resource for a client?
  - id: get_flairs-1
    intent: List flair scopes for a client
    question: Which flair scopes exist for a given client?
  - id: getFlairScopesByFlairScopeId
    intent: Get a flair scope
    question: What resource does a flair scope cover?
  - id: patchFlairScopesByFlairScopeId
    intent: Update a flair scope
    question: How do I change the resource a flair scope covers?
  phrasing_ops: 4
  slug: livelike-flair-scopes-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Flairs API from LiveLike — 3 operation(s) for flairs.
  name: LiveLike Flairs API
  phrasing_intents:
  - id: get_flairs
    intent: List flairs
    question: Which flairs are available for a client?
  - id: post_flairs
    intent: Create a flair
    question: How do I add a new flair for a client?
  - id: get_flairs{flair_id}
    intent: Get a flair
    question: What are the details of one flair?
  - id: patch_flairs{flair_id}
    intent: Update a flair
    question: Can I change a flair's image or text color?
  - id: delete_flairs{flair_id}
    intent: Delete a flair
    question: How do I remove a flair?
  phrasing_ops: 5
  slug: livelike-flairs-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Football Live Action API from LiveLike — 2 operation(s) for football live action.
  name: LiveLike Football Live Action API
  phrasing_intents:
  - id: create-live-action
    intent: Create a live action automation
    question: How do I create a live action automation for a football match?
  - id: update-live-action
    intent: Update a live action automation
    question: Can I change the actions of an existing live action?
  - id: get-live-action
    intent: Get a live action automation
    question: What actions and status does a live action automation have?
  - id: delete-live-action
    intent: Delete a live action automation
    question: How do I delete a live action automation?
  phrasing_ops: 4
  slug: livelike-football-live-action-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Football Live Match Actions API from LiveLike — 2 operation(s) for football live match actions.
  name: LiveLike Football Live Match Actions API
  phrasing_intents:
  - id: create-match-action
    intent: Create a football live action
    question: How do I add a live prediction action to a football program?
  - id: update-match-action
    intent: Update a football live action
    question: Can I deactivate a football live action without deleting it?
  - id: get-match-action
    intent: Get a football live action
    question: What text and options does a live action have?
  - id: delete-match-action
    intent: Delete a football live action
    question: How do I remove a live prediction action from a football program?
  phrasing_ops: 4
  slug: livelike-football-live-match-actions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Image Number Prediction Follow Ups API from LiveLike — 1 operation(s) for image number prediction follow ups.
  name: LiveLike Image Number Prediction Follow Ups API
  phrasing_intents:
  - id: create-image-number-prediction-follow-up
    intent: Create a follow-up for a number prediction
    question: How do I add a follow-up to a number prediction?
  phrasing_ops: 1
  slug: livelike-image-number-prediction-follow-ups-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Image Number Prediction Options API from LiveLike — 2 operation(s) for image number prediction options.
  name: LiveLike Image Number Prediction Options API
  phrasing_intents:
  - id: post_image-prediction-options-1-1
    intent: Add an option to a number prediction widget
    question: How do I add a new number prediction option to a widget?
  - id: update-image-number-prediction-option
    intent: Update a number prediction option
    question: How do I change the correct number on a prediction option?
  phrasing_ops: 2
  slug: livelike-image-number-prediction-options-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Image Number Predictions API from LiveLike — 3 operation(s) for image number predictions.
  name: LiveLike Image Number Predictions API
  phrasing_intents:
  - id: create-an-image-number-prediction
    intent: Create an image number prediction
    question: How do I ask viewers to guess a number on an image?
  - id: update-image-number-prediction
    intent: Update an image number prediction
    question: Can I change the options on an existing number prediction?
  - id: get-image-number-prediction
    intent: Get an image number prediction
    question: What options and results does a number prediction have?
  phrasing_ops: 3
  slug: livelike-image-number-predictions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Image Polls API from LiveLike — 2 operation(s) for image polls.
  name: LiveLike Image Polls API
  phrasing_intents:
  - id: create-image-poll
    intent: Create an image prediction poll
    question: How do I create a prediction poll with images for a program?
  - id: get-an-image-poll
    intent: Get an image prediction poll
    question: What are the settings of an image prediction poll?
  phrasing_ops: 2
  slug: livelike-image-polls-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Image Prediction Follow Ups API from LiveLike — 1 operation(s) for image prediction follow ups.
  name: LiveLike Image Prediction Follow Ups API
  phrasing_intents:
  - id: create-image-prediction-follow-up
    intent: Mark a correct option on an image prediction
    question: How do I tell the image prediction follow-up system which option was correct?
  phrasing_ops: 1
  slug: livelike-image-prediction-follow-ups-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Image Prediction Options API from LiveLike — 2 operation(s) for image prediction options.
  name: LiveLike Image Prediction Options API
  phrasing_intents:
  - id: post_text-prediction-options-1
    intent: Add an image option to a number prediction
    question: How do I add a picture to a number prediction widget?
  - id: update-image-prediction-option
    intent: Mark an image prediction option correct
    question: How do I mark the right answer in an image prediction?
  phrasing_ops: 2
  slug: livelike-image-prediction-options-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Image Predictions API from LiveLike — 2 operation(s) for image predictions.
  name: LiveLike Image Predictions API
  phrasing_intents:
  - id: create-image-prediction
    intent: Create an image prediction
    question: How do I create a prediction with image options for a program?
  - id: get-image-prediction
    intent: Get an image prediction
    question: What are the options and results of an image prediction?
  phrasing_ops: 2
  slug: livelike-image-predictions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Image Quizzes API from LiveLike — 2 operation(s) for image quizzes.
  name: LiveLike Image Quizzes API
  phrasing_intents:
  - id: create-an-image-quiz
    intent: Create an image quiz
    question: How do I create an image quiz with a question and choices?
  - id: get-an-image-quiz
    intent: Get an image quiz
    question: What are the details of an image quiz?
  phrasing_ops: 2
  slug: livelike-image-quizzes-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Invoked Actions API from LiveLike — 1 operation(s) for invoked actions.
  name: LiveLike Invoked Actions API
  phrasing_intents:
  - id: list-invoked-reward-actions
    intent: List reward actions triggered for a profile
    question: Which reward actions has a player triggered in a program?
  - id: invoking-custom-actions
    intent: Trigger a reward action for a profile
    question: How do I trigger a reward action for a player?
  phrasing_ops: 2
  slug: livelike-invoked-actions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Leaderboard By Custom Id API from LiveLike — 2 operation(s) for leaderboard by custom id.
  name: LiveLike Leaderboard By Custom Id API
  phrasing_intents:
  - id: get-leaderboard-by-custom-id
    intent: Get a leaderboard by custom ID
    question: How do I look up a leaderboard's name and reward type by my own custom ID?
  - id: update-a-leaderboard-copy
    intent: Update a leaderboard by custom ID
    question: How do I rename a leaderboard or lock it so scores stop updating?
  phrasing_ops: 2
  slug: livelike-leaderboard-by-custom-id-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Leaderboard Views API from LiveLike — 3 operation(s) for leaderboard views.
  name: LiveLike Leaderboard Views API
  phrasing_intents:
  - id: get_
    intent: Get leaderboard view data
    question: What does a scoreboard look like right now?
  - id: create-a-leaderboard-view
    intent: Create a leaderboard view
    question: How do I create a new view on a leaderboard?
  - id: replace-profiles-in-a-view
    intent: Replace the profiles in a leaderboard view
    question: How do I clear all profiles out of a leaderboard view?
  - id: add-profiles-to-a-leaderboard-view
    intent: Add profiles to a leaderboard view
    question: How do I add more profiles to an existing leaderboard view?
  - id: delete-a-leaderboard-view
    intent: Delete a leaderboard view
    question: How do I delete a leaderboard view?
  - id: list-all-leaderboard-views-in-a-leaderboard
    intent: List a leaderboard's views
    question: What views exist on a leaderboard?
  phrasing_ops: 6
  slug: livelike-leaderboard-views-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Leaderboards API from LiveLike — 3 operation(s) for leaderboards.
  name: LiveLike Leaderboards API
  phrasing_intents:
  - id: list-leaderboards
    intent: List leaderboards
    question: Which leaderboards exist in my Livelike program?
  - id: create-leaderboard
    intent: Create a leaderboard
    question: How do I create a new leaderboard for my program?
  - id: get-leaderboard-details
    intent: Get a leaderboard's details
    question: What reward type does a leaderboard give?
  - id: update-leaderboard
    intent: Lock or rename a leaderboard
    question: How do I stop scores from updating on a leaderboard?
  - id: link-a-leaderboard-with-a-program
    intent: Link a leaderboard to a program
    question: How do I attach a leaderboard to a program?
  - id: unlink-a-leaderboard-from-a-program
    intent: Unlink a leaderboard from a program
    question: How do I detach a leaderboard from a program?
  phrasing_ops: 6
  slug: livelike-leaderboards-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: The List Scopes API from LiveLike — 1 operation(s) for list scopes.
  name: LiveLike List Scopes API
  phrasing_intents:
  - id: get_new-endpoint-1
    intent: List scopes for a resource
    question: Which scopes apply to a comment board?
  phrasing_ops: 1
  slug: livelike-list-scopes-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Match Insights Alerts API from LiveLike — 2 operation(s) for match insights alerts.
  name: LiveLike Match Insights Alerts API
  phrasing_intents:
  - id: create-match-insights
    intent: Create match insights for a match
    question: How do I create match insights for a match from OPTA?
  - id: get-match-insights
    intent: Get match insights
    question: What insights were generated for a match?
  - id: delete-match-insights
    intent: Delete match insights
    question: How do I delete match insights?
  phrasing_ops: 3
  slug: livelike-match-insights-alerts-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Media API from LiveLike — 2 operation(s) for media.
  name: LiveLike Media API
  phrasing_intents:
  - id: list-assets
    intent: List media assets
    question: Which media assets have a given tag?
  - id: get-an-asset-1
    intent: Upload a media asset
    question: How do I upload a video or image file to the media library?
  - id: get-an-asset
    intent: Get a media asset
    question: What are the details of one media asset?
  phrasing_ops: 3
  slug: livelike-media-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Memberships API from LiveLike — 1 operation(s) for memberships.
  name: LiveLike Memberships API
  phrasing_intents:
  - id: list-chat-room-memberships
    intent: List memberships of a chat room
    question: Who belongs to a particular chat room?
  - id: create-a-chat-room-membership
    intent: Add a member to a chat room
    question: How do I add a profile to a chat room?
  phrasing_ops: 2
  slug: livelike-memberships-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The New Endpoint 2 API from LiveLike — 1 operation(s) for new endpoint 2.
  name: LiveLike New Endpoint 2 API
  phrasing_intents:
  - id: post_new-endpoint-2
    intent: Start a new endpoint 2 session
    question: How do I start a new endpoint 2 session for a streak?
  phrasing_ops: 1
  slug: livelike-new-endpoint-2-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Periodic Streaks API from LiveLike — 5 operation(s) for periodic streaks.
  name: LiveLike Periodic Streaks API
  phrasing_intents:
  - id: create-a-periodic-streak
    intent: Create a periodic streak
    question: How do I set up a daily streak that counts a user's check-ins?
  - id: get_client-id-periodic-streaks
    intent: List a client's periodic streaks
    question: Which periodic streaks are set up for my client?
  - id: get_client-id-periodic-streaks-periodic-streak-id
    intent: Get a periodic streak
    question: What does a periodic streak on my client's account contain?
  - id: patch_client-id-periodic-streaks-periodic-streak-id
    intent: Update a periodic streak
    question: Can I change the period or action key of an existing streak?
  - id: delete_client-id-periodic-streaks-periodic-streak-id
    intent: Delete a periodic streak
    question: How do I permanently remove a periodic streak?
  - id: post_client-id-periodic-streaks-periodic-streak-id-archive
    intent: Archive a periodic streak
    question: How do I archive a periodic streak that I no longer need?
  - id: publish-periodic-streak
    intent: Publish a periodic streak
    question: How do I publish a periodic streak so it starts running?
  - id: post_client-id-periodic-streaks-periodic-streak-id-unarchive
    intent: Restore an archived periodic streak
    question: How do I bring back a periodic streak I archived?
  phrasing_ops: 8
  slug: livelike-periodic-streaks-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Permissions API from LiveLike — 1 operation(s) for permissions.
  name: LiveLike Permissions API
  phrasing_intents:
  - id: list-permissions
    intent: List permissions for role assignments
    question: Which permissions can I assign to roles?
  phrasing_ops: 1
  slug: livelike-permissions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Pinned Comments API from LiveLike — 2 operation(s) for pinned comments.
  name: LiveLike Pinned Comments API
  phrasing_intents:
  - id: create-a-pinned-comment
    intent: Pin a comment
    question: Can I pin a comment on a video so it shows at the top?
  - id: list-pinned-comments
    intent: List pinned comments
    question: Which comments are pinned on a comment board?
  - id: unpin-a-pinned-comment
    intent: Unpin a pinned comment
    question: How do I unpin a comment I pinned earlier?
  phrasing_ops: 3
  slug: livelike-pinned-comments-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Pinned Messages API from LiveLike — 2 operation(s) for pinned messages.
  name: LiveLike Pinned Messages API
  phrasing_intents:
  - id: create-a-pin-message
    intent: Pin a message in a chat room
    question: How do I pin a message to a chat room?
  - id: get-pinned-message-info
    intent: List pinned messages in a chat room
    question: Which messages are pinned in a chat room?
  - id: unpin-message
    intent: Unpin a message from a chat room
    question: How do I unpin a message from a chat room?
  phrasing_ops: 3
  slug: livelike-pinned-messages-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Profile Blocks API from LiveLike — 2 operation(s) for profile blocks.
  name: LiveLike Profile Blocks API
  phrasing_intents:
  - id: create-a-profile-block
    intent: Block a profile
    question: How do I block another user?
  - id: get-blocked-profiles
    intent: List profiles I have blocked
    question: Which profiles have I blocked?
  - id: unblock-profile
    intent: Unblock a profile
    question: How do I unblock someone I blocked?
  phrasing_ops: 3
  slug: livelike-profile-blocks-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Profile By Custom Id API from LiveLike — 1 operation(s) for profile by custom id.
  name: LiveLike Profile By Custom Id API
  phrasing_intents:
  - id: create-profile-by-custom-id
    intent: Create a user profile with a custom ID
    question: How do I create a user profile tied to my own custom ID?
  - id: get-profile-by-custom-id
    intent: Get a user profile by custom ID
    question: How do I look up a user profile when I know their custom ID?
  phrasing_ops: 2
  slug: livelike-profile-by-custom-id-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Profile Relationship Types API from LiveLike — 1 operation(s) for profile relationship types.
  name: LiveLike Profile Relationship Types API
  phrasing_intents:
  - id: list-relationship-types
    intent: List profile relationship types
    question: What relationship types are defined for my application?
  - id: create-a-relationship-type
    intent: Create a profile relationship type
    question: How do I add a new follow or block relationship type?
  phrasing_ops: 2
  slug: livelike-profile-relationship-types-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Profile Relationships API from LiveLike — 2 operation(s) for profile relationships.
  name: LiveLike Profile Relationships API
  phrasing_intents:
  - id: create-a-profile-relationship
    intent: Create a profile relationship
    question: How do I make one user follow another?
  - id: list-profile-relationships
    intent: List profile relationships
    question: Who is a given user following?
  - id: delete-a-profile-relationship
    intent: Delete a profile relationship
    question: How do I end a friendship between two profiles?
  phrasing_ops: 3
  slug: livelike-profile-relationships-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Profiles API from LiveLike — 18 operation(s) for profiles.
  name: LiveLike Profiles API
  phrasing_intents:
  - id: list-reward-item-balances
    intent: Check a player's reward item balance
    question: How many of a particular reward item does a player hold?
  - id: get_profiles{ProfileUUID}permissions-check
    intent: Check a user's permission on a resource
    question: Does a user have a given permission on a comment board or chat room?
  - id: prizeout-user-session
    intent: Start a prizeout session for a player
    question: How do I start a prizeout session for a player?
  - id: list-replies-to-profiles-comments
    intent: List replies to a user's comments
    question: Which replies have other users left on a profile's comments?
  - id: create-a-user-tier
    intent: Assign a tier to a user
    question: How do I assign a tier group to a user?
  - id: list-badge-progress
    intent: List a user's badge progress
    question: How far is a user from earning a badge?
  - id: get-users-badges
    intent: List badges a user has earned
    question: Which badges has a user earned?
  - id: award-a-badge-to-a-user
    intent: Give a player a badge
    question: How do I award a badge to a player?
  phrasing_ops: 21
  slug: livelike-profiles-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Program Bans API from LiveLike — 2 operation(s) for program bans.
  name: LiveLike Program Bans API
  phrasing_intents:
  - id: create-a-program-ban
    intent: Ban a user from a program
    question: How do I ban a user from a program?
  - id: get-program-bans
    intent: List program bans
    question: Which users have been banned from a program?
  - id: delete-a-program-ban
    intent: Remove a program ban
    question: How do I lift a ban a moderator placed?
  phrasing_ops: 3
  slug: livelike-program-bans-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Program By Custom Id API from LiveLike — 1 operation(s) for program by custom id.
  name: LiveLike Program By Custom Id API
  phrasing_intents:
  - id: get-program-by-custom-id
    intent: Look up a program by its custom ID
    question: How do I find a program using a custom ID I already set?
  phrasing_ops: 1
  slug: livelike-program-by-custom-id-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Programs API from LiveLike — 3 operation(s) for programs.
  name: LiveLike Programs API
  phrasing_intents:
  - id: create-program
    intent: Create a program
    question: How do I schedule a new program for my app?
  - id: list-programs
    intent: List an app's programs
    question: Which programs are scheduled for my app?
  - id: update-program
    intent: Update a program
    question: Can I reschedule an existing program?
  - id: get-program
    intent: Get a program
    question: What are the details of one program?
  phrasing_ops: 4
  slug: livelike-programs-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Quest Rewards API from LiveLike — 2 operation(s) for quest rewards.
  name: LiveLike Quest Rewards API
  phrasing_intents:
  - id: create-quest-rewards
    intent: Create rewards for a quest
    question: How do I add a reward to a quest?
  - id: get-list-of-quest-rewards
    intent: List rewards for a quest
    question: What rewards are set up for a given quest?
  - id: remove-a-quest-reward
    intent: Remove a quest reward
    question: How do I take a reward off a quest?
  phrasing_ops: 3
  slug: livelike-quest-rewards-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Quest Tasks API from LiveLike — 3 operation(s) for quest tasks.
  name: LiveLike Quest Tasks API
  phrasing_intents:
  - id: list-tasks
    intent: List quest tasks
    question: What tasks are assigned to a client in the engagement suite?
  - id: create-task
    intent: Create a task in a quest
    question: How do I add a new task to a quest?
  - id: get-task
    intent: Get a quest task
    question: What are the details of one quest task?
  - id: delete-task
    intent: Delete a quest task
    question: How do I remove a task from a quest?
  phrasing_ops: 4
  slug: livelike-quest-tasks-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Quests API from LiveLike — 5 operation(s) for quests.
  name: LiveLike Quests API
  phrasing_intents:
  - id: list-quests
    intent: List quests
    question: Which quests are available to a given client?
  - id: create-quests
    intent: Create a quest
    question: How do I create a new quest for a client?
  - id: get-quests
    intent: Get a quest
    question: What are the details of one quest?
  - id: delete-quest
    intent: Delete a quest
    question: How do I delete a quest?
  - id: get-quest-badges
    intent: List a quest's badges
    question: Which badges are attached to a quest?
  - id: add-quest-badges
    intent: Attach badges to a quest
    question: How do I give a quest a reward badge?
  - id: remove-badge-from-quest
    intent: Remove a badge from a quest
    question: How do I take a badge off a quest?
  phrasing_ops: 7
  slug: livelike-quests-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Reaction Emojis API from LiveLike — 2 operation(s) for reaction emojis.
  name: LiveLike Reaction Emojis API
  phrasing_intents:
  - id: create-reaction-emoji
    intent: Add an emoji to a Reaction pack
    question: How do I add a new reaction emoji to a pack?
  - id: update-reaction-emoji
    intent: Update a Reaction emoji
    question: How do I change the image or name of a Reaction emoji?
  - id: delete-reaction-emoji
    intent: Delete a Reaction emoji
    question: How do I remove an emoji from a Reaction pack?
  phrasing_ops: 3
  slug: livelike-reaction-emojis-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Reaction Packs API from LiveLike — 4 operation(s) for reaction packs.
  name: LiveLike Reaction Packs API
  phrasing_intents:
  - id: get_{profileID}reaction-packs
    intent: Get a user's reaction packs
    question: What reaction packs does a user have?
  - id: post_{profileID}reaction-packs
    intent: Add a reaction pack to a profile
    question: Can I add a reaction pack to a user or agent's profile?
  - id: delete_{profileID}reaction-packs{ReactionPackID}
    intent: Delete a user's reaction pack
    question: How do I remove a reaction pack from a user profile?
  - id: create-a-reaction-pack
    intent: Create a reaction pack
    question: How do I create a new reaction pack?
  - id: list-reaction-packs
    intent: List reaction packs
    question: Which reaction packs exist across my program?
  - id: delete-a-reaction-pack
    intent: Delete a reaction pack
    question: How do I delete a reaction pack?
  phrasing_ops: 6
  slug: livelike-reaction-packs-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Reaction Space By Target Group Id API from LiveLike — 3 operation(s) for reaction space by target group id.
  name: LiveLike Reaction Space By Target Group Id API
  phrasing_intents:
  - id: get_reaction-space-by-target-group-id-client-id-target-group-id
    intent: Look up a reaction space by target group
    question: How do I find the canonical URL of a reaction space for a target group?
  - id: patch_reaction-space-by-target-group-id-client-id-target-group-id-1
    intent: Replace a reaction space's reaction packs
    question: How do I change which reaction packs a target group can use?
  - id: delete_reaction-space-by-target-group-id-client-id-target-group-id-1-1
    intent: Delete a reaction space by target group
    question: How do I delete a reaction space for a target group?
  phrasing_ops: 3
  slug: livelike-reaction-space-by-target-group-id-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Reaction Spaces API from LiveLike — 4 operation(s) for reaction spaces.
  name: LiveLike Reaction Spaces API
  phrasing_intents:
  - id: list-reaction-spaces
    intent: List reaction spaces
    question: Which reaction spaces exist for a target group?
  - id: create-reaction-space
    intent: Create a reaction space
    question: How do I create a reaction space for a target group?
  - id: get-a-reaction-space
    intent: Get a reaction space
    question: What reaction packs and settings does a reaction space have?
  - id: update-a-reaction-space
    intent: Update a reaction space
    question: Can I change the reaction packs on an existing reaction space?
  - id: delete_new-endpoint
    intent: Delete a reaction space
    question: How do I delete a reaction space?
  phrasing_ops: 5
  slug: livelike-reaction-spaces-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Redemption Keys API from LiveLike — 2 operation(s) for redemption keys.
  name: LiveLike Redemption Keys API
  phrasing_intents:
  - id: list-redemption-keys
    intent: List redemption keys
    question: Which redemption keys exist for a client?
  - id: create-a-redemption-key
    intent: Create a redemption key
    question: How do I generate a new redemption key?
  - id: get-a-redemption-key
    intent: Get a redemption key
    question: What code and status does a redemption key have?
  - id: update-a-redemption-key
    intent: Update a redemption key
    question: Can I deactivate a redemption key without deleting it?
  - id: delete-a-redemption-key
    intent: Delete a redemption key
    question: Can I remove a redemption key I no longer need?
  phrasing_ops: 5
  slug: livelike-redemption-keys-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Redemption Keys By Code API from LiveLike — 1 operation(s) for redemption keys by code.
  name: LiveLike Redemption Keys By Code API
  phrasing_intents:
  - id: update-a-redemption-key-by-code
    intent: Activate or deactivate a redemption key
    question: Can I deactivate a redemption key without deleting it?
  phrasing_ops: 1
  slug: livelike-redemption-keys-by-code-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Registered Links API from LiveLike — 2 operation(s) for registered links.
  name: LiveLike Registered Links API
  phrasing_intents:
  - id: create-a-registered-link
    intent: Create a registered link
    question: How do I register a new link for tracking?
  - id: list-registered-links
    intent: List registered links
    question: Which registered links exist for my client?
  - id: delete-a-registered-link
    intent: Delete a registered link
    question: How do I remove a registered link I no longer need?
  phrasing_ops: 3
  slug: livelike-registered-links-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Reported Chat Room Messages API from LiveLike — 1 operation(s) for reported chat room messages.
  name: LiveLike Reported Chat Room Messages API
  phrasing_intents:
  - id: get-reported-chat-messages
    intent: List chat messages reported in a room
    question: Which messages have been reported in a chat room?
  phrasing_ops: 1
  slug: livelike-reported-chat-room-messages-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Resources API from LiveLike — 1 operation(s) for resources.
  name: LiveLike Resources API
  phrasing_intents:
  - id: get-list-of-resources
    intent: List resources
    question: What resources are available for engagement?
  phrasing_ops: 1
  slug: livelike-resources-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Reward Actions API from LiveLike — 1 operation(s) for reward actions.
  name: LiveLike Reward Actions API
  phrasing_intents:
  - id: list-reward-actions
    intent: List reward actions for an app
    question: What reward actions are set up for my application?
  - id: creating-reward-actions
    intent: Create a reward action
    question: How do I create a reward action for my experience?
  phrasing_ops: 2
  slug: livelike-reward-actions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Reward Items API from LiveLike — 2 operation(s) for reward items.
  name: LiveLike Reward Items API
  phrasing_intents:
  - id: list-reward-items
    intent: List reward items
    question: Which reward items are available to give out?
  - id: create-reward-item
    intent: Create a reward item
    question: How do I add a new reward item for a client?
  - id: create-reward-item-1
    intent: Get a reward item
    question: What are the details of one reward item?
  phrasing_ops: 3
  slug: livelike-reward-items-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Reward Multipliers API from LiveLike — 6 operation(s) for reward multipliers.
  name: LiveLike Reward Multipliers API
  phrasing_intents:
  - id: post_client-id-reward-multipliers
    intent: Create a reward multiplier
    question: How do I double rewards for certain users?
  - id: get_client-id-reward-multipliers
    intent: List reward multipliers
    question: Which reward multipliers are active for a client?
  - id: get_client-id-reward-multipliers-reward-multiplier-id
    intent: Get a reward multiplier
    question: What multiplier factor and reward items does a reward multiplier apply to?
  - id: patch_client-id-reward-multipliers-reward-multiplier-id
    intent: Update a reward multiplier
    question: Can I change the multiplier factor of an existing reward multiplier?
  - id: delete_client-id-reward-multipliers-reward-multiplier-id-1
    intent: Delete a reward multiplier
    question: How do I permanently remove a reward multiplier?
  - id: post_client-id-reward-multipliers-reward-multiplier-id-archive
    intent: Archive a reward multiplier
    question: Can I archive a reward multiplier without deleting it?
  - id: post_client-id-reward-multipliers-reward-multiplier-id-publish
    intent: Publish a reward multiplier
    question: How do I make an archived reward multiplier live again?
  - id: post_client-id-reward-multipliers-reward-multiplier-id-unarchive
    intent: Restore an archived reward multiplier
    question: Can I unarchive a reward multiplier that was archived?
  phrasing_ops: 8
  slug: livelike-reward-multipliers-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Reward Tables API from LiveLike — 6 operation(s) for reward tables.
  name: LiveLike Reward Tables API
  phrasing_intents:
  - id: list-reward-tables
    intent: List reward tables
    question: What reward tables exist for a client?
  - id: create-reward-table
    intent: Create a reward table
    question: How do I create a new reward table for a client?
  - id: get-reward-table
    intent: Get a reward table
    question: What entries are in a particular reward table?
  - id: delete-reward-table
    intent: Delete a reward table
    question: How do I delete a reward table I no longer use?
  - id: create-reward-table-entry
    intent: Add an entry to a reward table
    question: How do I add a new reward item to a reward table?
  - id: delete-reward-table-entry
    intent: Remove an entry from a reward table
    question: How do I take a reward item out of a reward table?
  - id: get-reward-table-entry
    intent: Get one entry in a reward table
    question: What reward amount and action does a specific entry in a reward table have?
  - id: link-a-reward-table-with-a-program
    intent: Link a reward table to a program
    question: How do I attach a reward table to a program?
  phrasing_ops: 9
  slug: livelike-reward-tables-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Reward Transactions API from LiveLike — 1 operation(s) for reward transactions.
  name: LiveLike Reward Transactions API
  phrasing_intents:
  - id: list-reward-transactions
    intent: List earned reward transactions
    question: Which reward transactions have been earned by a profile?
  phrasing_ops: 1
  slug: livelike-reward-transactions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Rich Posts API from LiveLike — 3 operation(s) for rich posts.
  name: LiveLike Rich Posts API
  phrasing_intents:
  - id: create-a-rich-post
    intent: Create a rich post
    question: How do I publish a rich post with HTML content?
  - id: list-rich-posts
    intent: List rich posts in a program
    question: Which rich posts exist in a given program?
  - id: get-a-rich-post
    intent: Get a rich post
    question: What content is in a specific rich post?
  - id: list-rich-posts-1
    intent: Edit a rich post
    question: Can I change the title of a rich post after it's published?
  - id: list-rich-posts-1-1
    intent: Delete a rich post
    question: How do I delete a published rich post?
  phrasing_ops: 5
  slug: livelike-rich-posts-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Role Assignments API from LiveLike — 2 operation(s) for role assignments.
  name: LiveLike Role Assignments API
  phrasing_intents:
  - id: create-role-assignments
    intent: Assign a role to a user
    question: How do I give a user a role on a resource?
  - id: get_new-endpoint
    intent: List role assignments
    question: Which users have a given role assigned to them?
  - id: delete-role-assignment
    intent: Revoke a role assignment
    question: How do I take a role away from a user?
  phrasing_ops: 3
  slug: livelike-role-assignments-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Role Grants API from LiveLike — 2 operation(s) for role grants.
  name: LiveLike Role Grants API
  phrasing_intents:
  - id: get_role-grants
    intent: List role grants for a client
    question: Which roles have been assigned to users on my client?
  - id: post_role-grants
    intent: Assign a role to a user
    question: How do I give a user a role in the engagement suite?
  - id: get_role-grants-1
    intent: Get a role grant
    question: What role and user does a specific role grant cover?
  - id: get_role-grants-2
    intent: Revoke a role grant
    question: How do I take a role away from a user?
  phrasing_ops: 4
  slug: livelike-role-grants-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Role Templates API from LiveLike — 1 operation(s) for role templates.
  name: LiveLike Role Templates API
  phrasing_intents:
  - id: get-role-templates
    intent: List role templates
    question: Which role templates are available for my engagement suite?
  phrasing_ops: 1
  slug: livelike-role-templates-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Roles API from LiveLike — 2 operation(s) for roles.
  name: LiveLike Roles API
  phrasing_intents:
  - id: create-roles
    intent: Create a role
    question: How do I create a new role with a key and name?
  - id: get-roles
    intent: List roles in an application
    question: Which roles exist in my application?
  - id: update-a-role
    intent: Add permissions to a role
    question: How do I add a permission to an existing role?
  - id: patch-update-a-role-copy
    intent: Replace a role's permissions
    question: How do I replace all permissions on a role with a new set?
  - id: delete-a-role
    intent: Delete a role
    question: How do I delete a role?
  phrasing_ops: 5
  slug: livelike-roles-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Schedule API from LiveLike — 1 operation(s) for schedule.
  name: LiveLike Schedule API
  phrasing_intents:
  - id: publish-widget
    intent: Schedule a widget to go live
    question: How do I publish a widget at a future time?
  phrasing_ops: 1
  slug: livelike-schedule-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Social Embeds API from LiveLike — 2 operation(s) for social embeds.
  name: LiveLike Social Embeds API
  phrasing_intents:
  - id: create-a-social-embed
    intent: Create a social media embed
    question: How do I post a social media embed of my program's content?
  - id: get-a-social-embed
    intent: Get a social embed
    question: How do I fetch a social embed I created?
  phrasing_ops: 2
  slug: livelike-social-embeds-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Sponsors API from LiveLike — 1 operation(s) for sponsors.
  name: LiveLike Sponsors API
  phrasing_intents:
  - id: list-program-sponsors
    intent: List sponsors of an application
    question: Which sponsors are backing my application?
  phrasing_ops: 1
  slug: livelike-sponsors-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Sticker Packs API from LiveLike — 4 operation(s) for sticker packs.
  name: LiveLike Sticker Packs API
  phrasing_intents:
  - id: get_{ProfileID}sticker-packs
    intent: List sticker packs for a profile
    question: Which sticker packs does a particular profile have?
  - id: post_{ProfileID}sticker-packs
    intent: Create a sticker pack for a profile
    question: How do I add a sticker pack to a chat profile?
  - id: delete_{ProfileID}sticker-packs{StickerPackID}
    intent: Delete a sticker pack from a profile
    question: How do I remove a sticker pack from a profile?
  - id: get_<profileID>sticker-packs
    intent: List sticker packs for a profile
    question: What sticker packs belong to a chat profile?
  - id: post_{id}
    intent: Create a sticker pack
    question: How do I create a sticker pack from a file?
  phrasing_ops: 5
  slug: livelike-sticker-packs-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Stickers API from LiveLike — 1 operation(s) for stickers.
  name: LiveLike Stickers API
  phrasing_intents:
  - id: create-a-sticker
    intent: Add a sticker to a sticker pack
    question: How do I add a new sticker to a sticker pack?
  phrasing_ops: 1
  slug: livelike-stickers-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Streak Milestones API from LiveLike — 2 operation(s) for streak milestones.
  name: LiveLike Streak Milestones API
  phrasing_intents:
  - id: post_client-id-streak-milestones
    intent: Create a streak milestone
    question: How do I reward users after a certain number of consecutive days?
  - id: get_client-id-streak-milestones
    intent: List a streak's milestone rewards
    question: Which rewards unlock at each milestone of a streak?
  - id: delete_client-id-streak-milestones-milestone-id
    intent: Delete a streak milestone
    question: How do I remove a milestone from a streak?
  - id: patch_client-id-streak-milestones-milestone-id
    intent: Rename or change a streak milestone
    question: How do I rename a milestone in a streak?
  phrasing_ops: 4
  slug: livelike-streak-milestones-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Streak Targets API from LiveLike — 2 operation(s) for streak targets.
  name: LiveLike Streak Targets API
  phrasing_intents:
  - id: post_client-id-streak-targets
    intent: Create a streak target
    question: How do I add a new streak target for a client?
  - id: get_client-id-streak-targets
    intent: List a client's streak targets
    question: What streak targets are set up for a client?
  - id: patch_client-id-streak-targets-streak-target-id
    intent: Rename a streak target
    question: How do I rename an existing streak target?
  - id: delete_client-id-streak-targets-streak-target-id
    intent: Delete a streak target
    question: How do I remove a streak target?
  phrasing_ops: 4
  slug: livelike-streak-targets-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Templates API from LiveLike — 2 operation(s) for templates.
  name: LiveLike Templates API
  phrasing_intents:
  - id: post_templates
    intent: Create a message template
    question: How do I create a new message template?
  - id: get_templates
    intent: List message templates
    question: Which message templates are available in my application?
  - id: get_templates-1
    intent: Get a message template
    question: How do I see the full object of a template?
  - id: get_templates-2
    intent: Update a message template
    question: How do I edit an existing template?
  - id: get_templates-3
    intent: Delete a message template
    question: How do I delete a template?
  phrasing_ops: 5
  slug: livelike-templates-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Text Ask API from LiveLike — 1 operation(s) for text ask.
  name: LiveLike Text Ask API
  phrasing_intents:
  - id: create-a-text-ask-widget
    intent: Ask the audience a question and collect replies
    question: How do I ask my audience a question and collect their replies?
  phrasing_ops: 1
  slug: livelike-text-ask-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Text Asks API from LiveLike — 1 operation(s) for text asks.
  name: LiveLike Text Asks API
  phrasing_intents:
  - id: get-a-text-ask-widget
    intent: Get a text ask widget
    question: How do I fetch the widget for a text ask?
  phrasing_ops: 1
  slug: livelike-text-asks-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Text Polls API from LiveLike — 2 operation(s) for text polls.
  name: LiveLike Text Polls API
  phrasing_intents:
  - id: create-text-poll
    intent: Create a text prediction poll
    question: How do I create a text-based prediction poll for a program?
  - id: get-a-text-poll
    intent: Get a text prediction poll
    question: How do I fetch a text poll by its ID?
  phrasing_ops: 2
  slug: livelike-text-polls-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Text Prediction API from LiveLike — 2 operation(s) for text prediction.
  name: LiveLike Text Prediction API
  phrasing_intents:
  - id: create-text-prediction
    intent: Create a text prediction
    question: How do I create a text prediction with several answer options?
  - id: get-text-prediction
    intent: Get a text prediction
    question: What are the options and votes for a text prediction?
  - id: update-text-prediction
    intent: Update a text prediction's options
    question: Can I change the answer options on a text prediction?
  phrasing_ops: 3
  slug: livelike-text-prediction-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Text Prediction Follow Ups API from LiveLike — 1 operation(s) for text prediction follow ups.
  name: LiveLike Text Prediction Follow Ups API
  phrasing_intents:
  - id: create-text-prediction-follow-up
    intent: Mark a prediction option as correct
    question: How do I mark the right answer on a text prediction?
  phrasing_ops: 1
  slug: livelike-text-prediction-follow-ups-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Text Prediction Options API from LiveLike — 2 operation(s) for text prediction options.
  name: LiveLike Text Prediction Options API
  phrasing_intents:
  - id: patch_image-number-prediction-options{option_id}-1
    intent: Update an image number prediction option
    question: How do I change the description of an image number prediction option?
  - id: update-text-prediction-option
    intent: Update a text prediction option
    question: How do I mark a text prediction option as correct?
  phrasing_ops: 2
  slug: livelike-text-prediction-options-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Text Quizzes API from LiveLike — 2 operation(s) for text quizzes.
  name: LiveLike Text Quizzes API
  phrasing_intents:
  - id: create-a-text-quiz
    intent: Create a text quiz
    question: How do I create a text quiz for a program?
  - id: get-a-text-quiz
    intent: Get a text quiz
    question: What are the choices of a text quiz?
  phrasing_ops: 2
  slug: livelike-text-quizzes-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Tier Benefits API from LiveLike — 2 operation(s) for tier benefits.
  name: LiveLike Tier Benefits API
  phrasing_intents:
  - id: create-tier-benefit
    intent: Create a tier benefit
    question: How do I add a new perk to a membership tier?
  - id: retrive-tier-benefit
    intent: Get a tier benefit
    question: What reward and image does a tier benefit have?
  - id: update-tier-benefit
    intent: Update a tier benefit
    question: Can I change the order or status of a tier benefit?
  - id: delete-tier-benefit
    intent: Delete a tier benefit
    question: How do I remove a perk from a membership tier?
  phrasing_ops: 4
  slug: livelike-tier-benefits-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Tier Groups API from LiveLike — 3 operation(s) for tier groups.
  name: LiveLike Tier Groups API
  phrasing_intents:
  - id: create-tier-group
    intent: Create a tier group
    question: How do I create a new tier group for my engagement suite?
  - id: update-tier-group
    intent: Update a tier group
    question: How do I rename or deactivate a tier group?
  - id: delete-a-tier-group
    intent: Delete a tier group
    question: How do I delete a tier group?
  - id: list-tier
    intent: List tiers in a tier group
    question: What tiers are in a tier group?
  phrasing_ops: 4
  slug: livelike-tier-groups-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: The Tier Transactions API from LiveLike — 1 operation(s) for tier transactions.
  name: LiveLike Tier Transactions API
  phrasing_intents:
  - id: list-tier-transactions
    intent: List tier transactions
    question: How do I see all tier transactions for a tier?
  phrasing_ops: 1
  slug: livelike-tier-transactions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Tiers API from LiveLike — 3 operation(s) for tiers.
  name: LiveLike Tiers API
  phrasing_intents:
  - id: create-tier
    intent: Create a tier in a tier group
    question: How do I create a tier under a tier group?
  - id: retrieve-a-tier
    intent: Get a tier
    question: What is the status and reward of a specific tier?
  - id: update-tier
    intent: Update a tier
    question: How do I change a tier's reward threshold?
  - id: delete-tier
    intent: Delete a tier
    question: How do I remove a tier from a tier group?
  - id: list-tier-benefits
    intent: List the benefits of a tier
    question: What benefits does a particular tier grant?
  phrasing_ops: 5
  slug: livelike-tiers-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Unblock By Profile Custom Id API from LiveLike — 1 operation(s) for unblock by profile custom id.
  name: LiveLike Unblock By Profile Custom Id API
  phrasing_intents:
  - id: delete_unblock-by-profile-custom-id-client-id-blocked-profile-custom-id
    intent: Unblock a blocked profile
    question: How do I unblock a profile I blocked by its custom ID?
  phrasing_ops: 1
  slug: livelike-unblock-by-profile-custom-id-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Unclaimed Widget Interactions API from LiveLike — 1 operation(s) for unclaimed widget interactions.
  name: LiveLike Unclaimed Widget Interactions API
  phrasing_intents:
  - id: get-unclaimed-widget-interactions
    intent: List widget interactions not claimed by anyone
    question: Which widget interactions on a profile have not been claimed yet?
  phrasing_ops: 1
  slug: livelike-unclaimed-widget-interactions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The User Quest Rewards API from LiveLike — 1 operation(s) for user quest rewards.
  name: LiveLike User Quest Rewards API
  phrasing_intents:
  - id: get-user-quest-rewards
    intent: Get a user's quest rewards
    question: Which rewards has a user claimed on a quest?
  phrasing_ops: 1
  slug: livelike-user-quest-rewards-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The User Quest Task Progress API from LiveLike — 1 operation(s) for user quest task progress.
  name: LiveLike User Quest Task Progress API
  phrasing_intents:
  - id: update-user-quest-task-progress
    intent: Update a user's quest task progress
    question: How do I mark a user's quest task as completed?
  phrasing_ops: 1
  slug: livelike-user-quest-task-progress-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The User Quests API from LiveLike — 5 operation(s) for user quests.
  name: LiveLike User Quests API
  phrasing_intents:
  - id: list-user-quests
    intent: List a user's quests
    question: Which quests has a player started?
  - id: create-user-quest
    intent: Start a quest for a player
    question: How do I start a new quest for a player?
  - id: delete-userquest
    intent: Delete a user quest
    question: Can I remove a user quest I started?
  - id: claim-user-quest-badges
    intent: Award badges for a completed quest
    question: How do I give a player the badges they earned on a quest?
  - id: claim-user-quest-rewards
    intent: Claim rewards on a user quest
    question: How do I claim the rewards on a user quest?
  - id: update-user-quest
    intent: Update a user quest
    question: Can I update the tasks on a user quest?
  phrasing_ops: 6
  slug: livelike-user-quests-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The User Reactions API from LiveLike — 2 operation(s) for user reactions.
  name: LiveLike User Reactions API
  phrasing_intents:
  - id: create-a-user-reaction
    intent: React to a chat message or post
    question: How do I record a user's reaction to a chat message?
  - id: list-user-reactions
    intent: List user reactions
    question: Which users reacted to a chat message or post?
  - id: delete-a-user-reaction
    intent: Delete a user reaction
    question: How do I remove a reaction a user posted?
  phrasing_ops: 3
  slug: livelike-user-reactions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The User Reactions Count API from LiveLike — 1 operation(s) for user reactions count.
  name: LiveLike User Reactions Count API
  phrasing_intents:
  - id: get-user-reaction-count-1
    intent: Count reactions on a target
    question: How many reactions has a given target received?
  phrasing_ops: 1
  slug: livelike-user-reactions-count-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The User Reward Multipliers API from LiveLike — 2 operation(s) for user reward multipliers.
  name: LiveLike User Reward Multipliers API
  phrasing_intents:
  - id: get_profile-id-user-reward-multipliers
    intent: List user reward multipliers
    question: Which user reward multipliers are set up for a profile?
  - id: post_profile-id-user-reward-multipliers-user-reward-multiplier-id-activate
    intent: Activate a user reward multiplier
    question: How do I turn on a user reward multiplier?
  phrasing_ops: 2
  slug: livelike-user-reward-multipliers-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The User Streak API from LiveLike — 1 operation(s) for user streak.
  name: LiveLike User Streak API
  phrasing_intents:
  - id: post_user-streak-user-streak-id-reset
    intent: Reset a user's streak
    question: How do I reset a user's streak back to zero?
  phrasing_ops: 1
  slug: livelike-user-streak-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The User Streak Milestones API from LiveLike — 1 operation(s) for user streak milestones.
  name: LiveLike User Streak Milestones API
  phrasing_intents:
  - id: get_profile-id-user-streak-milestones
    intent: Get a user's streak milestones
    question: Which milestones has a user reached on their streak?
  phrasing_ops: 1
  slug: livelike-user-streak-milestones-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The User Streaks API from LiveLike — 3 operation(s) for user streaks.
  name: LiveLike User Streaks API
  phrasing_intents:
  - id: post_user-streaks
    intent: Start a user streak
    question: How do I start a user streak for a profile?
  - id: patch_user-streaks-user-streak-id-progress
    intent: Log progress on a user streak
    question: How do I record the latest activity for a user's streak?
  - id: get_profile-id-user-streaks
    intent: List a user's streaks
    question: What streaks has a user completed or is still on?
  phrasing_ops: 3
  slug: livelike-user-streaks-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Video Alerts API from LiveLike — 2 operation(s) for video alerts.
  name: LiveLike Video Alerts API
  phrasing_intents:
  - id: create-a-video-alert
    intent: Send a video alert to viewers
    question: How do I push a video clip out to my viewers as an alert?
  - id: get-a-video-alert
    intent: Get a video alert
    question: What video and link does a video alert contain?
  - id: update-a-video-alert
    intent: Update a video alert
    question: Can I change the text or link on a video alert after sending it?
  - id: delete-a-video-alert
    intent: Delete a video alert
    question: How do I remove a video alert I sent out?
  phrasing_ops: 4
  slug: livelike-video-alerts-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Widget Interactions API from LiveLike — 2 operation(s) for widget interactions.
  name: LiveLike Widget Interactions API
  phrasing_intents:
  - id: create-poll-vote
    intent: Vote in an image poll
    question: How do I record a viewer's vote in an image poll?
  - id: get-widget-interactions
    intent: List widget interactions for a profile
    question: What votes has a viewer cast in polls on my profile?
  phrasing_ops: 2
  slug: livelike-widget-interactions-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Widget Messages API from LiveLike — 1 operation(s) for widget messages.
  name: LiveLike Widget Messages API
  phrasing_intents:
  - id: post_chat-room-id-widget-messages
    intent: Send a widget message to a chat room
    question: How do I send a text poll into a chat room?
  phrasing_ops: 1
  slug: livelike-widget-messages-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Widget Reports API from LiveLike — 2 operation(s) for widget reports.
  name: LiveLike Widget Reports API
  phrasing_intents:
  - id: report-a-widget
    intent: Report a widget
    question: How do I report a bad widget to moderation?
  - id: list-widget-reports
    intent: List reported widgets
    question: Which widgets have been reported in my program?
  - id: moderate-a-widget-report
    intent: Moderate a widget report
    question: How do I accept or dismiss a reported widget?
  phrasing_ops: 3
  slug: livelike-widget-reports-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Widgets API from LiveLike — 1 operation(s) for widgets.
  name: LiveLike Widgets API
  phrasing_intents:
  - id: get_client-id-widgets
    intent: List a client's widgets
    question: Which widgets are published for a client?
  phrasing_ops: 1
  slug: livelike-widgets-api
- baseURL: https://cf-blast.livelikecdn.com/api/v1/
  baseurl_source: declared
  description: The Wildmoka Video Alerts API from LiveLike — 2 operation(s) for wildmoka video alerts.
  name: LiveLike Wildmoka Video Alerts API
  phrasing_intents:
  - id: create-wildmoka-video-alerts
    intent: Create a Wildmoka video alert
    question: How do I show a video alert on my widget when a Wildmoka match starts?
  - id: get-wildmoka-video-alerts
    intent: Get a Wildmoka video alert
    question: What match and program does a Wildmoka video alert point to?
  - id: update-wildmoka-video-alerts
    intent: Update a Wildmoka video alert
    question: Can I change the widget title or timeout of an existing Wildmoka video alert?
  - id: delete-wildmoka-video-alerts
    intent: Delete a Wildmoka video alert
    question: How do I remove a Wildmoka video alert?
  phrasing_ops: 4
  slug: livelike-wildmoka-video-alerts-api
artifact_total: 146
asyncapis:
- description: ''
  name: Livelike Webhooks
  slug: livelike-webhooks
common:
- group: other
  href: https://artifacts.apis.io/livelike/capabilities/livelike-capability-edges.yml
  title: LiveLike Business Capability Map
  type: CapabilityMap
  url: capabilities/livelike-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/livelike/agentic-access/livelike-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/livelike-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/livelike/rules/livelike-rules.yml
  title: ''
  type: Spectral
  url: rules/livelike-rules.yml
- group: design
  href: https://artifacts.apis.io/livelike/json-ld/livelike-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/livelike-context.jsonld
- group: design
  href: https://artifacts.apis.io/livelike/vocabulary/livelike-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/livelike-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/livelike/conventions/livelike-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/livelike-conventions.yml
- group: design
  href: https://artifacts.apis.io/livelike/conformance/livelike-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livelike-conformance.yml
- group: other
  href: https://artifacts.apis.io/livelike/hosts/livelike-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livelike-hosts.yml
- group: other
  href: https://artifacts.apis.io/livelike/vendors/livelike-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livelike-vendors.yml
- group: auth
  href: https://artifacts.apis.io/livelike/scopes/livelike-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/livelike-scopes.yml
- group: auth
  href: https://artifacts.apis.io/livelike/security/livelike-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/livelike-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/livelike/security/livelike-trust-center.yml
  title: ''
  type: Compliance
  url: security/livelike-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/livelike/security/livelike-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livelike-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.livelike.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.livelike.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.livelike.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.livelike.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.livelike.com/docs/rest-api-getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.livelike.com/reference/authentication
- group: company
  title: ''
  type: Blog
  url: https://www.livelike.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.livelike.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.livelike.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/livelike
- group: start
  title: ''
  type: Login
  url: https://cf-blast.livelikecdn.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.livelike.com/changelog
- group: agent
  href: https://artifacts.apis.io/livelike/llms/livelike-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livelike-llms.txt
- group: build
  href: https://artifacts.apis.io/livelike/packages/livelike-packages.yml
  title: ''
  type: Packages
  url: packages/livelike-packages.yml
- group: build
  href: https://artifacts.apis.io/livelike/packages/livelike-packages.yml
  title: ''
  type: SDKs
  url: packages/livelike-packages.yml
- group: agent
  href: https://artifacts.apis.io/livelike/mcp/livelike-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/livelike-mcp.yml
- group: design
  href: https://artifacts.apis.io/livelike/asyncapi/livelike-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/livelike-webhooks.yml
- group: design
  href: https://artifacts.apis.io/livelike/conventions/livelike-conventions.yml
  title: ''
  type: Conventions
  url: conventions/livelike-conventions.yml
- group: design
  href: https://artifacts.apis.io/livelike/errors/livelike-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/livelike-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/livelike/authentication/livelike-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livelike-authentication.yml
- group: design
  href: https://artifacts.apis.io/livelike/lifecycle/livelike-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/livelike-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/livelike/changelog/livelike-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/livelike-changelog.yml
- group: agent
  href: https://artifacts.apis.io/livelike/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/livelike/privacy/livelike-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/livelike-privacy-policy.yml
created: '2026-07-17'
description: LiveLike is an AI-powered fan engagement platform used by sports teams, leagues, media companies, and venues to drive registration, retention, and monetization through interactive experiences. Its developer platform exposes a REST API, GraphQL, webhooks, and native SDKs (iOS, Android, Web, React Native) for building live interactive widgets (polls, quizzes, predictions, alerts), real-time chat and community features, gamification (leaderboards, badges, quests, streaks, rewards), user profiles, and analytics that can be synchronized to live and on-demand video. LiveLike also publishes an official Model Context Protocol (MCP) server so AI assistants can manage programs and widgets.
image: https://www.livelike.com/favicon.ico
json_schemas:
- name: CardMetadata
  property_count: 5
  slug: livelike-card-metadata
- name: CollectionItemsResponse
  property_count: 2
  slug: livelike-collection-items-response
- name: Collection
  property_count: 3
  slug: livelike-collection
- name: Dashboard
  property_count: 6
  slug: livelike-dashboard
- name: ExportJsonRow
  property_count: 0
  slug: livelike-export-json-row
- name: QueryRequestBody
  property_count: 1
  slug: livelike-query-request-body
jsonld:
- class_count: 13
  name: Livelike Context
  property_count: 22
  slug: livelike-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 24 tools listed.
  name: LiveLike MCP Server
  slug: livelike
modified: '2026-07-20'
name: LiveLike
nav: Providers
network: true
overview: 'LiveLike publishes 49 API contracts, indexed on the [APIs.io](https://apis.io/) network as 129 APIs, including Ab Test Quest API, Ab Test Quests API, Alerts API, and 126 more. Tagged areas include Company, Fan Engagement, Live Streaming, Interactive Video, and Chat.


  The LiveLike catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LiveLike''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, changelog, and 30 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: LiveLike API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 4
    warn: 2
  slug: livelike-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.93
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 54.1
    discoverability: 76.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 128
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/livelike/livelike-2026-07-25T225358.png
security:
- kind: authentication
  name: LiveLike Authentication
  slug: livelike-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: LiveLike Domain Security
  slug: livelike-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: LiveLike Trust Center
  slug: livelike-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Manage LiveLike programs
  slug: livelike-manage-programs
  url: https://artifacts.apis.io/livelike/skills/livelike-manage-programs.md
- name: Create and authenticate a user profile
  slug: livelike-onboard-profile
  url: https://artifacts.apis.io/livelike/skills/livelike-onboard-profile.md
- name: Publish an interactive poll widget to a program
  slug: livelike-publish-poll-widget
  url: https://artifacts.apis.io/livelike/skills/livelike-publish-poll-widget.md
slug: livelike
tags:
- Company
- Fan Engagement
- Live Streaming
- Interactive Video
- Chat
- Gamification
- Widgets
- Sports
- Media
website: https://www.livelike.com/
---
