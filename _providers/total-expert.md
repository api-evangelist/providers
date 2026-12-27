---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: Total Expert Agentic Access
  operation_count: 129
  slug: total-expert-agentic-access
  summary_line: 129 operations · 57 acting
api_count: 1
apis:
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Account Endpoints API from Total Expert — 7 operation(s) for account endpoints.
  name: Total Expert Account Endpoints API
  phrasing_intents:
  - id: fetchAccount
    intent: Get one account
    question: How do I look up a single account by ID?
  - id: updateAccount
    intent: Update an account
    question: Can I change an existing account's details?
  - id: fetchAccounts
    intent: List accounts
    question: How do I list all accounts in the system?
  - id: createAccounts
    intent: Create an account
    question: How do I add a new account to the system?
  - id: fetchAccountType
    intent: Get an account type
    question: What attributes does a given account type have?
  - id: updateAccountType
    intent: Update an account type
    question: How do I change the attributes of an account type?
  - id: fetchAccountTypes
    intent: List account types
    question: How do I list all account types?
  - id: createAccountType
    intent: Create an account type
    question: How do I add a new account type for a contact type?
  phrasing_ops: 13
  slug: total-expert-account-endpoints-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Activity Endpoints API from Total Expert — 2 operation(s) for activity endpoints.
  name: Total Expert Activity Endpoints API
  phrasing_intents:
  - id: fetchActivities
    intent: List activities
    question: What activities have been logged for a contact?
  - id: fetchActivity
    intent: Get one activity
    question: Can I fetch a single activity by its ID?
  phrasing_ops: 2
  slug: total-expert-activity-endpoints-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The ALM Leads (formerly Lead Opportunities) API from Total Expert — 2 operation(s) for alm leads (formerly lead opportunities).
  name: Total Expert ALM Leads (formerly Lead Opportunities) API
  phrasing_intents:
  - id: fetchLeadOpportunity
    intent: Get a lead opportunity
    question: What details are stored on a lead opportunity?
  - id: updateLeadOpportunity2
    intent: Update a lead opportunity
    question: Can I change a lead's status or notes?
  - id: createLeadOpportunity
    intent: Create a lead opportunity
    question: How do I create a lead opportunity?
  phrasing_ops: 3
  slug: total-expert-alm-leads-formerly-lead-opportunities-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Authentication API from Total Expert — 1 operation(s) for authentication.
  name: Total Expert Authentication API
  phrasing_intents:
  - id: fetchATokenFromClientCredentialsGrant
    intent: Get an access token from client credentials
    question: How do I get an access token for the Total Expert API using my client ID and secret?
  phrasing_ops: 1
  slug: total-expert-authentication-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Contact Endpoints API from Total Expert — 21 operation(s) for contact endpoints.
  name: Total Expert Contact Endpoints API
  phrasing_intents:
  - id: fetchContact
    intent: Get a contact by ID
    question: How do I look up one contact's details by their ID?
  - id: updateContact
    intent: Update a contact
    question: How do I change a contact's name or email?
  - id: deleteContact
    intent: Delete a contact
    question: How do I delete a contact?
  - id: fetchContacts
    intent: List contacts
    question: How do I page through all my contacts?
  - id: createContactAsAdmin
    intent: Create a contact as an admin
    question: How do I create a new contact as an organization admin?
  - id: grantConsentOnUpdate
    intent: Grant consent on an update
    question: How do I grant consent on an update?
  - id: fetchContactGroup
    intent: Get a contact group
    question: How do I look up a contact group by its ID?
  - id: updateContactGroup
    intent: Update a contact group
    question: How do I change a contact group's name?
  phrasing_ops: 40
  slug: total-expert-contact-endpoints-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Email APIs API from Total Expert — 4 operation(s) for email apis.
  name: Total Expert Email APIs API
  phrasing_intents:
  - id: archiveEmailEncodedIdOrgidMsgid
    intent: Get an archived email by encoded id
    question: Can I read an archived email when I only have the org id and msg id combined?
  - id: archiveEmailRawNumericMsgid
    intent: Get an archived email by numeric id
    question: How do I pull an archived email when I only know its message id?
  - id: emailTemplateRenderByTemplateId
    intent: Render a saved email template by its ID
    question: Can I preview a saved email template by its template ID with the placeholders filled in for a sender and recipient?
  - id: postUserImages
    intent: Upload a user's profile image
    question: How do I upload a profile photo for a team member?
  phrasing_ops: 4
  slug: total-expert-email-apis-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Email Unsubscribes API from Total Expert — 3 operation(s) for email unsubscribes.
  name: Total Expert Email Unsubscribes API
  phrasing_intents:
  - id: fetchEmailDomains
    intent: List sending email domains
    question: Which email domains is my campaign email going out from?
  - id: createEmailUnsubscribe
    intent: Change an email's subscription status
    question: How do I unsubscribe an email address from Total Expert messages?
  - id: fetchEmailUnsubscribes
    intent: List email unsubscribes
    question: Which email addresses have unsubscribed from our emails?
  - id: fetchEmailUnsubscribe
    intent: Get one email unsubscribe
    question: When did a specific email unsubscribe?
  phrasing_ops: 4
  slug: total-expert-email-unsubscribes-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Entities API from Total Expert — 3 operation(s) for entities.
  name: Total Expert Entities API
  phrasing_intents:
  - id: fetchEntity
    intent: Get an entity by ID
    question: How do I look up one person or organization in Total Expert by its ID?
  - id: updateEntity
    intent: Update an existing entity
    question: How do I change an existing person or organization record?
  - id: deleteEntity
    intent: Delete an entity
    question: How do I delete a person or organization record?
  - id: fetchEntities
    intent: List entities
    question: How do I page through all the people and organizations in Total Expert?
  - id: createEntityAsAdmin
    intent: Create an entity
    question: How do I create a new person or organization record?
  - id: fetchEntityRelationshipTypes
    intent: List entity relationship types
    question: What kinds of relationships can I set up between entities?
  phrasing_ops: 6
  slug: total-expert-entities-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Heartbeat API from Total Expert — 2 operation(s) for heartbeat.
  name: Total Expert Heartbeat API
  phrasing_intents:
  - id: fetchHeartbeat
    intent: Check the API is up with a heartbeat
    question: Is the API up and responding right now?
  - id: fetchTeapot
    intent: Check whether the API is a teapot
    question: Is the API actually a teapot?
  phrasing_ops: 2
  slug: total-expert-heartbeat-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Insight Endpoints API from Total Expert — 3 operation(s) for insight endpoints.
  name: Total Expert Insight Endpoints API
  phrasing_intents:
  - id: fetchInsightTypes
    intent: List insight types
    question: What insight types can I create?
  - id: fetchInsight
    intent: Get an insight
    question: How do I read one insight by ID?
  - id: fetchInsights
    intent: List insights
    question: Which insights exist in my account?
  - id: createInsightAsAdmin
    intent: Create an insight as admin
    question: How do I create an insight as an organization admin?
  phrasing_ops: 4
  slug: total-expert-insight-endpoints-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Lead Opportunities (New) API from Total Expert — 2 operation(s) for lead opportunities (new).
  name: Total Expert Lead Opportunities (New) API
  phrasing_intents:
  - id: missingRequiredFields
    intent: Create a lead opportunity with missing fields
    question: What happens if I create a lead opportunity without a first name or last name?
  - id: invalidFilterExpression
    intent: List lead opportunities with an invalid filter
    question: Why does a lead opportunity filter return a syntax error?
  - id: getLeadOpportunityById
    intent: Get a lead opportunity by ID
    question: How do I look up one lead opportunity by its ID?
  - id: updateLeadOpportunity
    intent: Update a lead opportunity
    question: Can I change the stage of an existing lead opportunity?
  phrasing_ops: 4
  slug: total-expert-lead-opportunities-new-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Loan Endpoints API from Total Expert — 10 operation(s) for loan endpoints.
  name: Total Expert Loan Endpoints API
  phrasing_intents:
  - id: fetchLoan
    intent: Get a loan
    question: How do I look up one loan by its ID?
  - id: updateLoan
    intent: Update a loan
    question: Can I change the details of an existing loan?
  - id: deleteLoan
    intent: Delete a loan
    question: How do I delete a loan?
  - id: fetchLoans
    intent: List loans
    question: Which loans are in the system?
  - id: createLoanAsAdmin
    intent: Create a loan as an admin
    question: How do I create a loan as an admin?
  - id: fetchLoanType
    intent: Get a loan type
    question: How do I look up one loan type by ID?
  - id: fetchLoanTypes
    intent: List loan types
    question: Which loan types are available?
  - id: createLoanType
    intent: Create a loan type
    question: How do I add a new loan type for my mortgage programs?
  phrasing_ops: 17
  slug: total-expert-loan-endpoints-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Scenarios API from Total Expert — 2 operation(s) for scenarios.
  name: Total Expert Scenarios API
  phrasing_intents:
  - id: fetchScenario
    intent: Get a scenario by ID
    question: How do I look up one scenario by its ID?
  - id: updateScenario
    intent: Update a scenario
    question: How do I edit an existing scenario?
  - id: deleteScenario
    intent: Delete a scenario
    question: How do I delete a scenario?
  - id: fetchScenarios
    intent: List scenarios
    question: Which scenarios are available to me?
  - id: createScenarioAsAdmin
    intent: Create a scenario
    question: How do I create a new scenario?
  phrasing_ops: 5
  slug: total-expert-scenarios-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Schema Endpoints API from Total Expert — 2 operation(s) for schema endpoints.
  name: Total Expert Schema Endpoints API
  phrasing_intents:
  - id: fetchCustomFieldSchema
    intent: Get the custom field schema
    question: What custom fields are defined in my organization?
  - id: fetchLoanParticipantRolesSchema
    intent: Get the loan participant roles schema
    question: What loan participant roles are defined for my organization?
  phrasing_ops: 2
  slug: total-expert-schema-endpoints-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The SMS Opting API from Total Expert — 2 operation(s) for sms opting.
  name: Total Expert SMS Opting API
  phrasing_intents:
  - id: createOptIn
    intent: Record a phone number as opted in to SMS
    question: How do I add a contact's phone number to my SMS text list?
  - id: createOptOut
    intent: Record a phone number as opted out of SMS
    question: How do I remove a phone number from my SMS text list?
  phrasing_ops: 2
  slug: total-expert-sms-opting-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The User Endpoints API from Total Expert — 9 operation(s) for user endpoints.
  name: Total Expert User Endpoints API
  phrasing_intents:
  - id: fetchUser
    intent: Get a user by ID
    question: How do I look up one user's details by their ID?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's role or team?
  - id: fetchUsers
    intent: List users
    question: How do I list all users in the system?
  - id: createUsers
    intent: Create a user
    question: How do I add a new user with an email and role?
  - id: fetchUserRoles
    intent: List user roles
    question: What user roles exist in the system?
  - id: fetchUserRole
    intent: Get a user role
    question: How do I look up one user role by ID?
  - id: fetchPermissionsForUserRole
    intent: Get a role's permissions
    question: Which permissions does a given user role grant?
  - id: fetchTeam
    intent: Get a team
    question: How do I look up one team by ID?
  phrasing_ops: 14
  slug: total-expert-user-endpoints-api
- baseURL: https://public.totalexpert.net/v1
  baseurl_source: declared
  description: The Webhooks API from Total Expert — 3 operation(s) for webhooks.
  name: Total Expert Webhooks API
  phrasing_intents:
  - id: fetchWebhookActions
    intent: List webhook actions I can subscribe to
    question: Which actions can I subscribe to for webhooks?
  - id: createWebhookSubscription
    intent: Subscribe to webhook actions
    question: How do I start receiving webhooks when contacts are created?
  - id: fetchWebhookSubscriptions
    intent: List my webhook subscriptions
    question: Which webhook subscriptions do I have set up?
  - id: fetchWebhookSubscription
    intent: Get one webhook subscription
    question: What actions and URL does a specific webhook subscription use?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop webhooks being sent to my URL?
  - id: updateWebhookSubscription
    intent: Rotate a webhook subscription's secret
    question: How do I rotate the secret on an existing webhook subscription?
  phrasing_ops: 6
  slug: total-expert-webhooks-api
artifact_total: 65
asyncapis:
- description: ''
  name: Total Expert Webhooks
  slug: total-expert-webhooks
collections:
- collection_type: postman
  name: Total Expert Public Account Endpoints API
  slug: postman-total-expert-account-endpoints-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Activity Endpoints API
  slug: postman-total-expert-activity-endpoints-api
- collection_type: postman
  name: Total Expert Public Account Endpoints ALM Leads (formerly Lead Opportunities) API
  slug: postman-total-expert-alm-leads-formerly-lead-opportunities-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Authentication API
  slug: postman-total-expert-authentication-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Contact Endpoints API
  slug: postman-total-expert-contact-endpoints-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Email APIs API
  slug: postman-total-expert-email-apis-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Email Unsubscribes API
  slug: postman-total-expert-email-unsubscribes-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Entities API
  slug: postman-total-expert-entities-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Heartbeat API
  slug: postman-total-expert-heartbeat-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Insight Endpoints API
  slug: postman-total-expert-insight-endpoints-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Lead Opportunities (New) API
  slug: postman-total-expert-lead-opportunities-new-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Loan Endpoints API
  slug: postman-total-expert-loan-endpoints-api
- collection_type: postman
  name: Total Expert Public API
  slug: postman-total-expert-public-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Scenarios API
  slug: postman-total-expert-scenarios-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Schema Endpoints API
  slug: postman-total-expert-schema-endpoints-api
- collection_type: postman
  name: Total Expert Public Account Endpoints SMS Opting API
  slug: postman-total-expert-sms-opting-api
- collection_type: postman
  name: Total Expert Public Account Endpoints User Endpoints API
  slug: postman-total-expert-user-endpoints-api
- collection_type: postman
  name: Total Expert Public Account Endpoints Webhooks API
  slug: postman-total-expert-webhooks-api
- collection_type: open
  name: Total Expert Public Account Endpoints API
  slug: open-total-expert-account-endpoints-api
- collection_type: open
  name: Total Expert Public Account Endpoints Activity Endpoints API
  slug: open-total-expert-activity-endpoints-api
- collection_type: open
  name: Total Expert Public Account Endpoints ALM Leads (formerly Lead Opportunities) API
  slug: open-total-expert-alm-leads-formerly-lead-opportunities-api
- collection_type: open
  name: Total Expert Public Account Endpoints Authentication API
  slug: open-total-expert-authentication-api
- collection_type: open
  name: Total Expert Public Account Endpoints Contact Endpoints API
  slug: open-total-expert-contact-endpoints-api
- collection_type: open
  name: Total Expert Public Account Endpoints Email APIs API
  slug: open-total-expert-email-apis-api
- collection_type: open
  name: Total Expert Public Account Endpoints Email Unsubscribes API
  slug: open-total-expert-email-unsubscribes-api
- collection_type: open
  name: Total Expert Public Account Endpoints Entities API
  slug: open-total-expert-entities-api
- collection_type: open
  name: Total Expert Public Account Endpoints Heartbeat API
  slug: open-total-expert-heartbeat-api
- collection_type: open
  name: Total Expert Public Account Endpoints Insight Endpoints API
  slug: open-total-expert-insight-endpoints-api
- collection_type: open
  name: Total Expert Public Account Endpoints Lead Opportunities (New) API
  slug: open-total-expert-lead-opportunities-new-api
- collection_type: open
  name: Total Expert Public Account Endpoints Loan Endpoints API
  slug: open-total-expert-loan-endpoints-api
- collection_type: open
  name: Total Expert Public Account Endpoints Scenarios API
  slug: open-total-expert-scenarios-api
- collection_type: open
  name: Total Expert Public Account Endpoints Schema Endpoints API
  slug: open-total-expert-schema-endpoints-api
- collection_type: open
  name: Total Expert Public Account Endpoints SMS Opting API
  slug: open-total-expert-sms-opting-api
- collection_type: open
  name: Total Expert Public Account Endpoints User Endpoints API
  slug: open-total-expert-user-endpoints-api
- collection_type: open
  name: Total Expert Public Account Endpoints Webhooks API
  slug: open-total-expert-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/total-expert/rules/total-expert-rules.yml
  title: ''
  type: Spectral
  url: rules/total-expert-rules.yml
- group: other
  href: https://artifacts.apis.io/total-expert/hosts/total-expert-hosts.yml
  title: ''
  type: Hosts
  url: hosts/total-expert-hosts.yml
- group: build
  href: https://artifacts.apis.io/total-expert/integrations/total-expert-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/total-expert-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/total-expert/vendors/total-expert-vendors.yml
  title: ''
  type: Vendors
  url: vendors/total-expert-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.totalexpert.com/resources/news
- group: other
  title: ''
  type: Leadership
  url: https://www.totalexpert.com/leadership
- group: company
  title: ''
  type: BlogRSS
  url: https://www.totalexpert.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/total-expert/capabilities/total-expert-capability-edges.yml
  title: Total Expert Business Capability Map
  type: CapabilityMap
  url: capabilities/total-expert-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/total-expert/overview
- group: company
  title: ''
  type: Website
  url: https://www.totalexpert.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.totalexpert.net
- group: docs
  title: ''
  type: Documentation
  url: https://documenter.getpostman.com/view/1929166/total-expert-public-api/6Z2RYyU
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/1929166/total-expert-public-api/6Z2RYyU
- group: start
  title: ''
  type: GettingStarted
  url: https://public.totalexpert.net/v1/docs/Getting+Started.pdf
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/1929166/total-expert-public-api/6Z2RYyU
- group: operate
  title: ''
  type: Support
  url: https://www.totalexpert.com/services/support
- group: company
  title: ''
  type: Blog
  url: https://www.totalexpert.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TotalExpert
- group: operate
  title: ''
  type: StatusPage
  url: https://status.totalexpert.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.totalexpert.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.totalexpert.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.totalexpert.com/security
- group: auth
  href: https://artifacts.apis.io/total-expert/security/total-expert-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/total-expert-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/total-expert/authentication/total-expert-authentication.yml
  title: ''
  type: Authentication
  url: authentication/total-expert-authentication.yml
- group: auth
  href: https://artifacts.apis.io/total-expert/scopes/total-expert-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/total-expert-scopes.yml
- group: agent
  href: https://artifacts.apis.io/total-expert/agentic-access/total-expert-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/total-expert-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/total-expert/security/total-expert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/total-expert-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/total-expert/mcp/total-expert-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/total-expert-mcp.yml
- group: other
  href: https://artifacts.apis.io/total-expert/overlays/total-expert-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/total-expert-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/total-expert/conformance/total-expert-conformance.yml
  title: ''
  type: Conformance
  url: conformance/total-expert-conformance.yml
- group: design
  href: https://artifacts.apis.io/total-expert/errors/total-expert-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/total-expert-problem-types.yml
- group: design
  href: https://artifacts.apis.io/total-expert/lifecycle/total-expert-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/total-expert-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/total-expert/sandbox/total-expert-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/total-expert-sandbox.yml
- group: design
  href: https://artifacts.apis.io/total-expert/conventions/total-expert-conventions.yml
  title: ''
  type: Conventions
  url: conventions/total-expert-conventions.yml
- group: design
  href: https://artifacts.apis.io/total-expert/conventions/total-expert-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/total-expert-conventions.yml
- group: operate
  href: https://artifacts.apis.io/total-expert/rate-limits/total-expert-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/total-expert-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/total-expert/asyncapi/total-expert-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/total-expert-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/total-expert/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/total-expert/data-model/total-expert-data-model.yml
  title: ''
  type: DataModel
  url: data-model/total-expert-data-model.yml
- group: operate
  href: https://artifacts.apis.io/total-expert/changelog/total-expert-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/total-expert-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://totalexpert.freshdesk.com/support/solutions/22000109162
- group: commercial
  href: https://artifacts.apis.io/total-expert/plans/total-expert-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/total-expert-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/total-expert/components/total-expert-components.yml
  title: ''
  type: Components
  url: components/total-expert-components.yml
- group: design
  href: https://artifacts.apis.io/total-expert/vocabulary/total-expert-te-connect-ppe-schema.yml
  title: ''
  type: Vocabulary
  url: vocabulary/total-expert-te-connect-ppe-schema.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://totalexpert.freshdesk.com/support/home
- group: start
  title: ''
  type: Login
  url: https://totalexpert.net/login
- group: commercial
  href: https://artifacts.apis.io/total-expert/terms/total-expert-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/total-expert-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/total-expert/privacy/total-expert-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/total-expert-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/total-expert/compliance/total-expert-compliance.yml
  title: ''
  type: Attestations
  url: compliance/total-expert-compliance.yml
- group: other
  href: https://artifacts.apis.io/total-expert/eligibility/total-expert-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/total-expert-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/total-expert/ai-preferences/total-expert-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/total-expert-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/total-expert/data-license/total-expert-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/total-expert-data-license.yml
created: '2026-07-17'
description: Total Expert is a fintech CRM and customer-engagement platform built for banks, credit unions, lenders, and mortgage companies. Its Public API is a REST/JSON surface at public.totalexpert.net/v1, secured with OAuth 2.0 (client-credentials for admin integrations, authorization-code for user-level access), covering contacts, leads, loans, insights, surveys, campaigns, users, teams, accounts, and webhook subscriptions, with documented deduplication, pagination, and rate-limit contracts and an isolated sandbox environment for integration partners.
finops:
- has_sources: true
  method: derived
  name: Total Expert Finops
  primary_unit: ''
  service_category: ''
  slug: total-expert-finops
  template: true
image: https://developer.totalexpert.net/img/Total-Expert-Logo-Color.png
layout: provider
modified: '2026-10-06'
name: Total Expert
nav: Providers
network: true
overview: 'Total Expert publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account Endpoints API, Activity Endpoints API, ALM Leads (formerly Lead Opportunities) API, and 14 more. Tagged areas include Company, Fintech, CRM, Marketing Automation, and Mortgage.


  The Total Expert catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Total Expert''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 45 more developer resources.'
plans:
- name: Total Expert Plans Pricing
  plan_count: 0
  slug: total-expert-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Total Expert Rate Limits
  slug: total-expert-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Total Expert API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: total-expert-rules
scopes:
- name: Total Expert Scopes
  scope_count: 5
  slug: total-expert-scopes
  summary_line: 5 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 20.4
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.27
  coverage:
    artifact_dirs: 45
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 45.5
    contract_quality: 59.5
    developer_ergonomics: 69.2
    discoverability: 69.6
    operational_transparency: 59.5
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/total-expert/total-expert-2026-08-17T082415.png
security:
- kind: authentication
  name: Total Expert Authentication
  slug: total-expert-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Total Expert Domain Security
  slug: total-expert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Total Expert Trust Center
  slug: total-expert-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: capture-survey-insights
  slug: total-expert-capture-survey-insights
  url: https://artifacts.apis.io/total-expert/skills/total-expert-capture-survey-insights.md
- name: subscribe-webhooks
  slug: total-expert-subscribe-webhooks
  url: https://artifacts.apis.io/total-expert/skills/total-expert-subscribe-webhooks.md
- name: sync-contacts
  slug: total-expert-sync-contacts
  url: https://artifacts.apis.io/total-expert/skills/total-expert-sync-contacts.md
slug: total-expert
tags:
- Company
- Fintech
- CRM
- Marketing Automation
- Mortgage
- Banking
- Lending
- Customer Engagement
website: https://www.totalexpert.com
---
