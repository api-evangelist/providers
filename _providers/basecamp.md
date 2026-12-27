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
    agent_skills: partial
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Basecamp Agentic Access
  operation_count: 77
  slug: basecamp-agentic-access
  summary_line: 77 operations · 41 acting
api_count: 2
apis:
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Basecamp Webhooks deliver real-time HTTP notifications when events occur within a project. Configure webhooks per project with an HTTPS payload URL and resource types.
  name: Basecamp Webhooks
  slug: basecamp-webhooks
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: OAuth 2.0 authorization code flow endpoints
  name: Basecamp Authorization API
  phrasing_intents:
  - id: authorizeUser
    intent: Start the authorization code flow
    question: How do I get an access token for a user's Basecamp account?
  phrasing_ops: 1
  slug: basecamp-authorization-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage project campfire chat rooms and lines
  name: Basecamp Campfires API
  phrasing_intents:
  - id: listCampfires
    intent: List chat rooms
    question: Which chat rooms do I have access to?
  - id: getCampfire
    intent: Get a chat room
    question: What are the details of one chat room?
  - id: listCampfireLines
    intent: List messages in a chat room
    question: Who said what in a chat room?
  - id: createCampfireLine
    intent: Post a message to a chat room
    question: How do I post a message to a campfire?
  - id: getCampfireLine
    intent: Get a chat message
    question: What did a specific message in a chat room say?
  - id: deleteCampfireLine
    intent: Delete a chat message
    question: Can I delete a message from a campfire?
  phrasing_ops: 6
  slug: basecamp-campfires-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage kanban-style card tables and card movements
  name: Basecamp Card Tables API
  phrasing_intents:
  - id: getCardTable
    intent: Get a card table
    question: How many cards are in each column of a card table?
  - id: moveCard
    intent: Move a card to a column
    question: How do I move a card to a different column on a card table?
  phrasing_ops: 2
  slug: basecamp-card-tables-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage comments on any commentable recording
  name: Basecamp Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments on a recording
    question: What comments have been posted on a recording?
  - id: createComment
    intent: Comment on a recording
    question: How do I post a comment on a recording?
  - id: getComment
    intent: Get a comment
    question: What does a specific comment say?
  - id: updateComment
    intent: Edit a comment
    question: Can I edit a comment I already posted?
  phrasing_ops: 4
  slug: basecamp-comments-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage documents stored in vaults
  name: Basecamp Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List documents in a vault
    question: What documents are stored in a Basecamp vault?
  - id: createDocument
    intent: Create a document in a vault
    question: How do I add a new document to a vault?
  - id: getDocument
    intent: Get a document
    question: How do I read the content of a document?
  - id: updateDocument
    intent: Update a document
    question: How do I edit an existing document?
  phrasing_ops: 4
  slug: basecamp-documents-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Retrieve authenticated user identity
  name: Basecamp Identity API
  phrasing_intents:
  - id: getIdentity
    intent: Get the authenticated user's identity
    question: Which Basecamp account does my access token belong to?
  phrasing_ops: 1
  slug: basecamp-identity-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage messages on message boards
  name: Basecamp Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages on a message board
    question: What messages are posted on a message board?
  - id: createMessage
    intent: Post a message to a message board
    question: How do I post a new message to a message board?
  - id: getMessage
    intent: Get a message
    question: What does a specific message say?
  - id: updateMessage
    intent: Edit a message's subject or content
    question: Can I change the subject or body of a message?
  phrasing_ops: 4
  slug: basecamp-messages-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage people, profiles, and project access
  name: Basecamp People API
  phrasing_intents:
  - id: listPeople
    intent: List everyone in the account
    question: Who are all the people in my Basecamp account?
  - id: listProjectPeople
    intent: List people on a project
    question: Who has access to a particular project?
  - id: updateProjectAccess
    intent: Grant or revoke project access
    question: How do I add someone to a project?
  - id: listPingablePeople
    intent: List people I can ping
    question: Who can I direct message in Basecamp?
  - id: getPerson
    intent: Get a person's profile
    question: What are the details of a specific person?
  - id: getMyProfile
    intent: Get my own profile
    question: What name, email and title are on my profile?
  - id: updateMyProfile
    intent: Update my own profile
    question: How do I change my name or time zone?
  phrasing_ops: 7
  slug: basecamp-people-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage Basecamp projects (buckets)
  name: Basecamp Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my projects
    question: Which projects do I have access to?
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: getProject
    intent: Get a project and its tools
    question: Which tools are enabled on a project?
  - id: updateProject
    intent: Rename or reschedule a project
    question: How do I rename an existing project?
  - id: deleteProject
    intent: Trash a project
    question: How do I delete a project?
  phrasing_ops: 5
  slug: basecamp-projects-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Common actions for all recordable resources (archive, trash, restore)
  name: Basecamp Recordings API
  phrasing_intents:
  - id: listRecordings
    intent: List recordings across projects
    question: How do I list recordings of a given type across all projects?
  - id: trashRecording
    intent: Move a recording to trash
    question: How do I move a message or to-do to the trash?
  - id: archiveRecording
    intent: Archive a recording
    question: How do I archive a recording so it's hidden from views?
  - id: unarchiveRecording
    intent: Restore an archived recording
    question: How do I bring an archived recording back into view?
  phrasing_ops: 4
  slug: basecamp-recordings-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage individual schedule events and recurring entries
  name: Basecamp Schedule Entries API
  phrasing_intents:
  - id: listScheduleEntries
    intent: List entries in a schedule
    question: What events are on a particular schedule?
  - id: createScheduleEntry
    intent: Add an event to a schedule
    question: How do I add a new event to a schedule?
  - id: getScheduleEntry
    intent: Get a schedule entry
    question: What are the details of one schedule entry?
  - id: updateScheduleEntry
    intent: Update a schedule entry
    question: How do I change the time or participants of an existing event?
  phrasing_ops: 4
  slug: basecamp-schedule-entries-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage project schedules
  name: Basecamp Schedules API
  phrasing_intents:
  - id: getSchedule
    intent: Get a schedule
    question: What configuration does a schedule have?
  - id: updateSchedule
    intent: Include due dates in a schedule
    question: Can a schedule include due dates from to-dos, cards and steps?
  phrasing_ops: 2
  slug: basecamp-schedules-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage per-recording notification subscriptions
  name: Basecamp Subscriptions API
  phrasing_intents:
  - id: getSubscription
    intent: Get a recording's subscribers
    question: Who is subscribed to a recording right now?
  - id: subscribeToRecording
    intent: Subscribe the current user to a recording
    question: How do I subscribe myself to a recording?
  - id: unsubscribeFromRecording
    intent: Unsubscribe the current user from a recording
    question: How do I stop being notified on a recording?
  - id: updateSubscription
    intent: Bulk add or remove recording subscribers
    question: How do I add several people to a recording's subscribers at once?
  phrasing_ops: 4
  slug: basecamp-subscriptions-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage project templates and construct projects from them
  name: Basecamp Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List project templates
    question: Which project templates are available to me?
  - id: createTemplate
    intent: Create a project template
    question: How do I save a recurring project setup as a template?
  - id: getTemplate
    intent: Get a project template
    question: What name and description does a particular template have?
  - id: updateTemplate
    intent: Update a project template
    question: How do I rename an existing template?
  - id: deleteTemplate
    intent: Move a template to trash
    question: How do I delete a template I no longer use?
  - id: createProjectFromTemplate
    intent: Start a project from a template
    question: How do I build a new project from a template?
  - id: getProjectConstruction
    intent: Check a project construction job
    question: Is my new project still being built?
  phrasing_ops: 7
  slug: basecamp-templates-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage to-do lists within a to-do set
  name: Basecamp To-Do Lists API
  phrasing_intents:
  - id: listTodoLists
    intent: List to-do lists in a to-do set
    question: What to-do lists exist in a to-do set?
  - id: createTodoList
    intent: Create a to-do list
    question: How do I create a to-do list in a to-do set?
  - id: getTodoList
    intent: Get a to-do list
    question: What is in a to-do list?
  - id: updateTodoList
    intent: Update a to-do list
    question: How do I rename a to-do list?
  phrasing_ops: 4
  slug: basecamp-to-do-lists-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage individual to-do items
  name: Basecamp To-Dos API
  phrasing_intents:
  - id: listTodos
    intent: List to-dos in a to-do list
    question: What active to-dos are in a to-do list?
  - id: createTodo
    intent: Add a to-do to a to-do list
    question: How do I add a to-do to a to-do list?
  - id: getTodo
    intent: Get a to-do
    question: What is the content and assignees of a to-do?
  - id: updateTodo
    intent: Update a to-do
    question: How do I change the due date of a to-do?
  - id: completeTodo
    intent: Mark a to-do as completed
    question: How do I mark a to-do as done?
  - id: uncompleteTodo
    intent: Mark a to-do as incomplete
    question: How do I undo a completed to-do?
  - id: repositionTodo
    intent: Move a to-do to a new position
    question: How do I move a to-do to the top of a list?
  phrasing_ops: 7
  slug: basecamp-to-dos-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Token exchange and refresh endpoints
  name: Basecamp Token API
  phrasing_intents:
  - id: exchangeCodeForToken
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into an access token?
  - id: refreshAccessToken
    intent: Refresh an access token
    question: How do I get a new access token without asking the user again?
  phrasing_ops: 2
  slug: basecamp-token-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage file uploads stored in vaults
  name: Basecamp Uploads API
  phrasing_intents:
  - id: listUploads
    intent: List files in a vault
    question: Which files are stored in a Basecamp vault?
  - id: createUpload
    intent: Attach a file to a vault
    question: How do I add a file to a vault using an attachable SGID?
  - id: getUpload
    intent: Get a file upload
    question: What is the description of a specific file upload?
  - id: updateUpload
    intent: Rename or redescribe a file upload
    question: Can I rename an existing file upload?
  phrasing_ops: 4
  slug: basecamp-uploads-api
- baseURL: https://3.basecampapi.com
  baseurl_source: declared
  description: Manage webhook subscriptions for a project
  name: Basecamp Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List a project's webhooks
    question: Which webhooks are configured for a project?
  - id: createWebhook
    intent: Create a webhook for a project
    question: How do I get Basecamp events pushed to my server?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and types does a webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I permanently remove a webhook?
  phrasing_ops: 5
  slug: basecamp-webhooks-api
artifact_total: 262
asyncapis:
- description: 'The Basecamp webhook system delivers real-time HTTP notifications to registered HTTPS endpoints when events occur within a Basecamp project. Webhooks are configured per project with a payload URL and '
  name: Basecamp Webhook Events
  slug: basecamp-webhooks-asyncapi
collections:
- collection_type: open
  name: Basecamp API
  slug: open-basecamp-api
- collection_type: open
  name: Basecamp Authorization API
  slug: open-basecamp-authorization-api
- collection_type: open
  name: Basecamp Authorization Campfires API
  slug: open-basecamp-campfires-api
- collection_type: open
  name: Basecamp Authorization Card Tables API
  slug: open-basecamp-card-tables-api
- collection_type: open
  name: Basecamp Authorization Comments API
  slug: open-basecamp-comments-api
- collection_type: open
  name: Basecamp Authorization Documents API
  slug: open-basecamp-documents-api
- collection_type: open
  name: Basecamp Authorization Identity API
  slug: open-basecamp-identity-api
- collection_type: open
  name: Basecamp Authorization Messages API
  slug: open-basecamp-messages-api
- collection_type: open
  name: Basecamp OAuth API
  slug: open-basecamp-oauth
- collection_type: open
  name: Basecamp Authorization People API
  slug: open-basecamp-people-api
- collection_type: open
  name: Basecamp Authorization Projects API
  slug: open-basecamp-projects-api
- collection_type: open
  name: Basecamp Authorization Recordings API
  slug: open-basecamp-recordings-api
- collection_type: open
  name: Basecamp Authorization Schedule Entries API
  slug: open-basecamp-schedule-entries-api
- collection_type: open
  name: Basecamp Authorization Schedules API
  slug: open-basecamp-schedules-api
- collection_type: open
  name: Basecamp Authorization Subscriptions API
  slug: open-basecamp-subscriptions-api
- collection_type: open
  name: Basecamp Authorization Templates API
  slug: open-basecamp-templates-api
- collection_type: open
  name: Basecamp Authorization To-Do Lists API
  slug: open-basecamp-to-do-lists-api
- collection_type: open
  name: Basecamp Authorization To-Dos API
  slug: open-basecamp-to-dos-api
- collection_type: open
  name: Basecamp Authorization Token API
  slug: open-basecamp-token-api
- collection_type: open
  name: Basecamp Authorization Uploads API
  slug: open-basecamp-uploads-api
- collection_type: open
  name: Basecamp Authorization Webhooks API
  slug: open-basecamp-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/basecamp/rules/basecamp-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/basecamp-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/basecamp/rules/basecamp-rules.yml
  title: ''
  type: Spectral
  url: rules/basecamp-rules.yml
- group: design
  href: https://artifacts.apis.io/basecamp/rules/basecamp-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/basecamp-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/basecamp/rules/basecamp-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/basecamp-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/basecamp/vocabulary/basecamp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/basecamp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/basecamp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/basecamp/asyncapi/basecamp-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/basecamp-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/basecamp/data-model/basecamp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/basecamp-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://37signals.com/trust
- group: design
  href: https://artifacts.apis.io/basecamp/errors/basecamp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/basecamp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/basecamp/conformance/basecamp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/basecamp-conformance.yml
- group: other
  href: https://artifacts.apis.io/basecamp/overlays/basecamp-authorization-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/basecamp-authorization-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/basecamp/well-known/basecamp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/basecamp-well-known.yml
- group: other
  href: https://artifacts.apis.io/basecamp/hosts/basecamp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/basecamp-hosts.yml
- group: build
  href: https://artifacts.apis.io/basecamp/integrations/basecamp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/basecamp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/basecamp/vendors/basecamp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/basecamp-vendors.yml
- group: build
  href: https://artifacts.apis.io/basecamp/packages/basecamp-packages.yml
  title: ''
  type: SDKs
  url: packages/basecamp-packages.yml
- group: build
  href: https://artifacts.apis.io/basecamp/packages/basecamp-packages.yml
  title: ''
  type: Packages
  url: packages/basecamp-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://basecamp.com/support
- group: auth
  title: ''
  type: Security
  url: https://basecamp.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://basecamp.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://basecamp.com/projects/client-onboarding
- group: auth
  href: https://artifacts.apis.io/basecamp/security/basecamp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/basecamp-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/basecamp/plans/basecamp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/basecamp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/basecamp/rate-limits/basecamp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/basecamp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/basecamp/finops/basecamp-finops.yml
  title: ''
  type: FinOps
  url: finops/basecamp-finops.yml
- group: other
  href: https://artifacts.apis.io/basecamp/capabilities/basecamp-capability-edges.yml
  title: Basecamp Business Capability Map
  type: CapabilityMap
  url: capabilities/basecamp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/basecamp/agentic-access/basecamp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/basecamp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/basecamp/security/basecamp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/basecamp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/basecamp/security/basecamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basecamp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/basecamp/authentication/basecamp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/basecamp-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/37signals
- group: company
  title: Basecamp
  type: Website
  url: https://basecamp.com/
- group: docs
  title: Basecamp API Documentation
  type: Documentation
  url: https://github.com/basecamp/bc3-api
- group: start
  title: 37signals Launchpad (App Registration)
  type: Signup
  url: https://launchpad.37signals.com/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://basecamp.com/about/policies/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://basecamp.com/about/policies/privacy
- group: design
  href: https://artifacts.apis.io/basecamp/rules/basecamp-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/basecamp-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/basecamp/vocabulary/basecamp-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/basecamp-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/basecamp/json-ld/basecamp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/basecamp-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://basecamp.com/integrations
- group: commercial
  href: https://artifacts.apis.io/basecamp/terms/basecamp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/basecamp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/basecamp/privacy/basecamp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/basecamp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/basecamp/eligibility/basecamp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/basecamp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/basecamp/data-license/basecamp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/basecamp-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/hey-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/basecamp-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/house-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/writebook-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/basecamp-local-agent-connector
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/fizzy-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/rails-to-rust
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/basecamp/banyan
created: '2024-01-01'
description: Basecamp is a project management and team collaboration platform developed by 37signals. The Basecamp REST API (bc3-api) provides programmatic access to projects, to-do lists, messages, documents, schedules, and team members. OAuth2 authentication via the 37signals Launchpad is required. The API returns JSON and is documented on GitHub at github.com/basecamp/bc3-api.
examples:
- key_count: 5
  name: Bucketref Example
  slug: bucketref-example
- key_count: 0
  name: Campfire Example
  slug: campfire-example
- key_count: 11
  name: Campfireline Example
  slug: campfireline-example
- key_count: 1
  name: Campfirelinecreaterequest Example
  slug: campfirelinecreaterequest-example
- key_count: 7
  name: Cardcolumn Example
  slug: cardcolumn-example
- key_count: 3
  name: Cardmoverequest Example
  slug: cardmoverequest-example
- key_count: 0
  name: Cardtable Example
  slug: cardtable-example
- key_count: 0
  name: Comment Example
  slug: comment-example
- key_count: 1
  name: Commentcreaterequest Example
  slug: commentcreaterequest-example
- key_count: 7
  name: Dockitem Example
  slug: dockitem-example
- key_count: 0
  name: Document Example
  slug: document-example
- key_count: 3
  name: Documentcreaterequest Example
  slug: documentcreaterequest-example
- key_count: 1
  name: Error Example
  slug: error-example
- key_count: 0
  name: Message Example
  slug: message-example
- key_count: 5
  name: Messagecreaterequest Example
  slug: messagecreaterequest-example
- key_count: 3
  name: Messageupdaterequest Example
  slug: messageupdaterequest-example
- key_count: 0
  name: Person Example
  slug: person-example
- key_count: 17
  name: Personref Example
  slug: personref-example
- key_count: 1
  name: Positionrequest Example
  slug: positionrequest-example
- key_count: 6
  name: Profileupdaterequest Example
  slug: profileupdaterequest-example
- key_count: 14
  name: Project Example
  slug: project-example
- key_count: 3
  name: Projectaccessrequest Example
  slug: projectaccessrequest-example
- key_count: 4
  name: Projectconstruction Example
  slug: projectconstruction-example
- key_count: 1
  name: Projectconstructionrequest Example
  slug: projectconstructionrequest-example
- key_count: 2
  name: Projectcreaterequest Example
  slug: projectcreaterequest-example
- key_count: 4
  name: Projectupdaterequest Example
  slug: projectupdaterequest-example
- key_count: 12
  name: Recording Example
  slug: recording-example
- key_count: 7
  name: Recurrenceschedule Example
  slug: recurrenceschedule-example
- key_count: 0
  name: Schedule Example
  slug: schedule-example
- key_count: 0
  name: Scheduleentry Example
  slug: scheduleentry-example
- key_count: 7
  name: Scheduleentrycreaterequest Example
  slug: scheduleentrycreaterequest-example
- key_count: 1
  name: Scheduleupdaterequest Example
  slug: scheduleupdaterequest-example
- key_count: 4
  name: Subscription Example
  slug: subscription-example
- key_count: 2
  name: Subscriptionupdaterequest Example
  slug: subscriptionupdaterequest-example
- key_count: 9
  name: Template Example
  slug: template-example
- key_count: 2
  name: Templatecreaterequest Example
  slug: templatecreaterequest-example
- key_count: 0
  name: Todo Example
  slug: todo-example
- key_count: 7
  name: Todocreaterequest Example
  slug: todocreaterequest-example
- key_count: 0
  name: Todolist Example
  slug: todolist-example
- key_count: 2
  name: Todolistcreaterequest Example
  slug: todolistcreaterequest-example
- key_count: 0
  name: Upload Example
  slug: upload-example
- key_count: 3
  name: Uploadcreaterequest Example
  slug: uploadcreaterequest-example
- key_count: 2
  name: Uploadupdaterequest Example
  slug: uploadupdaterequest-example
- key_count: 8
  name: Webhook Example
  slug: webhook-example
- key_count: 3
  name: Webhookcreaterequest Example
  slug: webhookcreaterequest-example
- key_count: 3
  name: Webhookupdaterequest Example
  slug: webhookupdaterequest-example
features:
- description: Create and manage projects with team access controls.
  name: Project Management
- description: Hierarchical to-do lists with assignments, due dates, and completion tracking.
  name: To-Do Lists
- description: Threaded message boards for team discussion and announcements.
  name: Message Boards
- description: Real-time group chat within projects.
  name: Campfire Chat
- description: Project calendars with events and milestones.
  name: Schedules
- description: Document and file storage with version history.
  name: File Storage
- description: Real-time event notifications for project activity.
  name: Webhooks
- description: Full REST API with OAuth2 authentication for third-party integrations.
  name: OAuth2 API
finops:
- has_sources: true
  method: derived
  name: Basecamp Finops
  primary_unit: subscription
  service_category: ''
  slug: basecamp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/basecamp.png
integrations:
- name: Zapier
- name: Make (Integromat)
- name: Slack
- name: GitHub
- name: Harvest
- name: Clockify
json_schemas:
- name: CampfireLineCreateRequest
  property_count: 1
  slug: basecamp-campfire-line-create-request
- name: CampfireLine
  property_count: 11
  slug: basecamp-campfire-line
- name: Campfire
  property_count: 13
  slug: basecamp-campfire
- name: CardMoveRequest
  property_count: 3
  slug: basecamp-card-move-request
- name: CardTable
  property_count: 13
  slug: basecamp-card-table
- name: CommentCreateRequest
  property_count: 1
  slug: basecamp-comment-create-request
- name: Comment
  property_count: 15
  slug: basecamp-comment
- name: DocumentCreateRequest
  property_count: 3
  slug: basecamp-document-create-request
- name: Document
  property_count: 16
  slug: basecamp-document
- name: Identity
  property_count: 3
  slug: basecamp-identity
- name: MessageCreateRequest
  property_count: 5
  slug: basecamp-message-create-request
- name: Message
  property_count: 17
  slug: basecamp-message
- name: MessageUpdateRequest
  property_count: 3
  slug: basecamp-message-update-request
- name: Person
  property_count: 22
  slug: basecamp-person
- name: PositionRequest
  property_count: 1
  slug: basecamp-position-request
- name: ProfileUpdateRequest
  property_count: 6
  slug: basecamp-profile-update-request
- name: ProjectAccessRequest
  property_count: 3
  slug: basecamp-project-access-request
- name: ProjectConstructionRequest
  property_count: 1
  slug: basecamp-project-construction-request
- name: ProjectConstruction
  property_count: 4
  slug: basecamp-project-construction
- name: ProjectCreateRequest
  property_count: 2
  slug: basecamp-project-create-request
- name: Basecamp Project
  property_count: 14
  slug: basecamp-project
- name: ProjectUpdateRequest
  property_count: 4
  slug: basecamp-project-update-request
- name: Recording
  property_count: 12
  slug: basecamp-recording
- name: RefreshTokenRequest
  property_count: 4
  slug: basecamp-refresh-token-request
- name: ScheduleEntryCreateRequest
  property_count: 7
  slug: basecamp-schedule-entry-create-request
- name: ScheduleEntry
  property_count: 20
  slug: basecamp-schedule-entry
- name: Schedule
  property_count: 15
  slug: basecamp-schedule
- name: ScheduleUpdateRequest
  property_count: 1
  slug: basecamp-schedule-update-request
- name: Subscription
  property_count: 4
  slug: basecamp-subscription
- name: SubscriptionUpdateRequest
  property_count: 2
  slug: basecamp-subscription-update-request
- name: TemplateCreateRequest
  property_count: 2
  slug: basecamp-template-create-request
- name: Template
  property_count: 9
  slug: basecamp-template
- name: TodoCreateRequest
  property_count: 7
  slug: basecamp-todo-create-request
- name: TodoListCreateRequest
  property_count: 2
  slug: basecamp-todo-list-create-request
- name: TodoList
  property_count: 19
  slug: basecamp-todo-list
- name: Todo
  property_count: 22
  slug: basecamp-todo
- name: TokenRequest
  property_count: 5
  slug: basecamp-token-request
- name: TokenResponse
  property_count: 4
  slug: basecamp-token-response
- name: UploadCreateRequest
  property_count: 3
  slug: basecamp-upload-create-request
- name: Upload
  property_count: 21
  slug: basecamp-upload
- name: UploadUpdateRequest
  property_count: 2
  slug: basecamp-upload-update-request
- name: WebhookCreateRequest
  property_count: 3
  slug: basecamp-webhook-create-request
- name: Basecamp Webhook Payload
  property_count: 6
  slug: basecamp-webhook-payload
- name: Webhook
  property_count: 8
  slug: basecamp-webhook
- name: WebhookUpdateRequest
  property_count: 3
  slug: basecamp-webhook-update-request
- name: BucketRef
  property_count: 5
  slug: bucketref
- name: Campfire
  property_count: 1
  slug: campfire
- name: CampfireLine
  property_count: 11
  slug: campfireline
- name: CampfireLineCreateRequest
  property_count: 1
  slug: campfirelinecreaterequest
- name: CardColumn
  property_count: 7
  slug: cardcolumn
- name: CardMoveRequest
  property_count: 3
  slug: cardmoverequest
- name: CardTable
  property_count: 1
  slug: cardtable
- name: Comment
  property_count: 3
  slug: comment
- name: CommentCreateRequest
  property_count: 1
  slug: commentcreaterequest
- name: DockItem
  property_count: 7
  slug: dockitem
- name: Document
  property_count: 4
  slug: document
- name: DocumentCreateRequest
  property_count: 3
  slug: documentcreaterequest
- name: Error
  property_count: 1
  slug: error
- name: Message
  property_count: 5
  slug: message
- name: MessageCreateRequest
  property_count: 5
  slug: messagecreaterequest
- name: MessageUpdateRequest
  property_count: 3
  slug: messageupdaterequest
- name: Person
  property_count: 5
  slug: person
- name: PersonRef
  property_count: 17
  slug: personref
- name: PositionRequest
  property_count: 1
  slug: positionrequest
- name: ProfileUpdateRequest
  property_count: 6
  slug: profileupdaterequest
- name: Project
  property_count: 14
  slug: project
- name: ProjectAccessRequest
  property_count: 3
  slug: projectaccessrequest
- name: ProjectConstruction
  property_count: 4
  slug: projectconstruction
- name: ProjectConstructionRequest
  property_count: 1
  slug: projectconstructionrequest
- name: ProjectCreateRequest
  property_count: 2
  slug: projectcreaterequest
- name: ProjectUpdateRequest
  property_count: 4
  slug: projectupdaterequest
- name: Recording
  property_count: 12
  slug: recording
- name: RecurrenceSchedule
  property_count: 7
  slug: recurrenceschedule
- name: Schedule
  property_count: 3
  slug: schedule
- name: ScheduleEntry
  property_count: 8
  slug: scheduleentry
- name: ScheduleEntryCreateRequest
  property_count: 7
  slug: scheduleentrycreaterequest
- name: ScheduleUpdateRequest
  property_count: 1
  slug: scheduleupdaterequest
- name: Subscription
  property_count: 4
  slug: subscription
- name: SubscriptionUpdateRequest
  property_count: 2
  slug: subscriptionupdaterequest
- name: Template
  property_count: 9
  slug: template
- name: TemplateCreateRequest
  property_count: 2
  slug: templatecreaterequest
- name: Todo
  property_count: 10
  slug: todo
- name: TodoCreateRequest
  property_count: 7
  slug: todocreaterequest
- name: TodoList
  property_count: 7
  slug: todolist
- name: TodoListCreateRequest
  property_count: 2
  slug: todolistcreaterequest
- name: Upload
  property_count: 9
  slug: upload
- name: UploadCreateRequest
  property_count: 3
  slug: uploadcreaterequest
- name: UploadUpdateRequest
  property_count: 2
  slug: uploadupdaterequest
- name: Webhook
  property_count: 8
  slug: webhook
- name: WebhookCreateRequest
  property_count: 3
  slug: webhookcreaterequest
- name: WebhookUpdateRequest
  property_count: 3
  slug: webhookupdaterequest
json_structures:
- name: Bucketref Structure
  property_count: 0
  slug: bucketref-structure
- name: Campfire Structure
  property_count: 0
  slug: campfire-structure
- name: Campfireline Structure
  property_count: 0
  slug: campfireline-structure
- name: Campfirelinecreaterequest Structure
  property_count: 0
  slug: campfirelinecreaterequest-structure
- name: Cardcolumn Structure
  property_count: 0
  slug: cardcolumn-structure
- name: Cardmoverequest Structure
  property_count: 0
  slug: cardmoverequest-structure
- name: Cardtable Structure
  property_count: 0
  slug: cardtable-structure
- name: Comment Structure
  property_count: 0
  slug: comment-structure
- name: Commentcreaterequest Structure
  property_count: 0
  slug: commentcreaterequest-structure
- name: Dockitem Structure
  property_count: 0
  slug: dockitem-structure
- name: Document Structure
  property_count: 0
  slug: document-structure
- name: Documentcreaterequest Structure
  property_count: 0
  slug: documentcreaterequest-structure
- name: Error Structure
  property_count: 0
  slug: error-structure
- name: Message Structure
  property_count: 0
  slug: message-structure
- name: Messagecreaterequest Structure
  property_count: 0
  slug: messagecreaterequest-structure
- name: Messageupdaterequest Structure
  property_count: 0
  slug: messageupdaterequest-structure
- name: Person Structure
  property_count: 0
  slug: person-structure
- name: Personref Structure
  property_count: 0
  slug: personref-structure
- name: Positionrequest Structure
  property_count: 0
  slug: positionrequest-structure
- name: Profileupdaterequest Structure
  property_count: 0
  slug: profileupdaterequest-structure
- name: Project Structure
  property_count: 0
  slug: project-structure
- name: Projectaccessrequest Structure
  property_count: 0
  slug: projectaccessrequest-structure
- name: Projectconstruction Structure
  property_count: 0
  slug: projectconstruction-structure
- name: Projectconstructionrequest Structure
  property_count: 0
  slug: projectconstructionrequest-structure
- name: Projectcreaterequest Structure
  property_count: 0
  slug: projectcreaterequest-structure
- name: Projectupdaterequest Structure
  property_count: 0
  slug: projectupdaterequest-structure
- name: Recording Structure
  property_count: 0
  slug: recording-structure
- name: Recurrenceschedule Structure
  property_count: 0
  slug: recurrenceschedule-structure
- name: Schedule Structure
  property_count: 0
  slug: schedule-structure
- name: Scheduleentry Structure
  property_count: 0
  slug: scheduleentry-structure
- name: Scheduleentrycreaterequest Structure
  property_count: 0
  slug: scheduleentrycreaterequest-structure
- name: Scheduleupdaterequest Structure
  property_count: 0
  slug: scheduleupdaterequest-structure
- name: Subscription Structure
  property_count: 0
  slug: subscription-structure
- name: Subscriptionupdaterequest Structure
  property_count: 0
  slug: subscriptionupdaterequest-structure
- name: Template Structure
  property_count: 0
  slug: template-structure
- name: Templatecreaterequest Structure
  property_count: 0
  slug: templatecreaterequest-structure
- name: Todo Structure
  property_count: 0
  slug: todo-structure
- name: Todocreaterequest Structure
  property_count: 0
  slug: todocreaterequest-structure
- name: Todolist Structure
  property_count: 0
  slug: todolist-structure
- name: Todolistcreaterequest Structure
  property_count: 0
  slug: todolistcreaterequest-structure
- name: Upload Structure
  property_count: 0
  slug: upload-structure
- name: Uploadcreaterequest Structure
  property_count: 0
  slug: uploadcreaterequest-structure
- name: Uploadupdaterequest Structure
  property_count: 0
  slug: uploadupdaterequest-structure
- name: Webhook Structure
  property_count: 0
  slug: webhook-structure
- name: Webhookcreaterequest Structure
  property_count: 0
  slug: webhookcreaterequest-structure
- name: Webhookupdaterequest Structure
  property_count: 0
  slug: webhookupdaterequest-structure
jsonld:
- class_count: 0
  name: Basecamp Context
  property_count: 124
  slug: basecamp-context
layout: provider
modified: '2026-05-19'
name: Basecamp
nav: Providers
network: true
overview: 'Basecamp publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Webhooks, Authorization API, Campfires API, and 17 more. Tagged areas include Collaboration, Project Management, REST, Software-as-a-Service, and Team Communication.


  The Basecamp catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Basecamp''s developer surface includes support, pricing, getting-started guide, authentication, documentation, signup flow, and 49 more developer resources.'
plans:
- name: Basecamp Plans Pricing
  plan_count: 1
  slug: basecamp-plans-pricing
- name: Basecamp Price Estimates
  plan_count: 0
  slug: basecamp-price-estimates
random_paper: 28
rate_limits:
- limit_count: 2
  name: Basecamp Rate Limits
  slug: basecamp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Basecamp — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: basecamp-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Basecamp — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: basecamp-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Basecamp API Rules
  rule_count: 69
  severity_counts:
    error: 56
    hint: 0
    info: 7
    warn: 6
  slug: basecamp-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Basecamp API Rules
  rule_count: 22
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 12
  slug: basecamp-spectral-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.64
  coverage:
    artifact_dirs: 42
    catalog_earned: 76.0
    catalog_earned_first_party: 8.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 74.8
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/basecamp/basecamp-2026-06-20T173011.png
security:
- kind: authentication
  name: Basecamp Authentication
  slug: basecamp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Basecamp Domain Security
  slug: basecamp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Basecamp Vulnerability Disclosure
  slug: basecamp-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Basecamp Trust Center
  slug: basecamp-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 4
skills:
- name: basecamp-create-and-complete-todo
  slug: basecamp-create-and-complete-todo
  url: https://artifacts.apis.io/basecamp/skills/basecamp-create-and-complete-todo.md
- name: basecamp-create-and-manage-todo-list
  slug: basecamp-create-and-manage-todo-list
  url: https://artifacts.apis.io/basecamp/skills/basecamp-create-and-manage-todo-list.md
- name: basecamp-messages-create-and-retrieve
  slug: basecamp-messages-create-and-retrieve
  url: https://artifacts.apis.io/basecamp/skills/basecamp-messages-create-and-retrieve.md
- name: basecamp-webhook-management
  slug: basecamp-webhook-management
  url: https://artifacts.apis.io/basecamp/skills/basecamp-webhook-management.md
slug: basecamp
tags:
- Collaboration
- Project Management
- REST
- Software-as-a-Service
- Team Communication
use_cases:
- description: Track sprints, bugs, and feature development with to-do lists.
  name: Software Development
- description: Manage client deliverables, approvals, and communications.
  name: Client Projects
- description: Asynchronous team communication and project coordination.
  name: Remote Team Collaboration
- description: Automate project workflows and reporting via REST API.
  name: Project Automation
- description: Multi-client project organization for agencies and consultancies.
  name: Agency Project Management
website: https://basecamp.com/
---
