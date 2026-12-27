---
access_model:
  confidence: high
  label: Free API with approved developer account
  onboarding: self-serve
  pricing: unknown
  public: true
  source:
  - https://developer.hootsuite.com/docs/faq
  - https://hootsuite.com/plans
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Hootsuite Agentic Access
  operation_count: 76
  slug: hootsuite-agentic-access
  summary_line: 76 operations · 35 acting
api_count: 8
apis:
- description: A remote Model Context Protocol endpoint served from Hootsuite's own ReadMe-hosted developer documentation site. Reachable and real, but gated — initialize and tools/list both return HTTP 401 "Authori
  name: Hootsuite Developer Documentation MCP
  slug: mcp
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: Hootsuite Analytics API
  name: Hootsuite Analytics API
  phrasing_intents:
  - id: listPosts
    intent: List published posts and lifetime metrics
    question: How do I get the lifetime metrics for posts published on a social network?
  - id: listProfilesMetrics
    intent: List daily profile analytics metrics
    question: Can I pull daily analytics metrics for my social profiles?
  - id: listPaid
    intent: List paid campaigns, ad sets or ads
    question: How do I list paid campaigns, ad sets or ads on a social network?
  - id: listPaidMetrics
    intent: Get daily paid performance metrics
    question: What are the daily spend and impressions for my paid campaigns?
  phrasing_ops: 4
  slug: hootsuite-analytics-api-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: Hootsuite uses OAuth2 to authenticate end users. Members authenticated with the Hootsuite API are subject to the same permissions configured as when using the Hootsuite Web Dashboard. Learn more about
  name: Hootsuite Authentication API
  phrasing_intents:
  - id: oauth2Authorize
    intent: Start the OAuth2 authorization flow
    question: How do I get an authorization code to connect my app to Hootsuite?
  - id: oauth2Token
    intent: Exchange an authorization code for a token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 2
  slug: hootsuite-authentication-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: The Comments API from Hootsuite — 3 operation(s) for comments.
  name: Hootsuite Comments API
  phrasing_intents:
  - id: retrieveComment
    intent: Get a comment after approval
    question: Can I read a comment that has already been approved?
  - id: approveComment
    intent: Approve a comment
    question: How do I approve a comment in the workflow?
  - id: rejectComment
    intent: Reject a comment
    question: How do I reject a comment with a reason?
  phrasing_ops: 3
  slug: hootsuite-comments-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: If you want to update contact attributes asynchronously, you'll need to call the Contact API. When calling the Contact API, the client needs to be authenticated. The [REST API authentication](#tag/res
  name: Hootsuite CRM Rest API
  phrasing_intents:
  - id: crmSetContactAttributes
    intent: Set attributes on a contact profile
    question: How do I update the contact attributes on a contact profile?
  phrasing_ops: 1
  slug: hootsuite-crm-rest-api-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: '### Webhook authentication When receiving data from Inbox 2.0, we provide two authentication options. Both mechanisms are in place so that you can make sure the request originates from Inbox 2.0. ####'
  name: Hootsuite CRM Webhooks API
  slug: hootsuite-crm-webhooks-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: Operations that you can do related with your authenticated member
  name: Hootsuite Me API
  phrasing_intents:
  - id: get_me
    intent: Get the authenticated member's profile
    question: What does the authenticated member's profile look like?
  - id: post_messages
    intent: Create a message as the authenticated member
    question: How do I post a message as myself?
  - id: get_my_organizations
    intent: List organizations the member belongs to
    question: Which organizations is the authenticated member a member of?
  - id: get_topics
    intent: List topics the member follows
    question: What topics am I following?
  - id: post_topics
    intent: Create a topic on the member's organization
    question: How do I create a new topic on my organization?
  - id: post_utms
    intent: Convert obfuscated member IDs back to member IDs
    question: How do I turn obfuscated member IDs back into real member IDs?
  - id: retrieveMe
    intent: Get the signed-in user
    question: Who am I signed in as on Hootsuite?
  - id: retrieveMeOrganizations
    intent: List organizations I belong to
    question: Which organizations am I a member of?
  phrasing_ops: 10
  slug: hootsuite-me-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: The Media API from Hootsuite — 2 operation(s) for media.
  name: Hootsuite Media API
  phrasing_intents:
  - id: createMedia
    intent: Request a media upload URL
    question: How do I upload a video or image to Hootsuite for a scheduled post?
  - id: getMedia
    intent: Check a media upload's status
    question: Has my uploaded video finished processing so I can use it in a message?
  phrasing_ops: 2
  slug: hootsuite-media-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: The Members API from Hootsuite — 3 operation(s) for members.
  name: Hootsuite Members API
  phrasing_intents:
  - id: retrieveMember
    intent: Get a member's profile
    question: What are the details of a member in Hootsuite?
  - id: createMember
    intent: Add a member to an organization
    question: How do I invite a new person to my Hootsuite organization?
  - id: retrieveMemberOrganizationsById
    intent: List organizations a member belongs to
    question: Which organizations is a given member part of?
  phrasing_ops: 3
  slug: hootsuite-members-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: The Messages API from Hootsuite — 5 operation(s) for messages.
  name: Hootsuite Messages API
  phrasing_intents:
  - id: scheduleMessage
    intent: Schedule a message to social profiles
    question: How do I schedule a post to go out later?
  - id: retrieveMessages
    intent: List scheduled and sent messages
    question: Which of my scheduled messages went out?
  - id: retrieveMessage
    intent: Get a scheduled or sent message
    question: What's the status of a scheduled message?
  - id: deleteMessage
    intent: Delete a scheduled or sent message
    question: How do I cancel a scheduled post?
  - id: approveMessage
    intent: Approve a message awaiting review
    question: How do I approve a message that's waiting for review?
  - id: rejectMessage
    intent: Reject a message awaiting review
    question: How do I turn down a message that's waiting for review?
  - id: getMessageHistory
    intent: View a message's review history
    question: Who reviewed a message and what did they say?
  phrasing_ops: 7
  slug: hootsuite-messages-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: The Organizations API from Hootsuite — 7 operation(s) for organizations.
  name: Hootsuite Organizations API
  phrasing_intents:
  - id: getOrganizationTeams
    intent: List teams in an organization
    question: Which teams exist in my Hootsuite organization?
  - id: retrieveOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: removeMemberFromOrganization
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  - id: retrieveOrganizationMemberOrganizationPermissions
    intent: Get a member's organization permissions
    question: What can a member do across the whole organization?
  - id: retrieveOrganizationMembersTeams
    intent: List teams a member belongs to
    question: Which teams is a particular member in?
  - id: retrieveOrganizationMembersSocialProfiles
    intent: List social profiles a member can access
    question: Which social profiles can a member access?
  - id: retrieveOrganizationSocialProfilePermissions
    intent: Get a member's permissions on a social profile
    question: What permissions does a member have on one social profile?
  phrasing_ops: 7
  slug: hootsuite-organizations-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: When calling the Proactive Messaging API, the client needs to be authenticated. The [REST API authentication](#tag/rest-api-authentication) section contains more details on how to authenticate your cl
  name: Hootsuite Proactive Messaging Rest API
  phrasing_intents:
  - id: proactiveSendMessage
    intent: Send a proactive message to a contact
    question: How do I send a proactive message to a contact on a channel?
  - id: proactiveGetStatusForCorrelationId
    intent: Check a proactive message's status
    question: Has my proactive message been delivered?
  - id: proactiveGetStatusDetailForCorrelationId
    intent: Get details of a proactive message status
    question: What happened to my proactive message at a specific status?
  phrasing_ops: 3
  slug: hootsuite-proactive-messaging-rest-api-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: When calling the Queue API, the client needs to be authenticated. The [REST API authentication](#tag/rest-api-authentication) section contains more details on how to authenticate your client.
  name: Hootsuite Queue Rest API
  phrasing_intents:
  - id: lock
    intent: List conversations locked by me
    question: Which conversations have I locked in the inbox queue?
  phrasing_ops: 1
  slug: hootsuite-queue-rest-api-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: When calling the Real-time Metrics API, the client needs to be authenticated. The [REST API authentication](#tag/rest-api-authentication) section contains more details on how to authenticate your clie
  name: Hootsuite Real Time Metrics Rest API
  phrasing_intents:
  - id: metricsInboundMessageVolume
    intent: Count inbound messages
    question: How many inbound messages did my team receive?
  - id: metricsOutboundMessageVolume
    intent: Count outbound messages
    question: How many messages did my team send out?
  - id: metricsAverageFirstResponseTime
    intent: Average time to first response
    question: How long does it take agents to reply to their first message?
  - id: metricsAverageConversationResponseTime
    intent: Average time between replies
    question: How long do agents take between replies in a conversation?
  - id: metricsResolvedWithReply
    intent: Count messages resolved with a reply
    question: How many messages were resolved after at least one reply?
  - id: metricsAverageHandleTime
    intent: Average time to handle a conversation
    question: How long does it take agents to handle a conversation?
  - id: metricsAgentAvailability
    intent: Count available and away agents
    question: How many agents are available versus away right now?
  - id: metricsContactsWaitingInQueue
    intent: Count contacts waiting in the queue
    question: How many contacts are waiting for a response right now?
  phrasing_ops: 9
  slug: hootsuite-real-time-metrics-rest-api-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: 'Follow the steps below to make an authenticated API request. # 1. Request client credentials ### Step 1: Create your OAuth 2.0 app Follow [these steps](https://developer.hootsuite.com/docs/getting-sta'
  name: Hootsuite Rest API Authentication API
  phrasing_intents:
  - id: oauthToken
    intent: Exchange credentials for an OAuth2 token
    question: How do I get an access token for the Hootsuite API with my client credentials?
  phrasing_ops: 1
  slug: hootsuite-rest-api-authentication-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: The SCIM 2.0 API from Hootsuite — 5 operation(s) for scim 2.0.
  name: Hootsuite SCIM 2.0 API
  phrasing_intents:
  - id: createScimUser
    intent: Create a user via SCIM
    question: How do I provision a new user through SCIM?
  - id: getScimUsers
    intent: List users via SCIM
    question: How do I pull all Hootsuite users through SCIM?
  - id: getScimUser
    intent: Get a user via SCIM
    question: How do I look up one user by SCIM member ID?
  - id: replaceScimUser
    intent: Replace a user via SCIM
    question: How do I overwrite a user's SCIM profile?
  - id: modifyScimUser
    intent: Patch a user via SCIM
    question: How do I change a single user field through SCIM?
  - id: createScimGroup
    intent: Create a team via SCIM
    question: How do I create a team through SCIM?
  - id: getScimGroups
    intent: List teams via SCIM
    question: How do I list Hootsuite teams through SCIM?
  - id: getScimGroup
    intent: Get a team via SCIM
    question: How do I look up one team by SCIM group ID?
  phrasing_ops: 11
  slug: hootsuite-scim-2-0-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: A social profile is a publishing channel on a social network account.
  name: Hootsuite Social Profiles API
  phrasing_intents:
  - id: getSocialProfiles
    intent: List social profiles I can access
    question: Which social profiles does my user have access to?
  - id: getSocialProfile
    intent: Get one social profile
    question: How do I look up a single social profile by ID?
  - id: getSocialProfileTeams
    intent: List teams with access to a social profile
    question: Which teams have access to a social profile?
  phrasing_ops: 3
  slug: hootsuite-social-profiles-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: The Teams API from Hootsuite — 6 operation(s) for teams.
  name: Hootsuite Teams API
  phrasing_intents:
  - id: createTeam
    intent: Create a team in an organization
    question: How do I create a new team for my organization?
  - id: addMemberToTeam
    intent: Add a member to a team
    question: How do I add a user to an existing team?
  - id: getTeamMembers
    intent: List the members of a team
    question: Who are the members of a particular team?
  - id: retrieveOrganizationMembersTeamPermissions
    intent: Get a member's team permissions
    question: What permissions does a team member have?
  - id: retrieveOrganizationTeamsSocialProfiles
    intent: List social profiles a team can access
    question: Which social profiles can a team access?
  - id: getTeam
    intent: Retrieve a team
    question: How do I look up a team by its ID?
  phrasing_ops: 6
  slug: hootsuite-teams-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: When calling the User Presence API, the client needs to be authenticated. The [REST API authentication](#tag/rest-api-authentication) section contains more details on how to authenticate your client.
  name: Hootsuite User Presence Rest API
  phrasing_intents:
  - id: onlineAgents
    intent: List online agents
    question: Which agents are currently online?
  phrasing_ops: 1
  slug: hootsuite-user-presence-rest-api-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: If you want to send the replies asynchronously or manipulate the conversation in your fulfillment code, you'll need to call the Virtual Agent REST API. The [REST API authentication](#tag/rest-api-auth
  name: Hootsuite Vai Rest API
  phrasing_intents:
  - id: vaiManipulateConversation
    intent: Respond to a conversation
    question: How do I send a reply to a conversation from my bot?
  - id: vaiUploadConversationAttachment
    intent: Upload an attachment to a conversation
    question: How do I upload a file so I can send it in a conversation?
  phrasing_ops: 2
  slug: hootsuite-vai-rest-api-api
- baseURL: https://platform.hootsuite.com/v1
  baseurl_source: declared
  description: '### Webhook authentication When setting up a virtual agent, you received a secret key that you can use to verify whether an incoming webhook request really comes from Inbox 2.0 without alterations. In'
  name: Hootsuite Vai Webhooks API
  slug: hootsuite-vai-webhooks-api
artifact_total: 42
asyncapis:
- description: ''
  name: Hootsuite Webhooks
  slug: hootsuite-webhooks
collections:
- collection_type: open
  name: Hootsuite Amplify REST API
  slug: open-hootsuite-amplify-api
- collection_type: open
  name: Hootsuite Analytics REST API
  slug: open-hootsuite-analytics-api
- collection_type: open
  name: Inbox 2.0 API Reference
  slug: open-hootsuite-inbox-api
- collection_type: open
  name: Hootsuite REST API
  slug: open-hootsuite-rest-api
- collection_type: open
  name: Hootsuite Platform API
  slug: open-hootsuite
common:
- group: other
  href: https://artifacts.apis.io/hootsuite/capabilities/hootsuite-capability-edges.yml
  title: Hootsuite Business Capability Map
  type: CapabilityMap
  url: capabilities/hootsuite-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hootsuite/overlays/hootsuite-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hootsuite-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hootsuite/overlays/hootsuite-analytics-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hootsuite-analytics-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hootsuite/overlays/hootsuite-inbox-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hootsuite-inbox-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/hootsuite/overlays/hootsuite-amplify-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hootsuite-amplify-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hootsuite/well-known/hootsuite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hootsuite-well-known.yml
- group: other
  href: https://artifacts.apis.io/hootsuite/well-known/hootsuite-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/hootsuite-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/hootsuite/agentic-access/hootsuite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hootsuite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hootsuite/security/hootsuite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hootsuite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hootsuite/security/hootsuite-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hootsuite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hootsuite/security/hootsuite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hootsuite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hootsuite/authentication/hootsuite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hootsuite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hootsuite/scopes/hootsuite-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hootsuite-scopes.yml
- group: design
  href: https://artifacts.apis.io/hootsuite/conventions/hootsuite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hootsuite-conventions.yml
- group: design
  href: https://artifacts.apis.io/hootsuite/conformance/hootsuite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hootsuite-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hootsuite/conformance/hootsuite-conformance.yml
  title: ''
  type: Compliance
  url: conformance/hootsuite-conformance.yml
- group: design
  href: https://artifacts.apis.io/hootsuite/errors/hootsuite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hootsuite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hootsuite/lifecycle/hootsuite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hootsuite-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hootsuite/lifecycle/hootsuite-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hootsuite-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hootsuite.com
- group: operate
  href: https://artifacts.apis.io/hootsuite/changelog/hootsuite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hootsuite-changelog.yml
- group: design
  href: https://artifacts.apis.io/hootsuite/data-model/hootsuite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hootsuite-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hootsuite/rate-limits/hootsuite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hootsuite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hootsuite/plans/hootsuite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hootsuite-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/hootsuite/packages/hootsuite-packages.yml
  title: ''
  type: Packages
  url: packages/hootsuite-packages.yml
- group: build
  href: https://artifacts.apis.io/hootsuite/packages/hootsuite-packages.yml
  title: ''
  type: SDKs
  url: packages/hootsuite-packages.yml
- group: design
  href: https://artifacts.apis.io/hootsuite/components/hootsuite-components.yml
  title: ''
  type: Components
  url: components/hootsuite-components.yml
- group: design
  href: https://artifacts.apis.io/hootsuite/asyncapi/hootsuite-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hootsuite-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hootsuite/mcp/hootsuite-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hootsuite-mcp.yml
- group: build
  href: https://artifacts.apis.io/hootsuite/mcp/hootsuite-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hootsuite-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hootsuite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hootsuite/llms/hootsuite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hootsuite-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.hootsuite.com/llms.txt
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/eeda0fcdf55ea26bd0ec
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hootsuite
- group: company
  title: ''
  type: Website
  url: https://www.hootsuite.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hootsuite.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hootsuite.com/docs/api-overview
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.hootsuite.com/docs/api/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hootsuite.com/docs/getting-started-with-the-rest-api
- group: start
  title: ''
  type: Signup
  url: https://hootsuite.com/plans
- group: commercial
  title: ''
  type: Pricing
  url: https://hootsuite.com/plans
- group: start
  title: ''
  type: Login
  url: https://hootsuite.com/login
- group: operate
  title: ''
  type: Support
  url: https://help.hootsuite.com
- group: company
  title: ''
  type: Blog
  url: https://blog.hootsuite.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hootsuite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hootsuite.com/legal/api-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hootsuite.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/hootsuite/terms/hootsuite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hootsuite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hootsuite/privacy/hootsuite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hootsuite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hootsuite/eligibility/hootsuite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hootsuite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hootsuite/ai-preferences/hootsuite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hootsuite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hootsuite/data-license/hootsuite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hootsuite-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hootsuite.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hootsuite.com/.well-known/agent-skills/index.json
created: '2026-05-11'
description: Hootsuite is a social media management platform that lets organizations schedule posts, monitor conversations, run paid campaigns, and analyze performance across LinkedIn, X (Twitter), Facebook, Instagram, TikTok, YouTube, and Pinterest from a single dashboard. The platform serves marketers, agencies, and enterprises with collaboration, approval, and governance workflows. Hootsuite publishes four first-party machine-readable API contracts on platform.hootsuite.com — a 48-operation REST API for messages, media, social profiles, members, teams and SCIM 2.0 provisioning; an Analytics API for organic and paid metrics; the Inbox 2.0 (Sparkcentral) API for CRM, virtual agents, queues and proactive messaging; and the Amplify employee-advocacy API — all authenticated with OAuth 2.0. It also serves an RFC 9727 API catalog, RFC 8414 authorization server metadata and RFC 9728 protected resource metadata.
finops:
- has_sources: true
  method: derived
  name: Hootsuite Finops
  primary_unit: user/month
  service_category: ''
  slug: hootsuite-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hootsuite.png
layout: provider
mcp_servers:
- description: Hootsuite serves a remote Model Context Protocol endpoint from its own developer-documentation host at https://developer.hootsuite.com/mcp. A plain GET returns the plain-text banner "This URL can only
  name: Hootsuite Developer Documentation MCP
  slug: hootsuite-developer-documentation-mcp
modified: '2026-08-13'
name: Hootsuite
nav: Providers
network: true
overview: 'Hootsuite publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Analytics API, Authentication API, Comments API, and 18 more. Tagged areas include Social Media, Social Media Management, Marketing, Content Scheduling, and Analytics.


  The Hootsuite catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hootsuite''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, signup flow, pricing, and 48 more developer resources.'
plans:
- name: Hootsuite Plans Pricing
  plan_count: 4
  slug: hootsuite-plans-pricing
- name: Hootsuite Price Estimates
  plan_count: 0
  slug: hootsuite-price-estimates
random_paper: 36
rate_limits:
- limit_count: 2
  name: Hootsuite Rate Limits
  slug: hootsuite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Hootsuite API Rules
  rule_count: 65
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 19
  slug: hootsuite-rules
scopes:
- name: Hootsuite Scopes
  scope_count: 2
  slug: hootsuite-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.99
  coverage:
    artifact_dirs: 41
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 68.4
    developer_ergonomics: 69.2
    discoverability: 80.0
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 73.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 60.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hootsuite/hootsuite-2026-06-20T182835.png
security:
- kind: authentication
  name: Hootsuite Authentication
  slug: hootsuite-authentication
  summary_line: oauth2/http/apiKey · 6 schemes
- kind: domain-security
  name: Hootsuite Domain Security
  slug: hootsuite-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hootsuite Vulnerability Disclosure
  slug: hootsuite-vulnerability-disclosure
  summary_line: Hackerone · security.txt
skill_count: 4
skills:
- name: hootsuite-approval-workflow
  slug: hootsuite-approval-workflow
  url: https://artifacts.apis.io/hootsuite/skills/hootsuite-approval-workflow.md
- name: hootsuite-provision-users-scim
  slug: hootsuite-provision-users-scim
  url: https://artifacts.apis.io/hootsuite/skills/hootsuite-provision-users-scim.md
- name: hootsuite-pull-analytics
  slug: hootsuite-pull-analytics
  url: https://artifacts.apis.io/hootsuite/skills/hootsuite-pull-analytics.md
- name: hootsuite-schedule-social-post
  slug: hootsuite-schedule-social-post
  url: https://artifacts.apis.io/hootsuite/skills/hootsuite-schedule-social-post.md
slug: hootsuite
tags:
- Social Media
- Social Media Management
- Marketing
- Content Scheduling
- Analytics
- Engagement
- Social Listening
- Employee Advocacy
- Customer Service
- SCIM
- OAuth
- Webhook
- Scheduling
- Canada
- Authentication
website: https://www.hootsuite.com
---
