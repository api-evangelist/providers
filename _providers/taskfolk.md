---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Activity API from Taskfolk — 1 operation(s) for activity.
  name: Taskfolk Activity API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyActivity
    intent: List activity on an issue
    question: What has happened on a particular issue in my project?
  phrasing_ops: 1
  slug: taskfolk-activity-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Agents API from Taskfolk — 5 operation(s) for agents.
  name: Taskfolk Agents API
  phrasing_intents:
  - id: getV1WorkspacesBySlugAgents
    intent: List connected agents
    question: Which AI agents are connected to my workspace?
  - id: getV1WorkspacesBySlugAgentsById
    intent: Get an agent's profile
    question: What scopes and owner does a particular agent have?
  - id: getV1WorkspacesBySlugAgentSessions
    intent: List agent work sessions
    question: What agent sessions are running right now?
  - id: postV1WorkspacesBySlugAgentSessions
    intent: Start an agent session
    question: How do I kick off an agent to work on a ticket?
  - id: getV1WorkspacesBySlugAgentSessionsById
    intent: Get an agent session
    question: What is the current state of an agent session?
  - id: patchV1WorkspacesBySlugAgentSessionsById
    intent: Update an agent session
    question: How do I mark an agent session as needs_input or done?
  - id: postV1WorkspacesBySlugAgentSessionsByIdUsage
    intent: Report agent session token usage
    question: How do I report the tokens and cost an agent used in a session turn?
  phrasing_ops: 7
  slug: taskfolk-agents-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Attachments API from Taskfolk — 3 operation(s) for attachments.
  name: Taskfolk Attachments API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyAttachments
    intent: List an issue's attachments
    question: What files have been attached to a project issue?
  - id: postV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyAttachments
    intent: Start uploading a file to an issue
    question: How do I upload a file to a project issue?
  - id: postV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyAttachmentsCommit
    intent: Finalize an uploaded file on an issue
    question: How do I finish uploading a file after the R2 PUT?
  - id: deleteV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyAttachmentsById
    intent: Delete an attachment from an issue
    question: How do I remove a file from a project issue?
  phrasing_ops: 4
  slug: taskfolk-attachments-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Automations API from Taskfolk — 3 operation(s) for automations.
  name: Taskfolk Automations API
  phrasing_intents:
  - id: getV1WorkspacesBySlugAutomations
    intent: List automation rules
    question: Which automation rules are set up in my workspace?
  - id: postV1WorkspacesBySlugAutomations
    intent: Create an automation rule
    question: How do I set up a rule that runs a workflow on a new task?
  - id: getV1WorkspacesBySlugAutomationsById
    intent: Get an automation rule
    question: What trigger and actions does a specific automation have?
  - id: patchV1WorkspacesBySlugAutomationsById
    intent: Update or enable an automation
    question: How do I turn an automation on or off?
  - id: deleteV1WorkspacesBySlugAutomationsById
    intent: Delete an automation rule
    question: How do I remove an automation I no longer need?
  - id: getV1WorkspacesBySlugAutomationsByIdRuns
    intent: List an automation's run history
    question: Did my automation run successfully last time?
  phrasing_ops: 6
  slug: taskfolk-automations-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Chat API from Taskfolk — 9 operation(s) for chat.
  name: Taskfolk Chat API
  phrasing_intents:
  - id: getV1WorkspacesBySlugChatChannels
    intent: List chat channels
    question: Which chat channels can I see in my workspace?
  - id: postV1WorkspacesBySlugChatChannels
    intent: Create a chat channel
    question: How do I create a new public chat channel?
  - id: getV1WorkspacesBySlugChatChannelsByChannelId
    intent: Get a chat channel
    question: What are the details of one chat channel?
  - id: patchV1WorkspacesBySlugChatChannelsByChannelId
    intent: Rename, set topic or archive a channel
    question: How do I rename a chat channel?
  - id: getV1WorkspacesBySlugChatChannelsByChannelIdMembers
    intent: List members of a chat channel
    question: Who are the members of a chat channel?
  - id: postV1WorkspacesBySlugChatChannelsByChannelIdMembers
    intent: Add a member to a chat channel
    question: How do I add a teammate to a chat channel?
  - id: deleteV1WorkspacesBySlugChatChannelsByChannelIdMembersByUserId
    intent: Remove a member from a chat channel
    question: How do I remove someone from a chat channel?
  - id: getV1WorkspacesBySlugChatChannelsByChannelIdMessages
    intent: List messages in a chat channel
    question: What messages have been sent in a channel?
  phrasing_ops: 14
  slug: taskfolk-chat-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Comments API from Taskfolk — 3 operation(s) for comments.
  name: Taskfolk Comments API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyComments
    intent: List comments on an issue
    question: What comments have been left on a particular issue?
  - id: postV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyComments
    intent: Comment on an issue
    question: How do I leave a comment on a project issue?
  - id: postV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyCommentsBulk
    intent: Post many comments on one issue
    question: Can I post several comments on a single issue in one request?
  - id: patchV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyCommentsById
    intent: Edit a comment
    question: How do I edit an existing comment on an issue?
  - id: deleteV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyCommentsById
    intent: Delete a comment
    question: How do I delete a comment from an issue?
  phrasing_ops: 5
  slug: taskfolk-comments-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Custom fields API from Taskfolk — 4 operation(s) for custom fields.
  name: Taskfolk Custom fields API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyCustomFields
    intent: List custom-field values on an issue
    question: What custom field values are set on a particular issue?
  - id: putV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyCustomFieldsByFieldId
    intent: Set a custom-field value on an issue
    question: How do I set a custom field value on an issue?
  - id: deleteV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyCustomFieldsByFieldId
    intent: Clear a custom-field value on an issue
    question: How do I clear a custom field value from an issue?
  - id: getV1WorkspacesBySlugProjectsByKeyCustomFieldDefs
    intent: List custom-field definitions in a project
    question: Which custom fields exist in a project?
  - id: postV1WorkspacesBySlugProjectsByKeyCustomFieldDefs
    intent: Create a custom field
    question: How do I add a custom field to a project?
  - id: patchV1WorkspacesBySlugProjectsByKeyCustomFieldDefsById
    intent: Update a custom field definition
    question: How do I rename or change a custom field definition?
  - id: deleteV1WorkspacesBySlugProjectsByKeyCustomFieldDefsById
    intent: Delete a custom field definition
    question: How do I delete a custom field from a project?
  phrasing_ops: 7
  slug: taskfolk-custom-fields-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Developer API from Taskfolk — 10 operation(s) for developer.
  name: Taskfolk Developer API
  phrasing_intents:
  - id: getV1WorkspacesBySlugApiKeys
    intent: List API keys
    question: Which API keys exist in my workspace?
  - id: postV1WorkspacesBySlugApiKeys
    intent: Create an API key
    question: How do I generate a new API key for my workspace?
  - id: getV1WorkspacesBySlugApiKeysById
    intent: Get an API key
    question: What scopes and rate limit does a particular API key have?
  - id: patchV1WorkspacesBySlugApiKeysById
    intent: Update an API key's rate limit
    question: Can I raise the request limit on an existing API key?
  - id: deleteV1WorkspacesBySlugApiKeysById
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  - id: getV1WorkspacesBySlugApiKeysByIdUsage
    intent: View an API key's usage
    question: How many requests has a particular API key made each day?
  - id: getV1WorkspacesBySlugWebhooks
    intent: List webhooks
    question: Which webhooks are configured in my workspace?
  - id: postV1WorkspacesBySlugWebhooks
    intent: Create a webhook
    question: How do I set up a webhook to receive events from my workspace?
  phrasing_ops: 18
  slug: taskfolk-developer-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Docs API from Taskfolk — 9 operation(s) for docs.
  name: Taskfolk Docs API
  phrasing_intents:
  - id: getV1WorkspacesBySlugDocs
    intent: List docs in a workspace or project
    question: Which docs exist in my workspace?
  - id: postV1WorkspacesBySlugDocs
    intent: Create a doc
    question: How do I create a new doc in a workspace?
  - id: postV1WorkspacesBySlugDocsBulk
    intent: Create many docs at once
    question: Can I create several docs in one request?
  - id: getV1WorkspacesBySlugDocsById
    intent: Get a doc's details
    question: What is the current content of a doc?
  - id: patchV1WorkspacesBySlugDocsById
    intent: Update a doc
    question: Can I rename a doc or change its icon?
  - id: deleteV1WorkspacesBySlugDocsById
    intent: Archive a doc
    question: How do I archive a doc instead of deleting it?
  - id: getV1WorkspacesBySlugDocsByIdExport
    intent: Export a doc
    question: Can I export a doc as Markdown, HTML or PDF?
  - id: getV1WorkspacesBySlugDocsByIdComments
    intent: List a doc's comments
    question: Who has commented on a doc?
  phrasing_ops: 14
  slug: taskfolk-docs-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Forms API from Taskfolk — 5 operation(s) for forms.
  name: Taskfolk Forms API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyForms
    intent: List a project's forms
    question: What forms are set up in my project?
  - id: postV1WorkspacesBySlugProjectsByKeyForms
    intent: Create a form in a project
    question: How do I create a new form for a project?
  - id: getV1WorkspacesBySlugProjectsByKeyFormsById
    intent: Get a form with its fields
    question: What fields does a particular form have?
  - id: patchV1WorkspacesBySlugProjectsByKeyFormsById
    intent: Update a form's settings
    question: How do I change a form's title or priority?
  - id: deleteV1WorkspacesBySlugProjectsByKeyFormsById
    intent: Delete a form
    question: How do I delete a form from a project?
  - id: getV1WorkspacesBySlugProjectsByKeyFormsByIdFields
    intent: List a form's fields
    question: In what order are the fields of a form defined?
  - id: getV1WorkspacesBySlugProjectsByKeyFormsByIdSubmissions
    intent: List a form's submissions
    question: Who has submitted to a form and what did they submit?
  - id: getV1WorkspacesBySlugProjectsByKeyFormsByIdSubmissionsBySid
    intent: Get one form submission
    question: What did a specific person submit to a form?
  phrasing_ops: 8
  slug: taskfolk-forms-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Goals API from Taskfolk — 2 operation(s) for goals.
  name: Taskfolk Goals API
  phrasing_intents:
  - id: getV1WorkspacesBySlugGoals
    intent: List goals in a workspace
    question: Which goals are in my workspace?
  - id: postV1WorkspacesBySlugGoals
    intent: Create a goal
    question: How do I create a goal for a portfolio?
  - id: getV1WorkspacesBySlugGoalsByGoalId
    intent: Get a goal with its progress
    question: What is the current progress and status of a goal?
  - id: patchV1WorkspacesBySlugGoalsByGoalId
    intent: Update a goal
    question: Can I change the owner or due date of an existing goal?
  - id: deleteV1WorkspacesBySlugGoalsByGoalId
    intent: Delete a goal (soft)
    question: How do I delete a goal without losing its children?
  phrasing_ops: 5
  slug: taskfolk-goals-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Issues API from Taskfolk — 8 operation(s) for issues.
  name: Taskfolk Issues API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyIssues
    intent: List issues in a project
    question: How do I list all bugs in a project?
  - id: postV1WorkspacesBySlugProjectsByKeyIssues
    intent: Create an issue
    question: How do I create a bug or feature request in a project?
  - id: getV1WorkspacesBySlugProjectsByKeyIssuesByIssueKey
    intent: Get an issue
    question: What are the details of one issue?
  - id: patchV1WorkspacesBySlugProjectsByKeyIssuesByIssueKey
    intent: Update an issue
    question: How do I change an issue's assignee or status?
  - id: deleteV1WorkspacesBySlugProjectsByKeyIssuesByIssueKey
    intent: Archive an issue
    question: How do I archive an issue instead of deleting it?
  - id: postV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyRestore
    intent: Restore an archived issue
    question: How do I bring back an issue I archived?
  - id: postV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyTransition
    intent: Move an issue to a status
    question: How do I move an issue to a different status on the board?
  - id: postV1WorkspacesBySlugProjectsByKeyIssuesBulk
    intent: Create many issues at once
    question: Can I create up to 50 issues in one request?
  phrasing_ops: 12
  slug: taskfolk-issues-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Key results API from Taskfolk — 2 operation(s) for key results.
  name: Taskfolk Key results API
  phrasing_intents:
  - id: getV1WorkspacesBySlugGoalsByGoalIdKeyResults
    intent: List a goal's key results
    question: What key results feed into a goal?
  - id: postV1WorkspacesBySlugGoalsByGoalIdKeyResults
    intent: Create a key result
    question: How do I add a new key result to a goal?
  - id: patchV1WorkspacesBySlugGoalsByGoalIdKeyResultsByKeyResultId
    intent: Update a key result
    question: How do I change a key result's target value?
  - id: deleteV1WorkspacesBySlugGoalsByGoalIdKeyResultsByKeyResultId
    intent: Delete a key result
    question: Can I delete a key result from a goal?
  phrasing_ops: 4
  slug: taskfolk-key-results-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Labels API from Taskfolk — 2 operation(s) for labels.
  name: Taskfolk Labels API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyLabels
    intent: List a project's labels
    question: What labels are defined in my project?
  - id: postV1WorkspacesBySlugProjectsByKeyLabels
    intent: Create a label
    question: How do I add a new label to a project?
  - id: patchV1WorkspacesBySlugProjectsByKeyLabelsById
    intent: Update a label
    question: Can I rename an existing label?
  - id: deleteV1WorkspacesBySlugProjectsByKeyLabelsById
    intent: Delete a label
    question: How do I remove a label from a project?
  phrasing_ops: 4
  slug: taskfolk-labels-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Members API from Taskfolk — 4 operation(s) for members.
  name: Taskfolk Members API
  phrasing_intents:
  - id: getV1WorkspacesBySlugMembers
    intent: List workspace members
    question: Who are the members of my workspace?
  - id: patchV1WorkspacesBySlugMembersByUserId
    intent: Change a member's role
    question: Can I change a member's role in my workspace?
  - id: deleteV1WorkspacesBySlugMembersByUserId
    intent: Remove a member from a workspace
    question: How do I remove someone from my workspace?
  - id: getV1WorkspacesBySlugInvites
    intent: List pending workspace invites
    question: Which invites are still pending in my workspace?
  - id: postV1WorkspacesBySlugInvites
    intent: Invite someone to a workspace
    question: How do I invite a teammate to my workspace?
  - id: deleteV1WorkspacesBySlugInvitesById
    intent: Revoke a pending invite
    question: How do I cancel an invite I sent by mistake?
  phrasing_ops: 6
  slug: taskfolk-members-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Meta API from Taskfolk — 1 operation(s) for meta.
  name: Taskfolk Meta API
  phrasing_intents:
  - id: getV1Me
    intent: Check which workspace my API key belongs to
    question: Which workspace does my current API key belong to?
  phrasing_ops: 1
  slug: taskfolk-meta-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Milestones API from Taskfolk — 2 operation(s) for milestones.
  name: Taskfolk Milestones API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyMilestones
    intent: List a project's milestones
    question: What milestones are set up on a project?
  - id: postV1WorkspacesBySlugProjectsByKeyMilestones
    intent: Create a milestone on a project
    question: How do I add a new milestone to a project?
  - id: getV1WorkspacesBySlugProjectsByKeyMilestonesById
    intent: Get a milestone's details
    question: When is a specific milestone due?
  - id: patchV1WorkspacesBySlugProjectsByKeyMilestonesById
    intent: Update a milestone
    question: Can I change a milestone's due date?
  - id: deleteV1WorkspacesBySlugProjectsByKeyMilestonesById
    intent: Delete a milestone (soft)
    question: How do I remove a milestone from a project?
  phrasing_ops: 5
  slug: taskfolk-milestones-api
- baseURL: https://taskfolk.ai
  baseurl_source: contract
  description: The Mpp API from Taskfolk — 4 operation(s) for mpp.
  name: Taskfolk Mpp API
  phrasing_intents:
  - id: buyCreditsSmall
    intent: Buy the small credit pack (2,000 credits)
    question: How do I buy 2,000 AI credits for my workspace?
  - id: buyCreditsMedium
    intent: Buy the medium credit pack (5,500 credits)
    question: Can I get a 9% discount on a 5,500-credit pack?
  - id: buyCreditsLarge
    intent: Buy the large credit pack (12,000 credits)
    question: What's in the large credit pack, and what bulk discount do I get?
  - id: buyCreditsCustom
    intent: Buy a custom number of AI credits
    question: How do I buy exactly 10,000 AI credits at list price?
  phrasing_ops: 4
  slug: taskfolk-mpp-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Notifications API from Taskfolk — 3 operation(s) for notifications.
  name: Taskfolk Notifications API
  phrasing_intents:
  - id: getV1WorkspacesBySlugNotifications
    intent: List my notifications
    question: What notifications has my workspace sent me?
  - id: patchV1WorkspacesBySlugNotificationsById
    intent: Mark a notification read
    question: How do I mark a single notification as read?
  - id: postV1WorkspacesBySlugNotificationsMarkAllRead
    intent: Mark all notifications read
    question: How do I clear all my unread notifications at once?
  phrasing_ops: 3
  slug: taskfolk-notifications-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Portfolios API from Taskfolk — 4 operation(s) for portfolios.
  name: Taskfolk Portfolios API
  phrasing_intents:
  - id: getV1WorkspacesBySlugPortfolios
    intent: List a workspace's portfolios
    question: Which portfolios exist in my workspace?
  - id: postV1WorkspacesBySlugPortfolios
    intent: Create a portfolio
    question: How do I create a new portfolio for a workspace?
  - id: getV1WorkspacesBySlugPortfoliosByPortfolioId
    intent: Get a portfolio
    question: What are the details of one portfolio?
  - id: patchV1WorkspacesBySlugPortfoliosByPortfolioId
    intent: Update a portfolio
    question: Can I rename a portfolio or change its lead?
  - id: deleteV1WorkspacesBySlugPortfoliosByPortfolioId
    intent: Delete a portfolio
    question: How do I delete a portfolio?
  - id: getV1WorkspacesBySlugPortfoliosByPortfolioIdProjects
    intent: List projects in a portfolio
    question: Which projects belong to a particular portfolio?
  - id: postV1WorkspacesBySlugPortfoliosByPortfolioIdProjects
    intent: Add a project to a portfolio
    question: How do I add a project to a portfolio?
  - id: deleteV1WorkspacesBySlugPortfoliosByPortfolioIdProjectsByProjectId
    intent: Remove a project from a portfolio
    question: How do I take a project out of a portfolio?
  phrasing_ops: 8
  slug: taskfolk-portfolios-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Projects API from Taskfolk — 5 operation(s) for projects.
  name: Taskfolk Projects API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjects
    intent: List projects in a workspace
    question: Which projects exist in my workspace?
  - id: postV1WorkspacesBySlugProjects
    intent: Create a project
    question: How do I create a new project?
  - id: getV1WorkspacesBySlugProjectsByKey
    intent: Get a project
    question: What are the details of one project?
  - id: patchV1WorkspacesBySlugProjectsByKey
    intent: Update a project
    question: Can I rename a project?
  - id: deleteV1WorkspacesBySlugProjectsByKey
    intent: Archive a project
    question: How do I archive a project?
  - id: postV1WorkspacesBySlugProjectsByKeyRestore
    intent: Restore an archived project
    question: How do I bring back an archived project?
  - id: getV1WorkspacesBySlugProjectsByKeyMembers
    intent: List a project's members
    question: Who has access to a project?
  - id: postV1WorkspacesBySlugProjectsByKeyMembers
    intent: Add or update a project member
    question: How do I give a user access to a project?
  phrasing_ops: 9
  slug: taskfolk-projects-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Releases API from Taskfolk — 2 operation(s) for releases.
  name: Taskfolk Releases API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyReleases
    intent: List a project's releases
    question: What releases have been cut for a project?
  - id: postV1WorkspacesBySlugProjectsByKeyReleases
    intent: Create a release
    question: How do I cut a new release for a project?
  - id: getV1WorkspacesBySlugProjectsByKeyReleasesById
    intent: Get a release
    question: What version and status does a specific release have?
  - id: patchV1WorkspacesBySlugProjectsByKeyReleasesById
    intent: Update a release
    question: How do I mark a release as released?
  - id: deleteV1WorkspacesBySlugProjectsByKeyReleasesById
    intent: Delete a release
    question: How do I delete a release without deleting its issues?
  phrasing_ops: 5
  slug: taskfolk-releases-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Reports API from Taskfolk — 1 operation(s) for reports.
  name: Taskfolk Reports API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyReportsByReport
    intent: Get a project report
    question: How do I get a project's velocity or burndown chart?
  phrasing_ops: 1
  slug: taskfolk-reports-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Saved views API from Taskfolk — 2 operation(s) for saved views.
  name: Taskfolk Saved views API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeySavedViews
    intent: List a project's saved views
    question: Which saved views exist in my project?
  - id: postV1WorkspacesBySlugProjectsByKeySavedViews
    intent: Create a saved view
    question: How do I save a filtered task list as a view?
  - id: patchV1WorkspacesBySlugProjectsByKeySavedViewsById
    intent: Update a saved view
    question: Can I rename a saved view?
  - id: deleteV1WorkspacesBySlugProjectsByKeySavedViewsById
    intent: Delete a saved view
    question: How do I remove a saved view I no longer use?
  phrasing_ops: 4
  slug: taskfolk-saved-views-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Search API from Taskfolk — 1 operation(s) for search.
  name: Taskfolk Search API
  phrasing_intents:
  - id: getV1WorkspacesBySlugSearch
    intent: Search issues and docs in a workspace
    question: How do I search issues and documentation in my workspace?
  phrasing_ops: 1
  slug: taskfolk-search-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Sprints API from Taskfolk — 2 operation(s) for sprints.
  name: Taskfolk Sprints API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeySprints
    intent: List sprints in a project
    question: What sprints have been run in a project?
  - id: postV1WorkspacesBySlugProjectsByKeySprints
    intent: Create a sprint
    question: How do I create a sprint in a project?
  - id: getV1WorkspacesBySlugProjectsByKeySprintsById
    intent: Get a sprint
    question: What are the dates and goal of a sprint?
  - id: patchV1WorkspacesBySlugProjectsByKeySprintsById
    intent: Update a sprint
    question: How do I rename a sprint or change its dates?
  - id: deleteV1WorkspacesBySlugProjectsByKeySprintsById
    intent: Delete a sprint
    question: Can I delete a sprint?
  phrasing_ops: 5
  slug: taskfolk-sprints-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Statuses API from Taskfolk — 2 operation(s) for statuses.
  name: Taskfolk Statuses API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyStatuses
    intent: List a project's board statuses
    question: What status columns exist on my project board?
  - id: postV1WorkspacesBySlugProjectsByKeyStatuses
    intent: Add a board status column
    question: How do I add a new column to my Kanban board?
  - id: patchV1WorkspacesBySlugProjectsByKeyStatusesById
    intent: Rename or recategorize a board status
    question: Can I change the color of an existing board status column?
  - id: deleteV1WorkspacesBySlugProjectsByKeyStatusesById
    intent: Delete a board status column
    question: Can I remove a status column from my board?
  phrasing_ops: 4
  slug: taskfolk-statuses-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Time API from Taskfolk — 1 operation(s) for time.
  name: Taskfolk Time API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyTime
    intent: Get time spent on an issue
    question: How many minutes have been logged on a Jira issue in Taskfolk?
  - id: patchV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyTime
    intent: Update time tracking on an issue
    question: How do I log time against a Jira issue?
  phrasing_ops: 2
  slug: taskfolk-time-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Watchers API from Taskfolk — 2 operation(s) for watchers.
  name: Taskfolk Watchers API
  phrasing_intents:
  - id: getV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyWatchers
    intent: List who watches an issue
    question: Who is watching a particular issue in my project?
  - id: postV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyWatchers
    intent: Start watching an issue
    question: How do I start watching an issue so I get notified of changes?
  - id: deleteV1WorkspacesBySlugProjectsByKeyIssuesByIssueKeyWatchersByUserId
    intent: Stop watching an issue
    question: How do I stop watching a task I'm no longer interested in?
  phrasing_ops: 3
  slug: taskfolk-watchers-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Workflows API from Taskfolk — 8 operation(s) for workflows.
  name: Taskfolk Workflows API
  phrasing_intents:
  - id: getV1WorkspacesBySlugWorkflows
    intent: List workflows in a workspace
    question: Which workflows are defined in my workspace?
  - id: postV1WorkspacesBySlugWorkflows
    intent: Create a workflow draft
    question: How do I create a new workflow draft?
  - id: getV1WorkspacesBySlugWorkflowsById
    intent: Get a workflow with its nodes and edges
    question: What nodes and edges make up a workflow?
  - id: patchV1WorkspacesBySlugWorkflowsById
    intent: Rename, redescribe or enable/disable a workflow
    question: Can I rename a workflow?
  - id: deleteV1WorkspacesBySlugWorkflowsById
    intent: Soft-delete a workflow
    question: How do I delete a workflow?
  - id: putV1WorkspacesBySlugWorkflowsByIdGraph
    intent: Replace a workflow's nodes and edges
    question: Can I replace a workflow's graph atomically?
  - id: getV1WorkspacesBySlugWorkflowsByIdRuns
    intent: List a workflow's runs
    question: What runs have been run against a workflow?
  - id: getV1WorkspacesBySlugWorkflowRunsById
    intent: Get a workflow run's stage states
    question: Which stages are in progress on a workflow run?
  phrasing_ops: 12
  slug: taskfolk-workflows-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Workspace views API from Taskfolk — 2 operation(s) for workspace views.
  name: Taskfolk Workspace views API
  phrasing_intents:
  - id: getV1WorkspacesBySlugViews
    intent: List workspace views
    question: Which views are shared across my projects?
  - id: postV1WorkspacesBySlugViews
    intent: Create a workspace view
    question: How do I save a filtered list of tasks as a view?
  - id: getV1WorkspacesBySlugViewsById
    intent: Get a workspace view
    question: What filter does a particular view use?
  - id: patchV1WorkspacesBySlugViewsById
    intent: Update a workspace view
    question: Can I rename a view or change its filter?
  - id: deleteV1WorkspacesBySlugViewsById
    intent: Delete a workspace view
    question: How do I remove a view I no longer use?
  phrasing_ops: 5
  slug: taskfolk-workspace-views-api
- baseURL: https://taskfolk.ai/api
  baseurl_source: declared
  description: The Workspaces API from Taskfolk — 3 operation(s) for workspaces.
  name: Taskfolk Workspaces API
  phrasing_intents:
  - id: getV1Workspaces
    intent: List workspaces I can access
    question: Which workspaces does my API key have access to?
  - id: getV1WorkspacesBySlug
    intent: Get a workspace's details
    question: What are the details of a workspace?
  - id: patchV1WorkspacesBySlug
    intent: Rename a workspace
    question: How do I rename a workspace?
  - id: getV1WorkspacesBySlugUsage
    intent: Check a workspace's usage
    question: How much storage and AI credit is my workspace using?
  phrasing_ops: 4
  slug: taskfolk-workspaces-api
artifact_total: 46
asyncapis:
- description: ''
  name: Taskfolk Webhooks
  slug: taskfolk-webhooks
common:
- group: other
  href: https://artifacts.apis.io/taskfolk/capabilities/taskfolk-capability-edges.yml
  title: Taskfolk Business Capability Map
  type: CapabilityMap
  url: capabilities/taskfolk-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://taskfolk.ai/api/mcp/v1
- group: agent
  href: https://artifacts.apis.io/taskfolk/mcp/taskfolk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taskfolk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/taskfolk/security/taskfolk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskfolk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/taskfolk/authentication/taskfolk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskfolk-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://taskfolk.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://taskfolk.ai/developer
- group: docs
  title: ''
  type: Documentation
  url: https://taskfolk.ai/developer
- group: docs
  title: ''
  type: APIReference
  url: https://taskfolk.ai/api/v1/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://taskfolk.ai/api/skill/taskfolk-product.skill.md
- group: operate
  title: ''
  type: Support
  url: https://taskfolk.ai/support
- group: company
  title: ''
  type: Blog
  url: https://taskfolk.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taskfolk
- group: operate
  title: ''
  type: Roadmap
  url: https://taskfolk.ai/feedback
- group: commercial
  title: ''
  type: Pricing
  url: https://taskfolk.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://taskfolk.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskfolk.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taskfolk.ai/legal/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://taskfolk.ai/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://taskfolk.ai/changelog
- group: operate
  href: https://artifacts.apis.io/taskfolk/changelog/taskfolk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taskfolk-changelog.yml
- group: agent
  href: https://artifacts.apis.io/taskfolk/llms/taskfolk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskfolk-llms.txt
- group: agent
  href: https://artifacts.apis.io/taskfolk/well-known/taskfolk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskfolk-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://taskfolk.ai/.well-known/api-catalog
- group: other
  href: https://artifacts.apis.io/taskfolk/a2a/taskfolk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/taskfolk-a2a.yml
- group: auth
  href: https://artifacts.apis.io/taskfolk/scopes/taskfolk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/taskfolk-scopes.yml
- group: design
  href: https://artifacts.apis.io/taskfolk/conventions/taskfolk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taskfolk-conventions.yml
- group: design
  href: https://artifacts.apis.io/taskfolk/conventions/taskfolk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/taskfolk-conventions.yml
- group: design
  href: https://artifacts.apis.io/taskfolk/errors/taskfolk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taskfolk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taskfolk/lifecycle/taskfolk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taskfolk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/taskfolk/conformance/taskfolk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taskfolk-conformance.yml
- group: design
  href: https://artifacts.apis.io/taskfolk/data-model/taskfolk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taskfolk-data-model.yml
- group: build
  href: https://artifacts.apis.io/taskfolk/packages/taskfolk-packages.yml
  title: ''
  type: Packages
  url: packages/taskfolk-packages.yml
- group: design
  href: https://artifacts.apis.io/taskfolk/asyncapi/taskfolk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/taskfolk-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/taskfolk/rate-limits/taskfolk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taskfolk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taskfolk/plans/taskfolk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taskfolk-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/taskfolk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/taskfolk/overlays/taskfolk-product-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/taskfolk-product-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/taskfolk/overlays/taskfolk-agent-commerce-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/taskfolk-agent-commerce-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/taskfolk/terms/taskfolk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/taskfolk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/taskfolk/privacy/taskfolk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taskfolk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taskfolk/compliance/taskfolk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taskfolk-compliance.yml
- group: other
  href: https://artifacts.apis.io/taskfolk/eligibility/taskfolk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/taskfolk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/taskfolk/ai-preferences/taskfolk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/taskfolk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/taskfolk/data-license/taskfolk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/taskfolk-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://taskfolk.ai/.well-known/agent-skills/index.json
created: '2026-08-20'
description: 'Taskfolk is a project-management and issue-tracking platform built for teams and their AI agents working side by side, operated by UTTER L.L.C-FZ of Dubai, UAE. Workspaces contain projects; projects contain issues moved across board, backlog, list, calendar and timeline views, with sprints, milestones, releases, portfolios, OKR goals, docs, chat, time tracking, custom fields, automations, visual workflows and public intake forms. Every human action has a programmatic twin: a public OpenAPI 3.1 REST API of 187 operations, a first-party hosted MCP server generated one-to-one from the same OpenAPI registry, installable agent skills served as live markdown endpoints, signed webhooks, and an OAuth 2.0 authorization server with 47 scopes, PKCE and anonymous dynamic client registration. AI agents join as named workspace members that are assignable like people and are never billed as seats. Taskfolk also publishes an RFC 9727 API catalog enumerating six agent surfaces including four
  machine-payment protocols (MPP, ACP, UCP and x402) for buying AI credits without a human in the loop.'
finops:
- has_sources: true
  method: derived
  name: Taskfolk Finops
  primary_unit: builder
  service_category: ''
  slug: taskfolk-finops
  template: false
image: https://taskfolk.ai/images/brand/taskfolk-icon.png
layout: provider
mcp_servers:
- description: ''
  name: Taskfolk MCP Server
  slug: v1
modified: '2026-08-20'
name: Taskfolk
nav: Providers
network: true
overview: 'Taskfolk publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Activity API, Agents API, Attachments API, and 29 more. Tagged areas include Project Management, Issue Tracking, Task Management, Productivity, and Collaboration.


  The Taskfolk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Taskfolk''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Taskfolk Plans Pricing
  plan_count: 3
  slug: taskfolk-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Taskfolk Rate Limits
  slug: taskfolk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Taskfolk API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 12
  slug: taskfolk-rules
scopes:
- name: Taskfolk Scopes
  scope_count: 47
  slug: taskfolk-scopes
  summary_line: 47 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.62
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/taskfolk/taskfolk-2026-09-02T162549.png
security:
- kind: authentication
  name: Taskfolk Authentication
  slug: taskfolk-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Taskfolk Domain Security
  slug: taskfolk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: taskfolk-agent-session-lifecycle
  slug: taskfolk-agent-session-lifecycle
  url: https://artifacts.apis.io/taskfolk/skills/taskfolk-agent-session-lifecycle.md
- name: taskfolk-product
  slug: taskfolk-product.skill
  url: https://artifacts.apis.io/taskfolk/skills/taskfolk-product.skill.md
- name: taskfolk-safe-writes-and-restore
  slug: taskfolk-safe-writes-and-restore
  url: https://artifacts.apis.io/taskfolk/skills/taskfolk-safe-writes-and-restore.md
- name: taskfolk-triage-and-plan
  slug: taskfolk-triage-and-plan
  url: https://artifacts.apis.io/taskfolk/skills/taskfolk-triage-and-plan.md
- name: taskfolk-webhook-consumer
  slug: taskfolk-webhook-consumer
  url: https://artifacts.apis.io/taskfolk/skills/taskfolk-webhook-consumer.md
slug: taskfolk
tags:
- Project Management
- Issue Tracking
- Task Management
- Productivity
- Collaboration
- MCP
- AI Agents
- Agent-Native
- Agentic Commerce
- A2A
- REST API
- OpenAPI
- Webhook
- OAuth
- Agile
- Sprints
- OKRs
- Developer Tools
- Authentication
website: https://taskfolk.ai
---
