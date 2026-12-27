---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Bulk export API for LeanKit / Planview AgilePlace reporting data — cards, card lane positions, blocked card history, comments, connections, lanes, tags, and user assignments — consumed from Excel, Pow
  name: Planview AgilePlace Advanced Reporting API
  slug: advanced-reporting-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The account API from LeanKit — 1 operation(s) for account.
  name: LeanKit Account API
  phrasing_intents:
  - id: accountGetMyAccount
    intent: Get my account settings
    question: What are my account settings?
  - id: accountUpdate
    intent: Update my account settings
    question: How do I change my account's title?
  phrasing_ops: 2
  slug: leankit-account-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The attachment API from LeanKit — 3 operation(s) for attachment.
  name: LeanKit Attachment API
  phrasing_intents:
  - id: attachmentCreate
    intent: Attach a file to a card
    question: How do I attach a file to a card?
  - id: attachmentList
    intent: List attachments on a card
    question: Which files are attached to a card?
  - id: attachmentDelete
    intent: Delete an attachment from a card
    question: How do I remove an attachment from a card?
  - id: attachmentGet
    intent: Download an attachment from a card
    question: How do I download a file attached to a card?
  phrasing_ops: 4
  slug: leankit-attachment-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The automation API from LeanKit — 5 operation(s) for automation.
  name: LeanKit Automation API
  phrasing_intents:
  - id: automationCreate
    intent: Create a card automation
    question: How do I add a new card automation to a board?
  - id: automationList
    intent: List card automations on a board
    question: What card automations are set up on my board?
  - id: automationInitiateBoardEvent
    intent: Trigger a board custom event
    question: Can I fire a custom event at the board level to run automations?
  - id: automationDelete
    intent: Delete a card automation
    question: How do I remove an automation rule from a board?
  - id: automationGet
    intent: Get a card automation
    question: How do I look up one automation rule by id?
  - id: automationUpdate
    intent: Update a card automation
    question: Can I change the conditions of an existing automation?
  - id: automationAuditList
    intent: List recent runs of an automation
    question: Did my automation run recently, and did it succeed?
  - id: automationInitiateCardEvent
    intent: Trigger a card custom event
    question: Can I fire a custom event on a single card to run automations?
  phrasing_ops: 8
  slug: leankit-automation-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The board API from LeanKit — 15 operation(s) for board.
  name: LeanKit Board API
  phrasing_intents:
  - id: boardCreate
    intent: Create a board
    question: How do I create a new Kanban board?
  - id: boardList
    intent: List all boards
    question: Which boards exist in my organization?
  - id: boardRemoveRolesBulk
    intent: Bulk remove board members
    question: Can I remove several users from a board at once?
  - id: boardUpdateRolesBulk
    intent: Bulk update board member roles
    question: Can I change many board members' roles at once?
  - id: boardDelete
    intent: Delete a board
    question: How do I delete a board I no longer use?
  - id: boardGet
    intent: Get a board's details
    question: What are the settings of a specific board?
  - id: boardUpdate
    intent: Update a board's settings
    question: Can I change a board's settings after creating it?
  - id: boardArchive
    intent: Archive a board
    question: How do I archive a board?
  phrasing_ops: 19
  slug: leankit-board-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The board-filter API from LeanKit — 2 operation(s) for board-filter.
  name: LeanKit Board Filter API
  phrasing_intents:
  - id: boardFilterCreate
    intent: Create a board filter
    question: How do I save a custom filter on a board?
  - id: boardFilterList
    intent: List a board's filters
    question: What filters are saved on my board?
  - id: boardFilterDelete
    intent: Delete a board filter
    question: How do I remove a saved filter from a board?
  - id: boardFilterGet
    intent: Get a board filter
    question: What does a particular saved filter on my board contain?
  - id: boardFilterUpdate
    intent: Update a board filter
    question: Can I change the criteria of a saved board filter?
  phrasing_ops: 5
  slug: leankit-board-filter-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The board-level API from LeanKit — 1 operation(s) for board-level.
  name: LeanKit Board Level API
  phrasing_intents:
  - id: boardLevelCreate
    intent: Create, update or delete board levels
    question: How do I add a new board level to a Kanban board?
  - id: boardLevelList
    intent: List board levels
    question: What board levels exist on my LeanKit boards?
  phrasing_ops: 2
  slug: leankit-board-level-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The board-template API from LeanKit — 2 operation(s) for board-template.
  name: LeanKit Board Template API
  phrasing_intents:
  - id: boardTemplateCreate
    intent: Create a board template from a board
    question: How do I save a Kanban board as a reusable template?
  - id: boardTemplateList
    intent: List board templates by category
    question: What board templates are available for creating Kanban boards?
  - id: boardTemplateDelete
    intent: Delete a board template
    question: How do I delete a board template I no longer use?
  - id: boardTemplateGet
    intent: Get a board template
    question: What lanes and settings does a particular board template have?
  phrasing_ops: 4
  slug: leankit-board-template-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The card API from LeanKit — 8 operation(s) for card.
  name: LeanKit Card API
  phrasing_intents:
  - id: cardCreate
    intent: Create a card
    question: How do I add a new card to a board?
  - id: cardDeleteMany
    intent: Delete several cards at once
    question: Can I remove many cards from a board in one request?
  - id: cardList
    intent: List cards on a board
    question: What cards are on my board?
  - id: cardAssignMembers
    intent: Assign users or teams to cards
    question: How do I assign a team to a card?
  - id: cardListCards
    intent: List cards matching a query
    question: Can I list cards with a POST body instead of query params?
  - id: cardMove
    intent: Move cards between lanes
    question: How do I move a card to another lane?
  - id: cardDelete
    intent: Delete a card
    question: How do I delete one card?
  - id: cardGet
    intent: Get a card's details
    question: What are the details of a specific card?
  phrasing_ops: 13
  slug: leankit-card-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The card-scoring API from LeanKit — 1 operation(s) for card-scoring.
  name: LeanKit Card Scoring API
  phrasing_intents:
  - id: cardScoringGetUsercardscoring
    intent: Get my card scoring state on a board
    question: How do I see which cards I've scored on a board?
  phrasing_ops: 1
  slug: leankit-card-scoring-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The card-type API from LeanKit — 2 operation(s) for card-type.
  name: LeanKit Card Type API
  phrasing_intents:
  - id: cardTypeCreate
    intent: Create a card type on a board
    question: How do I add a new card type to a board?
  - id: cardTypeList
    intent: List card types on a board
    question: What card types are defined on my LeanKit board?
  - id: cardTypeDelete
    intent: Delete a card type from a board
    question: How do I remove a card type from a board?
  - id: cardTypeGet
    intent: Get a card type on a board
    question: What are the details of one card type on a board?
  - id: cardTypeUpdate
    intent: Update a card type on a board
    question: How do I rename or reorder a card type?
  phrasing_ops: 5
  slug: leankit-card-type-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The comment API from LeanKit — 2 operation(s) for comment.
  name: LeanKit Comment API
  phrasing_intents:
  - id: commentCreate
    intent: Comment on a card
    question: How do I add a comment to a Kanban card?
  - id: commentList
    intent: List comments on a card
    question: What comments have been left on a Kanban card?
  - id: commentDelete
    intent: Delete a comment from a card
    question: How do I delete a comment from a Kanban card?
  - id: commentUpdate
    intent: Edit a comment on a card
    question: Can I edit a comment I already posted on a card?
  phrasing_ops: 4
  slug: leankit-comment-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The config API from LeanKit — 1 operation(s) for config.
  name: LeanKit Config API
  phrasing_intents:
  - id: scimGetServiceProviderConfigs
    intent: Get SCIM service provider configuration
    question: Which SCIM operations does AgilePlace support?
  phrasing_ops: 1
  slug: leankit-config-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The connections API from LeanKit — 8 operation(s) for connections.
  name: LeanKit Connections API
  phrasing_intents:
  - id: connectionsCreate
    intent: Connect cards as parent and child
    question: How do I link a parent card to a child card?
  - id: connectionsDeleteMany
    intent: Delete parent-child connections
    question: Can I remove several parent or child connections in one request?
  - id: connectionsChildBoards
    intent: List child board connections for a card
    question: Which child boards are connected to a parent card?
  - id: connectionsChildren
    intent: List child cards of a parent card
    question: What child cards belong to a parent card?
  - id: connectionsConnectMany
    intent: Connect a parent to child cards
    question: How do I link several child cards to one parent card?
  - id: connectionsParentBoards
    intent: List the parent boards a card connects to
    question: Which parent boards are connected to a given card?
  - id: connectionsParents
    intent: List the parent cards of a child
    question: What parent cards point to a given child card?
  - id: connectionsDeleteByBoard
    intent: Delete all connections to a child board
    question: Can I disconnect a card from every child card on one board?
  phrasing_ops: 9
  slug: leankit-connections-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The custom-field API from LeanKit — 1 operation(s) for custom-field.
  name: LeanKit Custom Field API
  phrasing_intents:
  - id: customFieldList
    intent: List a board's custom fields
    question: What custom fields are defined on my Kanban board?
  - id: customFieldUpdate
    intent: Add, update or remove custom fields on a board
    question: How do I add a new custom field to a board?
  phrasing_ops: 2
  slug: leankit-custom-field-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The custom-icon API from LeanKit — 2 operation(s) for custom-icon.
  name: LeanKit Custom Icon API
  phrasing_intents:
  - id: customIconCreate
    intent: Create a custom icon on a board
    question: How do I add a new custom icon to a board?
  - id: customIconList
    intent: List custom icons on a board
    question: What custom icons are defined on my LeanKit board?
  - id: customIconDelete
    intent: Delete a custom icon from a board
    question: How do I remove a custom icon from a board?
  - id: customIconGet
    intent: Get a custom icon on a board
    question: What are the details of one custom icon on a board?
  - id: customIconUpdate
    intent: Update a custom icon on a board
    question: Can I rename or edit a custom icon on a board?
  phrasing_ops: 5
  slug: leankit-custom-icon-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The dependencies API from LeanKit — 2 operation(s) for dependencies.
  name: LeanKit Dependencies API
  phrasing_intents:
  - id: dependenciesCreate
    intent: Create a card dependency
    question: How do I record that one card depends on another?
  - id: dependenciesDelete
    intent: Delete a card dependency
    question: How do I remove a dependency between cards?
  - id: dependenciesUpdate
    intent: Update a card dependency
    question: Can I change an existing card dependency?
  - id: dependenciesGetCard
    intent: List dependencies for a card
    question: Which cards does a given card depend on?
  phrasing_ops: 4
  slug: leankit-dependencies-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The lane API from LeanKit — 1 operation(s) for lane.
  name: LeanKit Lane API
  phrasing_intents:
  - id: laneUpdate
    intent: Update a lane
    question: How do I rename a lane on a board?
  phrasing_ops: 1
  slug: leankit-lane-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The planning-series API from LeanKit — 6 operation(s) for planning-series.
  name: LeanKit Planning Series API
  phrasing_intents:
  - id: planningSeriesCreateSeries
    intent: Create a planning series
    question: How do I create a new planning series?
  - id: planningSeriesListSeries
    intent: List planning series
    question: What planning series exist in my account?
  - id: planningSeriesDeleteSeries
    intent: Delete a planning series
    question: How do I delete a planning series?
  - id: planningSeriesGetSeries
    intent: Get a planning series
    question: What are the details of one planning series?
  - id: planningSeriesUpdateSeries
    intent: Update a planning series
    question: Can I rename or edit a planning series?
  - id: planningSeriesCreateIncrement
    intent: Create an increment in a series
    question: How do I add a new increment to a planning series?
  - id: planningSeriesListIncrement
    intent: List increments in a planning series
    question: What increments are in a planning series?
  - id: planningSeriesDeleteIncrement
    intent: Delete an increment from a series
    question: How do I delete an increment from a planning series?
  phrasing_ops: 12
  slug: leankit-planning-series-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The tags API from LeanKit — 2 operation(s) for tags.
  name: LeanKit Tags API
  phrasing_intents:
  - id: tagsDelete
    intent: Delete a tag from a board
    question: How do I remove a tag from a board?
  - id: tagsList
    intent: List tags on a board
    question: Which tags are used on my board and how many times each?
  - id: tagsUpdate
    intent: Rename or merge tags on a board
    question: Can I rename a tag on a board?
  phrasing_ops: 3
  slug: leankit-tags-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The team API from LeanKit — 5 operation(s) for team.
  name: LeanKit Team API
  phrasing_intents:
  - id: teamCreate
    intent: Create a team
    question: How do I create a new team?
  - id: teamList
    intent: List all teams in the organization
    question: Which teams exist in my LeanKit organization?
  - id: teamDelete
    intent: Delete a team and its data
    question: Can I permanently delete a team and everything in it?
  - id: teamGet
    intent: Get a team
    question: What are the details of one team?
  - id: teamUpdate
    intent: Update a team's title, description or enabled status
    question: Can I rename a team or change its description?
  - id: teamListBoards
    intent: List boards assigned to a team
    question: Which boards is a team assigned to?
  - id: teamAddSubteams
    intent: Add subteams to a team
    question: How do I make a team a subteam of another team?
  - id: teamListSubteams
    intent: List a team's direct subteams
    question: What subteams sit directly under a team?
  phrasing_ops: 12
  slug: leankit-team-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The token-auth API from LeanKit — 2 operation(s) for token-auth.
  name: LeanKit Token Auth API
  phrasing_intents:
  - id: tokenAuthCreate
    intent: Create an API authentication token
    question: How do I get an API token to call LeanKit from my app?
  - id: tokenAuthList
    intent: List my API authentication tokens
    question: Which API tokens have I created for LeanKit?
  - id: tokenAuthDelete
    intent: Delete an API authentication token
    question: How do I revoke an API token I no longer use?
  phrasing_ops: 3
  slug: leankit-token-auth-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The user API from LeanKit — 6 operation(s) for user.
  name: LeanKit User API
  phrasing_intents:
  - id: userCreate
    intent: Create a new user
    question: How do I add a new user to the organization?
  - id: userList
    intent: List users in the organization
    question: Who are the users in my LeanKit organization?
  - id: userGetMe
    intent: Get the requesting user's profile
    question: What profile data is available for the user making the request?
  - id: userUpdateMe
    intent: Update the requesting user's profile
    question: How do I change my own user profile?
  - id: userListMyRecentBoards
    intent: List my favorite and recently accessed boards
    question: Which of my favorite boards appear first in my recent boards list?
  - id: userListMyCards
    intent: List cards assigned to or subscribed by me
    question: Which cards are assigned to me or to which I'm subscribed?
  - id: userDelete
    intent: Delete a user
    question: How do I remove a user from the organization?
  - id: userGet
    intent: Get a user's profile
    question: What profile data is stored for a specific user?
  phrasing_ops: 10
  slug: leankit-user-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The user-invitation API from LeanKit — 2 operation(s) for user-invitation.
  name: LeanKit User Invitation API
  phrasing_intents:
  - id: userInvitationList
    intent: List open user invitations
    question: Who has been invited to my board but hasn't accepted yet?
  - id: userInvitationUpdate
    intent: Revoke a user invitation
    question: How do I cancel an invitation sent to someone who won't join?
  phrasing_ops: 2
  slug: leankit-user-invitation-api
- baseURL: https://myaccount.leankit.com/io
  baseurl_source: declared
  description: The users API from LeanKit — 2 operation(s) for users.
  name: LeanKit Users API
  phrasing_intents:
  - id: scimCreateUser
    intent: Create a user
    question: How do I provision a new user?
  - id: scimSearchUsers
    intent: List users
    question: How do I list all users in LeanKit?
  - id: scimDeleteUser
    intent: Delete a user
    question: How do I deactivate a user?
  - id: scimGetUser
    intent: Get a user
    question: How do I look up a single user?
  - id: scimPatchUser
    intent: Update a user
    question: How do I change just a user's email?
  - id: scimReplaceUser
    intent: Replace a user's profile
    question: How do I overwrite a user's profile with a full update?
  phrasing_ops: 6
  slug: leankit-users-api
artifact_total: 84
asyncapis:
- description: ''
  name: Leankit Automation Webhooks
  slug: leankit-automation-webhooks
collections:
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account API
  slug: postman-leankit-account-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account attachment API
  slug: postman-leankit-attachment-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account automation API
  slug: postman-leankit-automation-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account board API
  slug: postman-leankit-board-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account board-filter API
  slug: postman-leankit-board-filter-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account board-level API
  slug: postman-leankit-board-level-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account board-template API
  slug: postman-leankit-board-template-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account card API
  slug: postman-leankit-card-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account card-scoring API
  slug: postman-leankit-card-scoring-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account card-type API
  slug: postman-leankit-card-type-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account comment API
  slug: postman-leankit-comment-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account config API
  slug: postman-leankit-config-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account connections API
  slug: postman-leankit-connections-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account custom-field API
  slug: postman-leankit-custom-field-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account custom-icon API
  slug: postman-leankit-custom-icon-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account dependencies API
  slug: postman-leankit-dependencies-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account lane API
  slug: postman-leankit-lane-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account planning-series API
  slug: postman-leankit-planning-series-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account tags API
  slug: postman-leankit-tags-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account team API
  slug: postman-leankit-team-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account token-auth API
  slug: postman-leankit-token-auth-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account user API
  slug: postman-leankit-user-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account user-invitation API
  slug: postman-leankit-user-invitation-api
- collection_type: postman
  name: Planview AgilePlace API (LeanKit) v2 account users API
  slug: postman-leankit-users-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account API
  slug: open-leankit-account-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account attachment API
  slug: open-leankit-attachment-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account automation API
  slug: open-leankit-automation-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account board API
  slug: open-leankit-board-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account board-filter API
  slug: open-leankit-board-filter-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account board-level API
  slug: open-leankit-board-level-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account board-template API
  slug: open-leankit-board-template-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account card API
  slug: open-leankit-card-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account card-scoring API
  slug: open-leankit-card-scoring-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account card-type API
  slug: open-leankit-card-type-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account comment API
  slug: open-leankit-comment-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account config API
  slug: open-leankit-config-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account connections API
  slug: open-leankit-connections-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account custom-field API
  slug: open-leankit-custom-field-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account custom-icon API
  slug: open-leankit-custom-icon-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account dependencies API
  slug: open-leankit-dependencies-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account lane API
  slug: open-leankit-lane-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account planning-series API
  slug: open-leankit-planning-series-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account tags API
  slug: open-leankit-tags-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account team API
  slug: open-leankit-team-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account token-auth API
  slug: open-leankit-token-auth-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account user API
  slug: open-leankit-user-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account user-invitation API
  slug: open-leankit-user-invitation-api
- collection_type: open
  name: Planview AgilePlace API (LeanKit) v2 account users API
  slug: open-leankit-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/leankit/plans/leankit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leankit-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.planview.com/feed/
- group: other
  href: https://artifacts.apis.io/leankit/capabilities/leankit-capability-edges.yml
  title: LeanKit Business Capability Map
  type: CapabilityMap
  url: capabilities/leankit-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/leankit/overlays/leankit-agileplace-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leankit-agileplace-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/leankit/overview
- group: auth
  href: https://artifacts.apis.io/leankit/security/leankit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leankit-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.planview.com/products-solutions/products/agileplace/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://success.planview.com/Planview_AgilePlace/AgilePlace_API
- group: docs
  title: ''
  type: Documentation
  url: https://success.planview.com/Planview_AgilePlace
- group: docs
  title: ''
  type: APIReference
  url: https://success.planview.com/Planview_AgilePlace/AgilePlace_API/01_v2
- group: start
  title: ''
  type: GettingStarted
  url: https://success.planview.com/Planview_AgilePlace/Getting_Started
- group: operate
  title: ''
  type: Support
  url: https://success.planview.com/Planview_AgilePlace/Support
- group: company
  title: ''
  type: Blog
  url: https://blog.planview.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeanKit
- group: commercial
  title: ''
  type: Pricing
  url: https://www.planview.com/products-solutions/products/agileplace/agileplace-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.planview.com/products-solutions/products/agileplace/get-agileplace/
- group: start
  title: ''
  type: Login
  url: https://login.leankit.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planview.com/legal/legal-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planview.com/trust/privacy/statement/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.planview.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.planview.com/
- group: auth
  href: https://artifacts.apis.io/leankit/conformance/leankit-conformance.yml
  title: ''
  type: Compliance
  url: conformance/leankit-conformance.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.planview.com/products-solutions/products/agileplace/integrations/
- group: operate
  title: ''
  type: ChangeLog
  url: https://success.planview.com/Planview_AgilePlace/Product_Releases
- group: operate
  href: https://artifacts.apis.io/leankit/changelog/leankit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leankit-changelog.yml
- group: build
  href: https://artifacts.apis.io/leankit/packages/leankit-packages.yml
  title: ''
  type: Packages
  url: packages/leankit-packages.yml
- group: build
  href: https://artifacts.apis.io/leankit/packages/leankit-packages.yml
  title: ''
  type: SDKs
  url: packages/leankit-packages.yml
- group: agent
  href: https://artifacts.apis.io/leankit/well-known/leankit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leankit-well-known.yml
- group: agent
  href: https://artifacts.apis.io/leankit/mcp/leankit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/leankit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leankit/llms/leankit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leankit-llms.txt
- group: design
  href: https://artifacts.apis.io/leankit/conformance/leankit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leankit-conformance.yml
- group: design
  href: https://artifacts.apis.io/leankit/errors/leankit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leankit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leankit/lifecycle/leankit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leankit-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/leankit/lifecycle/leankit-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/leankit-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/leankit/authentication/leankit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leankit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leankit/security/leankit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leankit-domain-security.yml
- group: design
  href: https://artifacts.apis.io/leankit/conventions/leankit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leankit-conventions.yml
- group: operate
  href: https://artifacts.apis.io/leankit/conventions/leankit-conventions.yml
  title: ''
  type: RateLimits
  url: conventions/leankit-conventions.yml
- group: design
  href: https://artifacts.apis.io/leankit/asyncapi/leankit-automation-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leankit-automation-webhooks.yml
- group: design
  href: https://artifacts.apis.io/leankit/data-model/leankit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leankit-data-model.yml
- group: agent
  href: https://artifacts.apis.io/leankit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: LeanKit is the enterprise Kanban platform now shipped by Planview as Planview AgilePlace, used to visually track and manage the flow of work from strategy to delivery across boards, lanes, cards, taskboards, and connected parent/child hierarchies. LeanKit exposes a documented RESTful v2 API at https://<yourhostname>.leankit.com/io/ covering boards, cards, lanes, comments, attachments, card types, custom fields, custom icons, tags, teams, users, board filters, connections, dependencies, planning series and increments, and board automations, plus a SCIM 1.1 User Provisioning API and an Advanced Reporting export API. Authentication is Basic or Bearer API token, responses are JSON, list endpoints page with limit/offset, and every response carries X-RateLimit-* headers. LeanKit was acquired by Planview in 2017 and the product was renamed Planview AgilePlace; the leankit.com host remains the per-account API and application domain.
finops:
- has_sources: true
  method: derived
  name: LeanKit Finops
  primary_unit: ''
  service_category: ''
  slug: leankit-finops
  template: true
image: https://www.planview.com/wp-content/uploads/2023/06/planview-logo.svg
layout: provider
modified: '2026-10-06'
name: LeanKit
nav: Providers
network: true
overview: 'LeanKit publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Attachment API, Automation API, and 22 more. Tagged areas include Company, Kanban, Project Management, Agile, and Work Management.


  The LeanKit catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LeanKit''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: LeanKit Plans Pricing
  plan_count: 2
  slug: leankit-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: LeanKit API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 6
  slug: leankit-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.61
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 66.5
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 64.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/leankit/leankit-2026-07-25T224738.png
security:
- kind: authentication
  name: LeanKit Authentication
  slug: leankit-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: LeanKit Domain Security
  slug: leankit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LeanKit Trust Center
  slug: leankit-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
skill_count: 4
skills:
- name: leankit-create-and-place-card
  slug: leankit-create-and-place-card
  url: https://artifacts.apis.io/leankit/skills/leankit-create-and-place-card.md
- name: leankit-provision-users
  slug: leankit-provision-users
  url: https://artifacts.apis.io/leankit/skills/leankit-provision-users.md
- name: leankit-sync-external-work
  slug: leankit-sync-external-work
  url: https://artifacts.apis.io/leankit/skills/leankit-sync-external-work.md
- name: leankit-triage-blocked-work
  slug: leankit-triage-blocked-work
  url: https://artifacts.apis.io/leankit/skills/leankit-triage-blocked-work.md
slug: leankit
tags:
- Company
- Kanban
- Project Management
- Agile
- Work Management
- Collaboration
- Enterprise Software
- Workflow Automation
- Software-as-a-Service
- Project Portfolio Management
website: https://www.planview.com/products-solutions/products/agileplace/
---
