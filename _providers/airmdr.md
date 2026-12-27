---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Hosted, unauthenticated Streamable-HTTP MCP server on the AirMDR documentation host (Mintlify-operated) exposing three tools: search the AirMDR documentation, run read-only queries against a virtual f'
  name: AirMDR Documentation MCP Server
  slug: airmdr-documentation-mcp-server
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The AlertCatalog API from AirMDR — 8 operation(s) for alertcatalog.
  name: AirMDR Alert Catalog API
  phrasing_intents:
  - id: listAlertCatalogTypeAPI
    intent: List alert providers and types
    question: Which alert providers and types are available for alert cataloging?
  - id: listAlertCatalogProvidersAPI
    intent: List alert providers
    question: What alert providers are configured for alert cataloging?
  - id: getAlertCatalogDetailsAPI
    intent: Get alert catalog details
    question: What alert types does a given provider support?
  - id: getCaseInAlertCatalogAPI
    intent: Get a case's alert catalog details
    question: How do I see which alert provider and type a case is cataloged under?
  - id: upsertCaseInAlertCatalogAPI
    intent: Catalog a case under a provider and type
    question: How do I add a case to the alert catalog under a provider and type?
  - id: GenerateAlertUsingLLMAPI
    intent: Generate an alert with an LLM
    question: Can I have an LLM generate an alert for me?
  - id: getAlertCatalogExecutionHistoryAPI
    intent: Get alert catalog execution history
    question: What has the alert catalog executed so far?
  - id: getAlertCatalogByExecutionIdAPI
    intent: Get an alert catalog execution
    question: How do I see the details of one alert catalog execution?
  phrasing_ops: 10
  slug: airmdr-alertcatalog-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Alerts API from AirMDR — 15 operation(s) for alerts.
  name: AirMDR Alerts API
  phrasing_intents:
  - id: createAlertsAPI
    intent: Create an alert from a provider
    question: How do I import an alert from a security provider into airmdr?
  - id: analyzeAlertAPI
    intent: Analyze an alert's content
    question: Can I get an analysis of an alert's content without creating a case?
  - id: exportAlertsAPI
    intent: Export alert data
    question: How do I export all alerts for a report?
  - id: getAlertAPI
    intent: Get an alert's details
    question: What are the details of a specific alert?
  - id: updateAlertAPI
    intent: Update an alert's details
    question: How do I change an alert's investigation status?
  - id: investigateAlertAPI
    intent: Investigate or re-investigate an alert
    question: How do I open an investigation on a case management alert?
  - id: investigateAlertAgenticPreviewAPI
    intent: Preview an alert with the agentic investigation
    question: Can I run a preview investigation on an alert without creating a case?
  - id: bulkHardDeleteAlertsAPI
    intent: Permanently delete alerts in bulk
    question: How do I permanently delete several alerts at once?
  phrasing_ops: 16
  slug: airmdr-alerts-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The AlertTypes API from AirMDR — 3 operation(s) for alerttypes.
  name: AirMDR Alert Types API
  phrasing_intents:
  - id: listAlertTypesByProvidersAPI
    intent: Get alert types for several providers
    question: What alert types exist across a list of providers?
  - id: upsertAlertTypeAPI
    intent: Create or update an alert type
    question: How do I add a new alert type for a provider?
  - id: listAlertTypesByProviderAPI
    intent: List alert types for one provider
    question: Which alert types are defined for a single provider?
  phrasing_ops: 3
  slug: airmdr-alerttypes-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Case Manager API from AirMDR — 32 operation(s) for case manager.
  name: AirMDR Case Manager API
  phrasing_intents:
  - id: createCaseAPI
    intent: Create a case
    question: How do I open a new case for an alert?
  - id: getCaseAPI
    intent: Get a case by UUID
    question: How do I look up a case by its UUID?
  - id: updateCaseAPI
    intent: Update a case
    question: How do I change the status or assignee of an existing case?
  - id: emailCaseDetailsAPI
    intent: Email a case's details
    question: How do I email a case to a list of recipients?
  - id: getCaseFromIdAPI
    intent: Get a case by its ID
    question: How do I open a specific case when I know its ID?
  - id: getCasesForOrgAPI
    intent: List an organization's cases
    question: How do I list all cases for my organization?
  - id: archiveCasesAPI
    intent: Archive cases by UUID (legacy)
    question: How do I archive several cases at once using the older endpoint?
  - id: archiveCasesAPIV2
    intent: Archive cases by UUID
    question: How do I archive cases through the v2 endpoint?
  phrasing_ops: 36
  slug: airmdr-case-manager-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Case Manager Internal API from AirMDR — 10 operation(s) for case manager internal.
  name: AirMDR Case Manager Internal API
  phrasing_intents:
  - id: reindexCasesV2API
    intent: Reindex cases into OpenSearch (v2)
    question: How do I reindex all cases into OpenSearch through the v2 endpoint?
  - id: reindexCasesAPI
    intent: Reindex cases into OpenSearch
    question: How do I rebuild the OpenSearch index for cases?
  - id: addOrgCodeAPI
    intent: Add organization codes to all cases
    question: How do I backfill org codes on every case in an organization?
  - id: purgeCacheAPI
    intent: Purge OpenSearch case cache
    question: How do I clear cached case data from Redis?
  - id: chargeInvestigationCredits
    intent: Charge investigation credits for an alert
    question: How do I spend investigation credits on an alert investigation?
  - id: refundInvestigationCredits
    intent: Refund an investigation credit charge
    question: How do I refund credits spent on a failed investigation?
  - id: reindexAlertsAPI
    intent: Reindex alerts into OpenSearch
    question: How do I rebuild the OpenSearch index for alerts?
  - id: markAlertAgentInvestigatedAPI
    intent: Mark an alert as agent-investigated
    question: How do I flag an alert as investigated by an agent?
  phrasing_ops: 10
  slug: airmdr-case-manager-internal-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Case Manager V2 API from AirMDR — 43 operation(s) for case manager v2.
  name: AirMDR Case Manager V2 API
  phrasing_intents:
  - id: createCaseAPIV2
    intent: Create a case
    question: How do I open a new case for a customer request?
  - id: getCaseAPIV2
    intent: Get a case
    question: What is the status and severity of a case?
  - id: updateCaseAPIV2
    intent: Update a case
    question: How do I change a case's status or severity?
  - id: archiveCaseAPI
    intent: Archive a case
    question: How do I archive a case?
  - id: deleteCaseAPI
    intent: Permanently delete a case
    question: How do I permanently delete a case?
  - id: ignoreCaseMetricAPI
    intent: Ignore a case for metrics
    question: How do I exclude a case from metrics?
  - id: addCaseFindingAPI
    intent: Add a finding to a case
    question: How do I add a finding to a case?
  - id: updateCaseFindingAPI
    intent: Update a finding in a case
    question: How do I change a finding's risk or summary?
  phrasing_ops: 59
  slug: airmdr-case-manager-v2-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The CaseDecisionAutomation API from AirMDR — 4 operation(s) for casedecisionautomation.
  name: AirMDR Case Decision Automation API
  phrasing_intents:
  - id: createCaseDecisionMetricsAPI
    intent: Record decision metrics for a case
    question: How do I log a risk assessment and IOC findings for a case?
  - id: updateCaseDecisionMetricsAPI
    intent: Update a case's decision metrics
    question: Can I change the risk assessment on a case I already logged?
  - id: getCaseDecisionMetricsAPI
    intent: Get decision metrics for a case
    question: What risk assessment and IOC findings are on a case?
  - id: createCaseExecutionMetricsAPI
    intent: Record execution metrics for a case
    question: How do I log an IOC score for a case execution?
  - id: getCaseExecutionMetricsAPI
    intent: Get execution metrics for a case
    question: What IOC score did a case execution get?
  phrasing_ops: 5
  slug: airmdr-casedecisionautomation-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Dashboard API from AirMDR — 20 operation(s) for dashboard.
  name: AirMDR Dashboard API
  phrasing_intents:
  - id: getCaseMetrics
    intent: Get case metrics for a time window
    question: How many cases were opened in the last 30 days?
  - id: getCaseAnalyticsMetrics
    intent: Get case analytics dashboard metrics
    question: What case analytics metrics are available for a date range?
  - id: getCaseSocPerformanceMetrics
    intent: Get SOC performance dashboard metrics
    question: What SOC performance metrics are available for a date range?
  - id: getCaseExecutiveMetrics
    intent: Get executive dashboard metrics
    question: What executive dashboard metrics are available for a date range?
  - id: getCaseMetricsLLMSummaryAPI
    intent: Get an LLM summary of case metrics
    question: Can I ask an LLM to summarize case metrics for a time range?
  - id: getDetailedCaseMetricsAPI
    intent: Get detailed case metrics for a time range
    question: Can I get detailed case metrics for a specific start and end time?
  - id: getCostTrimAnalysis
    intent: Get the cost-trim analysis snapshot
    question: Which alert types produce few escalations and could be trimmed?
  - id: listSystemWidgetsAPI
    intent: List system widgets
    question: What system widgets are available for the dashboards?
  phrasing_ops: 26
  slug: airmdr-dashboard-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Internal API from AirMDR — 8 operation(s) for internal.
  name: AirMDR Internal API
  phrasing_intents:
  - id: uploadFileAPI
    intent: Upload a file for an organization
    question: How do I upload a logo file for an organization?
  - id: getOrgAncestorsAPI
    intent: List an organization's ancestor organizations
    question: Which ancestor organizations does a given organization report to?
  - id: getOrganizationInternalAPI
    intent: Get an organization's details including deleted ones
    question: Can I look up an organization by its code even if it's deleted?
  - id: fetchDefaultUserAPI
    intent: Get the default user for an organization
    question: Who is the default user for an organization?
  - id: listDisabledPermissionsAPI
    intent: List disabled permissions for a user
    question: Which permissions are disabled for the current user?
  - id: getAccessibleOrgsRBACAPI
    intent: List organizations a user can access
    question: Which organizations can a user access for a given feature?
  - id: getAncestorOrgsRBACAPI
    intent: List ancestor organizations for a feature
    question: What ancestor organizations exist for a feature from a user's perspective?
  - id: CrossEnvSyncOrgAPI
    intent: Sync an organization from another environment
    question: How do I sync an organization from a different environment?
  phrasing_ops: 8
  slug: airmdr-internal-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The MitreTactics API from AirMDR — 1 operation(s) for mitretactics.
  name: AirMDR Mitre Tactics API
  phrasing_intents:
  - id: listMitreTacticsAPI
    intent: List MITRE tactics
    question: What MITRE ATT&CK tactics are available for our case management?
  - id: addMitreTacticsAPI
    intent: Add a MITRE tactic
    question: How do I add a new MITRE tactic to a case?
  phrasing_ops: 2
  slug: airmdr-mitretactics-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage organizations
  name: AirMDR Organization API
  phrasing_intents:
  - id: createOrganizationAPI
    intent: Create an organization
    question: How do I create a new organization under a parent?
  - id: getOrganizationListAPI
    intent: List organizations I can access
    question: Which organizations can I see as a logged-in user?
  - id: filterOrganizationAPI
    intent: Filter organizations by criteria
    question: How do I find organizations that can have child organizations?
  - id: getOrganizationAPI
    intent: Get an organization's details
    question: What are the details of a specific organization?
  - id: updateOrganizationAPI
    intent: Update an organization
    question: How do I change an organization's contact email?
  - id: deleteOrganizationAPI
    intent: Delete an organization
    question: Can I delete an organization and all its children?
  - id: uploadOrganizationLogoAPI
    intent: Upload an organization logo
    question: How do I upload a logo for my organization?
  - id: getOrganizationInvestigationConfigurationAPI
    intent: Get an organization's investigation configuration
    question: What investigation settings does an organization have?
  phrasing_ops: 13
  slug: airmdr-organization-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage user password
  name: AirMDR Password API
  phrasing_intents:
  - id: setPasswordAPI
    intent: Set a password with a reset token
    question: How do I set a new password for a user using a reset token?
  - id: forgotPasswordAPI
    intent: Send a password reset email
    question: How do I send a password reset link to a user?
  - id: changePasswordAPI
    intent: Change a user's password
    question: How do I change my own password?
  - id: forcePasswordResetAPI
    intent: Force a user to reset their password
    question: How do I force a user to reset their password?
  phrasing_ops: 4
  slug: airmdr-password-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to read system permissions
  name: AirMDR Permission API
  phrasing_intents:
  - id: listPermissionsAPI
    intent: List all system permissions
    question: What permissions are available in the system?
  - id: listDisabledPermissionsAPI
    intent: List disabled permissions for a user
    question: Which permissions are disabled for a user in my organization?
  - id: ListOrganizationRBACTemplateAPI
    intent: List organization RBAC templates
    question: What RBAC templates are available for my organization?
  - id: createOrganizationRBACTemplateAPI
    intent: Create an organization RBAC template
    question: How do I create a new role-based access control template for the organization?
  - id: getOrganizationRBACTemplateAPI
    intent: Get an organization RBAC template
    question: How do I view one organization RBAC template by its ID?
  - id: updateOrganizationRBACTemplateAPI
    intent: Update an organization RBAC template
    question: Can I change the visibility settings of an existing organization RBAC template?
  - id: deleteOrganizationRBACTemplateAPI
    intent: Delete an organization RBAC template
    question: How do I delete an organization RBAC template?
  - id: listOrganizationRBACTemplatePermissionAPI
    intent: List permissions allowed by an RBAC template
    question: Which permissions does a given organization RBAC template allow?
  phrasing_ops: 9
  slug: airmdr-permission-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Ping API from AirMDR — 1 operation(s) for ping.
  name: AirMDR Ping API
  phrasing_intents:
  - id: getPingAPI
    intent: Ping the Airmdr service
    question: Is the Airmdr service up right now?
  phrasing_ops: 1
  slug: airmdr-ping-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Query DSL API from AirMDR — 3 operation(s) for query dsl.
  name: AirMDR Query DSL API
  phrasing_intents:
  - id: executeQueryAPI
    intent: Run a DSL query against cases or alerts
    question: How do I run a custom query on cases or alerts with the Query DSL?
  - id: validateQueryAPI
    intent: Validate a DSL query before executing it
    question: Can I check a DSL query for syntax errors before running it?
  - id: getQuerySchemaAPI
    intent: Get the query schema for Case Manager
    question: What fields can I filter, select, sort or aggregate on a collection?
  phrasing_ops: 3
  slug: airmdr-query-dsl-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Security Review API from AirMDR — 5 operation(s) for security review.
  name: AirMDR Security Review API
  phrasing_intents:
  - id: generateSecurityReportAPI
    intent: Generate a security review report
    question: How do I generate a security review report for a customer?
  - id: listSecurityReportsAPI
    intent: List security review reports
    question: Which security review reports can I see?
  - id: getSecurityReportAPI
    intent: Get a security review report
    question: How do I read the full security review report?
  - id: updateSecurityReportAPI
    intent: Update a security review report
    question: How do I change the status of a security review?
  - id: deleteSecurityReportAPI
    intent: Delete a security review report
    question: How do I delete a security review report?
  - id: emailSecurityReportAPI
    intent: Email a security review report
    question: How do I email a security review to stakeholders?
  - id: listReportWatchersAPI
    intent: List report watchers
    question: Who receives the security review emails?
  - id: upsertReportWatcherAPI
    intent: Add or update a security report watcher
    question: How do I get the security review emailed weekly or monthly?
  phrasing_ops: 9
  slug: airmdr-security-review-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage sessions
  name: AirMDR Session API
  phrasing_intents:
  - id: authenticateUserAPI
    intent: Authenticate a user with a session token
    question: How do I log a user in with a session token from a browser?
  - id: loginUserAPI
    intent: Log a user in with email and password
    question: How do I sign a user in with their email and password?
  - id: getLoginUrlAPI
    intent: Get a login URL for a user
    question: How do I generate a link a user can click to log in?
  - id: logoutUserAPI
    intent: Log a user out of their session
    question: How do I end a user's session and log them out?
  - id: getSessionAPI
    intent: Get the current user's session details
    question: What session is the current user signed into?
  - id: updateSessionAPI
    intent: Switch the active organization in a session
    question: How do I switch which organization a user is active in?
  phrasing_ops: 6
  slug: airmdr-session-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage tokens
  name: AirMDR Token API
  phrasing_intents:
  - id: createAPITokenForUserAPI
    intent: Create an API token for a user
    question: How do I generate a new API token for a user?
  - id: listTokensForUserAPI
    intent: List API tokens a user owns
    question: Which API tokens has a particular user created?
  - id: createAPITokenForSlackWorkflowAPI
    intent: Get the Slack workflow API token
    question: What happens if a user already has a Slack workflow token?
  - id: deleteTokenAPI
    intent: Delete an API token
    question: Can I revoke an API token I no longer use?
  phrasing_ops: 4
  slug: airmdr-token-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Trial API from AirMDR — 1 operation(s) for trial.
  name: AirMDR Trial API
  phrasing_intents:
  - id: registerTrialAPI
    intent: Register a trial account
    question: How do I sign up for a trial account?
  phrasing_ops: 1
  slug: airmdr-trial-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manager users
  name: AirMDR User API
  phrasing_intents:
  - id: createUserAPI
    intent: Create a user in an organization
    question: How do I add a new user to an organization?
  - id: filterUsersAPI
    intent: Search users across organizations
    question: Which users exist across my accessible organizations?
  - id: filterLoggedInUsersAPI
    intent: List users currently logged in
    question: Who is currently logged in to my accessible organizations?
  - id: bulkDeleteUsersAPI
    intent: Delete several users at once
    question: How do I remove multiple users from an organization in one call?
  - id: fetchUserAPI
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: updateUserAPI
    intent: Update a user's details
    question: How do I change a user's name or role?
  - id: deleteUserAPI
    intent: Delete a user
    question: How do I remove a user from an organization?
  - id: fetchUserFromEmailAPI
    intent: Find a user by email
    question: How do I look up a user's profile from their email?
  phrasing_ops: 10
  slug: airmdr-user-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: Endpoints to manage user groups
  name: AirMDR User Group API
  phrasing_intents:
  - id: createUserGroupAPI
    intent: Create a user group
    question: How do I create a user group that can only access descendant organizations?
  - id: filterUserGroupsAPI
    intent: List user groups
    question: Which user groups exist in my accessible organizations?
  - id: getUserGroupAPI
    intent: Get a user group
    question: What users and accessible organizations belong to a user group?
  - id: updateUserGroupAPI
    intent: Update a user group
    question: How do I change which organizations a user group can access?
  - id: deleteUserGroupAPI
    intent: Delete a user group
    question: How do I delete a user group?
  phrasing_ops: 5
  slug: airmdr-user-group-api
- baseURL: https://app.airmdr.com/airmdrapi
  baseurl_source: declared
  description: The Webhooks API from AirMDR — 3 operation(s) for webhooks.
  name: AirMDR Webhooks API
  phrasing_intents:
  - id: createWebhookAPI
    intent: Create a webhook for alerting
    question: How do I create a webhook so my system can receive alerts?
  - id: listWebhooksAPI
    intent: List webhooks in my organization
    question: Which webhooks are set up in my organization?
  - id: deleteWebhookAPI
    intent: Delete a webhook
    question: How do I stop a webhook from receiving alerts?
  - id: createAlertFromWebhookAPI
    intent: Create an alert from a webhook call
    question: How does a webhook call create an alert without a session?
  phrasing_ops: 4
  slug: airmdr-webhooks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Airmdr Webhooks
  slug: airmdr-webhooks
common:
- group: other
  href: https://artifacts.apis.io/airmdr/capabilities/airmdr-capability-edges.yml
  title: AirMDR Business Capability Map
  type: CapabilityMap
  url: capabilities/airmdr-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/airmdr/security/airmdr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airmdr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airmdr/authentication/airmdr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airmdr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://airmdr.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.airmdr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.airmdr.com/essentials/Landingpage
- group: docs
  title: ''
  type: APIReference
  url: https://docs.airmdr.com/api-reference/apilandingpage
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.airmdr.com/api-reference/apitoken
- group: company
  title: ''
  type: Blog
  url: https://airmdr.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://airmdr.com/blog/rss.xml
- group: company
  title: ''
  type: Newsroom
  url: https://airmdr.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://airmdr.com/about-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AirMDR
- group: commercial
  title: ''
  type: Pricing
  url: https://airmdr.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.airmdr.com/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airmdr.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://airmdr.com/contact-us
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.airmdr.com/changelog/changelog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airmdr/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AirMDR_Company
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC_qHwQAACG8K20-X3JaB-yA
- group: build
  href: https://artifacts.apis.io/airmdr/packages/airmdr-packages.yml
  title: ''
  type: Packages
  url: packages/airmdr-packages.yml
- group: agent
  href: https://artifacts.apis.io/airmdr/well-known/airmdr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airmdr-well-known.yml
- group: other
  href: https://artifacts.apis.io/airmdr/a2a/airmdr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/airmdr-a2a.yml
- group: agent
  href: https://artifacts.apis.io/airmdr/mcp/airmdr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/airmdr-mcp.yml
- group: build
  href: https://artifacts.apis.io/airmdr/mcp/airmdr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/airmdr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/airmdr/llms/airmdr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airmdr-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.airmdr.com/llms.txt
- group: other
  href: https://artifacts.apis.io/airmdr/overlays/airmdr-case-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airmdr-case-manager-overlay.yaml
- group: other
  href: https://artifacts.apis.io/airmdr/overlays/airmdr-user-management-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airmdr-user-management-service-overlay.yaml
- group: design
  href: https://artifacts.apis.io/airmdr/conformance/airmdr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airmdr-conformance.yml
- group: design
  href: https://artifacts.apis.io/airmdr/errors/airmdr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airmdr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airmdr/lifecycle/airmdr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airmdr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/airmdr/conventions/airmdr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airmdr-conventions.yml
- group: design
  href: https://artifacts.apis.io/airmdr/data-model/airmdr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airmdr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/airmdr/changelog/airmdr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airmdr-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/airmdr/plans/airmdr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airmdr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airmdr/rate-limits/airmdr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airmdr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/airmdr/asyncapi/airmdr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airmdr-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/airmdr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/airmdr/regulatory/airmdr-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/airmdr-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/airmdr/privacy/airmdr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airmdr-privacy-policy.yml
created: '2026-09-19'
description: AirMDR is an AI-native managed detection and response (MDR) provider whose virtual security analyst, Darryl, automates alert triage, investigation and response across endpoint, cloud, SaaS, identity, email and network tools. The platform ingests alerts from 200+ integrations, runs automated or AI-generated investigation playbooks, and produces documented cases; it is sold as a full-service MDR for small security teams, an AI SOC platform for MSSPs and enterprise SOCs, and a free plan with 100 alert investigations. Programmatic access is a REST API on app.airmdr.com (Case Manager and User Management services, documented in Redoc), authenticated with an API token sent as a Session cookie, plus a webhook endpoint for pushing alerts into the platform.
finops:
- has_sources: true
  method: derived
  name: AirMDR Finops
  primary_unit: ''
  service_category: ''
  slug: airmdr-finops
  template: true
image: https://airmdr.com/hubfs/Favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.airmdr.com over streamable HTTP; 3 tools listed.
  name: AirMDR documentation MCP
  slug: airmdr-documentation-mcp
modified: '2026-09-19'
name: AirMDR
nav: Providers
network: true
overview: 'AirMDR publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Alert Catalog API, Alerts API, Alert Types API, and 20 more. Tagged areas include Security, Managed Detection and Response, Security Operations, Alert Triage, and Incident Response.


  The AirMDR catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AirMDR''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 35 more developer resources.'
plans:
- name: AirMDR Plans Pricing
  plan_count: 3
  slug: airmdr-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: AirMDR Rate Limits
  slug: airmdr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: AirMDR API Rules
  rule_count: 53
  severity_counts:
    error: 33
    hint: 0
    info: 5
    warn: 15
  slug: airmdr-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.11
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 52.2
    developer_ergonomics: 62.8
    discoverability: 83.3
    operational_transparency: 26.2
  previous_composite: 54.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/airmdr/airmdr-2026-10-11T093426.png
security:
- kind: authentication
  name: AirMDR Authentication
  slug: airmdr-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: AirMDR Domain Security
  slug: airmdr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: airmdr-api-token-lifecycle
  slug: airmdr-api-token-lifecycle
  url: https://artifacts.apis.io/airmdr/skills/airmdr-api-token-lifecycle.md
- name: airmdr-ingest-alert-and-track-investigation
  slug: airmdr-ingest-alert-and-track-investigation
  url: https://artifacts.apis.io/airmdr/skills/airmdr-ingest-alert-and-track-investigation.md
- name: airmdr
  slug: airmdr-provider-skill
  url: https://artifacts.apis.io/airmdr/skills/airmdr-provider-skill.md
- name: airmdr-triage-and-close-case
  slug: airmdr-triage-and-close-case
  url: https://artifacts.apis.io/airmdr/skills/airmdr-triage-and-close-case.md
slug: airmdr
tags:
- Security
- Managed Detection and Response
- Security Operations
- Alert Triage
- Incident Response
- AI Agents
- SOC Automation
- Threat Detection
- MCP
- A2A
website: https://airmdr.com/
---
