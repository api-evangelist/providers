---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.forgerock.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.pingidentity.com/en.html?utm_source=forgerock.com&utm_medium=referral&utm_campaign=fr-blanket-redirect — a different registrable domain (forgerock.com -> pingidentity.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 1
  name: ForgeRock Agentic Access
  operation_count: 176
  slug: forgerock-agentic-access
  summary_line: 176 operations · 77 acting · 1 human-in-the-loop
api_count: 8
apis:
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Request and approve access to resources
  name: ForgeRock Access Requests API
  phrasing_intents:
  - id: listAccessRequests
    intent: List access requests
    question: Which users have requested access to applications or roles?
  - id: createAccessRequest
    intent: Request access to a resource
    question: How do I request access to an application or role?
  - id: getAccessRequest
    intent: Get an access request
    question: What are the details of a specific access request?
  - id: accessRequestAction
    intent: Approve, deny or cancel an access request
    question: How do I approve an access request?
  phrasing_ops: 4
  slug: forgerock-access-requests-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Conduct and manage access review items
  name: ForgeRock Access Reviews API
  phrasing_intents:
  - id: listCertificationItems
    intent: List items in an access review campaign
    question: What entitlement assignments are up for review in a certification campaign?
  - id: getCertificationItem
    intent: Get one item in an access review
    question: What does a single entitlement review item contain?
  - id: reviewCertificationItem
    intent: Approve, revoke or exception an entitlement review item
    question: How do I approve a user's access in an access review?
  phrasing_ops: 3
  slug: forgerock-access-reviews-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Analytics pipeline status and results
  name: ForgeRock Analytics API
  phrasing_intents:
  - id: getAnalyticsStatus
    intent: Check the analytics pipeline status
    question: Is the analytics pipeline currently training or ready?
  - id: listAnalyticsReports
    intent: List analytics reports
    question: What analytics reports are available from completed pipeline runs?
  phrasing_ops: 2
  slug: forgerock-analytics-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Query onboarded application data
  name: ForgeRock Applications API
  phrasing_intents:
  - id: listApplications
    intent: List onboarded applications
    question: Which applications are onboarded into Autonomous Identity?
  - id: getApplication
    intent: Get an onboarded application
    question: What details are stored for one onboarded application?
  phrasing_ops: 2
  slug: forgerock-applications-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Access audit log records
  name: ForgeRock Audit API
  phrasing_intents:
  - id: queryAuditLogs
    intent: Query audit log entries for a topic
    question: How do I see the audit trail for config changes?
  - id: getAuditLogEntry
    intent: Get one audit log entry
    question: What happened in a specific audit event?
  phrasing_ops: 2
  slug: forgerock-audit-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Authenticate users via authentication trees and modules
  name: ForgeRock Authentication API
  phrasing_intents:
  - id: authenticate
    intent: Start or continue a login journey
    question: How do I kick off a login session in a realm?
  - id: authenticateUser
    intent: Log in a user with callbacks
    question: How do I log in a user through an authentication tree?
  phrasing_ops: 2
  slug: forgerock-authentication-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage access certification campaigns
  name: ForgeRock Certifications API
  phrasing_intents:
  - id: listCertifications
    intent: List access certification campaigns
    question: Which access certification campaigns are open for review?
  - id: createCertification
    intent: Create an access certification campaign
    question: How do I start a role certification campaign?
  - id: getCertification
    intent: Get a certification campaign
    question: What are the details of a specific certification campaign?
  - id: patchCertification
    intent: Close or cancel a certification campaign
    question: Can I close a certification campaign early?
  phrasing_ops: 4
  slug: forgerock-certifications-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Company-wide analytics and dashboards
  name: ForgeRock Company View API
  phrasing_intents:
  - id: getCompanyView
    intent: Get company-wide entitlement analytics
    question: What is the overall confidence score distribution across the company?
  phrasing_ops: 1
  slug: forgerock-company-view-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Read and update IDM configuration
  name: ForgeRock Configuration API
  phrasing_intents:
  - id: listConfigurations
    intent: List configuration objects
    question: Which configuration objects are stored in IDM?
  - id: getConfiguration
    intent: Get a configuration object
    question: How do I read one configuration object by its ID?
  - id: updateConfiguration
    intent: Replace a configuration object
    question: How do I overwrite an entire configuration object?
  - id: deleteConfiguration
    intent: Delete a configuration object
    question: How do I delete a configuration object?
  phrasing_ops: 4
  slug: forgerock-configuration-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Query entitlements and confidence scores
  name: ForgeRock Entitlements API
  phrasing_intents:
  - id: listEntitlements
    intent: List entitlements across all applications
    question: Which entitlements exist across all my onboarded applications?
  - id: getEntitlement
    intent: Get details of one entitlement
    question: What confidence score does a particular entitlement have?
  - id: listEntitlementUsers
    intent: List users assigned to an entitlement
    question: Who currently holds a given entitlement?
  - id: getEntitlementRecommendations
    intent: Get users who should get an entitlement
    question: Which users don't have an entitlement but should?
  - id: getGovernanceEntitlement
    intent: List entitlements from the governance catalog
    question: What entitlements are in the centralized governance catalog?
  - id: getGovernanceEntitlementByEntitlementId
    intent: Get a governance entitlement
    question: What are the details of one entitlement in the governance catalog?
  phrasing_ops: 6
  slug: forgerock-entitlements-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Generic LDAP entry operations via HDAP
  name: ForgeRock Entries API
  phrasing_intents:
  - id: listEntries
    intent: List entries in a directory collection
    question: How do I list all entries in a directory collection?
  phrasing_ops: 1
  slug: forgerock-entries-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage group entries in the directory
  name: ForgeRock Groups API
  phrasing_intents:
  - id: listGroups
    intent: List directory groups
    question: Which groups exist in the directory?
  - id: createGroup
    intent: Create a directory group
    question: How do I create a new group in the directory?
  - id: getGroup
    intent: Get a directory group
    question: What members belong to a particular group?
  - id: updateGroup
    intent: Replace a directory group
    question: How do I overwrite a group's members in one request?
  - id: patchGroup
    intent: Add or remove members of a group
    question: How do I add a single member to a group without resending the whole group?
  - id: deleteGroup
    intent: Delete a directory group
    question: How do I remove a group from the directory?
  phrasing_ops: 6
  slug: forgerock-groups-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Health and status monitoring
  name: ForgeRock Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check if the directory server is alive
    question: Is the directory server up and responding?
  - id: detailedHealthCheck
    intent: Check directory server health with replication state
    question: Is the directory server healthy and how is replication doing?
  phrasing_ops: 2
  slug: forgerock-health-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: CRUD operations on managed identity objects
  name: ForgeRock Managed Objects API
  phrasing_intents:
  - id: listManagedObjects
    intent: List managed objects of a type
    question: How do I list all users in a realm?
  - id: createManagedObject
    intent: Create a managed object
    question: How do I create a new user or role in Identity Cloud?
  - id: getManagedObject
    intent: Get a managed object
    question: How do I read one user or role by ID?
  - id: updateManagedObject
    intent: Replace a managed object
    question: How do I fully replace a user or role record?
  - id: patchManagedObject
    intent: Patch a managed object
    question: How do I change just an email on a user without resending the whole record?
  - id: deleteManagedObject
    intent: Delete a managed object
    question: How do I delete a user or role?
  phrasing_ops: 6
  slug: forgerock-managed-objects-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: CRUD operations on managed role objects
  name: ForgeRock Managed Roles API
  phrasing_intents:
  - id: listManagedRoles
    intent: List managed roles in a realm
    question: Which managed roles exist in my identity cloud realm?
  - id: createManagedRole
    intent: Create a managed role
    question: How do I create a conditional role that grants access only under certain conditions?
  - id: getManagedRole
    intent: Get a managed role
    question: What condition and temporal constraints does a managed role have?
  phrasing_ops: 3
  slug: forgerock-managed-roles-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: CRUD operations on managed user objects
  name: ForgeRock Managed Users API
  phrasing_intents:
  - id: listManagedUsers
    intent: List managed users in a realm
    question: How do I list all the managed users in a realm?
  - id: createManagedUser
    intent: Create a managed user
    question: How do I create a new managed user in a realm?
  - id: getManagedUser
    intent: Get a managed user
    question: How do I look up one managed user by ID?
  - id: updateManagedUser
    intent: Replace a managed user's record
    question: How do I replace every field of a managed user object in one request?
  - id: patchManagedUser
    intent: Partially update a managed user
    question: How do I change just a few fields of a managed user?
  - id: deleteManagedUser
    intent: Delete a managed user
    question: How do I delete a managed user from a realm?
  phrasing_ops: 6
  slug: forgerock-managed-users-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Health check and monitoring endpoints
  name: ForgeRock Monitoring API
  phrasing_intents:
  - id: getMonitoringSummary
    intent: Get a monitoring summary of IG
    question: How many requests has my IG instance handled and what are the response times?
  - id: getEndpointMonitoring
    intent: Get monitoring for one endpoint
    question: How many requests has a specific IG route received and what are its response times?
  - id: getHealthStatus
    intent: Check the IG health status
    question: Is my IG instance up and responding?
  phrasing_ops: 3
  slug: forgerock-monitoring-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage OAuth 2.0 client registrations
  name: ForgeRock OAuth2 Clients API
  phrasing_intents:
  - id: authorizeOAuth2
    intent: Start an OAuth 2.0 authorization flow
    question: How do I send a user to the login page for an OAuth client?
  - id: getAccessToken
    intent: Exchange a code or refresh token for an access token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 2
  slug: forgerock-oauth2-clients-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Inspect live IG configuration objects
  name: ForgeRock Objects API
  phrasing_intents:
  - id: listObjects
    intent: List live IG configuration objects
    question: Which routes, handlers and filters are loaded in my IG runtime?
  - id: getObject
    intent: Get a live IG configuration object
    question: What are the details of a specific route or handler in the IG runtime?
  phrasing_ops: 2
  slug: forgerock-objects-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: OpenID Connect discovery and userinfo
  name: ForgeRock OpenID Connect API
  phrasing_intents:
  - id: oidcUserInfo
    intent: Get claims about the signed-in user
    question: How do I get the claims of the user behind my access token?
  - id: oidcDiscovery
    intent: Get OpenID Connect provider configuration
    question: Where are the OpenID Connect endpoints and supported scopes?
  phrasing_ops: 2
  slug: forgerock-openid-connect-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage authorization policies
  name: ForgeRock Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List authorization policies in a realm
    question: Which authorization policies are defined in a realm?
  - id: createPolicyOrEvaluate
    intent: Create a policy or evaluate policies
    question: How do I create a new authorization policy?
  - id: getPolicy
    intent: Get an authorization policy
    question: What are the conditions of one policy?
  - id: updatePolicy
    intent: Replace an authorization policy
    question: How do I change the conditions of an existing policy?
  - id: deletePolicy
    intent: Delete an authorization policy
    question: How do I remove a policy from a realm?
  phrasing_ops: 5
  slug: forgerock-policies-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage AM realms
  name: ForgeRock Realms API
  phrasing_intents:
  - id: listRealms
    intent: List AM realms
    question: Which authentication realms are configured in my AM deployment?
  - id: createRealm
    intent: Create an AM realm
    question: How do I add a new realm to my AM deployment?
  - id: getRealm
    intent: Get an AM realm's configuration
    question: What are the configuration settings of a specific realm?
  - id: updateRealm
    intent: Update an AM realm's configuration
    question: How do I rename an existing realm or change its parent?
  - id: deleteRealm
    intent: Delete an AM realm
    question: How do I remove a realm from my AM deployment?
  phrasing_ops: 5
  slug: forgerock-realms-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Trigger and manage reconciliation operations
  name: ForgeRock Reconciliation API
  phrasing_intents:
  - id: triggerReconciliation
    intent: Reconcile a sync mapping
    question: How do I kick off a reconciliation for a sync mapping?
  - id: listReconciliations
    intent: List reconciliation runs
    question: What reconciliation runs have happened on my sync mappings?
  - id: getReconciliation
    intent: Get a reconciliation run
    question: How do I see the details of one reconciliation run?
  phrasing_ops: 3
  slug: forgerock-reconciliation-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage resource types for authorization
  name: ForgeRock Resource Types API
  phrasing_intents:
  - id: listResourceTypes
    intent: List resource types for authorization policies
    question: Which resource types are defined for my authorization policies?
  - id: createResourceType
    intent: Create a resource type for authorization policies
    question: How do I define a new resource type for my authorization policies?
  - id: getResourceType
    intent: Get a resource type by UUID
    question: What URL patterns and actions does a given resource type have?
  - id: updateResourceType
    intent: Replace an existing resource type
    question: How do I change the URL patterns of a resource type I already have?
  - id: deleteResourceType
    intent: Delete a resource type by UUID
    question: How do I remove a resource type I no longer use?
  phrasing_ops: 5
  slug: forgerock-resource-types-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage identity governance roles
  name: ForgeRock Roles API
  phrasing_intents:
  - id: listGovernanceRoles
    intent: List governance roles
    question: Which governance roles are used in our access policies?
  phrasing_ops: 1
  slug: forgerock-roles-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage IG route configurations
  name: ForgeRock Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List routes loaded in the IG router
    question: Which routes are currently loaded in my IG router?
  - id: createRoute
    intent: Deploy a new route to the IG router
    question: How do I deploy a new route to my IG router?
  - id: getRoute
    intent: Get a route configuration
    question: What condition and handler does a specific route use?
  - id: updateRoute
    intent: Replace a route configuration
    question: How do I change the condition of an existing route?
  - id: deleteRoute
    intent: Remove a route from the router
    question: How do I remove a route from the IG router?
  phrasing_ops: 5
  slug: forgerock-routes-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Access entitlement assignment rules and justifications
  name: ForgeRock Rules API
  phrasing_intents:
  - id: listRules
    intent: List entitlement assignment rules
    question: Which AI-derived rules explain why a given entitlement is assigned?
  - id: getRule
    intent: Get an entitlement assignment rule
    question: What does a specific assignment rule say about why an entitlement is given?
  phrasing_ops: 2
  slug: forgerock-rules-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage scheduled tasks and jobs
  name: ForgeRock Scheduler API
  phrasing_intents:
  - id: listScheduledJobs
    intent: List scheduled jobs
    question: Which jobs are scheduled in ForgeRock Identity Manager?
  - id: createScheduledJob
    intent: Schedule a job to run
    question: How do I run a service on a cron schedule?
  - id: getScheduledJob
    intent: Get a scheduled job
    question: What schedule and service does a particular scheduled job use?
  - id: updateScheduledJob
    intent: Replace a scheduled job
    question: How do I change the schedule of an existing job?
  - id: deleteScheduledJob
    intent: Delete a scheduled job
    question: How do I remove a scheduled job?
  phrasing_ops: 5
  slug: forgerock-scheduler-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage AM scripts
  name: ForgeRock Scripts API
  phrasing_intents:
  - id: listScripts
    intent: List scripts in a realm
    question: Which JavaScript or Groovy scripts are configured in a realm?
  - id: getScript
    intent: Get a script by UUID
    question: How do I fetch one script's code by its UUID?
  phrasing_ops: 2
  slug: forgerock-scripts-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Retrieve server information and configuration
  name: ForgeRock Server Info API
  phrasing_intents:
  - id: getServerInfo
    intent: Get server information for a realm
    question: What features does the server support in a given realm?
  phrasing_ops: 1
  slug: forgerock-server-info-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Query, validate, and manage authenticated sessions
  name: ForgeRock Sessions API
  phrasing_intents:
  - id: querySessions
    intent: List active sessions in a realm
    question: Which users are still logged in to my realm?
  - id: sessionAction
    intent: Perform an action on a session
    question: How do I log out a user's session by token?
  - id: manageSessions
    intent: Manage sessions through the AM endpoint
    question: Can I get session info or refresh the idle timeout through the AM endpoint?
  phrasing_ops: 3
  slug: forgerock-sessions-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: IG Studio route design endpoints
  name: ForgeRock Studio API
  phrasing_intents:
  - id: listStudioRoutes
    intent: List routes in the IG Studio editor
    question: Which routes can I edit in the IG Studio interface?
  - id: createStudioRoute
    intent: Create a route through the IG Studio API
    question: Can I create a new route through the Studio API with a simple config?
  phrasing_ops: 2
  slug: forgerock-studio-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Trigger on-demand synchronization
  name: ForgeRock Synchronization API
  phrasing_intents:
  - id: triggerSync
    intent: Trigger an on-demand sync of an object
    question: How do I force ForgeRock to sync a changed object right away?
  phrasing_ops: 1
  slug: forgerock-synchronization-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Access objects in connected remote systems
  name: ForgeRock System Objects API
  phrasing_intents:
  - id: listSystemObjects
    intent: List objects from a connected system
    question: How do I list users or groups from a connected HR system?
  - id: getSystemObject
    intent: Get one object from a connected system
    question: How do I fetch a single user from a connected system?
  phrasing_ops: 2
  slug: forgerock-system-objects-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Query user entitlement data and recommendations
  name: ForgeRock Users API
  phrasing_intents:
  - id: listUserEntitlements
    intent: List a user's entitlements with confidence
    question: Which entitlements has a user been granted, and how confident is the system?
  - id: getUserRecommendations
    intent: Get recommended entitlements for a user
    question: What entitlements would an AI model recommend for a user?
  - id: listUsers
    intent: Search directory users
    question: How do I find users in the directory by a filter?
  - id: createUser
    intent: Create a directory user
    question: How do I add a new user to the directory?
  - id: userAction
    intent: Reset or change a user's password
    question: How do I reset a user's password?
  phrasing_ops: 5
  slug: forgerock-users-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage policy violations and segregation of duties
  name: ForgeRock Violations API
  phrasing_intents:
  - id: listViolations
    intent: List segregation of duties and compliance violations
    question: Which users have segregation of duties violations?
  - id: getViolation
    intent: Get a policy violation
    question: What does a specific policy violation record contain?
  - id: violationAction
    intent: Resolve a policy violation
    question: How do I remediate a segregation of duties violation?
  phrasing_ops: 3
  slug: forgerock-violations-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: Manage BPMN workflow processes and tasks
  name: ForgeRock Workflow API
  phrasing_intents:
  - id: listProcessDefinitions
    intent: List workflow process definitions
    question: Which BPMN workflow process definitions are deployed in IDM?
  - id: listProcessInstances
    intent: List active workflow process instances
    question: What workflow processes are running right now?
  - id: createProcessInstance
    intent: Start a workflow process instance
    question: How do I start a new workflow process from a process definition?
  - id: listTaskInstances
    intent: List active workflow task instances
    question: Which user tasks are waiting in running workflows?
  - id: getTaskInstance
    intent: Get a workflow task instance
    question: What details are available for a specific workflow task?
  - id: completeTaskInstance
    intent: Complete a workflow task instance
    question: How do I approve or reject a workflow task?
  phrasing_ops: 6
  slug: forgerock-workflow-api
- baseURL: https://{tenant}.forgeblocks.com
  baseurl_source: declared
  description: OAuth 2.0 token and authorization endpoints
  name: ForgeRock O Auth2 API
  phrasing_intents:
  - id: oAuth2Authorize
    intent: Start an OAuth 2.0 authorization flow
    question: How do I send a user to the login page for an OAuth 2.0 app?
  - id: oAuth2Token
    intent: Exchange credentials for access tokens
    question: How do I get an access token from an authorization code?
  - id: oAuth2TokenInfo
    intent: Introspect an access token
    question: Is this access token still valid and what scope does it have?
  phrasing_ops: 3
  slug: forgerock-oauth2-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Operations related to certificates
  name: ForgeRock Certificates API
  phrasing_intents:
  - id: getCertificates
    intent: List certificates installed in the tenant
    question: Which certificates are installed on my tenant?
  - id: createCertificate
    intent: Upload a certificate to the tenant
    question: How do I upload a new certificate to my tenant?
  - id: deleteCertificateByID
    intent: Delete a tenant certificate
    question: How do I remove a certificate from my tenant?
  - id: getCertificateByID
    intent: Get a tenant certificate
    question: What are the details of one certificate installed on my tenant?
  - id: updateCertificateByID
    intent: Enable or disable a tenant certificate
    question: Can I disable a certificate that is still active?
  phrasing_ops: 5
  slug: forgerock-certificates-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Operations related to content security policy
  name: ForgeRock Content Security Policy API
  phrasing_intents:
  - id: getEnforcedContentSecurityPolicy
    intent: Get the enforced content security policy
    question: What content security policy is currently enforced on my tenant?
  - id: setEnforcedContentSecurityPolicy
    intent: Set the enforced content security policy
    question: How do I change the content security policy that is actively enforced?
  - id: getReportOnlyContentSecurityPolicy
    intent: Get the report-only content security policy
    question: What content security policy is set in report-only mode?
  - id: setReportOnlyContentSecurityPolicy
    intent: Set the report-only content security policy
    question: How do I change the content security policy that only reports violations?
  phrasing_ops: 4
  slug: forgerock-content-security-policy-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Operations related to cookie domains
  name: ForgeRock Cookie Domains API
  phrasing_intents:
  - id: getCookieDomains
    intent: List cookie domains
    question: Which domains are configured for cookies in my PingOne Advanced Identity Cloud tenant?
  - id: setCookieDomains
    intent: Set cookie domains
    question: How do I change which domains are allowed for cookies?
  phrasing_ops: 2
  slug: forgerock-cookie-domains-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Count is used to quickly identify how many variables and secrets are in an environment.
  name: ForgeRock Count API
  phrasing_intents:
  - id: getCount
    intent: Count environment secrets and variables
    question: How many environment secrets and variables are in my PingOne Advanced Identity Cloud environment?
  phrasing_ops: 1
  slug: forgerock-count-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Operations related to certificate signing requests
  name: ForgeRock CSRs API
  phrasing_intents:
  - id: getCertificateSigningRequests
    intent: List certificate signing requests
    question: Which certificate signing requests have I created in PingOne?
  - id: createCertificateSigningRequest
    intent: Create a certificate signing request
    question: How do I generate a CSR for a new SSL certificate?
  - id: deleteCertificateSigningRequestById
    intent: Delete a certificate signing request
    question: Can I delete a CSR I no longer need?
  - id: getCertificateSigningRequestById
    intent: Get a certificate signing request
    question: What details are stored on one CSR?
  - id: updateCertificateSigningRequestById
    intent: Install a certificate on a CSR
    question: How do I complete a CSR by uploading the signed certificate?
  phrasing_ops: 5
  slug: forgerock-csrs-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Operations related to custom domains
  name: ForgeRock Custom Domains API
  phrasing_intents:
  - id: verifyCustomDomains
    intent: Verify a custom domain's CNAME
    question: How do I confirm a custom domain's CNAME record is correct?
  - id: getCustomDomains
    intent: List custom domains for a realm
    question: Which custom domains are configured for my realm?
  - id: setCustomDomains
    intent: Set custom domains for a realm
    question: How do I add a custom domain to my realm?
  phrasing_ops: 3
  slug: forgerock-custom-domains-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Operations related to federation enforcement
  name: ForgeRock Federation Enforcement API
  phrasing_intents:
  - id: getEnforcement
    intent: Get federation enforcement settings
    question: Is federation enforcement currently on?
  - id: setEnforcement
    intent: Set federation enforcement groups
    question: How do I require certain admin groups to use federation?
  phrasing_ops: 2
  slug: forgerock-federation-enforcement-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: API endpoints related to self-service promotions
  name: ForgeRock Promotion API
  phrasing_intents:
  - id: lock
    intent: Lock lower and upper environments before promotion
    question: How do I lock the lower and upper environments before promoting configuration?
  - id: check-lock
    intent: Check the lock status of environments
    question: Are the lower and upper environments locked for promotion?
  - id: unlock
    intent: Unlock environments after promotion
    question: How do I unlock the lower and upper environments after promotion?
  - id: progress
    intent: Check the status of an in-progress promotion
    question: Is a promotion currently in progress?
  - id: start
    intent: Promote configuration from lower to upper environment
    question: How do I promote configuration from the lower environment to the upper environment?
  - id: getLastReport
    intent: Get the last promotion report
    question: What did the last promotion report contain?
  - id: getProvisionalReport
    intent: Preview changes since the last promotion
    question: Can I see what has changed in the lower environment since the last promotion?
  - id: getProvisionalRollbackReport
    intent: Preview changes from a rollback
    question: How would configuration look if I rolled back to the previous promotion?
  phrasing_ops: 11
  slug: forgerock-promotion-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Operations related to release management
  name: ForgeRock Release API
  phrasing_intents:
  - id: getReleaseInfo
    intent: Get the current release version
    question: Which release version is my PingOne Advanced Identity Cloud environment on?
  phrasing_ops: 1
  slug: forgerock-release-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: A restart of Identity Cloud services is used when new variables or secrets have been created and need to be injected into Identity Cloud configuration.
  name: ForgeRock Restart API
  phrasing_intents:
  - id: getRestartStatus
    intent: Check whether a rollout restart is in progress
    question: Is a rollout restart currently running on Identity Cloud?
  - id: restart
    intent: Restart Identity Cloud services
    question: How do I restart Identity Cloud services to pick up new variables?
  phrasing_ops: 2
  slug: forgerock-restart-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Secrets are used to set configuration values that need encrypting. The values may or may not need to be different for each tenant environment. Authorization passwords and authentication signing keys a
  name: ForgeRock Secrets API
  phrasing_intents:
  - id: getAllSecrets
    intent: List secrets in the environment
    question: Which secrets are stored in my PingOne Advanced Identity Cloud environment?
  - id: deleteSecret
    intent: Delete a secret and all its versions
    question: How do I remove a secret and every version of it?
  - id: getSecret
    intent: Get a secret's metadata
    question: What encoding and placeholder use does a secret have?
  - id: actionSecret
    intent: Set a secret's description
    question: Can I add a description to an existing secret?
  - id: createSecret
    intent: Create a secret with a first version
    question: How do I store a new secret and its first version in one call?
  - id: getSecretVersions
    intent: List a secret's versions
    question: What versions exist for a secret?
  - id: createSecretVersion
    intent: Add a new version to a secret
    question: How do I rotate a secret by adding a new version?
  - id: deleteSecretVersion
    intent: Delete a secret version
    question: How do I remove an old secret version?
  phrasing_ops: 10
  slug: forgerock-secrets-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Operations related to single sign-on cookies
  name: ForgeRock SSO Cookie API
  phrasing_intents:
  - id: getSSOCookie
    intent: Get the SSO cookie configuration
    question: What SSO cookie settings are currently configured?
  - id: resetSSOCookie
    intent: Reset the SSO cookie configuration
    question: How do I restore the SSO cookie settings to their defaults?
  - id: setSSOCookie
    intent: Set the SSO cookie configuration
    question: How do I change the SSO cookie settings?
  phrasing_ops: 3
  slug: forgerock-sso-cookie-api
- baseURL: https://openam-example.id.forgerock.io/
  baseurl_source: declared
  description: Variables are used to set configuration values that need to be different for each tenant environment. For example, an external service might need one URL in your development environment, but a differe
  name: ForgeRock Variables API
  phrasing_intents:
  - id: getAllVariables
    intent: List environment variables
    question: What variables are defined in my PingOne environment?
  - id: deleteVariable
    intent: Delete an environment variable
    question: How do I remove an environment variable?
  - id: getVariable
    intent: Get an environment variable
    question: What value does a specific environment variable hold?
  - id: actionVariable
    intent: Set a variable's description
    question: How do I add a description to an environment variable?
  - id: createVariables
    intent: Create or update an environment variable
    question: How do I set a base64-encoded value on an environment variable?
  phrasing_ops: 5
  slug: forgerock-variables-api
artifact_total: 226
collections:
- collection_type: postman
  name: ForgeRock Access Management Access Requests API
  slug: postman-forgerock-access-requests-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Access Reviews API
  slug: postman-forgerock-access-reviews-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Analytics API
  slug: postman-forgerock-analytics-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Applications API
  slug: postman-forgerock-applications-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Audit API
  slug: postman-forgerock-audit-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Authentication API
  slug: postman-forgerock-authentication-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Certifications API
  slug: postman-forgerock-certifications-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Company View API
  slug: postman-forgerock-company-view-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Configuration API
  slug: postman-forgerock-configuration-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Entitlements API
  slug: postman-forgerock-entitlements-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Entries API
  slug: postman-forgerock-entries-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Groups API
  slug: postman-forgerock-groups-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Health API
  slug: postman-forgerock-health-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Managed Objects API
  slug: postman-forgerock-managed-objects-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Managed Roles API
  slug: postman-forgerock-managed-roles-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Managed Users API
  slug: postman-forgerock-managed-users-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Monitoring API
  slug: postman-forgerock-monitoring-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests OAuth2 API
  slug: postman-forgerock-oauth2-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests OAuth2 Clients API
  slug: postman-forgerock-oauth2-clients-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Objects API
  slug: postman-forgerock-objects-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests OpenID Connect API
  slug: postman-forgerock-openid-connect-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Policies API
  slug: postman-forgerock-policies-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Realms API
  slug: postman-forgerock-realms-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Reconciliation API
  slug: postman-forgerock-reconciliation-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Resource Types API
  slug: postman-forgerock-resource-types-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Roles API
  slug: postman-forgerock-roles-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Routes API
  slug: postman-forgerock-routes-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Rules API
  slug: postman-forgerock-rules-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Scheduler API
  slug: postman-forgerock-scheduler-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Scripts API
  slug: postman-forgerock-scripts-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Server Info API
  slug: postman-forgerock-server-info-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Sessions API
  slug: postman-forgerock-sessions-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Studio API
  slug: postman-forgerock-studio-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Synchronization API
  slug: postman-forgerock-synchronization-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests System Objects API
  slug: postman-forgerock-system-objects-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Users API
  slug: postman-forgerock-users-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Violations API
  slug: postman-forgerock-violations-api
- collection_type: postman
  name: ForgeRock Access Management Access Requests Workflow API
  slug: postman-forgerock-workflow-api
- collection_type: open
  name: ForgeRock Access Management API
  slug: open-forgerock-access-management
- collection_type: open
  name: ForgeRock Access Management Access Requests API
  slug: open-forgerock-access-requests-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Analytics API
  slug: open-forgerock-analytics-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Applications API
  slug: open-forgerock-applications-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Audit API
  slug: open-forgerock-audit-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Authentication API
  slug: open-forgerock-authentication-api
- collection_type: open
  name: ForgeRock Autonomous Identity API
  slug: open-forgerock-autonomous-identity
- collection_type: open
  name: ForgeRock Access Management Access Requests Certifications API
  slug: open-forgerock-certifications-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Company View API
  slug: open-forgerock-company-view-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Configuration API
  slug: open-forgerock-configuration-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Entitlements API
  slug: open-forgerock-entitlements-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Entries API
  slug: open-forgerock-entries-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Groups API
  slug: open-forgerock-groups-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Health API
  slug: open-forgerock-health-api
- collection_type: open
  name: ForgeRock Identity Cloud REST API
  slug: open-forgerock-identity-cloud
- collection_type: open
  name: ForgeRock Identity Gateway API
  slug: open-forgerock-identity-gateway
- collection_type: open
  name: ForgeRock Identity Governance API
  slug: open-forgerock-identity-governance
- collection_type: open
  name: ForgeRock Identity Management API
  slug: open-forgerock-identity-management
- collection_type: open
  name: ForgeRock Access Management Access Requests Managed Objects API
  slug: open-forgerock-managed-objects-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Managed Roles API
  slug: open-forgerock-managed-roles-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Managed Users API
  slug: open-forgerock-managed-users-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Monitoring API
  slug: open-forgerock-monitoring-api
- collection_type: open
  name: ForgeRock Access Management Access Requests OAuth2 API
  slug: open-forgerock-oauth2-api
- collection_type: open
  name: ForgeRock Access Management Access Requests OAuth2 Clients API
  slug: open-forgerock-oauth2-clients-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Objects API
  slug: open-forgerock-objects-api
- collection_type: open
  name: ForgeRock Access Management Access Requests OpenID Connect API
  slug: open-forgerock-openid-connect-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Policies API
  slug: open-forgerock-policies-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Realms API
  slug: open-forgerock-realms-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Reconciliation API
  slug: open-forgerock-reconciliation-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Resource Types API
  slug: open-forgerock-resource-types-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Roles API
  slug: open-forgerock-roles-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Routes API
  slug: open-forgerock-routes-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Rules API
  slug: open-forgerock-rules-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Scheduler API
  slug: open-forgerock-scheduler-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Scripts API
  slug: open-forgerock-scripts-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Server Info API
  slug: open-forgerock-server-info-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Sessions API
  slug: open-forgerock-sessions-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Studio API
  slug: open-forgerock-studio-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Synchronization API
  slug: open-forgerock-synchronization-api
- collection_type: open
  name: ForgeRock Access Management Access Requests System Objects API
  slug: open-forgerock-system-objects-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Users API
  slug: open-forgerock-users-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Violations API
  slug: open-forgerock-violations-api
- collection_type: open
  name: ForgeRock Access Management Access Requests Workflow API
  slug: open-forgerock-workflow-api
common:
- group: operate
  href: https://artifacts.apis.io/forgerock/rate-limits/forgerock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forgerock-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forgerock/finops/forgerock-finops.yml
  title: ''
  type: FinOps
  url: finops/forgerock-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pingidentity.com/en/platform/pricing.html
- group: commercial
  href: https://artifacts.apis.io/forgerock/plans/forgerock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forgerock-plans-pricing.yml
- group: other
  title: Ping Identity
  type: ParentCompany
  url: https://apis.io/providers/ping-identity/
- group: other
  href: https://artifacts.apis.io/forgerock/capabilities/forgerock-capability-edges.yml
  title: ForgeRock Business Capability Map
  type: CapabilityMap
  url: capabilities/forgerock-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/forgerock/overview
- group: agent
  href: https://artifacts.apis.io/forgerock/agentic-access/forgerock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forgerock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/forgerock/security/forgerock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forgerock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forgerock/security/forgerock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forgerock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forgerock/authentication/forgerock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forgerock-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forgerock
- group: start
  title: ''
  type: Portal
  url: https://backstage.forgerock.com
- group: docs
  title: ''
  type: Documentation
  url: https://backstage.forgerock.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://community.forgerock.com/c/getting-started-guides/36
- group: auth
  title: ''
  type: Authentication
  url: https://backstage.forgerock.com/docs/idcloud/latest/developer-docs/authenticate-to-rest-api-overview.html
- group: company
  title: ''
  type: Blog
  url: https://www.forgerock.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.id.forgerock.io
- group: operate
  title: ''
  type: Support
  url: https://backstage.forgerock.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forgerock.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forgerock.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ForgeRock
- group: operate
  title: ''
  type: Community
  url: https://community.forgerock.com/
- group: company
  title: ''
  type: Website
  url: https://www.forgerock.com
- group: start
  title: ''
  type: Login
  url: https://backstage.forgerock.com/account
- group: start
  title: ''
  type: Signup
  url: https://backstage.forgerock.com/account/register
- group: build
  title: ''
  type: SDKs
  url: https://docs.pingidentity.com/sdks/latest/index.html
- group: design
  href: https://artifacts.apis.io/forgerock/json-ld/forgerock-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/forgerock-context.jsonld
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-managed-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-managed-user-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-session-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-session-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-policy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-policy-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-oauth2-token-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-oauth2-token-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-managed-role-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-managed-role-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-entitlement-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-entitlement-schema.json
- group: docs
  href: https://artifacts.apis.io/forgerock/json-schema/forgerock-directory-entry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/forgerock-directory-entry-schema.json
- group: other
  href: https://artifacts.apis.io/forgerock/privacy/forgerock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forgerock-privacy-policy.yml
created: '2024'
description: ForgeRock, now part of Ping Identity, provides digital identity and access management solutions for secure authentication, authorization, and identity governance across cloud and hybrid environments.
finops:
- has_sources: true
  method: derived
  name: ForgeRock Finops
  primary_unit: user
  service_category: ''
  slug: forgerock-finops
  template: false
image: https://www.forgerock.com/themes/custom/forgerock/logo.svg
json_schemas:
- name: AccessRequest
  property_count: 9
  slug: forgerock-accessrequest
- name: AccessRequestList
  property_count: 3
  slug: forgerock-accessrequestlist
- name: AnalyticsReportList
  property_count: 2
  slug: forgerock-analyticsreportlist
- name: AnalyticsStatus
  property_count: 6
  slug: forgerock-analyticsstatus
- name: Application
  property_count: 6
  slug: forgerock-application
- name: ApplicationList
  property_count: 2
  slug: forgerock-applicationlist
- name: AuditEntry
  property_count: 13
  slug: forgerock-auditentry
- name: AuditQueryResult
  property_count: 3
  slug: forgerock-auditqueryresult
- name: AuthenticationCallbackRequest
  property_count: 2
  slug: forgerock-authenticationcallbackrequest
- name: AuthenticationRequest
  property_count: 2
  slug: forgerock-authenticationrequest
- name: AuthenticationResponse
  property_count: 5
  slug: forgerock-authenticationresponse
- name: Callback
  property_count: 3
  slug: forgerock-callback
- name: Certification
  property_count: 9
  slug: forgerock-certification
- name: CertificationItem
  property_count: 9
  slug: forgerock-certificationitem
- name: CertificationItemList
  property_count: 3
  slug: forgerock-certificationitemlist
- name: CertificationList
  property_count: 3
  slug: forgerock-certificationlist
- name: CompanyView
  property_count: 6
  slug: forgerock-companyview
- name: ConfigObject
  property_count: 4
  slug: forgerock-configobject
- name: ForgeRock Directory Entry
  property_count: 15
  slug: forgerock-directory-entry
- name: EndpointMonitoring
  property_count: 5
  slug: forgerock-endpointmonitoring
- name: ForgeRock Entitlement
  property_count: 10
  slug: forgerock-entitlement
- name: EntitlementDetail
  property_count: 8
  slug: forgerock-entitlementdetail
- name: EntitlementList
  property_count: 3
  slug: forgerock-entitlementlist
- name: EntitlementUserList
  property_count: 2
  slug: forgerock-entitlementuserlist
- name: EntryQueryResult
  property_count: 4
  slug: forgerock-entryqueryresult
- name: ErrorResponse
  property_count: 3
  slug: forgerock-errorresponse
- name: GovernanceRole
  property_count: 6
  slug: forgerock-governancerole
- name: GovernanceRoleList
  property_count: 2
  slug: forgerock-governancerolelist
- name: Group
  property_count: 5
  slug: forgerock-group
- name: GroupQueryResult
  property_count: 4
  slug: forgerock-groupqueryresult
- name: ForgeRock Managed Role
  property_count: 8
  slug: forgerock-managed-role
- name: ForgeRock Managed User
  property_count: 21
  slug: forgerock-managed-user
- name: ManagedObject
  property_count: 2
  slug: forgerock-managedobject
- name: ManagedRole
  property_count: 6
  slug: forgerock-managedrole
- name: ManagedRoleList
  property_count: 4
  slug: forgerock-managedrolelist
- name: ManagedUser
  property_count: 11
  slug: forgerock-manageduser
- name: ManagedUserList
  property_count: 6
  slug: forgerock-manageduserlist
- name: MonitoringSummary
  property_count: 4
  slug: forgerock-monitoringsummary
- name: ForgeRock OAuth 2.0 Token Response
  property_count: 6
  slug: forgerock-oauth2-token
- name: OAuthError
  property_count: 2
  slug: forgerock-oautherror
- name: OAuthErrorResponse
  property_count: 2
  slug: forgerock-oautherrorresponse
- name: ObjectList
  property_count: 2
  slug: forgerock-objectlist
- name: OIDCConfiguration
  property_count: 13
  slug: forgerock-oidcconfiguration
- name: PatchOperations
  property_count: 0
  slug: forgerock-patchoperations
- name: ForgeRock Authorization Policy
  property_count: 14
  slug: forgerock-policy
- name: PolicyDecision
  property_count: 4
  slug: forgerock-policydecision
- name: PolicyEvaluationRequest
  property_count: 4
  slug: forgerock-policyevaluationrequest
- name: PolicyList
  property_count: 3
  slug: forgerock-policylist
- name: ProcessDefinition
  property_count: 6
  slug: forgerock-processdefinition
- name: ProcessDefinitionList
  property_count: 2
  slug: forgerock-processdefinitionlist
- name: ProcessInstance
  property_count: 6
  slug: forgerock-processinstance
- name: ProcessInstanceList
  property_count: 2
  slug: forgerock-processinstancelist
- name: QueryResult
  property_count: 6
  slug: forgerock-queryresult
- name: Realm
  property_count: 4
  slug: forgerock-realm
- name: RealmList
  property_count: 2
  slug: forgerock-realmlist
- name: RecommendationList
  property_count: 2
  slug: forgerock-recommendationlist
- name: ReconciliationList
  property_count: 2
  slug: forgerock-reconciliationlist
- name: ReconciliationResult
  property_count: 9
  slug: forgerock-reconciliationresult
- name: ResourceType
  property_count: 5
  slug: forgerock-resourcetype
- name: ResourceTypeList
  property_count: 2
  slug: forgerock-resourcetypelist
- name: Route
  property_count: 7
  slug: forgerock-route
- name: RouteList
  property_count: 2
  slug: forgerock-routelist
- name: Rule
  property_count: 6
  slug: forgerock-rule
- name: RuleList
  property_count: 2
  slug: forgerock-rulelist
- name: SchedulerJob
  property_count: 8
  slug: forgerock-schedulerjob
- name: SchedulerJobList
  property_count: 2
  slug: forgerock-schedulerjoblist
- name: Script
  property_count: 10
  slug: forgerock-script
- name: ScriptList
  property_count: 2
  slug: forgerock-scriptlist
- name: ServerInfo
  property_count: 8
  slug: forgerock-serverinfo
- name: ForgeRock Session
  property_count: 10
  slug: forgerock-session
- name: SessionActionResult
  property_count: 3
  slug: forgerock-sessionactionresult
- name: SessionInfo
  property_count: 6
  slug: forgerock-sessioninfo
- name: SessionQueryResult
  property_count: 3
  slug: forgerock-sessionqueryresult
- name: TaskInstance
  property_count: 9
  slug: forgerock-taskinstance
- name: TaskInstanceList
  property_count: 2
  slug: forgerock-taskinstancelist
- name: TokenInfo
  property_count: 7
  slug: forgerock-tokeninfo
- name: TokenResponse
  property_count: 6
  slug: forgerock-tokenresponse
- name: User
  property_count: 11
  slug: forgerock-user
- name: UserEntitlementList
  property_count: 2
  slug: forgerock-userentitlementlist
- name: UserInfo
  property_count: 8
  slug: forgerock-userinfo
- name: UserQueryResult
  property_count: 4
  slug: forgerock-userqueryresult
- name: Violation
  property_count: 8
  slug: forgerock-violation
- name: ViolationList
  property_count: 3
  slug: forgerock-violationlist
json_structures:
- name: ForgeRock Structure
  property_count: 0
  slug: forgerock-structure
jsonld:
- class_count: 0
  name: Forgerock Context
  property_count: 11
  slug: forgerock-context
layout: provider
modified: '2026-05-19'
name: ForgeRock
nav: Providers
network: true
overview: 'ForgeRock publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Access Requests API, Access Reviews API, Analytics API, and 48 more. Tagged areas include Identity and Access Management, Authentication, Authorization, Identity Governance, and OAuth.


  The ForgeRock catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ForgeRock''s developer surface includes pricing, authentication, developer portal, documentation, getting-started guide, engineering blog, support, and 29 more developer resources.'
plans:
- name: ForgeRock Plans Pricing
  plan_count: 5
  slug: forgerock-plans-pricing
- name: ForgeRock Price Estimates
  plan_count: 0
  slug: forgerock-price-estimates
random_paper: 2
rate_limits:
- limit_count: 2
  name: ForgeRock Rate Limits
  slug: forgerock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ForgeRock — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: forgerock-jsonschema-spectral-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.69
  coverage:
    artifact_dirs: 28
    catalog_earned: 63.3
    catalog_earned_first_party: 12.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 9.8
    contract_quality: 66.1
    developer_ergonomics: 64.0
    discoverability: 62.5
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 31.6
      derived: 0
      marker_coverage: 25.5
      total: 51
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/forgerock/forgerock-2026-06-20T181426.png
security:
- kind: authentication
  name: ForgeRock Authentication
  slug: forgerock-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: ForgeRock Domain Security
  slug: forgerock-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ForgeRock Vulnerability Disclosure
  slug: forgerock-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: forgerock
tags:
- Identity and Access Management
- Authentication
- Authorization
- Identity Governance
- OAuth
- OpenID Connect
- Identity Federation
website: https://www.forgerock.com
---
