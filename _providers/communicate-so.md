---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 183
  human_in_the_loop: 7
  name: communicate-so Agentic Access
  operation_count: 270
  slug: communicate-so-agentic-access
  summary_line: 270 operations · 183 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Account credentials API from communicate-so — 4 operation(s) for account credentials.
  name: communicate-so Account credentials API
  phrasing_intents:
  - id: bootstrapAccountCredential
    intent: Issue a new account credential from email and password
    question: How do I get an account credential without cookies or an Origin?
  - id: createAccountCredential
    intent: Create an application credential for a user
    question: How do I create an API credential scoped to my own user account?
  - id: listAccountCredentials
    intent: List my account credential metadata
    question: Which credentials have I issued for my account?
  - id: editAccountCredential
    intent: Rename or narrow an active credential
    question: Can I rename a credential I already issued?
  - id: revokeAccountCredential
    intent: Revoke an owned credential
    question: How do I revoke a credential I issued?
  - id: rotateAccountCredential
    intent: Rotate a credential without expanding its authority
    question: How do I rotate a credential so it keeps the same authority?
  phrasing_ops: 6
  slug: communicate-so-account-credentials-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Account preferences API from communicate-so — 1 operation(s) for account preferences.
  name: communicate-so Account preferences API
  phrasing_intents:
  - id: getAccountPreferences
    intent: Read account preferences
    question: What inbox view does the signed-in user prefer across workspaces?
  - id: updateAccountPreferences
    intent: Set account preferences
    question: How do I change the inbox view the user sees everywhere?
  phrasing_ops: 2
  slug: communicate-so-account-preferences-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Agents API from communicate-so — 73 operation(s) for agents.
  name: communicate-so Agents API
  phrasing_intents:
  - id: readMemberAgentAccess
    intent: Read a member's agent allow-list
    question: Which agents is a particular member allowed to use?
  - id: updateMemberAgentAccess
    intent: Replace a member's agent allow-list
    question: How do I restrict which agents a member can use?
  - id: readAgentAnalytics
    intent: Read an agent's analytics for recent days
    question: How has my agent performed over the last 30 days?
  - id: readAgentAnalyticsSummary
    intent: Read an agent's analytics summary
    question: What is the overall analytics summary for one agent?
  - id: readAgentAnalyticsSurface
    intent: List an agent's available analytics views
    question: Which analytics views can I see for an agent?
  - id: readAgentAnalyticsReport
    intent: Read one analytics report for an agent
    question: Can I pull a specific analytics report for an agent?
  - id: readAgentClassificationPolicy
    intent: Read an agent's topic classification policy
    question: How are conversations classified for an agent's analytics?
  - id: setClassificationPolicy
    intent: Set how conversations are classified for analytics
    question: How do I change how conversations are classified for analytics?
  phrasing_ops: 94
  slug: communicate-so-agents-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Authentication API from communicate-so — 1 operation(s) for authentication.
  name: communicate-so Authentication API
  phrasing_intents:
  - id: createAccessToken
    intent: Exchange an API key for an access token
    question: How do I get an access token for the Communicate So API?
  phrasing_ops: 1
  slug: communicate-so-authentication-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Chat API from communicate-so — 1 operation(s) for chat.
  name: communicate-so Chat API
  phrasing_intents:
  - id: chatWithAgent
    intent: Send a chat turn to an agent
    question: How do I send a prompt to an agent and get one full response back?
  phrasing_ops: 1
  slug: communicate-so-chat-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Discovery API from communicate-so — 1 operation(s) for discovery.
  name: communicate-so Discovery API
  phrasing_intents:
  - id: listCapabilities
    intent: List registered contracts and adapters
    question: Which shared contracts and schemas are registered?
  phrasing_ops: 1
  slug: communicate-so-discovery-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Grill API from communicate-so — 8 operation(s) for grill.
  name: communicate-so Grill API
  phrasing_intents:
  - id: readActiveGrillRound
    intent: Resume the active training round
    question: Is there an active training round I can resume?
  - id: createGrillRound
    intent: Start a new training round
    question: How do I start a new training round for an agent?
  - id: readGrillRound
    intent: Read a training round and its questions
    question: What questions are in a training round?
  - id: answerGrillQuestion
    intent: Answer a training question
    question: How do I answer a training question?
  - id: draftGrillAnswer
    intent: Draft an answer from live retrieval
    question: Can I draft an answer without saving it?
  - id: skipGrillQuestion
    intent: Skip a training question
    question: How do I skip a training question?
  - id: regenerateGrillQuestion
    intent: Replace an unanswered training question
    question: How do I get a new training question when I skip one?
  - id: finishGrillRound
    intent: Publish a training round as Q&A knowledge
    question: How do I publish answered training pairs as Q&A knowledge?
  phrasing_ops: 8
  slug: communicate-so-grill-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Inbox API from communicate-so — 16 operation(s) for inbox.
  name: communicate-so Inbox API
  phrasing_intents:
  - id: listInboxLiveSupportRequests
    intent: List support requests still live on a conversation
    question: Which support requests on a conversation still need a disposition?
  - id: requestInboxCopilotSuggestion
    intent: Draft, summarize, answer or translate a reply draft
    question: Can Copilot draft a reply to a customer message without sending it?
  - id: endorseInboxCopilotLearning
    intent: Record a teammate's use of a Copilot suggestion
    question: How do I tell the system a teammate used a Copilot suggestion?
  - id: presignInboxAttachment
    intent: Stage an attachment for a reply
    question: How do I get a short-lived upload URL for a reply attachment?
  - id: confirmInboxAttachment
    intent: Verify and scan an uploaded attachment
    question: How do I verify an attachment I uploaded so it can be included in a reply?
  - id: readInboxAttachmentUrl
    intent: Get a download URL for a conversation attachment
    question: How do I download an attachment that's already on a conversation?
  - id: retryInboxReply
    intent: Re-queue a failed or uncertain reply
    question: How do I resend a reply that failed or was uncertain?
  - id: attachInboxLabel
    intent: Add a label to a conversation
    question: How do I label a conversation in the inbox?
  phrasing_ops: 18
  slug: communicate-so-inbox-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Learnings API from communicate-so — 3 operation(s) for learnings.
  name: communicate-so Learnings API
  phrasing_intents:
  - id: listLearnings
    intent: Review an agent's captured learnings
    question: What knowledge has my agent captured so far?
  - id: approveLearning
    intent: Approve a captured learning
    question: How do I publish an agent's captured knowledge?
  - id: rejectLearning
    intent: Reject a captured learning
    question: How do I discard an agent's captured knowledge?
  phrasing_ops: 3
  slug: communicate-so-learnings-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Notifications API from communicate-so — 9 operation(s) for notifications.
  name: communicate-so Notifications API
  phrasing_intents:
  - id: readNotificationPublicKey
    intent: Get the VAPID public key for push notifications
    question: Where do I get the VAPID public key my browser push subscription needs?
  - id: listNotificationDevices
    intent: List my push notification devices
    question: Which devices have I registered for push notifications?
  - id: registerNotificationDevice
    intent: Register a push subscription for notifications
    question: How do I register a browser push subscription so I get notifications?
  - id: readNotificationBadge
    intent: Get my unread notification count
    question: How many unread notifications do I have?
  - id: renameNotificationDevice
    intent: Rename a notification device
    question: Can I rename a push subscription I registered?
  - id: deleteNotificationDevice
    intent: Remove a notification device
    question: How do I stop push notifications on a device I no longer use?
  - id: readNotificationSettings
    intent: Get my notification settings for a workspace
    question: What notifications am I set up to receive in a workspace?
  - id: updateNotificationSettings
    intent: Update my notification preferences
    question: How do I turn off push notifications for new messages?
  phrasing_ops: 11
  slug: communicate-so-notifications-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Sources API from communicate-so — 11 operation(s) for sources.
  name: communicate-so Sources API
  phrasing_intents:
  - id: createSource
    intent: Add a text or Q&A source to an agent
    question: How do I train an agent on a new text or Q&A source?
  - id: listSources
    intent: List an agent's knowledge sources
    question: Which sources are ready and how many chunks does each have?
  - id: readSourceContent
    intent: Read an agent's source content
    question: What text is in a particular source on my agent?
  - id: updateSourceContent
    intent: Replace a source's title or content
    question: How do I change the title of an existing source?
  - id: deleteSource
    intent: Remove a source and its indexed knowledge
    question: How do I delete a source and everything indexed from it?
  - id: uploadSourceFile
    intent: Upload and extract a knowledge document
    question: How do I upload a PDF or Word document for an agent to read?
  - id: recrawlSource
    intent: Queue a website source for a fresh crawl
    question: How do I force a website source to be crawled again?
  - id: updateSourceRefresh
    intent: Turn scheduled refresh on or off for a source
    question: How do I stop a website source from refreshing automatically?
  phrasing_ops: 15
  slug: communicate-so-sources-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Teams API from communicate-so — 4 operation(s) for teams.
  name: communicate-so Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams in a workspace
    question: Which teams exist in my workspace and who belongs to each?
  - id: createTeam
    intent: Create a team in a workspace
    question: How do I create a new team for a workspace?
  - id: updateTeam
    intent: Rename a team
    question: Can I rename an existing team?
  - id: deleteTeam
    intent: Delete a team from a workspace
    question: How do I delete a team from a workspace?
  - id: addTeamMember
    intent: Add a member to a team
    question: How do I add a workspace member to a team?
  - id: removeTeamMember
    intent: Remove a member from a team
    question: How do I take a member off a team?
  phrasing_ops: 6
  slug: communicate-so-teams-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Workspace members API from communicate-so — 6 operation(s) for workspace members.
  name: communicate-so Workspace members API
  phrasing_intents:
  - id: listWorkspaceMembers
    intent: List members and identities in a workspace
    question: Who are the members of my workspace and what roles do they hold?
  - id: addWorkspaceMember
    intent: Add a user to a workspace
    question: How do I invite a teammate to my workspace?
  - id: updateWorkspaceMemberRole
    intent: Change a member's role in a workspace
    question: Can I promote or demote a teammate's role?
  - id: removeWorkspaceMember
    intent: Remove a non-owner member from a workspace
    question: How do I remove someone from my workspace?
  - id: listWorkspaceInvites
    intent: List pending workspace invitations
    question: Which invitations are still waiting to be accepted in my workspace?
  - id: createWorkspaceInvite
    intent: Invite someone to a workspace
    question: How do I invite a new person to my workspace?
  - id: resendWorkspaceInvite
    intent: Resend or reactivate a workspace invitation
    question: How do I resend an invitation that never went through?
  - id: cancelWorkspaceInvite
    intent: Cancel a workspace invitation
    question: How do I withdraw an invitation I sent by mistake?
  phrasing_ops: 9
  slug: communicate-so-workspace-members-api
- baseURL: https://app.communicate.so/api/v1
  baseurl_source: declared
  description: The Workspaces API from communicate-so — 79 operation(s) for workspaces.
  name: communicate-so Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces I own
    question: Which workspaces does my account have access to?
  - id: createWorkspace
    intent: Create a new workspace
    question: How do I create a new workspace for my account?
  - id: createContact
    intent: Add a contact to a workspace
    question: How do I add a person as a contact in a workspace?
  - id: listContacts
    intent: Search contacts in a workspace
    question: How do I find a contact in a workspace by name?
  - id: removeContact
    intent: Remove a contact from a workspace
    question: How do I remove a contact from a workspace without deleting their conversations?
  - id: readContactProfile
    intent: Read a contact's profile
    question: How do I look up one contact's profile in a workspace?
  - id: updateContactProfile
    intent: Edit a contact's profile
    question: How do I change a contact's email or company in a workspace?
  - id: mergeSupportRequests
    intent: Merge duplicate support requests
    question: How do I merge several duplicate support requests into one?
  phrasing_ops: 95
  slug: communicate-so-workspaces-api
artifact_total: 83
common:
- group: other
  href: https://artifacts.apis.io/communicate-so/capabilities/communicate-so-capability-edges.yml
  title: communicate-so Business Capability Map
  type: CapabilityMap
  url: capabilities/communicate-so-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/communicate-so/agentic-access/communicate-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/communicate-so-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/communicate-so/rate-limits/communicate-so-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/communicate-so-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/communicate-so/plans/communicate-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/communicate-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/communicate-so/rules/communicate-so-rules.yml
  title: ''
  type: Spectral
  url: rules/communicate-so-rules.yml
- group: design
  href: https://artifacts.apis.io/communicate-so/json-ld/communicate-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/communicate-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/communicate-so/vocabulary/communicate-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/communicate-so-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/communicate-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/communicate-so/data-model/communicate-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/communicate-so-data-model.yml
- group: operate
  href: https://artifacts.apis.io/communicate-so/changelog/communicate-so-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/communicate-so-changelog.yml
- group: design
  href: https://artifacts.apis.io/communicate-so/conventions/communicate-so-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/communicate-so-conventions.yml
- group: design
  href: https://artifacts.apis.io/communicate-so/conventions/communicate-so-conventions.yml
  title: ''
  type: Conventions
  url: conventions/communicate-so-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://communicate.so/security
- group: auth
  href: https://artifacts.apis.io/communicate-so/authentication/communicate-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/communicate-so-authentication.yml
- group: auth
  href: https://artifacts.apis.io/communicate-so/scopes/communicate-so-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/communicate-so-scopes.yml
- group: design
  href: https://artifacts.apis.io/communicate-so/errors/communicate-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/communicate-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/communicate-so/conformance/communicate-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/communicate-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/communicate-so/llms/communicate-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/communicate-so-llms.txt
- group: other
  href: https://artifacts.apis.io/communicate-so/a2a/communicate-so-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/communicate-so-a2a.yml
- group: build
  href: https://artifacts.apis.io/communicate-so/mcp/communicate-so-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/communicate-so-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/communicate-so/mcp/communicate-so-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/communicate-so-mcp.yml
- group: agent
  href: https://artifacts.apis.io/communicate-so/well-known/communicate-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/communicate-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/communicate-so/hosts/communicate-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/communicate-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/communicate-so/vendors/communicate-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/communicate-so-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://communicate.so/security
- group: start
  title: ''
  type: Login
  url: https://app.communicate.so/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://communicate.so/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.communicate.so/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/communicate-so/security/communicate-so-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/communicate-so-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/communicate-so/security/communicate-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/communicate-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/communicate-so/security/communicate-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/communicate-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://communicate.so/
- group: docs
  title: ''
  type: Documentation
  url: https://communicate.so/developers
- group: docs
  title: ''
  type: APIReference
  url: https://communicate.so/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://communicate.so/pricing
- group: operate
  title: ''
  type: Support
  url: https://communicate.so/contact
- group: company
  title: ''
  type: Blog
  url: https://communicate.so/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/communicateso
- group: commercial
  title: ''
  type: TermsOfService
  url: https://communicate.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://communicate.so/privacy
- group: commercial
  href: https://artifacts.apis.io/communicate-so/terms/communicate-so-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/communicate-so-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/communicate-so/privacy/communicate-so-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/communicate-so-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/communicate-so/eligibility/communicate-so-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/communicate-so-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/communicate-so/ai-preferences/communicate-so-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/communicate-so-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/communicate-so/data-license/communicate-so-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/communicate-so-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://communicate.so/openapi.json
  - status: null
    url: https://communicate.so/mcp
  - status: null
    url: https://developer.communicate.so/mcp
  - status: 401
    url: https://app.communicate.so/mcp
  - status: 200
    url: https://communicate.so/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Communicate provides an AI-powered customer support platform that answers queries instantly in the brand’s voice across all channels. It transforms help center articles, tickets, and product documentation into a conversational agent, offering grounded answers, seamless handoff to human agents, and robust data privacy controls. Teams benefit from higher resolution rates, reduced deflection, and flexible pricing with a $1 activation and credit‑based usage.
finops:
- has_sources: true
  method: derived
  name: communicate-so Finops
  primary_unit: subscription
  service_category: ''
  slug: communicate-so-finops
  template: false
image: https://communicate.so/og/home
json_schemas:
- name: AccountCredentialBootstrap
  property_count: 5
  slug: communicate-so-account-credential-bootstrap
- name: AccountCredentialCreate
  property_count: 4
  slug: communicate-so-account-credential-create
- name: AccountCredentialEdit
  property_count: 4
  slug: communicate-so-account-credential-edit
- name: AccountCredentialList
  property_count: 2
  slug: communicate-so-account-credential-list
- name: AccountCredentialMetadata
  property_count: 9
  slug: communicate-so-account-credential-metadata
- name: AccountCredentialReceipt
  property_count: 6
  slug: communicate-so-account-credential-receipt
- name: AccountPreferences
  property_count: 1
  slug: communicate-so-account-preferences
- name: addTeamMemberResponse
  property_count: 2
  slug: communicate-so-add-team-member-response
- name: addWorkspaceMemberResponse
  property_count: 5
  slug: communicate-so-add-workspace-member-response
- name: answerGrillQuestionResponse
  property_count: 1
  slug: communicate-so-answer-grill-question-response
- name: approveLearningResponse
  property_count: 1
  slug: communicate-so-approve-learning-response
- name: CapabilityDocument
  property_count: 3
  slug: communicate-so-capability-document
- name: ChatRequest
  property_count: 3
  slug: communicate-so-chat-request
- name: ChatResponse
  property_count: 9
  slug: communicate-so-chat-response
- name: createAgentResponse
  property_count: 26
  slug: communicate-so-create-agent-response
- name: createContactResponse
  property_count: 9
  slug: communicate-so-create-contact-response
- name: createGrillRoundResponse
  property_count: 3
  slug: communicate-so-create-grill-round-response
- name: createSourceResponse
  property_count: 0
  slug: communicate-so-create-source-response
- name: createTeamResponse
  property_count: 5
  slug: communicate-so-create-team-response
- name: createWorkspaceInviteResponse
  property_count: 10
  slug: communicate-so-create-workspace-invite-response
- name: deleteTeamResponse
  property_count: 1
  slug: communicate-so-delete-team-response
- name: duplicateAgentResponse
  property_count: 26
  slug: communicate-so-duplicate-agent-response
- name: fetchAgentLogoResponse
  property_count: 26
  slug: communicate-so-fetch-agent-logo-response
- name: listContactsResponse
  property_count: 4
  slug: communicate-so-list-contacts-response
- name: listLearningsResponse
  property_count: 0
  slug: communicate-so-list-learnings-response
- name: listNotificationDevicesResponse
  property_count: 1
  slug: communicate-so-list-notification-devices-response
- name: listSourcesResponse
  property_count: 0
  slug: communicate-so-list-sources-response
- name: listTeamsResponse
  property_count: 0
  slug: communicate-so-list-teams-response
- name: listWorkspaceAgentsResponse
  property_count: 0
  slug: communicate-so-list-workspace-agents-response
- name: listWorkspaceInvitesResponse
  property_count: 0
  slug: communicate-so-list-workspace-invites-response
- name: listWorkspaceMembersResponse
  property_count: 0
  slug: communicate-so-list-workspace-members-response
- name: OAuthTokenResponse
  property_count: 4
  slug: communicate-so-oauth-token-response
- name: readActiveGrillRoundResponse
  property_count: 3
  slug: communicate-so-read-active-grill-round-response
- name: readAgentResponse
  property_count: 26
  slug: communicate-so-read-agent-response
- name: readContactProfileResponse
  property_count: 2
  slug: communicate-so-read-contact-profile-response
- name: readGrillRoundResponse
  property_count: 3
  slug: communicate-so-read-grill-round-response
- name: readInboxConversationResponse
  property_count: 10
  slug: communicate-so-read-inbox-conversation-response
- name: readNotificationSettingsResponse
  property_count: 4
  slug: communicate-so-read-notification-settings-response
- name: readSourceContentResponse
  property_count: 11
  slug: communicate-so-read-source-content-response
- name: regenerateGrillQuestionResponse
  property_count: 2
  slug: communicate-so-regenerate-grill-question-response
- name: rejectLearningResponse
  property_count: 1
  slug: communicate-so-reject-learning-response
- name: removeTeamMemberResponse
  property_count: 1
  slug: communicate-so-remove-team-member-response
- name: resendWorkspaceInviteResponse
  property_count: 10
  slug: communicate-so-resend-workspace-invite-response
- name: sendNotificationTestRequest
  property_count: 2
  slug: communicate-so-send-notification-test-request
- name: skipGrillQuestionResponse
  property_count: 3
  slug: communicate-so-skip-grill-question-response
- name: transitionSupportRequestRequest
  property_count: 5
  slug: communicate-so-transition-support-request-request
- name: updateContactProfileResponse
  property_count: 9
  slug: communicate-so-update-contact-profile-response
- name: updateNotificationSettingsRequest
  property_count: 10
  slug: communicate-so-update-notification-settings-request
- name: updateNotificationSettingsResponse
  property_count: 10
  slug: communicate-so-update-notification-settings-response
- name: updateNotificationVisibilityResponse
  property_count: 2
  slug: communicate-so-update-notification-visibility-response
- name: updateSourceContentRequest
  property_count: 3
  slug: communicate-so-update-source-content-request
- name: updateSourceContentResponse
  property_count: 11
  slug: communicate-so-update-source-content-response
- name: updateTeamResponse
  property_count: 4
  slug: communicate-so-update-team-response
- name: updateWorkspaceMemberRoleResponse
  property_count: 5
  slug: communicate-so-update-workspace-member-role-response
- name: uploadSourceFileResponse
  property_count: 7
  slug: communicate-so-upload-source-file-response
- name: WorkspaceList
  property_count: 0
  slug: communicate-so-workspace-list
jsonld:
- class_count: 120
  name: Communicate So Context
  property_count: 175
  slug: communicate-so-context
layout: provider
mcp_servers:
- description: Remote MCP server at communicate.so.
  name: communicate-so MCP Server
  slug: communicate-so-mcp-yml
modified: '2026-10-29'
name: communicate-so
nav: Providers
network: true
overview: 'communicate-so publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account credentials API, Account preferences API, Agents API, and 11 more. Tagged areas include Artificial Intelligence, Customer Service, Chatbots, Software-as-a-Service, and Automation.


  The communicate-so catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  communicate-so''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, support, and 38 more developer resources.'
plans:
- name: communicate-so Plans Pricing
  plan_count: 2
  slug: communicate-so-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: communicate-so Rate Limits
  slug: communicate-so-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: communicate-so API Rules
  rule_count: 63
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 12
  slug: communicate-so-rules
scopes:
- name: communicate-so Scopes
  scope_count: 2
  slug: communicate-so-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 17.9
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.86
  coverage:
    artifact_dirs: 48
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 62.1
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/communicate-so/communicate-so-2026-11-03T124945.png
security:
- kind: authentication
  name: communicate-so Authentication
  slug: communicate-so-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: communicate-so Domain Security
  slug: communicate-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: communicate-so Vulnerability Disclosure
  slug: communicate-so-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: communicate-so Trust Center
  slug: communicate-so-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: bootstrap-account-credential
  slug: communicate-so-bootstrap-account-credential
  url: https://artifacts.apis.io/communicate-so/skills/communicate-so-bootstrap-account-credential.md
slug: communicate-so
tags:
- Artificial Intelligence
- Customer Service
- Chatbots
- Software-as-a-Service
- Automation
website: https://communicate.so/
---
