---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: PEXA Agentic Access
  operation_count: 81
  slug: pexa-agentic-access
  summary_line: 81 operations · 42 acting
api_count: 7
apis:
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The PEXA Exchange API covers key facets of PEXA Exchange e-conveyancing functionality — creating and updating workspaces, invitations, participants, land title references, documents, conversations, fi
  name: PEXA Exchange API
  slug: pexa-exchange-api
- baseURL: https://plus.pexa.com.au/api/plus/v1
  baseurl_source: contract
  description: The Billing API from PEXA — 1 operation(s) for billing.
  name: PEXA Billing API
  phrasing_intents:
  - id: retrieveBilling
    intent: Get a billing invoice for a date range
    question: Can I pull the invoice for a specific period?
  phrasing_ops: 1
  slug: pexa-billing-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Conversation API from PEXA — 8 operation(s) for conversation.
  name: PEXA Conversation API
  phrasing_intents:
  - id: postMessageUsingPOST
    intent: Send a message to a conversation (v1)
    question: How do I reply to a conversation thread in the v1 API?
  - id: retrieveUnreadConversationsUsingGET
    intent: List unread conversations (v1)
    question: Which conversations have I not read yet in the v1 API?
  - id: markConversationAsReadUsingPUT
    intent: Mark a conversation read (v1)
    question: How do I mark a conversation as read in the v1 API?
  - id: retrieveConversationsListUsingGET
    intent: List conversations in a workspace (v1)
    question: What conversations exist in a workspace according to the v1 API?
  - id: postV2SubscriberConversationByConversationIdMessage
    intent: Send a message to a conversation (v2)
    question: How do I reply to a conversation in the v2 API?
  - id: getV2SubscriberConversations
    intent: List unread conversation messages
    question: Which messages are waiting in my conversations?
  - id: putV2SubscriberConversationsByConversationIdMarkAsRead
    intent: Mark a conversation read (v2)
    question: How do I mark a conversation as read in the v2 API?
  - id: getV2WorkspaceByWorkspaceIdConversations
    intent: List conversations in a workspace (v2)
    question: What conversations exist in a workspace according to the v2 API?
  phrasing_ops: 8
  slug: pexa-conversation-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Document API from PEXA — 4 operation(s) for document.
  name: PEXA Document API
  phrasing_intents:
  - id: retrieveLodgedDocumentsV1UsingGET
    intent: List lodged documents in a workspace (v1)
    question: Which documents have been signed and lodged in my workspace?
  - id: createUsingPOST
    intent: Create a discharge mortgage document (v1)
    question: How do I create a discharge document for a mortgage in a workspace?
  - id: getV2WorkspaceDocuments
    intent: List lodged documents in a workspace (v2)
    question: Which documents have been lodged in my workspace under the v2 API?
  - id: postV2WorkspaceDocumentsDischargeMortgage
    intent: Create a discharge of mortgage document via v2
    question: What does the v2 discharge mortgage endpoint need to draft a discharge of mortgage in a Pexa workspace?
  phrasing_ops: 4
  slug: pexa-document-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Invitation API from PEXA — 6 operation(s) for invitation.
  name: PEXA Invitation API
  phrasing_intents:
  - id: respondInvitationV1UsingPUT
    intent: Respond to a workspace invitation (v1)
    question: How do I accept or decline a workspace invitation with the v1 API?
  - id: retrieveOutstandingInvitationsV1UsingGET
    intent: List outstanding invitations (v1)
    question: Which workspace invitations have I not responded to yet?
  - id: createInvitationUsingPOST
    intent: Invite a subscriber to a workspace (v1)
    question: How do I invite another subscriber to join a workspace?
  - id: putV2SubscriberInvitation
    intent: Respond to or withdraw an invitation (v2)
    question: How do I accept, decline or forward an invitation with the v2 API?
  - id: getV2SubscriberInvitations
    intent: List outstanding invitations (v2)
    question: What invitations are still waiting on me in the v2 API?
  - id: postV2WorkspaceInvitation
    intent: Invite a subscriber to a workspace (v2)
    question: How do I invite a subscriber to a workspace with the v2 API?
  phrasing_ops: 6
  slug: pexa-invitation-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Landtitle API from PEXA — 2 operation(s) for landtitle.
  name: PEXA Landtitle API
  phrasing_intents:
  - id: LTRV
    intent: Check a land title's registry status (legacy v1)
    question: Is a land title reference already in use in another workspace?
  - id: getV2LandRegistryTitleStatus
    intent: Check land title status before electronic lodgement
    question: Is this land title reference tied up in someone else's workspace right now?
  phrasing_ops: 2
  slug: pexa-landtitle-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Notification API from PEXA — 1 operation(s) for notification.
  name: PEXA Notification API
  phrasing_intents:
  - id: notification
    intent: Get project notifications
    question: How do I fetch notifications for a project?
  phrasing_ops: 1
  slug: pexa-notification-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: Registration related endpoints
  name: PEXA Notification Registration API
  phrasing_intents:
  - id: createNotificationRegistrationV3
    intent: Register a webhook for PEXA event notifications (v3)
    question: How do I register a webhook to get PEXA event notifications with the v3 API?
  - id: updateNotificationRegistrationV3
    intent: Update a webhook registration (v3)
    question: How do I change the events a v3 webhook registration listens for?
  - id: getNotificationRegistrationsV2
    intent: List webhook registrations (v2)
    question: Which webhook registrations exist for receiving PEXA event notifications?
  - id: createNotificationRegistration
    intent: Register a webhook for event notifications
    question: How do I start receiving PEXA event notifications at my own webhook?
  - id: updateNotificationRegistration
    intent: Update a webhook registration (v1)
    question: How do I point an existing webhook registration at a new URL?
  - id: deleteNotificationRegistration
    intent: Delete a webhook registration (v1)
    question: How do I stop PEXA from sending event notifications to a webhook?
  - id: createNotificationSecretRotation
    intent: Rotate a webhook registration's shared secret
    question: How do I rotate the shared secret on a webhook registration?
  phrasing_ops: 7
  slug: pexa-notificationregistration-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Project API from PEXA — 4 operation(s) for project.
  name: PEXA Project API
  phrasing_intents:
  - id: createProject
    intent: Create a new project
    question: How do I create a new project in a jurisdiction?
  - id: updateProject
    intent: Update an existing project
    question: Can I change the estimated settlement date of a project I already created?
  - id: statuses
    intent: Get a project's status details
    question: What is the current status of a project?
  - id: workspaces
    intent: List a project's workspaces
    question: Which workspaces exist for a project?
  phrasing_ops: 4
  slug: pexa-project-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Settlement API from PEXA — 8 operation(s) for settlement.
  name: PEXA Settlement API
  phrasing_intents:
  - id: retrieveSetllementStatementV1UsingGET
    intent: Get the financial settlement statement (v1)
    question: What financial line items are on the settlement statement for my workspace?
  - id: createUsingPOST_1
    intent: Upload financial settlement line items (v1)
    question: How do I create a settlement schedule and add line items with the v1 financial endpoint?
  - id: settlementAvailability
    intent: List settlement times for a date (v1)
    question: When is settlement available on a given date?
  - id: maintainsettlement_1
    intent: Set or accept a settlement date (v1)
    question: How do I accept the proposed settlement date for a workspace?
  - id: retrieveSettlementCompletionRecordV1UsingGET
    intent: Generate the settlement completion record (v1)
    question: How do I generate the settlement completion record for a completed workspace?
  - id: createUsingGET
    intent: Set the balance due to effect settlement (v1)
    question: How do I set the balance amount due to the vendor that will affect settlement?
  - id: createUsingPUT
    intent: Set the balance due to the vendor (legacy)
    question: How do I record the amount owed to the vendor before settlement using the older endpoint?
  - id: getV2WorkspaceFinancial
    intent: Get the settlement statement for a workspace
    question: What financial line items are on my settlement statement in the v2 API?
  phrasing_ops: 14
  slug: pexa-settlement-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Standalone Discharge Experience API from PEXA — 1 operation(s) for standalone discharge experience.
  name: PEXA Standalone Discharge Experience API
  phrasing_intents:
  - id: processDischarge
    intent: Create a standalone discharge
    question: How do I discharge a mortgage on a title without a conveyancing transaction?
  phrasing_ops: 1
  slug: pexa-standalone-discharge-experience-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Subscriber API from PEXA — 6 operation(s) for subscriber.
  name: PEXA Subscriber API
  phrasing_intents:
  - id: retrieveworkgroups
    intent: List workgroups and user assignments (v1)
    question: Which workgroups and user assignments does my subscriber have in the v1 API?
  - id: subscribersearch
    intent: Search active subscribers (v2)
    question: How do I find an active subscriber by name in the v2 API?
  - id: retrieveNotificationsV2UsingGET
    intent: List notifications (v2)
    question: What notifications can my subscriber see in the v2 API?
  - id: getV3SubscriberWorkgroups
    intent: List workgroups and user assignments
    question: Which workgroups exist in PEXA, and who is assigned to each?
  - id: getV4Subscriber
    intent: Search active publishers registered on PEXA
    question: How do I find an active publisher registered in PEXA by name?
  - id: getV4SubscriberNotifications
    intent: List notifications (v4)
    question: What notifications can my subscriber see in the v4 API?
  phrasing_ops: 6
  slug: pexa-subscriber-api
- baseURL: https://plus.pexa.com.au/api/plus/v1
  baseurl_source: contract
  description: The TitleSearch API from PEXA — 3 operation(s) for titlesearch.
  name: PEXA Title Search API
  phrasing_intents:
  - id: createTitleSearch
    intent: Start a title search
    question: How do I start a title search for a property's land title?
  - id: retrieveTitleSearch
    intent: Get a title search
    question: What are the details of a title search?
  - id: retrieveTitleSearchDocuments
    intent: Get documents from a title search
    question: Where do I get the documents returned by a title search?
  phrasing_ops: 3
  slug: pexa-titlesearch-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The User API from PEXA — 2 operation(s) for user.
  name: PEXA User API
  phrasing_intents:
  - id: getUserProfileUsingGET
    intent: Get the logged-in user's profile (v1)
    question: What does the v1 user profile endpoint return for the logged-in user?
  - id: getV3User
    intent: Get the logged-in user's profile (v3)
    question: Which scopes do I need to read my own profile with the v3 user endpoint?
  phrasing_ops: 2
  slug: pexa-user-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Workspace API from PEXA — 9 operation(s) for workspace.
  name: PEXA Workspace API
  phrasing_intents:
  - id: workspacecreation_1
    intent: Update a workspace (legacy v1)
    question: Can I update a workspace through the older v1 workspace update endpoint?
  - id: updateUsingPUT
    intent: Update default workspace data
    question: Can I change the default data stored in a workspace?
  - id: updateV1UsingPUT
    intent: Add or edit transfer duty in a workspace
    question: How do I add or edit stamp duty in a workspace with a transfer document?
  - id: retrieveWorkspaceSummaryV2UsingGET
    intent: Get a workspace summary (legacy v2)
    question: Can I get a summary of a workspace through the legacy v2 endpoint?
  - id: workspacecreation
    intent: Create a workspace (v2)
    question: How do I create a new workspace with the v2 endpoint?
  - id: retrieveWorkspacesV3UsingGET
    intent: List workspaces (v3)
    question: Which workspaces can I access through the v3 workspaces list?
  - id: putV4Workspace
    intent: Update a workspace (v4)
    question: Can I update a workspace with the v4 endpoint?
  - id: putV4WorkspaceDuty
    intent: Add or edit transfer duty on a transfer workspace
    question: How do I add stamp duty details to a transfer that already has a workspace?
  phrasing_ops: 11
  slug: pexa-workspace-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Workspaces API from PEXA — 6 operation(s) for workspaces.
  name: PEXA Workspaces API
  phrasing_intents:
  - id: createWorkspace
    intent: Create a workspace for a project
    question: How do I create a new workspace for an existing project?
  - id: updateWorkspace
    intent: Update an existing workspace
    question: Can I change the subscriber reference on a workspace I already created?
  - id: createFinancials
    intent: Add financial settlement line items to a workspace
    question: How do I add settlement line items to an existing workspace?
  - id: addParties
    intent: Add parties to a workspace
    question: How do I add new parties to an existing workspace?
  - id: updateParties
    intent: Replace parties on a workspace
    question: Can I overwrite the parties on a workspace with a new list?
  - id: deleteParties
    intent: Remove parties from a workspace
    question: Can I remove specific parties from a workspace?
  - id: addParticipants
    intent: Add participants to a workspace
    question: How do I add participants to an existing workspace?
  - id: deleteParticipants
    intent: Remove people from a workspace
    question: How do I take people out of a workspace?
  phrasing_ops: 9
  slug: pexa-workspaces-api
- baseURL: https://api.pexa.com.au
  baseurl_source: declared
  description: The Health Check API from PEXA, for health check.
  name: PEXA Health Check API
  phrasing_intents:
  - id: HealthCheck
    intent: Check the application is up
    question: Is the application up and running?
  - id: getV2Health
    intent: Check the v2 application health
    question: Is the v2 health check working?
  phrasing_ops: 2
  slug: pexa-health-check-api
artifact_total: 88
asyncapis:
- description: ''
  name: Pexa Notification Webhooks
  slug: pexa-notification-webhooks
collections:
- collection_type: postman
  name: Notification Service [$]
  slug: postman-pexa-notification-service
- collection_type: postman
  name: PEXA Plus Marketplace B2B API
  slug: postman-pexa-plus-marketplace-b2b-api-oas300
- collection_type: postman
  name: PEXA Plus Marketplace B2B API
  slug: postman-pexa-plus-marketplace-b2b-api
- collection_type: postman
  name: Projects API
  slug: postman-pexa-projects-api-v4
- collection_type: postman
  name: Standalone Discharge Experience API
  slug: postman-pexa-standalone-discharge-experience-api
- collection_type: open
  name: PEXA Exchange API
  slug: open-pexa-exchange-api-legacy-swagger
- collection_type: open
  name: PEXA Exchange API
  slug: open-pexa-exchange-api-swagger
common:
- group: commercial
  href: https://artifacts.apis.io/pexa/finops/pexa-finops.yml
  title: ''
  type: FinOps
  url: finops/pexa-finops.yml
- group: design
  href: https://artifacts.apis.io/pexa/rules/pexa-rules.yml
  title: ''
  type: Spectral
  url: rules/pexa-rules.yml
- group: design
  href: https://artifacts.apis.io/pexa/json-ld/pexa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pexa-context.jsonld
- group: design
  href: https://artifacts.apis.io/pexa/vocabulary/pexa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pexa-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/pexa/lifecycle/pexa-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pexa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pexa/errors/pexa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pexa-problem-types.yml
- group: other
  href: https://artifacts.apis.io/pexa/hosts/pexa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pexa-hosts.yml
- group: other
  href: https://artifacts.apis.io/pexa/vendors/pexa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pexa-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/pexa/plans/pexa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pexa-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pexa/capabilities/pexa-capability-edges.yml
  title: PEXA Business Capability Map
  type: CapabilityMap
  url: capabilities/pexa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pexa/skills/pexa-discharge-a-mortgage.md
  title: ''
  type: AgentSkill
  url: skills/pexa-discharge-a-mortgage.md
- group: agent
  href: https://artifacts.apis.io/pexa/skills/pexa-order-a-title-search.md
  title: ''
  type: AgentSkill
  url: skills/pexa-order-a-title-search.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pexa/overview
- group: agent
  href: https://artifacts.apis.io/pexa/agentic-access/pexa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pexa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pexa/security/pexa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pexa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pexa/security/pexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pexa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pexa/scopes/pexa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pexa-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pexa/authentication/pexa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pexa-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.pexa.com.au/
- group: start
  title: ''
  type: Portal
  url: https://developer.pexa.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pexa.com.au/
- group: start
  title: ''
  type: SignUp
  url: https://www.pexa.com.au/pexa-apis/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pexa.com.au/api-pricing/
- group: auth
  title: ''
  type: Authentication
  url: https://auth.pexa.com.au/.well-known/openid-configuration
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pexa.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.pexa.com.au/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.pexa-group.com/content-hub/news/
- group: company
  title: ''
  type: About
  url: https://www.pexa-group.com/about/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.pexa-group.com/investor-centre/
- group: agent
  href: https://artifacts.apis.io/pexa/well-known/pexa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pexa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pexa/well-known/pexa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pexa-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.pexa.com.au/security/
- group: design
  href: https://artifacts.apis.io/pexa/conventions/pexa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pexa-conventions.yml
- group: design
  href: https://artifacts.apis.io/pexa/conventions/pexa-conventions.yml
  title: Webhook delivery idempotency (webhook-id)
  type: Idempotency
  url: conventions/pexa-conventions.yml
- group: design
  href: https://artifacts.apis.io/pexa/errors/pexa-error-codes.yml
  title: PEXA exception and error code registries
  type: ErrorCatalog
  url: errors/pexa-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pexa/errors/pexa-problem-types.yml
  title: Derived 4xx/5xx response map
  type: ErrorCodes
  url: errors/pexa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pexa/lifecycle/pexa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pexa-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pexa/changelog/pexa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pexa-changelog.yml
- group: operate
  title: PEXA Exchange APIs Changelog
  type: ChangeLog
  url: https://developer.pexa.com.au/Exchange/docs/changelog/
- group: design
  href: https://artifacts.apis.io/pexa/conformance/pexa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pexa-conformance.yml
- group: auth
  title: PEXA Compliance Hub
  type: Compliance
  url: https://compliance.pexa.com.au/
- group: design
  href: https://artifacts.apis.io/pexa/data-model/pexa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pexa-data-model.yml
- group: design
  href: https://artifacts.apis.io/pexa/components/pexa-components.yml
  title: PEXA Web deep links
  type: Components
  url: components/pexa-components.yml
- group: agent
  href: https://artifacts.apis.io/pexa/mcp/pexa-mcp.yml
  title: Candidate MCP tool surface derived from PEXA operations
  type: X-MCPServerCandidate
  url: mcp/pexa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pexa/skills/_index.yml
  title: PEXA agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pexa/asyncapi/pexa-notification-webhooks.yml
  title: PEXA Webhooks event catalogue (110 events)
  type: Webhooks
  url: asyncapi/pexa-notification-webhooks.yml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-exchange-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-exchange-legacy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-exchange-legacy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-projects-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-projects-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-notification-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-notification-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-standalone-discharge-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-standalone-discharge-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-plus-marketplace-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-plus-marketplace-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pexa/overlays/pexa-plus-marketplace-oas300-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexa-plus-marketplace-oas300-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.pexa.com.au/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.pexa.com.au/Exchange/api/apireference/
- group: start
  title: PEXA API onboarding - six step integration path
  type: GettingStarted
  url: https://www.pexa.com.au/pexa-apis/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.pexa.com.au/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pexa.com.au/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pexa.com.au/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PEXA-AU
- group: commercial
  href: https://artifacts.apis.io/pexa/terms/pexa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pexa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pexa/privacy/pexa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pexa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pexa/compliance/pexa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pexa-compliance.yml
- group: other
  href: https://artifacts.apis.io/pexa/eligibility/pexa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pexa-eligibility.yml
created: '2026-07-26'
description: 'PEXA (Property Exchange Australia) operates Australia''s dominant Electronic Lodgement Network (ELN), the digital rail on which property is settled and title dealings are lodged with the state land registries. Where the Australian real estate value chain splits into a listings duopoly (REA Group and Domain) sitting over progressively privatised state land registries, PEXA occupies the transaction layer underneath both — electronic conveyancing, settlement funds movement, digital signing and lodgement — and e-conveyancing is now effectively mandated for most dealings in most Australian jurisdictions, making PEXA the closest thing in the property sector to a required, national, machine-readable rail. Its API posture is correspondingly unusual: PEXA publishes a genuine developer portal at developer.pexa.com.au with Swagger UI reference documentation and machine-readable OpenAPI/Swagger contracts for the Exchange, Projects, Notification (webhooks), Standalone Discharge and PEXA
  Plus Marketplace APIs, and the ARNECC Model Operating Requirements oblige it to offer API access to third parties on an equivalent basis. But that surface is not self-serve: PEXA states plainly that access to the Developer Portal and to test or production credentials is contingent on having signed PEXA''s API Agreement, so a developer registers via a form, is validated and approved, signs an agreement, and is then issued OAuth 2.0 client credentials (or mutual TLS). RESO is absent — it is a North American MLS standard with no bearing on Australian e-conveyancing — so there is no RESO Web API or Data Dictionary certification here, and none should be expected. This is a well-documented, regulated, licensed-access API estate rather than an open one.'
finops:
- has_sources: true
  method: derived
  name: PEXA Finops
  primary_unit: ''
  service_category: ''
  slug: pexa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pexa.png
json_schemas:
- name: AddParticipantsResponse
  property_count: 2
  slug: pexa-add-participants-response
- name: CreatePartiesRequest
  property_count: 2
  slug: pexa-add-parties-response
- name: au.net.pexa.api.schema._1.BalanceDueToEffectSettlementResponse
  property_count: 2
  slug: pexa-au-net-pexa-api-schema-1-balance-due-to-effect-settlement-response-2
- name: au.net.pexa.api.schema._1.ConversationsRetrievalResponse
  property_count: 1
  slug: pexa-au-net-pexa-api-schema-1-conversations-retrieval-response
- name: au.net.pexa.api.schema._1.CreateDischargeOfMortgageRequest
  property_count: 4
  slug: pexa-au-net-pexa-api-schema-1-create-discharge-of-mortgage-request
- name: au.net.pexa.api.schema._1.CreateDischargeOfMortgageResponse
  property_count: 1
  slug: pexa-au-net-pexa-api-schema-1-create-discharge-of-mortgage-response
- name: au.net.pexa.api.schema._1.CreateMessageRequest
  property_count: 3
  slug: pexa-au-net-pexa-api-schema-1-create-message-request
- name: au.net.pexa.api.schema._1.CreateMessageResponse
  property_count: 1
  slug: pexa-au-net-pexa-api-schema-1-create-message-response
- name: au.net.pexa.api.schema._1.CreateWorkspaceInvitationRequest
  property_count: 8
  slug: pexa-au-net-pexa-api-schema-1-create-workspace-invitation-request-2
- name: au.net.pexa.api.schema._1.CreateWorkspaceInvitationRequest
  property_count: 7
  slug: pexa-au-net-pexa-api-schema-1-create-workspace-invitation-request
- name: au.net.pexa.api.schema._1.CreateWorkspaceInvitationResponse
  property_count: 1
  slug: pexa-au-net-pexa-api-schema-1-create-workspace-invitation-response
- name: au.net.pexa.api.schema._1.InvitationRetrievalResponse
  property_count: 2
  slug: pexa-au-net-pexa-api-schema-1-invitation-retrieval-response
- name: au.net.pexa.api.schema._1.LandTitleReferenceVerificationResponse
  property_count: 2
  slug: pexa-au-net-pexa-api-schema-1-land-title-reference-verification-response
- name: au.net.pexa.api.schema._1.MaintainSettlementDateAndTimeRequest
  property_count: 6
  slug: pexa-au-net-pexa-api-schema-1-maintain-settlement-date-and-time-request
- name: au.net.pexa.api.schema._1.RespondInvitationRequest
  property_count: 9
  slug: pexa-au-net-pexa-api-schema-1-respond-invitation-request-2
- name: au.net.pexa.api.schema._1.RespondInvitationRequest
  property_count: 9
  slug: pexa-au-net-pexa-api-schema-1-respond-invitation-request
- name: au.net.pexa.api.schema._1.SettlementAvailabilityResponse
  property_count: 3
  slug: pexa-au-net-pexa-api-schema-1-settlement-availability-response
- name: au.net.pexa.api.schema._1.SettlementStatementRetrieval
  property_count: 2
  slug: pexa-au-net-pexa-api-schema-1-settlement-statement-retrieval
- name: au.net.pexa.api.schema._1.SettlementUploadRequest
  property_count: 4
  slug: pexa-au-net-pexa-api-schema-1-settlement-upload-request
- name: au.net.pexa.api.schema._1.SettlementUploadResponse
  property_count: 1
  slug: pexa-au-net-pexa-api-schema-1-settlement-upload-response
- name: au.net.pexa.api.schema._1.UserProfileRetrievalResponse
  property_count: 1
  slug: pexa-au-net-pexa-api-schema-1-user-profile-retrieval-response
- name: au.net.pexa.api.schema._1.WorkgroupRetrievalResponse
  property_count: 1
  slug: pexa-au-net-pexa-api-schema-1-workgroup-retrieval-response
- name: au.net.pexa.api.schema._1.WorkspaceDocumentRetrieval
  property_count: 1
  slug: pexa-au-net-pexa-api-schema-1-workspace-document-retrieval
- name: au.net.pexa.api.schema._1.WorkspaceUpdateRequest
  property_count: 8
  slug: pexa-au-net-pexa-api-schema-1-workspace-update-request-2
- name: au.net.pexa.api.schema._1.WorkspaceUpdateRequest
  property_count: 8
  slug: pexa-au-net-pexa-api-schema-1-workspace-update-request
- name: au.net.pexa.api.schema._2.RetrieveNotificationsResponse
  property_count: 1
  slug: pexa-au-net-pexa-api-schema-2-retrieve-notifications-response
- name: au.net.pexa.api.schema._2.SubscriberSearchResponse
  property_count: 3
  slug: pexa-au-net-pexa-api-schema-2-subscriber-search-response
- name: au.net.pexa.api.schema._2.WorkspaceCreationRequest
  property_count: 14
  slug: pexa-au-net-pexa-api-schema-2-workspace-creation-request-2
- name: au.net.pexa.api.schema._2.WorkspaceCreationRequest
  property_count: 14
  slug: pexa-au-net-pexa-api-schema-2-workspace-creation-request
- name: au.net.pexa.api.schema._2.WorkspaceCreationResponse
  property_count: 4
  slug: pexa-au-net-pexa-api-schema-2-workspace-creation-response
- name: au.net.pexa.api.schema._2.WorkspaceSummaryResponse
  property_count: 12
  slug: pexa-au-net-pexa-api-schema-2-workspace-summary-response
- name: CreateNotificationRegistrationRequest
  property_count: 2
  slug: pexa-create-notification-registration-request
- name: Invoice
  property_count: 1
  slug: pexa-invoice
- name: NotificationRegistrationCreateDto
  property_count: 9
  slug: pexa-notification-registration-create-dto
- name: NotificationRegistrationDto
  property_count: 7
  slug: pexa-notification-registration-dto
- name: Project
  property_count: 20
  slug: pexa-project
- name: ProjectStatus
  property_count: 8
  slug: pexa-project-status
- name: ProjectsWorkspace
  property_count: 11
  slug: pexa-projects-workspace
- name: ProposeSettlementRequest
  property_count: 2
  slug: pexa-propose-settlement-request
- name: RetrieveNotificationsResponse
  property_count: 1
  slug: pexa-retrieve-notifications-response
- name: standaloneDischarge
  property_count: 16
  slug: pexa-standalone-discharge
- name: TitleSearchDocuments
  property_count: 2
  slug: pexa-title-search-documents
- name: TitleSearch
  property_count: 6
  slug: pexa-title-search
- name: UpdateWorkspaceRequest
  property_count: 2
  slug: pexa-update-workspace-request
- name: UpdateWorkspaceResponse
  property_count: 3
  slug: pexa-update-workspace-response
- name: WebhookNotificationRegistrationRequest
  property_count: 3
  slug: pexa-webhook-notification-registration-request
- name: WebhookNotificationRegistrationResponseV3
  property_count: 11
  slug: pexa-webhook-notification-registration-response-v3
- name: WebhookNotificationRegistrationUpdateResponseV3
  property_count: 9
  slug: pexa-webhook-notification-registration-update-response-v3
- name: Workspace
  property_count: 8
  slug: pexa-workspace
jsonld:
- class_count: 120
  name: Pexa Context
  property_count: 253
  slug: pexa-context
layout: provider
modified: '2026-07-26'
name: PEXA
nav: Providers
network: true
overview: 'PEXA publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Exchange API, Billing API, Conversation API, and 14 more. Tagged areas include Real Estate, Australia, Conveyancing, Property Settlement, and Land Registry.


  The PEXA catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PEXA''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, support, engineering blog, and 57 more developer resources.'
plans:
- name: PEXA Plans Pricing
  plan_count: 0
  slug: pexa-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: PEXA API Rules
  rule_count: 63
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 16
  slug: pexa-rules
scopes:
- name: PEXA Scopes
  scope_count: 11
  slug: pexa-scopes
  summary_line: 11 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.75
      facet: regulatory
      mean: 15.1
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.51
  coverage:
    artifact_dirs: 47
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 69.7
    developer_ergonomics: 36.2
    discoverability: 78.6
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 28.6
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pexa/pexa-2026-07-27T125357.png
security:
- kind: authentication
  name: PEXA Authentication
  slug: pexa-authentication
  summary_line: oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: PEXA Domain Security
  slug: pexa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PEXA Vulnerability Disclosure
  slug: pexa-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: create-a-pexa-workspace-and-take-it-to-settlement
  slug: pexa-create-workspace-and-settle
  url: https://artifacts.apis.io/pexa/skills/pexa-create-workspace-and-settle.md
- name: discharge-a-mortgage-through-pexa
  slug: pexa-discharge-a-mortgage
  url: https://artifacts.apis.io/pexa/skills/pexa-discharge-a-mortgage.md
- name: order-a-title-search-and-reconcile-billing-on-pexa-plus-marketpl
  slug: pexa-order-a-title-search
  url: https://artifacts.apis.io/pexa/skills/pexa-order-a-title-search.md
- name: settle-a-multi-lot-development-through-pexa-projects
  slug: pexa-settle-a-multi-lot-project
  url: https://artifacts.apis.io/pexa/skills/pexa-settle-a-multi-lot-project.md
- name: subscribe-to-pexa-workspace-events-over-webhooks
  slug: pexa-subscribe-to-workspace-events
  url: https://artifacts.apis.io/pexa/skills/pexa-subscribe-to-workspace-events.md
slug: pexa
tags:
- Real Estate
- Australia
- Conveyancing
- Property Settlement
- Land Registry
- Title
- PropTech
- Mortgage
- Digital Signing
- Webhook
website: https://www.pexa.com.au/
---
