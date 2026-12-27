---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 0
  name: OpenText Cybersecurity Agentic Access
  operation_count: 159
  slug: opentext-cybersecurity-agentic-access
  summary_line: 159 operations · 71 acting
api_count: 1
apis:
- description: The Webroot Unity API is the multi-tenant REST platform OpenText Cybersecurity partners and managed service providers use to reach Webroot and Secure Cloud services — endpoint status, Global Site Mana
  name: Webroot Unity API
  slug: webroot-unity-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The Applications API from OpenText Cybersecurity — 15 operation(s) for applications.
  name: OpenText Cybersecurity Applications API
  phrasing_intents:
  - id: ApplicationsV3_GetApplication
    intent: Get an application
    question: What are the details of one application?
  - id: ApplicationsV3_PutApplication
    intent: Update an application
    question: How do I rename an application?
  - id: ApplicationsV3_Delete
    intent: Delete an application
    question: Can I delete an application?
  - id: ApplicationsV3_GetApplications
    intent: List applications
    question: Which applications exist in my tenant?
  - id: ApplicationsV3_PostApplication
    intent: Create an application and release
    question: How do I add a new application with a release?
  - id: ApplicationsV3_GetAutoReport
    intent: Get an application's auto-run report
    question: Which auto-run report type is set for an application?
  - id: ApplicationsV3_PostAutoReport
    intent: Set an application's auto-run report
    question: How do I schedule an auto-run report for an application?
  - id: ApplicationsV3_GetApplicationUsers
    intent: List users with access to an application
    question: Who has access to a given application?
  phrasing_ops: 22
  slug: opentext-cybersecurity-applications-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The Attributes API from OpenText Cybersecurity — 2 operation(s) for attributes.
  name: OpenText Cybersecurity Attributes API
  phrasing_intents:
  - id: AttributesV3_GetAttribute
    intent: List custom attributes
    question: What custom attributes are defined in my tenant?
  - id: AttributesV3_PostAttribute
    intent: Create a custom attribute
    question: How do I add a custom attribute to my tenant?
  - id: AttributesV3_PutAttribute
    intent: Update a custom attribute
    question: Can I change the default value of an existing attribute?
  - id: AttributesV3_Delete
    intent: Delete a custom attribute
    question: How do I remove a custom attribute?
  phrasing_ops: 4
  slug: opentext-cybersecurity-attributes-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The AuditTemplate API from OpenText Cybersecurity — 1 operation(s) for audittemplate.
  name: OpenText Cybersecurity Audit Template API
  phrasing_intents:
  - id: AuditTemplateV3_GetGlobalAuditTemplates
    intent: List global audit templates
    question: Which global audit templates are available for my tenant?
  - id: AuditTemplateV3_PutGlobalAuditTemplates
    intent: Create or update global audit templates
    question: How do I create a global audit template?
  phrasing_ops: 2
  slug: opentext-cybersecurity-audittemplate-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The FortifyOnDemandConnectNetworks API from OpenText Cybersecurity — 1 operation(s) for fortifyondemandconnectnetworks.
  name: OpenText Cybersecurity Fortify On Demand Connect Networks API
  phrasing_intents:
  - id: FortifyOnDemandConnectNetworksV3_GetNetworks
    intent: List Connect networks
    question: Which Connect networks are available for my tenant?
  phrasing_ops: 1
  slug: opentext-cybersecurity-fortifyondemandconnectnetworks-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The MultiFactorAuthorizationCode API from OpenText Cybersecurity — 1 operation(s) for multifactorauthorizationcode.
  name: OpenText Cybersecurity Multi Factor Authorization Code API
  phrasing_intents:
  - id: MultiFactorAuthorizationCodeV3_Post
    intent: Send a multi-factor authorization code
    question: How do I send a one-time code to a user for multi-factor login?
  phrasing_ops: 1
  slug: opentext-cybersecurity-multifactorauthorizationcode-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The Notifications API from OpenText Cybersecurity — 3 operation(s) for notifications.
  name: OpenText Cybersecurity Notifications API
  phrasing_intents:
  - id: NotificationsV3_GetUnreadNotifications
    intent: List unread notifications
    question: Which notifications have I not read yet?
  - id: NotificationsV3_GetReadNotifications
    intent: List read notifications
    question: What notifications have I already read?
  - id: NotificationsV3_MarkNotificaitonsAsRead
    intent: Mark notifications as read
    question: How do I mark several notifications as read at once?
  phrasing_ops: 3
  slug: opentext-cybersecurity-notifications-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The Releases API from OpenText Cybersecurity — 15 operation(s) for releases.
  name: OpenText Cybersecurity Releases API
  phrasing_intents:
  - id: ReleasesV3_GetRelease
    intent: Get a release
    question: What is the name and status of a specific release?
  - id: ReleasesV3_PutRelease
    intent: Update a release
    question: How do I rename an existing release or change its status?
  - id: ReleasesV3_DeleteRelease
    intent: Delete a release
    question: How do I delete a release I no longer need?
  - id: ReleasesV3_GetReleases
    intent: List releases
    question: Which releases exist for an application?
  - id: ReleasesV3_PostRelease
    intent: Create a release
    question: How do I create a new release for an application?
  - id: ReleasesV3_GetReleaseScanByScanId
    intent: Poll a scan's status
    question: Is a particular scan on a release finished yet?
  - id: ReleasesV3_GetReleasesFPR
    intent: Get a release's findings per release
    question: What is the findings per release (FPR) for a release?
  - id: ReleasesV3_CategoryRollups
    intent: Count vulnerabilities by category and severity
    question: How many vulnerabilities does each category have in a release?
  phrasing_ops: 18
  slug: opentext-cybersecurity-releases-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The Reports API from OpenText Cybersecurity — 7 operation(s) for reports.
  name: OpenText Cybersecurity Reports API
  phrasing_intents:
  - id: ReportsV3_GetReport
    intent: Get a report summary
    question: Can I pull the summary data for a specific report?
  - id: ReportsV3_Delete
    intent: Delete a report
    question: How do I delete a report?
  - id: ReportsV3_GetReports
    intent: List reports
    question: Which reports have been generated?
  - id: ReportsV3_PostReport
    intent: Create a report
    question: How do I generate a new report from an application release?
  - id: ReportsV3_Download
    intent: Download a report
    question: How do I download a report as a file?
  - id: ReportsV3_GetDataExports
    intent: List data export reports
    question: What data export reports exist?
  - id: ReportsV3_PostDataExport
    intent: Create a data export report
    question: How do I create a data export report?
  - id: ReportsV3_DownloadExport
    intent: Download a report export
    question: How do I download the binary file of a data export?
  phrasing_ops: 10
  slug: opentext-cybersecurity-reports-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The Scans API from OpenText Cybersecurity — 8 operation(s) for scans.
  name: OpenText Cybersecurity Scans API
  phrasing_intents:
  - id: ScansV3_GetScans
    intent: List scans
    question: Which scans have been completed in the last week?
  - id: ScansV3_GetScanSummary
    intent: Get a scan's summary
    question: What summary information is available for one scan?
  - id: ScansV3_DownloadManifest
    intent: Download a scan's manifest
    question: Where do I download the manifest file for a scan?
  - id: ScansV3_GetSiteTree
    intent: Get a scan's site tree
    question: What pages and URLs did a scan cover?
  - id: ScansV3_DownloadStaticScanSourceFile
    intent: Download a scan's source file
    question: Where do I download the static scan source file?
  - id: ScansV3_GetFPRByScanId
    intent: Download a scan's FPR file
    question: Where do I download the FPR file for a scan?
  - id: ScansV3_GetValidationResults
    intent: Check mobile scan validation results
    question: Did the mobile app payload validation pass?
  - id: ScansV3_PutScan
    intent: Update a scan
    question: Can I change attributes of an existing scan?
  phrasing_ops: 8
  slug: opentext-cybersecurity-scans-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The TenantEntitlements API from OpenText Cybersecurity — 2 operation(s) for tenantentitlements.
  name: OpenText Cybersecurity Tenant Entitlements API
  phrasing_intents:
  - id: TenantEntitlementsV3_Get
    intent: List active tenant entitlements
    question: Which entitlements does my tenant currently hold?
  - id: TenantEntitlementsV3_GetOpenSourceEntitlements
    intent: List active open source entitlements
    question: Which open source licenses are active for my tenant?
  phrasing_ops: 2
  slug: opentext-cybersecurity-tenantentitlements-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The TenantHeatMaps API from OpenText Cybersecurity — 1 operation(s) for tenantheatmaps.
  name: OpenText Cybersecurity Tenant Heat Maps API
  phrasing_intents:
  - id: TenantHeatMapsV3_GetTenantHeatMap
    intent: Get a tenant's security heat map values
    question: How secure is my tenant's code across the SDLC?
  phrasing_ops: 1
  slug: opentext-cybersecurity-tenantheatmaps-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The Tenants API from OpenText Cybersecurity — 2 operation(s) for tenants.
  name: OpenText Cybersecurity Tenants API
  phrasing_intents:
  - id: TenantsV3_GetFeatures
    intent: List the features available to my tenant
    question: Which features are enabled for my tenant?
  - id: TenantsV3_GetTenant
    intent: Get my tenant's data
    question: What tenant data is available to me?
  phrasing_ops: 2
  slug: opentext-cybersecurity-tenants-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The TenantSummary API from OpenText Cybersecurity — 1 operation(s) for tenantsummary.
  name: OpenText Cybersecurity Tenant Summary API
  phrasing_intents:
  - id: TenantSummaryV3_GetTenantSummary
    intent: Get a summary of the tenant
    question: What does the tenant summary show?
  phrasing_ops: 1
  slug: opentext-cybersecurity-tenantsummary-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The UserApplicationAccess API from OpenText Cybersecurity — 2 operation(s) for userapplicationaccess.
  name: OpenText Cybersecurity User Application Access API
  phrasing_intents:
  - id: UserApplicationAccessV3_GetUserApplicationAccess
    intent: List applications a user can access
    question: Which applications is a given user allowed to access?
  - id: UserApplicationAccessV3_PostUserApplicationAccess
    intent: Grant a user access to an application
    question: How do I give a user access to an application?
  - id: UserApplicationAccessV3_DeleteUserApplicationAccess
    intent: Revoke a user's access to an application
    question: How do I take away a user's access to an application?
  phrasing_ops: 3
  slug: opentext-cybersecurity-userapplicationaccess-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The UserGroupApplicationAccess API from OpenText Cybersecurity — 2 operation(s) for usergroupapplicationaccess.
  name: OpenText Cybersecurity User Group Application Access API
  phrasing_intents:
  - id: UserGroupApplicationAccessV3_GetUserGroupApplicationAccess
    intent: List applications a user group can access
    question: Which applications does a particular user group have access to?
  - id: UserGroupApplicationAccessV3_PostUserGroupApplicationAccess
    intent: Grant a user group access to an application
    question: How do I give a user group access to an application?
  - id: UserGroupApplicationAccessV3_DeleteUserGroupApplicationAccess
    intent: Revoke a user group's access to an application
    question: How do I remove an application from a user group's access?
  phrasing_ops: 3
  slug: opentext-cybersecurity-usergroupapplicationaccess-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The Users API from OpenText Cybersecurity — 2 operation(s) for users.
  name: OpenText Cybersecurity Users API
  phrasing_intents:
  - id: UsersV3_GetUser
    intent: Get a user
    question: How do I look up one user's details by ID?
  - id: UsersV3_PutUser
    intent: Update a user
    question: How do I change an existing user's email or role?
  - id: UsersV3_DeleteUser
    intent: Delete a user
    question: How do I remove a user from the tenant?
  - id: UsersV3_GetUsers
    intent: List users
    question: How do I list all users in the tenant?
  - id: UsersV3_PostUser
    intent: Create a user
    question: How do I add a new user to the tenant?
  phrasing_ops: 5
  slug: opentext-cybersecurity-users-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: The Vulnerabilities API from OpenText Cybersecurity — 20 operation(s) for vulnerabilities.
  name: OpenText Cybersecurity Vulnerabilities API
  phrasing_intents:
  - id: VulnerabilitiesV3_GetVulnerabilities
    intent: List vulnerabilities in a release
    question: What security vulnerabilities were found in a particular release?
  - id: VulnerabilitiesV3_GetVulnerabilityAllData
    intent: Get full data for one vulnerability
    question: How do I see every detail of a single vulnerability, including its history and screenshots?
  - id: VulnerabilitiesV3_GetVulnerabilitySummary
    intent: Get a vulnerability's summary
    question: What is the summary of a specific vulnerability?
  - id: VulnerabilitiesV3_GetVulnerabilityDetails
    intent: Get a vulnerability's details
    question: What are the details of a specific vulnerability?
  - id: VulnerabilitiesV3_GetVulnerabilityRecommendations
    intent: Get remediation recommendations for a vulnerability
    question: What remediation recommendations does Fortify give for a vulnerability?
  - id: VulnerabilitiesV3_GetVulnerabilityHistory
    intent: Get a vulnerability's history
    question: How has a vulnerability changed over time?
  - id: VulnerabilitiesV3_GetVulnerabilityScreenshots
    intent: List screenshots of a vulnerability
    question: What screenshots are attached to a vulnerability?
  - id: VulnerabilitiesV3_GetScreenshot
    intent: Get one vulnerability screenshot
    question: How do I download a single screenshot of a vulnerability?
  phrasing_ops: 20
  slug: opentext-cybersecurity-vulnerabilities-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The API Key Management API from OpenText Cybersecurity — 5 operation(s) for api key management.
  name: OpenText Cybersecurity API Key Management API
  phrasing_intents:
  - id: ApiKeyManagementV3_GetApiKeys
    intent: List API keys
    question: Which API keys have been issued to my tenant?
  - id: ApiKeyManagementV3_PostApiKey
    intent: Create an API key
    question: How do I generate a new API key for an application?
  - id: ApiKeyManagementV3_GetApiKey
    intent: Get an API key
    question: What role and name does a specific API key have?
  - id: ApiKeyManagementV3_PutApiKey
    intent: Update an API key
    question: Can I rename an existing API key or change its role?
  - id: ApiKeyManagementV3_DeleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key my tenant no longer uses?
  - id: ApiKeyManagementV3_PostNewSecret
    intent: Rotate an API key's secret
    question: Can I rotate the secret of an existing API key without creating a new one?
  - id: ApiKeyManagementV3_GetAssignedApplicationsToApiKey
    intent: List apps assigned to an API key
    question: Which applications currently have access to a given API key?
  - id: ApiKeyManagementV3_ApplicationAccess
    intent: Assign applications to an API key
    question: How do I grant an application access to an API key?
  phrasing_ops: 9
  slug: opentext-cybersecurity-api-key-management-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The DAST Automated Scans API from OpenText Cybersecurity — 9 operation(s) for dast automated scans.
  name: OpenText Cybersecurity DAST Automated Scans API
  phrasing_intents:
  - id: DastAutomatedScansV3_GetDastAutomatedScanSetup
    intent: Get a release's automated DAST scan setup
    question: What scan setup is configured for a release's automated DAST scans?
  - id: DastAutomatedScansV3_PutDastAutomatedWebsiteScanSetup
    intent: Set up automated scanning of a website
    question: How do I configure automated DAST scans for a website?
  - id: DastAutomatedScansV3_PutDastAutomatedWorkflowScanSetup
    intent: Set up automated scanning of a workflow
    question: How do I configure automated DAST scans for a workflow?
  - id: DastAutomatedScansV3_PutDastAutomatedOpenApiScanSetup
    intent: Save OpenAPI automated scan settings
    question: How do I save the setup for an automated OpenAPI scan?
  - id: DastAutomatedScansV3_PutDastAutomatedGraphQlScanSetup
    intent: Save GraphQL automated scan settings
    question: How do I save the setup for an automated GraphQL scan?
  - id: DastAutomatedScansV3_PutDastAutomatedGrpcScanSetup
    intent: Save gRPC automated scan settings
    question: How do I save the setup for an automated gRPC scan?
  - id: DastAutomatedScansV3_PutDastAutomatedPostmanScanSetup
    intent: Save Postman automated scan settings
    question: How do I save the setup for an automated Postman collection scan?
  - id: DastAutomatedScansV3_PatchDastAutomatedScanFileUpload
    intent: Upload a file for automated scans
    question: How do I upload a file for automated DAST scans?
  phrasing_ops: 9
  slug: opentext-cybersecurity-dast-automated-scans-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The Dynamic Scans API from OpenText Cybersecurity — 6 operation(s) for dynamic scans.
  name: OpenText Cybersecurity Dynamic Scans API
  phrasing_intents:
  - id: DynamicScansV3_GetDynamicScanSetup
    intent: Get a dynamic scan's setup
    question: What URL and authentication settings are configured for a dynamic scan?
  - id: DynamicScansV3_PutDynamicScanSetup
    intent: Save a dynamic scan's setup
    question: How do I set the URL and credentials for a dynamic scan?
  - id: DynamicScansV3_PatchDynamicScanManifestSetup
    intent: Upload a web service manifest
    question: How do I upload a Postman collection or OpenAPI document for a web service scan?
  - id: DynamicScansV3_StartDynamicScan
    intent: Start a dynamic scan
    question: How do I kick off a dynamic scan for a release?
  - id: DynamicScansV3_PutImportScan
    intent: Import a dynamic scan file
    question: How do I import an existing dynamic scan file in chunks?
  - id: DynamicScansV3_PutDynamicSetupDetailsToDastAutomated
    intent: Switch dynamic scan to DAST automated
    question: How do I convert a dynamic scan setup into a DAST automated scan?
  - id: DynamicScansV3_ParseTotpQrCode
    intent: Extract a TOTP secret from a QR code
    question: Can I read the TOTP secret out of a QR code image?
  phrasing_ops: 7
  slug: opentext-cybersecurity-dynamic-scans-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The Event Logs API from OpenText Cybersecurity — 1 operation(s) for event logs.
  name: OpenText Cybersecurity Event Logs API
  phrasing_intents:
  - id: EventLogsV3_Download
    intent: Download the last 24 hours of event logs
    question: Can I export the event logs from the last day as CSV?
  phrasing_ops: 1
  slug: opentext-cybersecurity-event-logs-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The Lookup Items API from OpenText Cybersecurity — 1 operation(s) for lookup items.
  name: OpenText Cybersecurity Lookup Items API
  phrasing_intents:
  - id: LookupItemsV3_GetLookupItems
    intent: List lookup items of a given type
    question: What lookup items are available for a given type?
  phrasing_ops: 1
  slug: opentext-cybersecurity-lookup-items-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The Mobile Scans API from OpenText Cybersecurity — 3 operation(s) for mobile scans.
  name: OpenText Cybersecurity Mobile Scans API
  phrasing_intents:
  - id: MobileScansV3_GetMobileScanSetup
    intent: Get a mobile scan setup
    question: What mobile scan setup is configured for a release?
  - id: MobileScansV3_PutMobileScanSetup
    intent: Save a mobile scan setup
    question: How do I set up a mobile scan with a framework and time zone?
  - id: MobileScansV3_Scan
    intent: Start a mobile scan
    question: How do I start a mobile scan for a release?
  - id: MobileScansV3_PutImportScan
    intent: Import a mobile scan file
    question: How do I import a mobile scan file in fragments?
  phrasing_ops: 4
  slug: opentext-cybersecurity-mobile-scans-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The Open Source Components API from OpenText Cybersecurity — 2 operation(s) for open source components.
  name: OpenText Cybersecurity Open Source Components API
  phrasing_intents:
  - id: OpenSourceComponentsV3_GetOpenSourceComponents
    intent: List open source components in an application
    question: Which open source components are used in my application?
  - id: OpenSourceComponentsV3_DownloadOpenSourceSbomFile
    intent: Download an application's open source SBOM
    question: How do I download the software bill of materials for an open source scan?
  phrasing_ops: 2
  slug: opentext-cybersecurity-open-source-components-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The Open Source Scans API from OpenText Cybersecurity — 1 operation(s) for open source scans.
  name: OpenText Cybersecurity Open Source Scans API
  phrasing_intents:
  - id: OpenSourceScansV3_StartScan
    intent: Start an open source scan on a release
    question: How do I kick off an open source scan for a release?
  phrasing_ops: 1
  slug: opentext-cybersecurity-open-source-scans-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The Personal Access Tokens API from OpenText Cybersecurity — 3 operation(s) for personal access tokens.
  name: OpenText Cybersecurity Personal Access Tokens API
  phrasing_intents:
  - id: PersonalAccessTokensV3_GetPersonalAccessToken
    intent: Get a personal access token
    question: How do I look up one personal access token by its ID?
  - id: PersonalAccessTokensV3_PutPersonalAccessToken
    intent: Update a personal access token
    question: Can I rename a personal access token or change its scopes?
  - id: PersonalAccessTokensV3_DeletePersonalAccessToken
    intent: Delete a personal access token
    question: How do I permanently delete a personal access token?
  - id: PersonalAccessTokensV3_GetPersonalAccessTokens
    intent: List personal access tokens
    question: Which personal access tokens exist in my tenant?
  - id: PersonalAccessTokensV3_PostPersonalAccessToken
    intent: Create a personal access token
    question: How do I create a personal access token with a limited lifetime?
  - id: PersonalAccessTokensV3_PutPersonalAccessTokenSecret
    intent: Create a new secret for a personal access token
    question: How do I rotate the secret of a personal access token?
  phrasing_ops: 6
  slug: opentext-cybersecurity-personal-access-tokens-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The Static Scans API from OpenText Cybersecurity — 6 operation(s) for static scans.
  name: OpenText Cybersecurity Static Scans API
  phrasing_intents:
  - id: StaticScansV3_StartScan
    intent: Start a static scan on a release
    question: How do I start a static scan on a release with a specific assessment type?
  - id: StaticScansV3_StartScanWithDefaults
    intent: Start a static scan using default settings
    question: Can I kick off a static scan on a release without choosing an assessment type?
  - id: StaticScansV3_StartScanAdvanced
    intent: Start a static scan with advanced options
    question: How do I start a static scan when an in-progress scan is already running?
  - id: StaticScansV3_PutImportScan
    intent: Import a static scan file
    question: How do I import a static scan file for a release?
  - id: StaticScansV3_GetStaticScanSetup
    intent: Get a release's static scan setup
    question: What assessment type and entitlement are set up for a release's static scans?
  - id: StaticScansV3_PutStaticScanSetup
    intent: Save a release's static scan setup
    question: How do I set the assessment type and entitlement for a release's static scans?
  - id: StaticScansV3_PutImportSarifScan
    intent: Import a SARIF file into a scan
    question: How do I import a SARIF file into a Fortify on Demand static scan?
  phrasing_ops: 7
  slug: opentext-cybersecurity-static-scans-api
- baseURL: https://unityapi.webrootcloudav.com
  baseurl_source: declared
  description: The User Management API from OpenText Cybersecurity — 3 operation(s) for user management.
  name: OpenText Cybersecurity User Management API
  phrasing_intents:
  - id: UserManagementV3_GetUserGroups
    intent: List user groups
    question: Which user groups exist in my tenant?
  - id: UserManagementV3_PostUserGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: UserManagementV3_PutGroup
    intent: Rename or clear a user group
    question: Can I rename an existing user group?
  - id: UserManagementV3_DeleteGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: UserManagementV3_GetGroupmembers
    intent: List members of a user group
    question: Who belongs to a particular user group?
  - id: UserManagementV3_UpdateGroupMembership
    intent: Add or remove users from a group
    question: How do I add specific users to a group?
  phrasing_ops: 6
  slug: opentext-cybersecurity-user-management-api
artifact_total: 145
asyncapis:
- description: ''
  name: Opentext Cybersecurity Webhooks
  slug: opentext-cybersecurity-webhooks
- description: ''
  name: Opentext Cybersecurity Webroot Unity Webhooks
  slug: opentext-cybersecurity-webroot-unity-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/opentext-cybersecurity/agentic-access/opentext-cybersecurity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opentext-cybersecurity-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/rules/opentext-cybersecurity-rules.yml
  title: ''
  type: Spectral
  url: rules/opentext-cybersecurity-rules.yml
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/json-ld/opentext-cybersecurity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opentext-cybersecurity-context.jsonld
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/vocabulary/opentext-cybersecurity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opentext-cybersecurity-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/asyncapi/opentext-cybersecurity-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opentext-cybersecurity-webhooks.yml
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/hosts/opentext-cybersecurity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opentext-cybersecurity-hosts.yml
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/vendors/opentext-cybersecurity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opentext-cybersecurity-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.opentext.com/en/media/solution-overview/opentext-secure-cloud-slo-en.pdf
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/overlays/opentext-cybersecurity-fortify-on-demand-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opentext-cybersecurity-fortify-on-demand-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/opentext-cybersecurity/security/opentext-cybersecurity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentext-cybersecurity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cybersecurity.opentext.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://community.opentext.com/cybersec/fortify
- group: docs
  title: ''
  type: Documentation
  url: https://community.opentext.com/cybersec/fortify/productdocs
- group: docs
  title: ''
  type: APIReference
  url: https://api.ams.fortify.com/swagger/ui/index
- group: start
  title: ''
  type: GettingStarted
  url: https://unityapi.webrootcloudav.com/Docs/en/APIDoc/GettingStarted
- group: operate
  title: ''
  type: Support
  url: https://cybersecurity.opentext.com/support/
- group: operate
  title: ''
  type: Community
  url: https://community.opentext.com/cybersec/fortify/f/discussions
- group: company
  title: ''
  type: Blog
  url: https://cybersecurity.opentext.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fortify
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fortify.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opentext.com/
- group: start
  title: ''
  type: SignUp
  url: https://cybersecurity.opentext.com/account-login/
- group: start
  title: ''
  type: Login
  url: https://my.webrootanywhere.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cybersecurity.opentext.com/legal/sdk-and-api-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opentext.com/about/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://cybersecurity.opentext.com/contact-us/
- group: agent
  href: https://artifacts.apis.io/opentext-cybersecurity/llms/opentext-cybersecurity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opentext-cybersecurity-llms.txt
- group: build
  href: https://artifacts.apis.io/opentext-cybersecurity/packages/opentext-cybersecurity-packages.yml
  title: ''
  type: Packages
  url: packages/opentext-cybersecurity-packages.yml
- group: build
  href: https://artifacts.apis.io/opentext-cybersecurity/packages/opentext-cybersecurity-packages.yml
  title: ''
  type: SDKs
  url: packages/opentext-cybersecurity-packages.yml
- group: build
  href: https://artifacts.apis.io/opentext-cybersecurity/cli/opentext-cybersecurity-cli.yml
  title: ''
  type: CLI
  url: cli/opentext-cybersecurity-cli.yml
- group: agent
  href: https://artifacts.apis.io/opentext-cybersecurity/mcp/opentext-cybersecurity-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opentext-cybersecurity-mcp.yml
- group: build
  href: https://artifacts.apis.io/opentext-cybersecurity/mcp/opentext-cybersecurity-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/opentext-cybersecurity-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opentext-cybersecurity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/opentext-cybersecurity/authentication/opentext-cybersecurity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opentext-cybersecurity-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opentext-cybersecurity/scopes/opentext-cybersecurity-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/opentext-cybersecurity-scopes.yml
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/conventions/opentext-cybersecurity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opentext-cybersecurity-conventions.yml
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/errors/opentext-cybersecurity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opentext-cybersecurity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/lifecycle/opentext-cybersecurity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opentext-cybersecurity-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/opentext-cybersecurity/lifecycle/opentext-cybersecurity-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/opentext-cybersecurity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/data-model/opentext-cybersecurity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opentext-cybersecurity-data-model.yml
- group: operate
  href: https://artifacts.apis.io/opentext-cybersecurity/rate-limits/opentext-cybersecurity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentext-cybersecurity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opentext-cybersecurity/plans/opentext-cybersecurity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opentext-cybersecurity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opentext-cybersecurity/changelog/opentext-cybersecurity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opentext-cybersecurity-changelog.yml
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/conformance/opentext-cybersecurity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentext-cybersecurity-conformance.yml
- group: auth
  href: https://artifacts.apis.io/opentext-cybersecurity/conformance/opentext-cybersecurity-conformance.yml
  title: ''
  type: Compliance
  url: conformance/opentext-cybersecurity-conformance.yml
- group: design
  href: https://artifacts.apis.io/opentext-cybersecurity/asyncapi/opentext-cybersecurity-webroot-unity-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opentext-cybersecurity-webroot-unity-webhooks.yml
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/grpc/opentext-cybersecurity-aviator-issue.proto
  title: ''
  type: Protobuf
  url: grpc/opentext-cybersecurity-aviator-issue.proto
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/grpc/opentext-cybersecurity-aviator-correlation.proto
  title: ''
  type: Protobuf
  url: grpc/opentext-cybersecurity-aviator-correlation.proto
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/grpc/opentext-cybersecurity-aviator-application.proto
  title: ''
  type: Protobuf
  url: grpc/opentext-cybersecurity-aviator-application.proto
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/grpc/opentext-cybersecurity-aviator-entitlement.proto
  title: ''
  type: Protobuf
  url: grpc/opentext-cybersecurity-aviator-entitlement.proto
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/grpc/opentext-cybersecurity-aviator-dast-entitlement.proto
  title: ''
  type: Protobuf
  url: grpc/opentext-cybersecurity-aviator-dast-entitlement.proto
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/grpc/opentext-cybersecurity-aviator-accesstoken.proto
  title: ''
  type: Protobuf
  url: grpc/opentext-cybersecurity-aviator-accesstoken.proto
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/capabilities/opentext-cybersecurity-capability-edges.yml
  title: OpenText Cybersecurity Business Capability Map
  type: CapabilityMap
  url: capabilities/opentext-cybersecurity-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/opentext-cybersecurity/terms/opentext-cybersecurity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opentext-cybersecurity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/privacy/opentext-cybersecurity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opentext-cybersecurity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opentext-cybersecurity/eligibility/opentext-cybersecurity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opentext-cybersecurity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opentext-cybersecurity/ai-preferences/opentext-cybersecurity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opentext-cybersecurity-ai-preferences.yml
created: '2026-09-13'
description: OpenText Cybersecurity is the security business of OpenText, assembled from the Micro Focus security portfolio (Fortify application security, ArcSight threat detection and response, NetIQ identity and access management, Voltage data privacy) and the SMB/MSP brands OpenText acquired through Webroot, Carbonite and Zix — endpoint protection, DNS protection, EDR/MDR, email threat protection and encryption, security awareness training, backup and disaster recovery. Two product lines expose a public developer surface. OpenText Core Application Security (Fortify on Demand) publishes a live Swagger 2.0 contract with 159 operations across applications, releases, static/dynamic/mobile scans, vulnerabilities, reports and tenant administration, served per region from api.ams / api.emea / api.apac.fortify.com. The Webroot Unity API is the multi-tenant REST platform managed service providers use to run Secure Cloud sites, endpoints, policies, licensing and near-real-time event notifications.
  Fortify also ships a first-party CLI (fcli), a first-party MCP server inside that CLI, and a published set of Agent Skills for Claude Code, GitHub Copilot, Codex and Gemini CLI.
finops:
- has_sources: true
  method: derived
  name: OpenText Cybersecurity Finops
  primary_unit: ''
  service_category: ''
  slug: opentext-cybersecurity-finops
  template: true
image: https://cari01mstrop62eprod.dxcloud.episerver.net/globalassets/smb-media/images/banners/csot-homepage-hero-2.webp
json_schemas:
- name: ApiKey
  property_count: 8
  slug: opentext-cybersecurity-api-key
- name: Application
  property_count: 11
  slug: opentext-cybersecurity-application
- name: ApplicationUserPermissions
  property_count: 11
  slug: opentext-cybersecurity-application-user-permissions
- name: AttributeItemListResponse
  property_count: 4
  slug: opentext-cybersecurity-attribute-item-list-response
- name: AuditTemplateListResponse
  property_count: 4
  slug: opentext-cybersecurity-audit-template-list-response
- name: AuditTemplateResponse
  property_count: 3
  slug: opentext-cybersecurity-audit-template-response
- name: CreatePersonalAccessTokenResult
  property_count: 2
  slug: opentext-cybersecurity-create-personal-access-token-result
- name: DataExportListResponse
  property_count: 4
  slug: opentext-cybersecurity-data-export-list-response
- name: DataExport
  property_count: 6
  slug: opentext-cybersecurity-data-export
- name: DataExportTemplateListResponse
  property_count: 4
  slug: opentext-cybersecurity-data-export-template-list-response
- name: DeleteApplicationResponse
  property_count: 2
  slug: opentext-cybersecurity-delete-application-response
- name: DeleteUserResponse
  property_count: 2
  slug: opentext-cybersecurity-delete-user-response
- name: FortifyConnectApiNetworkListResponse
  property_count: 4
  slug: opentext-cybersecurity-fortify-connect-api-network-list-response
- name: GetAuditOptionsResponse
  property_count: 6
  slug: opentext-cybersecurity-get-audit-options-response
- name: GetDastAutomatedScanSetupResponse
  property_count: 22
  slug: opentext-cybersecurity-get-dast-automated-scan-setup-response
- name: GetDynamicScanSetupResponse
  property_count: 47
  slug: opentext-cybersecurity-get-dynamic-scan-setup-response
- name: GetTenantEntitlementResponse
  property_count: 3
  slug: opentext-cybersecurity-get-tenant-entitlement-response
- name: GetTenantOpenSourceEntitlementsResponse
  property_count: 2
  slug: opentext-cybersecurity-get-tenant-open-source-entitlements-response
- name: GetTenantResponse
  property_count: 3
  slug: opentext-cybersecurity-get-tenant-response
- name: GetVulnerabilitiesResponseVulnerabilityDTOLight
  property_count: 6
  slug: opentext-cybersecurity-get-vulnerabilities-response-vulnerability-dtolight
- name: GetVulnerabilitiesResponseVulnerabilityListItem
  property_count: 6
  slug: opentext-cybersecurity-get-vulnerabilities-response-vulnerability-list-item
- name: ImportSarifScanResponse
  property_count: 1
  slug: opentext-cybersecurity-import-sarif-scan-response
- name: LookupItemListResponse
  property_count: 4
  slug: opentext-cybersecurity-lookup-item-list-response
- name: MarkNotificaitonsAsReadRequest
  property_count: 1
  slug: opentext-cybersecurity-mark-notificaitons-as-read-request
- name: MobileScanSetup
  property_count: 6
  slug: opentext-cybersecurity-mobile-scan-setup
- name: MobileValidationStatus
  property_count: 2
  slug: opentext-cybersecurity-mobile-validation-status
- name: NotificationListResponse
  property_count: 4
  slug: opentext-cybersecurity-notification-list-response
- name: OpenSourceComponentListResponse
  property_count: 4
  slug: opentext-cybersecurity-open-source-component-list-response
- name: PatchDynamicScanSetupManifestResponse
  property_count: 3
  slug: opentext-cybersecurity-patch-dynamic-scan-setup-manifest-response
- name: PatchUserGroupMembershipRequest
  property_count: 2
  slug: opentext-cybersecurity-patch-user-group-membership-request
- name: PersonalAccessTokenModelListResponse
  property_count: 4
  slug: opentext-cybersecurity-personal-access-token-model-list-response
- name: PersonalAccessTokenModel
  property_count: 10
  slug: opentext-cybersecurity-personal-access-token-model
- name: PollingScanSummary
  property_count: 18
  slug: opentext-cybersecurity-polling-scan-summary
- name: PostApplicationRequest
  property_count: 14
  slug: opentext-cybersecurity-post-application-request
- name: PostAttributeRequest
  property_count: 7
  slug: opentext-cybersecurity-post-attribute-request
- name: PostAttributeResponse
  property_count: 3
  slug: opentext-cybersecurity-post-attribute-response
- name: PostAutoReportRequest
  property_count: 6
  slug: opentext-cybersecurity-post-auto-report-request
- name: PostMobileScanResponse
  property_count: 1
  slug: opentext-cybersecurity-post-mobile-scan-response
- name: PostMultiFactorAuthorizationCodeRequest
  property_count: 3
  slug: opentext-cybersecurity-post-multi-factor-authorization-code-request
- name: PostPersonalAccessTokenRequest
  property_count: 5
  slug: opentext-cybersecurity-post-personal-access-token-request
- name: PostReleaseRequest
  property_count: 8
  slug: opentext-cybersecurity-post-release-request
- name: PostReportRequest
  property_count: 6
  slug: opentext-cybersecurity-post-report-request
- name: PostStartScanResponse
  property_count: 3
  slug: opentext-cybersecurity-post-start-scan-response
- name: PostUserApplicationAccessRequest
  property_count: 1
  slug: opentext-cybersecurity-post-user-application-access-request
- name: PostUserGroupApplicationAccessRequest
  property_count: 1
  slug: opentext-cybersecurity-post-user-group-application-access-request
- name: PostUserGroupRequest
  property_count: 4
  slug: opentext-cybersecurity-post-user-group-request
- name: PostUserGroupResponse
  property_count: 2
  slug: opentext-cybersecurity-post-user-group-response
- name: PostUserRequest
  property_count: 8
  slug: opentext-cybersecurity-post-user-request
- name: PostVulnerabilityBulkEditRequest
  property_count: 8
  slug: opentext-cybersecurity-post-vulnerability-bulk-edit-request
- name: PutApplicationRequest
  property_count: 5
  slug: opentext-cybersecurity-put-application-request
- name: PutAttributeRequest
  property_count: 5
  slug: opentext-cybersecurity-put-attribute-request
- name: PutAttributeResponse
  property_count: 2
  slug: opentext-cybersecurity-put-attribute-response
- name: PutAuditTemplateFilterRequest
  property_count: 4
  slug: opentext-cybersecurity-put-audit-template-filter-request
- name: PutDastAutomatedGraphQLScanSetupRequest
  property_count: 15
  slug: opentext-cybersecurity-put-dast-automated-graph-qlscan-setup-request
- name: PutDastAutomatedGrpcScanSetupRequest
  property_count: 14
  slug: opentext-cybersecurity-put-dast-automated-grpc-scan-setup-request
- name: PutDastAutomatedOpenApiScanSetupRequest
  property_count: 13
  slug: opentext-cybersecurity-put-dast-automated-open-api-scan-setup-request
- name: PutDastAutomatedWebsiteScanSetupRequest
  property_count: 19
  slug: opentext-cybersecurity-put-dast-automated-website-scan-setup-request
- name: PutDastAutomatedWorkflowScanSetupRequest
  property_count: 11
  slug: opentext-cybersecurity-put-dast-automated-workflow-scan-setup-request
- name: PutDynamicScanSetupRequest
  property_count: 45
  slug: opentext-cybersecurity-put-dynamic-scan-setup-request
- name: PutDynamicScanSetupResponse
  property_count: 2
  slug: opentext-cybersecurity-put-dynamic-scan-setup-response
- name: PutImportScanResponse
  property_count: 2
  slug: opentext-cybersecurity-put-import-scan-response
- name: PutMobileScanSetupRequest
  property_count: 18
  slug: opentext-cybersecurity-put-mobile-scan-setup-request
- name: PutMobileScanSetupResponse
  property_count: 2
  slug: opentext-cybersecurity-put-mobile-scan-setup-response
- name: PutPersonalAccessTokenRequest
  property_count: 3
  slug: opentext-cybersecurity-put-personal-access-token-request
- name: PutPersonalAccessTokenSecretRequest
  property_count: 2
  slug: opentext-cybersecurity-put-personal-access-token-secret-request
- name: PutReleaseRequest
  property_count: 6
  slug: opentext-cybersecurity-put-release-request
- name: PutScanRequest
  property_count: 1
  slug: opentext-cybersecurity-put-scan-request
- name: PutScanResponse
  property_count: 2
  slug: opentext-cybersecurity-put-scan-response
- name: PutStaticScanSetupRequest
  property_count: 12
  slug: opentext-cybersecurity-put-static-scan-setup-request
- name: PutStaticScanSetupResponse
  property_count: 5
  slug: opentext-cybersecurity-put-static-scan-setup-response
- name: PutUserGroupRequest
  property_count: 3
  slug: opentext-cybersecurity-put-user-group-request
- name: PutUserRequest
  property_count: 9
  slug: opentext-cybersecurity-put-user-request
- name: PutUserResponse
  property_count: 2
  slug: opentext-cybersecurity-put-user-response
- name: Release
  property_count: 53
  slug: opentext-cybersecurity-release
- name: ReportListResponse
  property_count: 4
  slug: opentext-cybersecurity-report-list-response
- name: Report
  property_count: 13
  slug: opentext-cybersecurity-report
- name: ScanListResponse
  property_count: 4
  slug: opentext-cybersecurity-scan-list-response
- name: Scan
  property_count: 35
  slug: opentext-cybersecurity-scan
- name: ScanSummary
  property_count: 40
  slug: opentext-cybersecurity-scan-summary
- name: SiteTreeListResponse
  property_count: 4
  slug: opentext-cybersecurity-site-tree-list-response
- name: StartDynamicScanRequest
  property_count: 11
  slug: opentext-cybersecurity-start-dynamic-scan-request
- name: StaticScanSetup
  property_count: 16
  slug: opentext-cybersecurity-static-scan-setup
- name: TenantFeatureListResponse
  property_count: 4
  slug: opentext-cybersecurity-tenant-feature-list-response
- name: TenantHeatMap
  property_count: 5
  slug: opentext-cybersecurity-tenant-heat-map
- name: TenantSummaryListResponse
  property_count: 4
  slug: opentext-cybersecurity-tenant-summary-list-response
- name: UserApplicationAccessListResponse
  property_count: 4
  slug: opentext-cybersecurity-user-application-access-list-response
- name: UserGroupApplicationAccessListResponse
  property_count: 4
  slug: opentext-cybersecurity-user-group-application-access-list-response
- name: UserGroupListResponse
  property_count: 4
  slug: opentext-cybersecurity-user-group-list-response
- name: UserListResponse
  property_count: 4
  slug: opentext-cybersecurity-user-list-response
- name: User
  property_count: 15
  slug: opentext-cybersecurity-user
- name: VulnerabilityAllData
  property_count: 14
  slug: opentext-cybersecurity-vulnerability-all-data
- name: VulnerabilityAuditOptions
  property_count: 9
  slug: opentext-cybersecurity-vulnerability-audit-options
- name: VulnerabilityDetails
  property_count: 17
  slug: opentext-cybersecurity-vulnerability-details
- name: VulnerabilitySummary
  property_count: 20
  slug: opentext-cybersecurity-vulnerability-summary
jsonld:
- class_count: 120
  name: Opentext Cybersecurity Context
  property_count: 333
  slug: opentext-cybersecurity-context
layout: provider
mcp_servers:
- description: ''
  name: fcli MCP server (OpenText Fortify)
  slug: fcli-mcp-server-opentext-fortify
modified: '2026-09-13'
name: OpenText Cybersecurity
nav: Providers
network: true
overview: 'OpenText Cybersecurity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Applications API, Attributes API, Audit Template API, and 26 more. Tagged areas include Cybersecurity, Application Security, Vulnerability Management, SAST, and DAST.


  The OpenText Cybersecurity catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OpenText Cybersecurity''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 50 more developer resources.'
plans:
- name: OpenText Cybersecurity Plans Pricing
  plan_count: 0
  slug: opentext-cybersecurity-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: OpenText Cybersecurity Rate Limits
  slug: opentext-cybersecurity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: OpenText Cybersecurity API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: opentext-cybersecurity-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.77
  coverage:
    artifact_dirs: 44
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 66.6
    developer_ergonomics: 60.5
    discoverability: 73.3
    operational_transparency: 52.4
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opentext-cybersecurity/opentext-cybersecurity-2026-10-11T112103.png
security:
- kind: authentication
  name: OpenText Cybersecurity Authentication
  slug: opentext-cybersecurity-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: OpenText Cybersecurity Domain Security
  slug: opentext-cybersecurity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: fortify-exploitability-analysis
  slug: opentext-cybersecurity-agent-fortify-exploitability-analysis
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-agent-fortify-exploitability-analysis.md
- name: fortify-onboarding
  slug: opentext-cybersecurity-agent-fortify-onboard
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-agent-fortify-onboard.md
- name: fcli-common
  slug: opentext-cybersecurity-fcli-common
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-fcli-common.md
- name: fortify-change-review
  slug: opentext-cybersecurity-fortify-change-review
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-fortify-change-review.md
- name: fortify-cicd-integration
  slug: opentext-cybersecurity-fortify-cicd-integration
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-fortify-cicd-integration.md
- name: fortify-create-app
  slug: opentext-cybersecurity-fortify-create-app
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-fortify-create-app.md
- name: fortify-dependency-upgrade
  slug: opentext-cybersecurity-fortify-dependency-upgrade
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-fortify-dependency-upgrade.md
- name: fortify-exploitability-analysis
  slug: opentext-cybersecurity-fortify-exploitability-analysis
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-fortify-exploitability-analysis.md
- name: fortify-fod
  slug: opentext-cybersecurity-fortify-fod
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-fortify-fod.md
- name: fortify-remediate
  slug: opentext-cybersecurity-fortify-remediate
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-fortify-remediate.md
- name: fortify-ssc
  slug: opentext-cybersecurity-fortify-ssc
  url: https://artifacts.apis.io/opentext-cybersecurity/skills/opentext-cybersecurity-fortify-ssc.md
slug: opentext-cybersecurity
tags:
- Cybersecurity
- Application Security
- Vulnerability Management
- SAST
- DAST
- Endpoint Security
- Threat Detection
- Email Security
- Backup and Recovery
- Managed Service Providers
- Identity and Access
- Privacy
- Enterprise Software
website: https://cybersecurity.opentext.com/
---
