---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 3
  name: AppOmni Agentic Access
  operation_count: 131
  slug: appomni-agentic-access
  summary_line: 131 operations · 62 acting · 3 human-in-the-loop
api_count: 6
apis:
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: Create, read, update and delete AppOmni security policies and the rules inside them, run and inspect policy assessments, and handle rule events — closing them, converting them to exceptions, or bulk d
  name: AppOmni Policies API
  phrasing_intents:
  - id: retrievePosturePolicies
    intent: List posture policies for a service
    question: Which posture policies are configured for a SaaS service?
  - id: getPolicy
    intent: Get a posture policy
    question: What are the settings of one posture policy?
  - id: assignTargetTagsToPolicy
    intent: Target a policy at tagged services
    question: How do I make a posture policy apply only to services tagged with certain tags?
  - id: startPolicyScan
    intent: Start a scan of a policy
    question: How do I kick off a scan of a posture policy right away?
  - id: checkPolicyScanStatusAndResults
    intent: Check a policy scan's status
    question: Has my policy scan finished, and what did it find?
  - id: listOpenPolicyIssues
    intent: List open policy issues
    question: Which posture policies are currently violated?
  - id: listComplianceControlsForPolicyRule
    intent: List compliance controls for a rule
    question: Which compliance controls does a policy rule cover?
  - id: retrieveSelectedPosturePolicyRuleOptions
    intent: List rule options for a policy
    question: What rule options can I pick when configuring a posture policy rule?
  phrasing_ops: 22
  slug: appomni-policies-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: Register and administer the SaaS services AppOmni monitors, inspect their data-sync state, rotate ingest tokens, and manage the tenant-wide custom fields, custom field values, tags and value lists att
  name: AppOmni Monitored Services API
  phrasing_intents:
  - id: listMonitoredServices
    intent: List monitored SaaS services
    question: Which SaaS services are being monitored in my AppOmni environment?
  - id: monitoredServiceDetail
    intent: Get a monitored service instance
    question: What is the sync status and policy posture of one monitored service?
  - id: dataSyncs
    intent: Check sync timestamps for a service
    question: When did each data type last sync for a monitored service?
  - id: requestSyncDataType
    intent: Resync one data type on a monitored service
    question: How do I force a monitored service to refresh just one data type right now?
  - id: requestSyncAllDataTypes
    intent: Resync all data types on demand
    question: Can I trigger resyncs of every data type on a monitored service at once?
  - id: rotateIngestToken
    intent: Rotate a monitored service's ingest token
    question: How do I rotate the ingest token for a monitored service?
  - id: getIngestToken
    intent: Get a monitored service's ingest token
    question: Where do I get the ingest token a monitored service uses to sync?
  phrasing_ops: 7
  slug: appomni-monitored-services-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: 'Unified identities that stitch a person''s monitored-service accounts together by email, plus AppOmni platform users, limited users, groups, roles, permissions and the API authorization tokens used to '
  name: AppOmni Identity and Access API
  phrasing_intents:
  - id: listUnifiedIdentities
    intent: List unified identities (v1)
    question: Which unified identities exist across all monitored services?
  - id: unifiedIdentityDetails
    intent: Get a unified identity (v1)
    question: What are the details of one unified identity from the v1 endpoint?
  - id: listMonitoredServiceUsersLinkedToAUnifiedIdentity
    intent: List service users linked to a unified identity (v1)
    question: Which monitored service users are linked to a unified identity?
  - id: getMonitoredServiceUserDetails
    intent: Get a monitored service user (Lucid)
    question: What are the details of a monitored service user detected by a scan?
  - id: listUnifiedIdentities2
    intent: List unified identities with filters
    question: Which unified identities have at least one linked admin user?
  - id: getUnifiedIdentity
    intent: Get a unified identity (v2)
    question: What are the details of a unified identity on the v2 endpoint?
  - id: listServiceUsers
    intent: List monitored service users with filters
    question: Can I list service users who last logged in during a certain period?
  - id: getServiceUser
    intent: Get a monitored service user (v2)
    question: What are the details of a monitored service user on the v2 endpoint?
  phrasing_ops: 8
  slug: appomni-identity-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: AppOmni AgentGuard runtime prompt security — DLP and prompt-firewall classification for AI agent traffic.
  name: AppOmni Agent Guard API
  phrasing_intents:
  - id: classifyAgentPrompt
    intent: Classify an agent prompt for DLP and prompt firewall
    question: How do I check whether a prompt should be blocked before sending it to an agent?
  phrasing_ops: 1
  slug: appomni-agentguard-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: The AppOmni Developer Platform (AODP) enables the creation of custom service types allowing you to monitor the security posture of any application, including custom or proprietary apps that AppOmni do
  name: AppOmni AO Developer Platform API
  slug: appomni-ao-developer-platform-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: The Audit Logs API from AppOmni — 2 operation(s) for audit logs.
  name: AppOmni Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: Get AppOmni audit logs
    question: How do I pull the audit log entries for my tenant?
  - id: listAuditActionTypes
    intent: List audit action types
    question: What action types can I filter audit logs by?
  phrasing_ops: 2
  slug: appomni-audit-logs-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: The Authorization Tokens API from AppOmni — 7 operation(s) for authorization tokens.
  name: AppOmni Authorization Tokens API
  phrasing_intents:
  - id: exchangeRefreshTokenForNewAccessToken
    intent: Exchange a refresh token for a new access token
    question: How do I get a new access token when my current one expires?
  - id: manuallyGrantAccessTokenWithSpecificExpirationDate
    intent: Grant an access token with a custom expiration date
    question: How do I create a long-lived API token for a service-to-service integration?
  - id: introspectAccessToken
    intent: Check an access token's details
    question: Which user and application does my access token belong to?
  - id: revokeRefreshToken
    intent: Revoke a refresh token by its value
    question: How do I revoke a refresh token when I have the token string itself?
  - id: revokeRefreshTokenByTokenID
    intent: Revoke a refresh token by token ID
    question: Can I revoke a refresh token using its token ID?
  - id: getAPIApplicationByClientID
    intent: Look up an API application by client ID
    question: How do I find the API application ID from a client ID?
  - id: rotateAnAPIApplicationSClientSecret
    intent: Rotate an API application's client secret
    question: How do I rotate the client secret of an API application?
  phrasing_ops: 7
  slug: appomni-authorization-tokens-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: 'THIS FEATURE IS IN BETA - Please contact Customer Success to enable this early access API Provides a granular breakdown of policy assessments across monitored services, allowing you to identify areas '
  name: AppOmni [Beta] Policy Assessment Stats API
  phrasing_intents:
  - id: getPolicyStats
    intent: Get policy assessment stats for a policy
    question: How do I see the policy assessment stats for a posture policy?
  phrasing_ops: 1
  slug: appomni-beta-policy-assessment-stats-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: The Custom Field Values API accesses the value of the custom field associated with a given monitored service.
  name: AppOmni Custom Field Values for a Monitored Service API
  phrasing_intents:
  - id: listMSCustomFieldValue
    intent: List custom field values on a monitored service
    question: What values are set on the custom fields of a monitored service?
  - id: createMSCustomFieldValue
    intent: Create a custom field value for a monitored service
    question: How do I attach a new custom field value to a monitored service?
  - id: retrieveAMSCustomFieldValue
    intent: Get one custom field value on a monitored service
    question: What value is set on a specific custom field of a monitored service?
  - id: updateMSCustomFieldValue
    intent: Update a custom field value on a monitored service
    question: How do I change the value of a custom field on a monitored service?
  - id: deleteMSCustomFieldValue
    intent: Delete a custom field value from a monitored service
    question: How do I remove a custom field value from a monitored service?
  phrasing_ops: 5
  slug: appomni-custom-field-values-for-a-monitored-service-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: 'The Custom Fields API controls the tenant-wide fields that can be custom-created and assigned to different monitored services. Note : Delete operations for custom fields is disabled in this API for al'
  name: AppOmni Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields
    question: What custom fields have been created for my monitored services?
  - id: createCustomField
    intent: Create a new custom field
    question: How do I add a new custom field in AppOmni for my monitored services?
  - id: retrieveACustomField
    intent: Get a custom field
    question: What type and description does one custom field have?
  - id: updateCustomField
    intent: Edit an existing custom field
    question: Can I change the description of a custom field after it has been created?
  - id: listCustomFieldTypes
    intent: List custom field types
    question: Which data types can custom fields have?
  phrasing_ops: 5
  slug: appomni-custom-fields-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: The Discovery API from AppOmni — 3 operation(s) for discovery.
  name: AppOmni Discovery API
  phrasing_intents:
  - id: retrieveAppDiscoveryApp
    intent: Get one discovered app
    question: What does AppOmni know about a particular discovered app?
  - id: retrieveAppDiscoveryUserAppPage
    intent: Get a user's discovered app pages
    question: Which discovered apps has a given user opened?
  - id: retrieveAppDiscoveryUser
    intent: Look up a user in App Discovery
    question: Which user agents has a given user generated against our discovery data?
  phrasing_ops: 3
  slug: appomni-discovery-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: The Insights API from AppOmni — 6 operation(s) for insights.
  name: AppOmni Insights API
  phrasing_intents:
  - id: listInsights
    intent: List discovered insights
    question: Which discovered insights does AppOmni have for my tenant?
  - id: dismissInsightDismissASingleInsight
    intent: Dismiss a single discovered insight
    question: How do I mark a discovered security insight as dismissed?
  - id: listOccurrencesDB
    intent: List discovered insight occurrences
    question: What occurrences are recorded for every discovered insight?
  - id: getOccurrenceDetailsDB
    intent: Get a discovered insight occurrence
    question: What are the details of one discovered insight occurrence?
  - id: bulkDismissOccurrencesDB
    intent: Bulk dismiss insight occurrences (DB)
    question: Can I dismiss many discovered insight occurrences at once?
  - id: bulkRestoreOccurrencesDB
    intent: Bulk restore dismissed insight occurrences (DB)
    question: Can I undo the dismissal of several security findings at once?
  phrasing_ops: 6
  slug: appomni-insights-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: Marlin AI is an autonomous SaaS security AI that runs platform-wide deep analyses and correlations automatically across security observations in the AppOmni platform
  name: AppOmni Marlin AI API
  phrasing_intents:
  - id: marlinAIResults
    intent: Get the latest Marlin AI analysis results
    question: What did Marlin AI find in my environment last time?
  phrasing_ops: 1
  slug: appomni-marlin-ai-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: Posture Findings consolidates policy issues and Insights into a single view, allowing you to efficiently manage and resolve alerts. The Posture Findings API will exist concurrently with Insights and p
  name: AppOmni Posture Findings API
  slug: appomni-posture-findings-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: The Reports API from AppOmni — 6 operation(s) for reports.
  name: AppOmni Reports API
  phrasing_intents:
  - id: listAvailableReports
    intent: List the reports I can run
    question: Which compliance reports can I generate?
  - id: listReportCategories
    intent: List report categories
    question: What categories are the compliance reports grouped into?
  - id: generateASingleReport
    intent: Request a single report to be generated
    question: How do I request one report to be generated?
  - id: generateASingleReport2
    intent: Request a long report with POST
    question: Can I POST a long report request that would overflow a URL?
  - id: listReportGroups
    intent: List report groups
    question: Which report groups are configured?
  - id: createAReportGroup
    intent: Create a new report group
    question: How do I set up a group of compliance reports that generate on a schedule?
  - id: reportGroupDetails
    intent: Get a report group's details
    question: What are the details of a specific report group?
  - id: updateReportGroupDetails
    intent: Update an existing report group
    question: Can I rename a report group I already created or change who receives its reports?
  phrasing_ops: 9
  slug: appomni-reports-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: 'Use SCIM to connect your identity provider to AppOmni, and utilize this API to: - Get all users in a company - Activate or deactivate users - Update a user’s name, password, user name, email address -'
  name: AppOmni SCIM User Management API
  phrasing_intents:
  - id: updateUsers
    intent: Update a provisioned user
    question: How do I change a provisioned user's details?
  - id: user
    intent: Get a provisioned user
    question: How do I look up a provisioned user by ID?
  - id: allUsers
    intent: List provisioned users
    question: Which users have been provisioned to AppOmni?
  - id: userWithFilter
    intent: Find provisioned users by filter
    question: How do I find provisioned users matching a filter?
  - id: listGroups
    intent: List provisioned groups
    question: Which groups have been provisioned to AppOmni?
  phrasing_ops: 5
  slug: appomni-scim-user-management-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: The Users and Roles API from AppOmni — 7 operation(s) for users and roles.
  name: AppOmni Users and Roles API
  phrasing_intents:
  - id: listUsers
    intent: List all users in the instance
    question: Which users are configured in my AppOmni instance?
  - id: addUser
    intent: Create a new platform user
    question: How do I add a new user to AppOmni?
  - id: listUsersForRolesWithLimitedPermissions
    intent: List users for non-admin roles
    question: What user data can a non-admin user see?
  - id: listUsersByIDForRolesWithLimitedPermissions
    intent: Get one user for non-admin roles
    question: Can a non-admin user fetch a single user by ID?
  - id: listRBACRoles
    intent: List roles and permissions
    question: What roles and permissions are available?
  - id: getUserDetailsAndRoles
    intent: Get a user's details and roles
    question: What are the details and roles of a specific user?
  - id: deactivateOrActivateUser
    intent: Deactivate or reactivate a user
    question: How do I deactivate a user who left the company?
  - id: enableBreakglassAccessForEmergencies
    intent: Enable breakglass access for emergencies
    question: How do I let an admin bypass SSO in an emergency?
  phrasing_ops: 9
  slug: appomni-users-and-roles-api
- baseURL: https://{instance}.appomni.com
  baseurl_source: declared
  description: ValueList and ValueListElement are used to manage lists of items used by Insights. ValueLists have a type designation and will be used by Insights on convention based on their type. Overview - ValueLi
  name: AppOmni Value List API
  phrasing_intents:
  - id: listValueLists
    intent: List value lists
    question: What value lists are defined for my monitored services?
  - id: createValueList
    intent: Create a new value list
    question: Can I register a new named value list, such as a set of Power Platform domains?
  - id: listValueListElements
    intent: List elements of a value list
    question: What values are in a given value list?
  - id: createValueListElement
    intent: Add an element to a value list
    question: Can I add one more value, such as a URL, to an existing value list?
  phrasing_ops: 4
  slug: appomni-valuelist-api
artifact_total: 39
common:
- group: commercial
  href: https://artifacts.apis.io/appomni/finops/appomni-finops.yml
  title: ''
  type: FinOps
  url: finops/appomni-finops.yml
- group: other
  href: https://artifacts.apis.io/appomni/capabilities/appomni-capability-edges.yml
  title: AppOmni Business Capability Map
  type: CapabilityMap
  url: capabilities/appomni-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/appomni/overlays/appomni-security-events-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appomni-security-events-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/appomni/overlays/appomni-compliance-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appomni-compliance-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/appomni/overlays/appomni-scim-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appomni-scim-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/appomni/overlays/appomni-discovery-insights-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appomni-discovery-insights-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/appomni/overlays/appomni-developer-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appomni-developer-platform-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/appomni/overlays/appomni-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appomni-ai-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/appomni/openapi/_original/appomni-security-events-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/appomni-security-events-api-openapi.yml
- group: build
  title: ''
  type: Postman
  url: https://api.appomni.com/
- group: build
  href: https://artifacts.apis.io/appomni/collections/appomni-api.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/appomni-api.postman_collection.json
- group: build
  href: https://artifacts.apis.io/appomni/packages/appomni-packages.yml
  title: ''
  type: Packages
  url: packages/appomni-packages.yml
- group: agent
  href: https://artifacts.apis.io/appomni/mcp/appomni-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/appomni-mcp.yml
- group: build
  href: https://artifacts.apis.io/appomni/mcp/appomni-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/appomni-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/appomni/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/appomni/llms/appomni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appomni-llms.txt
- group: design
  href: https://artifacts.apis.io/appomni/conformance/appomni-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appomni-conformance.yml
- group: auth
  href: https://artifacts.apis.io/appomni/conformance/appomni-conformance.yml
  title: ''
  type: Compliance
  url: conformance/appomni-conformance.yml
- group: design
  href: https://artifacts.apis.io/appomni/errors/appomni-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appomni-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appomni/lifecycle/appomni-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appomni-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.appomni.com/
- group: design
  href: https://artifacts.apis.io/appomni/conventions/appomni-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appomni-conventions.yml
- group: design
  href: https://artifacts.apis.io/appomni/data-model/appomni-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appomni-data-model.yml
- group: auth
  href: https://artifacts.apis.io/appomni/authentication/appomni-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appomni-authentication.yml
- group: operate
  href: https://artifacts.apis.io/appomni/rate-limits/appomni-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appomni-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appomni/plans/appomni-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appomni-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/appomni/agentic-access/appomni-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appomni-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appomni/security/appomni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appomni-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appomni/security/appomni-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appomni-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://appomni.com/ao-labs-vulnerability-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/appomni/security/appomni-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/appomni-trust-center.yml
- group: auth
  title: ''
  type: Trust
  url: https://trust.appomni.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appomni
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appomni
- group: company
  title: ''
  type: Website
  url: https://appomni.com/
- group: docs
  title: ''
  type: Documentation
  url: https://appomni.com/resources/
- group: docs
  title: ''
  type: APIReference
  url: https://api.appomni.com/
- group: operate
  title: ''
  type: Support
  url: https://appomni.com/support/
- group: company
  title: ''
  type: Blog
  url: https://appomni.com/article-type/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://appomni.com/feed/
- group: start
  title: ''
  type: SignUp
  url: https://appomni.com/demo-request/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appomni.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appomni.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://appomni.com/newsroom/
- group: docs
  href: https://artifacts.apis.io/appomni/json-schema/appomni-paginated-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/appomni-paginated-list-schema.json
- group: build
  href: https://artifacts.apis.io/appomni/examples/appomni-occurrence-example.json
  title: ''
  type: Examples
  url: examples/appomni-occurrence-example.json
- group: design
  href: https://artifacts.apis.io/appomni/json-ld/appomni-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appomni-context.jsonld
- group: design
  href: https://artifacts.apis.io/appomni/vocabulary/appomni-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/appomni-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/appomni/rules/appomni-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/appomni-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/appomni/terms/appomni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appomni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appomni/privacy/appomni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appomni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appomni/eligibility/appomni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appomni-eligibility.yml
created: '2026-03-27'
description: AppOmni is a SaaS and AI security platform (SSPM) that gives security teams continuous visibility into the posture, identities, third-party connections and data exposure of the SaaS applications that run an enterprise — Salesforce, Microsoft 365, Google Workspace, Slack, ServiceNow, Okta, Workday, GitHub, Box, Zoom and custom applications built on its Developer Platform. It publishes a tenant-scoped REST API covering posture findings, policies, compliance reporting, monitored services, identity, discovery, insights, SCIM 2.0 provisioning and AI security, plus AskOmni (an MCP server) and AgentGuard runtime prompt protection for agentic AI.
examples:
- key_count: 12
  name: AppOmni Occurrence Example
  slug: appomni-occurrence-example
finops:
- has_sources: true
  method: derived
  name: AppOmni Finops
  primary_unit: ''
  service_category: ''
  slug: appomni-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appomni.png
json_schemas:
- name: Finding
  property_count: 27
  slug: appomni-finding
- name: Occurrence
  property_count: 12
  slug: appomni-occurrence
- name: PaginatedList
  property_count: 4
  slug: appomni-paginated-list
json_structures:
- name: AppOmni Occurrence Structure
  property_count: 0
  slug: appomni-occurrence-structure
jsonld:
- class_count: 25
  name: Appomni Context
  property_count: 5
  slug: appomni-context
layout: provider
mcp_servers:
- description: AskOmni is AppOmni's AI security assistant, and AppOmni publishes it as a Model Context Protocol server. Announced 2025-04-28 at RSA Conference as "the world's first MCP interface to SaaS security", i
  name: AskOmni MCP Server
  slug: askomni-mcp-server
modified: '2026-09-16'
name: AppOmni
nav: Providers
network: true
overview: 'AppOmni publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Policies API, Monitored Services API, Identity and Access API, and 15 more. Tagged areas include SaaS Security, SSPM, Compliance, Threat Detection, and CASB.


  The AppOmni catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AppOmni''s developer surface includes authentication, documentation, API reference, support, engineering blog, signup flow, code examples, and 45 more developer resources.'
plans:
- name: AppOmni Plans Pricing
  plan_count: 0
  slug: appomni-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: AppOmni Rate Limits
  slug: appomni-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AppOmni — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: appomni-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: AppOmni API Rules
  rule_count: 23
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 14
  slug: appomni-spectral-rules
score:
  band: strong
  composite: 58.3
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
    base: 55.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.33
  coverage:
    artifact_dirs: 39
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 76.1
    developer_ergonomics: 41.3
    discoverability: 78.3
    operational_transparency: 47.6
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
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
screenshot: https://apis.io/screenshots/appomni/appomni-2026-06-20T172343.png
security:
- kind: authentication
  name: AppOmni Authentication
  slug: appomni-authentication
  summary_line: http/apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: AppOmni Domain Security
  slug: appomni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AppOmni Vulnerability Disclosure
  slug: appomni-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: AppOmni Trust Center
  slug: appomni-trust-center
  summary_line: FedRAMP Moderate Authority to Operate, TX-RAMP, SOC 2 Type II, VPAT, NIST CSF, EU-US Data Privacy Framework, UK Extension to the EU-US Data Privacy Framework, Swiss-US Data Privacy Framework
skill_count: 4
skills:
- name: appomni-agentguard-prompt-firewall
  slug: appomni-agentguard-prompt-firewall
  url: https://artifacts.apis.io/appomni/skills/appomni-agentguard-prompt-firewall.md
- name: appomni-manage-policies-and-rules
  slug: appomni-manage-policies-and-rules
  url: https://artifacts.apis.io/appomni/skills/appomni-manage-policies-and-rules.md
- name: appomni-provision-users-scim
  slug: appomni-provision-users-scim
  url: https://artifacts.apis.io/appomni/skills/appomni-provision-users-scim.md
- name: appomni-triage-posture-findings
  slug: appomni-triage-posture-findings
  url: https://artifacts.apis.io/appomni/skills/appomni-triage-posture-findings.md
slug: appomni
tags:
- SaaS Security
- SSPM
- Compliance
- Threat Detection
- CASB
- Zero Trust
- Identity
- SCIM
- AI Security
- Posture Management
website: https://appomni.com/
---
