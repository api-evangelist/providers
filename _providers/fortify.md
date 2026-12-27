---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 1
  name: Fortify Agentic Access
  operation_count: 138
  slug: fortify-agentic-access
  summary_line: 138 operations · 62 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage alert definitions
  name: Fortify Alert Definitions API
  phrasing_intents:
  - id: listAlertDefinitions
    intent: List configured alert definitions
    question: Which alert definitions are configured in my Fortify Software Security Center?
  phrasing_ops: 1
  slug: fortify-alert-definitions-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage API keys for programmatic access
  name: Fortify API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List API keys
    question: Which API keys exist for my tenant?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for programmatic access?
  - id: getApiKey
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: updateApiKey
    intent: Update an API key
    question: Can I rename an existing API key?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I permanently remove an API key?
  phrasing_ops: 5
  slug: fortify-api-keys-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage applications and their configurations
  name: Fortify Applications API
  phrasing_intents:
  - id: listApplications
    intent: List applications in the tenant
    question: Which applications are in my Fortify on Demand tenant?
  - id: createApplication
    intent: Create an application with an initial release
    question: How do I add a new application to Fortify on Demand with its first release?
  - id: getApplication
    intent: Get an application
    question: What are the details of a specific application?
  - id: updateApplication
    intent: Update an application's properties
    question: How do I change the description or notification emails of an existing application?
  - id: deleteApplication
    intent: Delete an application and all its data
    question: How do I permanently remove an application and all its releases and scans?
  - id: listApplicationReleases
    intent: List an application's releases
    question: What releases have been created for a particular application?
  - id: listApplicationScans
    intent: List an application's scans
    question: Which static, dynamic and mobile scans have run against an application?
  - id: getApplicationIssueCountBySeverity
    intent: Count an application's issues by severity
    question: How many high and critical issues does an application have?
  phrasing_ops: 14
  slug: fortify-applications-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage scan artifacts and uploads
  name: Fortify Artifacts API
  phrasing_intents:
  - id: listProjectVersionArtifacts
    intent: List scan results uploaded to a project version
    question: Which FPR files have been uploaded to a project version?
  - id: uploadProjectVersionArtifact
    intent: Upload a scan results file to a project version
    question: How do I upload an FPR file so Fortify can process it?
  - id: getProjectVersionArtifact
    intent: Get a scan results artifact
    question: What details are stored for one uploaded artifact?
  - id: deleteProjectVersionArtifact
    intent: Delete a scan results artifact
    question: How do I remove an uploaded FPR file from a project version?
  phrasing_ops: 4
  slug: fortify-artifacts-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage application attributes
  name: Fortify Attributes API
  phrasing_intents:
  - id: listAttributes
    intent: List application attributes
    question: Which application attributes are defined for my tenant?
  - id: createAttribute
    intent: Create an application attribute
    question: How do I add a new attribute to an application?
  - id: updateAttribute
    intent: Update an application attribute
    question: How do I change the type of an existing application attribute?
  - id: deleteAttribute
    intent: Delete an application attribute
    question: How do I permanently remove an application attribute?
  - id: listProjectVersionAttributes
    intent: List attribute values on a project version
    question: What attribute values are set on a project version?
  - id: updateProjectVersionAttributes
    intent: Update attribute values on a project version
    question: How do I change the attribute values assigned to a project version?
  - id: listAttributeDefinitions
    intent: List attribute definitions
    question: What attribute definitions are configured in the system?
  - id: createAttributeDefinition
    intent: Create an attribute definition
    question: How do I define a new attribute type for the system?
  phrasing_ops: 8
  slug: fortify-attributes-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage audit templates for vulnerability triage
  name: Fortify Audit Templates API
  phrasing_intents:
  - id: setReleaseAuditAction
    intent: Set an audit action on a release
    question: How do I approve or reject vulnerabilities in a release?
  - id: getReleaseAuditOptions
    intent: Get the audit options for a release
    question: What statuses and custom fields can I audit on a release?
  phrasing_ops: 2
  slug: fortify-audit-templates-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage authentication entities (users and LDAP groups)
  name: Fortify Auth Entities API
  phrasing_intents:
  - id: listProjectVersionAuthEntities
    intent: List users and groups on a project version
    question: Which users and LDAP groups have access to a project version?
  - id: updateProjectVersionAuthEntities
    intent: Assign users and groups to a project version
    question: How do I grant users or LDAP groups access to a project version?
  phrasing_ops: 2
  slug: fortify-auth-entities-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage authentication tokens
  name: Fortify Authentication API
  phrasing_intents:
  - id: createToken
    intent: Create an API authentication token
    question: How do I get an API token to call the Software Security Center REST API?
  - id: revokeToken
    intent: Revoke an API authentication token
    question: How do I revoke an API token I no longer need?
  phrasing_ops: 2
  slug: fortify-authentication-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: CI/CD pipeline integration endpoints
  name: Fortify CI/CD API
  phrasing_intents:
  - id: startScanCicd
    intent: Start a DAST scan from CI/CD
    question: How do I kick off a dynamic scan from my CI/CD pipeline?
  - id: getScanSettingsCicdToken
    intent: Get a scan settings' CI/CD token
    question: Where do I get the token a CI/CD pipeline uses to trigger a scan?
  - id: regenerateScanSettingsCicdToken
    intent: Regenerate a scan settings' CI/CD token
    question: How do I rotate the CI/CD token for a scan settings configuration?
  phrasing_ops: 3
  slug: fortify-ci-cd-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage cloud scan worker pools
  name: Fortify Cloud Pools API
  phrasing_intents:
  - id: listCloudPools
    intent: List cloud scan worker pools
    question: Which cloud pools are available for scanning?
  phrasing_ops: 1
  slug: fortify-cloud-pools-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage custom tags for issue triage
  name: Fortify Custom Tags API
  phrasing_intents:
  - id: listProjectVersionCustomTags
    intent: List custom tags on a project version
    question: Which custom tags are configured on a project version?
  - id: getCustomTag
    intent: Get a custom tag
    question: What are the details of a custom tag?
  phrasing_ops: 2
  slug: fortify-custom-tags-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Configure and start DAST automated scans
  name: Fortify DAST Automated Scans API
  phrasing_intents:
  - id: getDastAutomatedScanSetup
    intent: Get a release's automated DAST scan setup
    question: What website and scan policy are set up for automated DAST scans on a release?
  - id: saveDastAutomatedWebsiteScanSetup
    intent: Save a release's automated website DAST scan setup
    question: How do I set the URL and scan policy for automated website scans on a release?
  - id: saveDastAutomatedOpenApiScanSetup
    intent: Save a release's automated OpenAPI DAST scan setup
    question: How do I configure automated API scans from an OpenAPI spec on a release?
  - id: startDastAutomatedScan
    intent: Start an automated DAST scan on a release
    question: How do I kick off an automated DAST scan for a release?
  phrasing_ops: 4
  slug: fortify-dast-automated-scans-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Configure and start dynamic application security testing scans
  name: Fortify Dynamic Scans API
  phrasing_intents:
  - id: getDynamicScanSetup
    intent: Get a release's dynamic scan setup
    question: What dynamic scan setup is configured for a release?
  - id: saveDynamicScanSetup
    intent: Save a dynamic scan setup for a release
    question: How do I configure dynamic scanning for a release, like the URL and time zone?
  - id: startDynamicScan
    intent: Start a dynamic scan on a release
    question: How do I kick off a dynamic scan for a release?
  phrasing_ops: 3
  slug: fortify-dynamic-scans-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Access tenant event logs
  name: Fortify Event Logs API
  phrasing_intents:
  - id: downloadEventLogs
    intent: Download the tenant's event logs
    question: Can I export the security events from the last 24 hours as a CSV?
  phrasing_ops: 1
  slug: fortify-event-logs-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: System feature and connectivity information
  name: Fortify Features API
  phrasing_intents:
  - id: listFeatures
    intent: List system features and connectivity
    question: Which system features are available on this Software Security Center instance?
  phrasing_ops: 1
  slug: fortify-features-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage file transfer tokens
  name: Fortify File Tokens API
  phrasing_intents:
  - id: createFileToken
    intent: Create a single-use file transfer token
    question: How do I get a token to upload or download an artifact?
  phrasing_ops: 1
  slug: fortify-file-tokens-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Retrieve issue filter metadata
  name: Fortify Issue Selectors API
  phrasing_intents:
  - id: getProjectVersionIssueSelectorSet
    intent: Get issue selector metadata for a project version
    question: What issue groupings and filters can I use when querying issues in a project version?
  phrasing_ops: 1
  slug: fortify-issue-selectors-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Access and manage vulnerability issues
  name: Fortify Issues API
  phrasing_intents:
  - id: listProjectVersionIssues
    intent: List issues in a project version
    question: What vulnerabilities are in a project version?
  - id: getProjectVersionIssue
    intent: Get one issue in a project version
    question: How do I see the details of a single issue?
  phrasing_ops: 2
  slug: fortify-issues-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Monitor processing jobs
  name: Fortify Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List processing jobs
    question: What artifact processing or report generation jobs are running on the server?
  - id: getJob
    intent: Get a processing job
    question: How do I check the status of one artifact processing job?
  phrasing_ops: 2
  slug: fortify-jobs-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Retrieve lookup and reference data
  name: Fortify Lookup Items API
  phrasing_intents:
  - id: listLookupItems
    intent: List lookup items by type
    question: What scan types, time zones and status values can I look up?
  phrasing_ops: 1
  slug: fortify-lookup-items-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage microservices within applications
  name: Fortify Microservices API
  phrasing_intents:
  - id: listApplicationMicroservices
    intent: List an application's microservices
    question: What microservices belong to my application?
  - id: createApplicationMicroservice
    intent: Add a microservice to an application
    question: How do I register a new microservice with an application?
  phrasing_ops: 2
  slug: fortify-microservices-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Configure and start mobile application security testing scans
  name: Fortify Mobile Scans API
  phrasing_intents:
  - id: getMobileScanSetup
    intent: Get a mobile scan setup
    question: What mobile scan setup is configured for a release?
  - id: saveMobileScanSetup
    intent: Save a mobile scan setup
    question: How do I change the mobile scan setup for a release?
  - id: startMobileScan
    intent: Start a mobile scan
    question: How do I upload an app binary to start a mobile scan?
  phrasing_ops: 3
  slug: fortify-mobile-scans-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage user notifications
  name: Fortify Notifications API
  phrasing_intents:
  - id: listUnreadNotifications
    intent: List unread notifications
    question: What unread security notifications have I received?
  - id: listReadNotifications
    intent: List read notifications
    question: Which notifications have I already read?
  - id: markNotificationsAsRead
    intent: Mark notifications as read
    question: How do I mark notifications as read?
  phrasing_ops: 3
  slug: fortify-notifications-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: View open source component data
  name: Fortify Open Source Components API
  phrasing_intents:
  - id: listOpenSourceComponents
    intent: List open source components across apps
    question: Which open source components are in my applications?
  phrasing_ops: 1
  slug: fortify-open-source-components-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage open source / software composition analysis scans
  name: Fortify Open Source Scans API
  phrasing_intents:
  - id: startOpenSourceScan
    intent: Start an open source scan on a release
    question: How do I kick off a software composition analysis scan on a release?
  - id: downloadOpenSourceSbom
    intent: Download an open source scan's SBOM
    question: Where do I get the Software Bill of Materials for an open source scan?
  phrasing_ops: 2
  slug: fortify-open-source-scans-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Access performance indicator data
  name: Fortify Performance Indicators API
  phrasing_intents:
  - id: listPerformanceIndicators
    intent: Get performance indicator data
    question: How healthy is the Software Security Center right now?
  phrasing_ops: 1
  slug: fortify-performance-indicators-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage personal access tokens
  name: Fortify Personal Access Tokens API
  phrasing_intents:
  - id: listPersonalAccessTokens
    intent: List my personal access tokens
    question: Which personal access tokens have I created?
  - id: createPersonalAccessToken
    intent: Create a personal access token
    question: How do I generate a personal access token for the API?
  - id: getPersonalAccessToken
    intent: Get a personal access token
    question: What are the details of one personal access token?
  - id: updatePersonalAccessToken
    intent: Rename a personal access token
    question: Can I rename a personal access token?
  - id: deletePersonalAccessToken
    intent: Delete a personal access token
    question: How do I permanently delete a personal access token?
  phrasing_ops: 5
  slug: fortify-personal-access-tokens-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage application versions within projects
  name: Fortify Project Versions API
  phrasing_intents:
  - id: listProjectVersions
    intent: List application versions
    question: Which application versions do I have access to in Fortify Software Security Center?
  - id: createProjectVersion
    intent: Create an application version
    question: How do I add a new application version to a project?
  - id: getProjectVersion
    intent: Get an application version
    question: What are the details of one application version?
  - id: updateProjectVersion
    intent: Update an application version
    question: Can I rename an application version?
  - id: deleteProjectVersion
    intent: Delete an application version
    question: Does deleting an application version also remove its scan data?
  - id: performProjectVersionAction
    intent: Commit or copy an application version
    question: How do I commit an application version so it can be analyzed?
  phrasing_ops: 6
  slug: fortify-project-versions-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage top-level projects
  name: Fortify Projects API
  phrasing_intents:
  - id: listProjects
    intent: List security projects
    question: Which security projects are set up in Fortify Software Security Center?
  - id: createProject
    intent: Create a security project
    question: How do I create a new project to organize application versions?
  - id: getProject
    intent: Get a security project
    question: What are the details of one security project?
  - id: updateProject
    intent: Update a security project
    question: Can I rename an existing security project?
  - id: deleteProject
    intent: Delete a security project
    question: How do I permanently delete a security project?
  phrasing_ops: 5
  slug: fortify-projects-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage releases within applications
  name: Fortify Releases API
  phrasing_intents:
  - id: listApplicationReleases
    intent: List the releases of an application
    question: What releases have been created for one application?
  - id: listReleases
    intent: List all releases across the tenant
    question: Which releases can my user account see across all applications?
  - id: createRelease
    intent: Create a release in an application
    question: How do I add a new release to an application?
  - id: getRelease
    intent: Get a release's details
    question: What are the details of a specific release?
  - id: updateRelease
    intent: Update a release's name or status
    question: Can I rename an existing release?
  - id: deleteRelease
    intent: Delete a release and its data
    question: How do I permanently delete a release?
  - id: listReleaseScans
    intent: List the scans run on a release
    question: Which scans have been run on a release?
  - id: getReleaseScan
    intent: Get a scan's summary on a release
    question: What summary does a specific scan on a release return?
  phrasing_ops: 16
  slug: fortify-releases-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Generate and download reports
  name: Fortify Reports API
  phrasing_intents:
  - id: downloadReleaseFpr
    intent: Download a release's FPR file
    question: How do I download the Fortify Project Results file for a release?
  - id: listReportDefinitions
    intent: List report definitions
    question: Which report definitions can I use to generate reports?
  phrasing_ops: 2
  slug: fortify-reports-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage saved report configurations
  name: Fortify Saved Reports API
  phrasing_intents:
  - id: listSavedReports
    intent: List generated reports
    question: Which generated reports exist in my Software Security Center?
  - id: generateReport
    intent: Schedule a report generation
    question: How do I generate a new report from a saved report definition?
  - id: getSavedReport
    intent: Get a saved report
    question: What are the details of a saved report?
  - id: deleteSavedReport
    intent: Delete a saved report
    question: How do I delete a saved report?
  phrasing_ops: 4
  slug: fortify-saved-reports-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage scan policies
  name: Fortify Scan Policies API
  phrasing_intents:
  - id: listScanPolicies
    intent: List DAST scan policies
    question: Which vulnerability check policies can I run scans against?
  - id: getScanPolicy
    intent: Get a DAST scan policy
    question: What checks does a particular scan policy include?
  phrasing_ops: 2
  slug: fortify-scan-policies-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage scheduled scans
  name: Fortify Scan Schedules API
  phrasing_intents:
  - id: listScanSchedules
    intent: List scheduled DAST scans
    question: Which dynamic application security scans are scheduled in ScanCentral?
  - id: createScanSchedule
    intent: Schedule a dynamic application security scan
    question: How do I schedule a recurring dynamic scan of a web app?
  - id: getScanSchedule
    intent: Get a scheduled scan
    question: What settings and schedule type does one scheduled scan use?
  - id: updateScanSchedule
    intent: Update a scheduled scan
    question: Can I change the start time of a scan I already scheduled?
  - id: deleteScanSchedule
    intent: Delete a scheduled scan
    question: How do I remove a scheduled scan?
  phrasing_ops: 5
  slug: fortify-scan-schedules-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage scan configuration settings
  name: Fortify Scan Settings API
  phrasing_intents:
  - id: listScanSettings
    intent: List scan settings
    question: Which scan settings configurations are defined for my WebInspect scans?
  - id: createScanSettings
    intent: Create a scan settings configuration
    question: How do I define a new scan configuration with a starting URL and policy?
  - id: getScanSettings
    intent: Get a scan settings configuration
    question: What starting URL and policy are set on a particular scan settings config?
  - id: updateScanSettings
    intent: Update a scan settings configuration
    question: How do I change the starting URL of an existing scan settings config?
  - id: deleteScanSettings
    intent: Delete a scan settings configuration
    question: How do I remove a scan settings configuration I no longer use?
  - id: getScanSettingsCicdToken
    intent: Get a scan settings CI/CD token
    question: How do I get the token to trigger a scan from my CI/CD pipeline?
  - id: regenerateScanSettingsCicdToken
    intent: Regenerate a scan settings CI/CD token
    question: How do I rotate the CI/CD token for a scan settings config?
  phrasing_ops: 7
  slug: fortify-scan-settings-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: View and manage security scans
  name: Fortify Scans API
  phrasing_intents:
  - id: listApplicationScans
    intent: List scans for an application
    question: Which scans have been run against an application?
  - id: listReleaseScans
    intent: List scans for a release
    question: What scans were run against a particular release?
  - id: getReleaseScan
    intent: Get a release scan's summary
    question: What summary information is available for one scan on a release?
  - id: getReleaseScanPollingSummary
    intent: Poll a release scan's progress
    question: Is a scan on a release still running?
  - id: listReleaseAssessmentTypes
    intent: List assessment types for a release
    question: What assessment types are available for a release?
  - id: getReleaseImportScanSessionId
    intent: Start an import scan session for a release
    question: How do I upload third-party scan results to a release?
  - id: listScans
    intent: List DAST scans
    question: Which DAST scans are in progress or finished?
  - id: getScan
    intent: Get a DAST scan's details
    question: What are the full details of a DAST scan?
  phrasing_ops: 14
  slug: fortify-scans-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage sensor pools for scan distribution
  name: Fortify Sensor Pools API
  phrasing_intents:
  - id: listSensorPools
    intent: List sensor pools
    question: Which sensor pools are available to group my WebInspect sensors?
  - id: createSensorPool
    intent: Create a sensor pool
    question: How do I group sensors together for scan distribution?
  - id: getSensorPool
    intent: Get a sensor pool
    question: What sensors belong to a particular sensor pool?
  - id: updateSensorPool
    intent: Update a sensor pool
    question: Can I rename an existing sensor pool?
  - id: deleteSensorPool
    intent: Delete a sensor pool
    question: How do I remove a sensor pool I no longer use?
  phrasing_ops: 5
  slug: fortify-sensor-pools-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage WebInspect sensors
  name: Fortify Sensors API
  phrasing_intents:
  - id: listSensors
    intent: List WebInspect sensors
    question: Which WebInspect sensors are registered with ScanCentral DAST?
  - id: getSensor
    intent: Get a WebInspect sensor
    question: What status and capabilities does a specific sensor have?
  - id: updateSensor
    intent: Assign a sensor to a pool
    question: How do I move a sensor into a different sensor pool?
  - id: deleteSensor
    intent: Remove a WebInspect sensor
    question: How do I unregister a sensor from ScanCentral DAST?
  phrasing_ops: 4
  slug: fortify-sensors-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Configure and start static application security testing scans
  name: Fortify Static Scans API
  phrasing_intents:
  - id: getReleaseStaticScanOptions
    intent: Get static scan options for a release
    question: Which technology stacks and language levels can I choose for a static scan on a release?
  phrasing_ops: 1
  slug: fortify-static-scans-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: System health and configuration
  name: Fortify System API
  phrasing_intents:
  - id: getHealth
    intent: Check ScanCentral DAST system health
    question: Is the ScanCentral DAST system up and databases reachable?
  phrasing_ops: 1
  slug: fortify-system-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Manage local user accounts
  name: Fortify Users API
  phrasing_intents:
  - id: listLocalUsers
    intent: List local user accounts
    question: Which local users are set up in Fortify Software Security Center?
  - id: createLocalUser
    intent: Create a local user account
    question: How do I add a new local user to Fortify Software Security Center?
  - id: getLocalUser
    intent: Get a local user account
    question: What roles and email does a specific local user have?
  - id: updateLocalUser
    intent: Update a local user account
    question: How do I change a local user's password or roles?
  - id: deleteLocalUser
    intent: Delete a local user account
    question: How do I permanently remove a local user account?
  phrasing_ops: 5
  slug: fortify-users-api
- baseURL: https://api.ams.fortify.com
  baseurl_source: declared
  description: Access and manage vulnerability findings
  name: Fortify Vulnerabilities API
  phrasing_intents:
  - id: getApplicationIssueCountBySeverity
    intent: Count an application's vulnerabilities by severity
    question: How many high and critical issues does an application have?
  - id: getApplicationVulnerability
    intent: Get one vulnerability in an application
    question: What are the details of a specific vulnerability in an application?
  - id: listReleaseCategoryRollups
    intent: Count a release's vulnerabilities by category and severity
    question: How many vulnerabilities of each category does a release have?
  phrasing_ops: 3
  slug: fortify-vulnerabilities-api
artifact_total: 253
collections:
- collection_type: postman
  name: Fortify on Demand Alert Definitions API
  slug: postman-fortify-alert-definitions-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions API Keys API
  slug: postman-fortify-api-keys-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Applications API
  slug: postman-fortify-applications-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Artifacts API
  slug: postman-fortify-artifacts-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Attributes API
  slug: postman-fortify-attributes-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Audit Templates API
  slug: postman-fortify-audit-templates-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Auth Entities API
  slug: postman-fortify-auth-entities-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Authentication API
  slug: postman-fortify-authentication-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions CI/CD API
  slug: postman-fortify-ci-cd-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Cloud Pools API
  slug: postman-fortify-cloud-pools-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Custom Tags API
  slug: postman-fortify-custom-tags-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions DAST Automated Scans API
  slug: postman-fortify-dast-automated-scans-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Dynamic Scans API
  slug: postman-fortify-dynamic-scans-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Event Logs API
  slug: postman-fortify-event-logs-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Features API
  slug: postman-fortify-features-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions File Tokens API
  slug: postman-fortify-file-tokens-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Issue Selectors API
  slug: postman-fortify-issue-selectors-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Issues API
  slug: postman-fortify-issues-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Jobs API
  slug: postman-fortify-jobs-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Lookup Items API
  slug: postman-fortify-lookup-items-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Microservices API
  slug: postman-fortify-microservices-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Mobile Scans API
  slug: postman-fortify-mobile-scans-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Notifications API
  slug: postman-fortify-notifications-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Open Source Components API
  slug: postman-fortify-open-source-components-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Open Source Scans API
  slug: postman-fortify-open-source-scans-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Performance Indicators API
  slug: postman-fortify-performance-indicators-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Personal Access Tokens API
  slug: postman-fortify-personal-access-tokens-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Project Versions API
  slug: postman-fortify-project-versions-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Projects API
  slug: postman-fortify-projects-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Releases API
  slug: postman-fortify-releases-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Reports API
  slug: postman-fortify-reports-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Saved Reports API
  slug: postman-fortify-saved-reports-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Scan Policies API
  slug: postman-fortify-scan-policies-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Scan Schedules API
  slug: postman-fortify-scan-schedules-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Scan Settings API
  slug: postman-fortify-scan-settings-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Scans API
  slug: postman-fortify-scans-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Sensor Pools API
  slug: postman-fortify-sensor-pools-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Sensors API
  slug: postman-fortify-sensors-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Static Scans API
  slug: postman-fortify-static-scans-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions System API
  slug: postman-fortify-system-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Users API
  slug: postman-fortify-users-api
- collection_type: postman
  name: Fortify on Demand Alert Definitions Vulnerabilities API
  slug: postman-fortify-vulnerabilities-api
- collection_type: open
  name: Fortify on Demand Alert Definitions API
  slug: open-fortify-alert-definitions-api
- collection_type: open
  name: Fortify on Demand Alert Definitions API Keys API
  slug: open-fortify-api-keys-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Applications API
  slug: open-fortify-applications-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Artifacts API
  slug: open-fortify-artifacts-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Attributes API
  slug: open-fortify-attributes-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Audit Templates API
  slug: open-fortify-audit-templates-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Auth Entities API
  slug: open-fortify-auth-entities-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Authentication API
  slug: open-fortify-authentication-api
- collection_type: open
  name: Fortify on Demand Alert Definitions CI/CD API
  slug: open-fortify-ci-cd-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Cloud Pools API
  slug: open-fortify-cloud-pools-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Custom Tags API
  slug: open-fortify-custom-tags-api
- collection_type: open
  name: Fortify on Demand Alert Definitions DAST Automated Scans API
  slug: open-fortify-dast-automated-scans-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Dynamic Scans API
  slug: open-fortify-dynamic-scans-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Event Logs API
  slug: open-fortify-event-logs-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Features API
  slug: open-fortify-features-api
- collection_type: open
  name: Fortify on Demand Alert Definitions File Tokens API
  slug: open-fortify-file-tokens-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Issue Selectors API
  slug: open-fortify-issue-selectors-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Issues API
  slug: open-fortify-issues-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Jobs API
  slug: open-fortify-jobs-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Lookup Items API
  slug: open-fortify-lookup-items-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Microservices API
  slug: open-fortify-microservices-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Mobile Scans API
  slug: open-fortify-mobile-scans-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Notifications API
  slug: open-fortify-notifications-api
- collection_type: open
  name: Fortify on Demand API
  slug: open-fortify-on-demand
- collection_type: open
  name: Fortify on Demand Alert Definitions Open Source Components API
  slug: open-fortify-open-source-components-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Open Source Scans API
  slug: open-fortify-open-source-scans-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Performance Indicators API
  slug: open-fortify-performance-indicators-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Personal Access Tokens API
  slug: open-fortify-personal-access-tokens-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Project Versions API
  slug: open-fortify-project-versions-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Projects API
  slug: open-fortify-projects-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Releases API
  slug: open-fortify-releases-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Reports API
  slug: open-fortify-reports-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Saved Reports API
  slug: open-fortify-saved-reports-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Scan Policies API
  slug: open-fortify-scan-policies-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Scan Schedules API
  slug: open-fortify-scan-schedules-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Scan Settings API
  slug: open-fortify-scan-settings-api
- collection_type: open
  name: Fortify ScanCentral DAST API
  slug: open-fortify-scancentral-dast
- collection_type: open
  name: Fortify on Demand Alert Definitions Scans API
  slug: open-fortify-scans-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Sensor Pools API
  slug: open-fortify-sensor-pools-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Sensors API
  slug: open-fortify-sensors-api
- collection_type: open
  name: Fortify Software Security Center API
  slug: open-fortify-software-security-center
- collection_type: open
  name: Fortify on Demand Alert Definitions Static Scans API
  slug: open-fortify-static-scans-api
- collection_type: open
  name: Fortify on Demand Alert Definitions System API
  slug: open-fortify-system-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Users API
  slug: open-fortify-users-api
- collection_type: open
  name: Fortify on Demand Alert Definitions Vulnerabilities API
  slug: open-fortify-vulnerabilities-api
common:
- group: commercial
  href: https://artifacts.apis.io/fortify/finops/fortify-finops.yml
  title: ''
  type: FinOps
  url: finops/fortify-finops.yml
- group: operate
  href: https://artifacts.apis.io/fortify/rate-limits/fortify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fortify-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fortify/rules/fortify-rules.yml
  title: ''
  type: Spectral
  url: rules/fortify-rules.yml
- group: design
  href: https://artifacts.apis.io/fortify/rules/fortify-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fortify-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fortify/json-ld/fortify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fortify-context.jsonld
- group: design
  href: https://artifacts.apis.io/fortify/vocabulary/fortify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fortify-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fortify/data-model/fortify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fortify-data-model.yml
- group: design
  href: https://artifacts.apis.io/fortify/errors/fortify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fortify-problem-types.yml
- group: other
  href: https://artifacts.apis.io/fortify/hosts/fortify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortify-hosts.yml
- group: other
  href: https://artifacts.apis.io/fortify/vendors/fortify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fortify-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cybersecurity.opentext.com/products/saas-backup/pricing/
- group: commercial
  href: https://artifacts.apis.io/fortify/plans/fortify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fortify-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/fortify/overlays/fortify-fod-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fortify-fod-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ams.fortify.com/swagger/ui/index
- group: docs
  title: ''
  type: APIReference
  url: https://api.ams.fortify.com/swagger/ui/index
- group: agent
  href: https://artifacts.apis.io/fortify/mcp/fortify-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fortify-mcp.yml
- group: build
  href: https://artifacts.apis.io/fortify/packages/fortify-packages.yml
  title: ''
  type: Packages
  url: packages/fortify-packages.yml
- group: build
  href: https://artifacts.apis.io/fortify/cli/fortify-cli.yml
  title: ''
  type: CLI
  url: cli/fortify-cli.yml
- group: agent
  href: https://artifacts.apis.io/fortify/well-known/fortify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortify-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fortify/well-known/fortify-well-known.yml
  title: ''
  type: SecurityTxt
  url: well-known/fortify-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fortify/llms/fortify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortify-llms.txt
- group: design
  href: https://artifacts.apis.io/fortify/conformance/fortify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortify-conformance.yml
- group: design
  href: https://artifacts.apis.io/fortify/lifecycle/fortify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fortify-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fortify/security/fortify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fortify-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.opentext.com/about/security-acknowledgements
- group: design
  href: https://artifacts.apis.io/fortify/conventions/fortify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fortify-conventions.yml
- group: agent
  href: https://artifacts.apis.io/fortify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/fortify/capabilities/fortify-capability-edges.yml
  title: Fortify Business Capability Map
  type: CapabilityMap
  url: capabilities/fortify-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fortify/overview
- group: agent
  href: https://artifacts.apis.io/fortify/agentic-access/fortify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fortify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fortify/security/fortify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fortify/authentication/fortify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortify-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://ams.fortify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.microfocus.com/documentation/fortify-on-demand/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.microfocus.com/documentation/fortify-on-demand/
- group: auth
  title: ''
  type: Authentication
  url: https://api.ams.fortify.com/swagger/ui/index
- group: company
  title: ''
  type: Blog
  url: https://community.opentext.com/cyberres/b/cybersecurity-blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fortify.com/
- group: operate
  title: ''
  type: Support
  url: https://www.opentext.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opentext.com/about/legal/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opentext.com/about/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fortify
- group: operate
  title: ''
  type: Community
  url: https://community.opentext.com/cybersec/fortify
- group: company
  title: ''
  type: Website
  url: https://www.opentext.com/products/fortify-on-demand
- group: start
  title: ''
  type: Login
  url: https://ams.fortify.com/
- group: start
  title: ''
  type: Signup
  url: https://www.opentext.com/products/fortify-on-demand/trial
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.opentext.com/cybersec/fortify/w/tips
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fortify/fortify-client-api
- group: design
  href: https://artifacts.apis.io/fortify/json-ld/fortify-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/fortify-context.jsonld
- group: docs
  href: https://artifacts.apis.io/fortify/json-schema/fortify-application-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fortify-application-schema.json
- group: docs
  href: https://artifacts.apis.io/fortify/json-schema/fortify-vulnerability-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fortify-vulnerability-schema.json
- group: docs
  href: https://artifacts.apis.io/fortify/json-schema/fortify-scan-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fortify-scan-schema.json
- group: docs
  href: https://artifacts.apis.io/fortify/json-schema/fortify-release-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fortify-release-schema.json
- group: docs
  href: https://artifacts.apis.io/fortify/json-schema/fortify-project-version-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fortify-project-version-schema.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fortify/skills
- group: other
  href: https://artifacts.apis.io/fortify/privacy/fortify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fortify-privacy-policy.yml
created: '2024-01-15'
description: Fortify is a comprehensive application security platform from OpenText that provides static application security testing (SAST), dynamic application security testing (DAST), and software composition analysis (SCA) capabilities. It helps organizations identify and remediate vulnerabilities across the software development lifecycle.
finops:
- has_sources: true
  method: derived
  name: Fortify Finops
  primary_unit: ''
  service_category: ''
  slug: fortify-finops
  template: true
image: https://www.microfocus.com/brand/fortify-logo.png
json_schemas:
- name: AlertDefinitionListResponse
  property_count: 2
  slug: fortify-alert-definition-list-response
- name: ApiKeyListResponse
  property_count: 2
  slug: fortify-api-key-list-response
- name: ApiKeyRequest
  property_count: 2
  slug: fortify-api-key-request
- name: ApiKeyResponse
  property_count: 1
  slug: fortify-api-key-response
- name: ApiKey
  property_count: 5
  slug: fortify-api-key
- name: ApiResultArtifact
  property_count: 3
  slug: fortify-api-result-artifact
- name: ApiResultAttributeDefinition
  property_count: 3
  slug: fortify-api-result-attribute-definition
- name: ApiResultAuthToken
  property_count: 3
  slug: fortify-api-result-auth-token
- name: ApiResultCustomTag
  property_count: 3
  slug: fortify-api-result-custom-tag
- name: ApiResultFileToken
  property_count: 3
  slug: fortify-api-result-file-token
- name: ApiResultIssue
  property_count: 3
  slug: fortify-api-result-issue
- name: ApiResultJob
  property_count: 3
  slug: fortify-api-result-job
- name: ApiResultLocalUser
  property_count: 3
  slug: fortify-api-result-local-user
- name: ApiResultProject
  property_count: 3
  slug: fortify-api-result-project
- name: ApiResultProjectVersion
  property_count: 3
  slug: fortify-api-result-project-version
- name: ApiResultSavedReport
  property_count: 3
  slug: fortify-api-result-saved-report
- name: ApiResultVoid
  property_count: 2
  slug: fortify-api-result-void
- name: ApplicationIssueCountListResponse
  property_count: 1
  slug: fortify-application-issue-count-list-response
- name: Fortify Application
  property_count: 10
  slug: fortify-application
- name: ArtifactListResponse
  property_count: 2
  slug: fortify-artifact-list-response
- name: AttributeListResponse
  property_count: 2
  slug: fortify-attribute-list-response
- name: AttributeValue
  property_count: 4
  slug: fortify-attribute-value
- name: AuthEntityListResponse
  property_count: 2
  slug: fortify-auth-entity-list-response
- name: AuthEntity
  property_count: 3
  slug: fortify-auth-entity
- name: CategoryRollupsResponse
  property_count: 1
  slug: fortify-category-rollups-response
- name: CloudPoolListResponse
  property_count: 2
  slug: fortify-cloud-pool-list-response
- name: CreateAttributeDefinitionRequest
  property_count: 6
  slug: fortify-create-attribute-definition-request
- name: CreateFileTokenRequest
  property_count: 1
  slug: fortify-create-file-token-request
- name: CreateLocalUserRequest
  property_count: 8
  slug: fortify-create-local-user-request
- name: CreateProjectRequest
  property_count: 3
  slug: fortify-create-project-request
- name: CreateProjectVersionRequest
  property_count: 6
  slug: fortify-create-project-version-request
- name: CreateScanScheduleRequest
  property_count: 6
  slug: fortify-create-scan-schedule-request
- name: CreateScanSettingsRequest
  property_count: 6
  slug: fortify-create-scan-settings-request
- name: CreateSensorPoolRequest
  property_count: 2
  slug: fortify-create-sensor-pool-request
- name: CreateTokenRequest
  property_count: 3
  slug: fortify-create-token-request
- name: CustomTagListResponse
  property_count: 2
  slug: fortify-custom-tag-list-response
- name: DastScan
  property_count: 17
  slug: fortify-dast-scan
- name: DastScanSummary
  property_count: 11
  slug: fortify-dast-scan-summary
- name: DeleteResponse
  property_count: 1
  slug: fortify-delete-response
- name: FeatureListResponse
  property_count: 2
  slug: fortify-feature-list-response
- name: FortifyConnectNetworkListResponse
  property_count: 2
  slug: fortify-fortify-connect-network-list-response
- name: GenerateReportRequest
  property_count: 4
  slug: fortify-generate-report-request
- name: GetAuditOptionsResponse
  property_count: 1
  slug: fortify-get-audit-options-response
- name: GetDastAutomatedScanSetupResponse
  property_count: 7
  slug: fortify-get-dast-automated-scan-setup-response
- name: GetDynamicScanSetupResponse
  property_count: 4
  slug: fortify-get-dynamic-scan-setup-response
- name: GetStaticScanOptionsResponse
  property_count: 2
  slug: fortify-get-static-scan-options-response
- name: HealthResponse
  property_count: 2
  slug: fortify-health-response
- name: IssueListResponse
  property_count: 2
  slug: fortify-issue-list-response
- name: IssueSelectorSetResponse
  property_count: 1
  slug: fortify-issue-selector-set-response
- name: JobListResponse
  property_count: 2
  slug: fortify-job-list-response
- name: LocalUserListResponse
  property_count: 2
  slug: fortify-local-user-list-response
- name: LookupItemListResponse
  property_count: 2
  slug: fortify-lookup-item-list-response
- name: MarkNotificationsAsReadRequest
  property_count: 1
  slug: fortify-mark-notifications-as-read-request
- name: MicroserviceListResponse
  property_count: 2
  slug: fortify-microservice-list-response
- name: MobileScanSetup
  property_count: 5
  slug: fortify-mobile-scan-setup
- name: NotificationListResponse
  property_count: 2
  slug: fortify-notification-list-response
- name: OpenSourceComponentListResponse
  property_count: 2
  slug: fortify-open-source-component-list-response
- name: PerformanceIndicatorListResponse
  property_count: 2
  slug: fortify-performance-indicator-list-response
- name: PersonalAccessToken
  property_count: 4
  slug: fortify-personal-access-token
- name: PollingScanSummary
  property_count: 5
  slug: fortify-polling-scan-summary
- name: PostApiKeyResponse
  property_count: 3
  slug: fortify-post-api-key-response
- name: PostApplicationRequest
  property_count: 9
  slug: fortify-post-application-request
- name: PostApplicationResponse
  property_count: 3
  slug: fortify-post-application-response
- name: PostAttributeRequest
  property_count: 4
  slug: fortify-post-attribute-request
- name: PostAuditActionRequest
  property_count: 1
  slug: fortify-post-audit-action-request
- name: PostMicroserviceRequest
  property_count: 1
  slug: fortify-post-microservice-request
- name: PostMicroserviceResponse
  property_count: 2
  slug: fortify-post-microservice-response
- name: PostReleaseRequest
  property_count: 5
  slug: fortify-post-release-request
- name: ProjectListResponse
  property_count: 2
  slug: fortify-project-list-response
- name: ProjectVersionActionRequest
  property_count: 2
  slug: fortify-project-version-action-request
- name: ProjectVersionListResponse
  property_count: 2
  slug: fortify-project-version-list-response
- name: Fortify Project Version
  property_count: 11
  slug: fortify-project-version
- name: PutApplicationRequest
  property_count: 5
  slug: fortify-put-application-request
- name: PutAttributeRequest
  property_count: 3
  slug: fortify-put-attribute-request
- name: PutDastAutomatedOpenApiScanSetupRequest
  property_count: 7
  slug: fortify-put-dast-automated-open-api-scan-setup-request
- name: PutDastAutomatedWebsiteScanSetupRequest
  property_count: 10
  slug: fortify-put-dast-automated-website-scan-setup-request
- name: PutDynamicScanSetupRequest
  property_count: 9
  slug: fortify-put-dynamic-scan-setup-request
- name: PutDynamicScanSetupResponse
  property_count: 1
  slug: fortify-put-dynamic-scan-setup-response
- name: PutMobileScanSetupRequest
  property_count: 5
  slug: fortify-put-mobile-scan-setup-request
- name: PutMobileScanSetupResponse
  property_count: 1
  slug: fortify-put-mobile-scan-setup-response
- name: Fortify Release
  property_count: 19
  slug: fortify-release
- name: ReportDefinitionListResponse
  property_count: 2
  slug: fortify-report-definition-list-response
- name: SavedReportListResponse
  property_count: 2
  slug: fortify-saved-report-list-response
- name: ScanPolicyListResponse
  property_count: 2
  slug: fortify-scan-policy-list-response
- name: ScanPolicy
  property_count: 4
  slug: fortify-scan-policy
- name: ScanScheduleListResponse
  property_count: 2
  slug: fortify-scan-schedule-list-response
- name: ScanSchedule
  property_count: 7
  slug: fortify-scan-schedule
- name: Fortify Scan
  property_count: 20
  slug: fortify-scan
- name: ScanSettingsListResponse
  property_count: 2
  slug: fortify-scan-settings-list-response
- name: ScanSettings
  property_count: 11
  slug: fortify-scan-settings
- name: SensorListResponse
  property_count: 2
  slug: fortify-sensor-list-response
- name: SensorPoolListResponse
  property_count: 2
  slug: fortify-sensor-pool-list-response
- name: SensorPool
  property_count: 5
  slug: fortify-sensor-pool
- name: Sensor
  property_count: 11
  slug: fortify-sensor
- name: StartDynamicScanRequest
  property_count: 8
  slug: fortify-start-dynamic-scan-request
- name: StartScanCicdRequest
  property_count: 2
  slug: fortify-start-scan-cicd-request
- name: StartScanRequest
  property_count: 3
  slug: fortify-start-scan-request
- name: StartScanResponse
  property_count: 2
  slug: fortify-start-scan-response
- name: UpdateLocalUserRequest
  property_count: 6
  slug: fortify-update-local-user-request
- name: UpdateProjectRequest
  property_count: 3
  slug: fortify-update-project-request
- name: UpdateProjectVersionRequest
  property_count: 5
  slug: fortify-update-project-version-request
- name: UpdateScanScheduleRequest
  property_count: 6
  slug: fortify-update-scan-schedule-request
- name: UpdateScanSettingsRequest
  property_count: 6
  slug: fortify-update-scan-settings-request
- name: UpdateSensorPoolRequest
  property_count: 2
  slug: fortify-update-sensor-pool-request
- name: UpdateSensorRequest
  property_count: 2
  slug: fortify-update-sensor-request
- name: VulnerabilityListResponse
  property_count: 2
  slug: fortify-vulnerability-list-response
- name: Fortify Vulnerability
  property_count: 24
  slug: fortify-vulnerability
jsonld:
- class_count: 0
  name: Fortify Context
  property_count: 11
  slug: fortify-context
layout: provider
modified: '2026-05-19'
name: Fortify
nav: Providers
network: true
overview: 'Fortify publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Alert Definitions API, API Keys API, Applications API, and 39 more. Tagged areas include Application Security, DAST, DevSecOps, SAST, and Software Composition Analysis.


  The Fortify catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Fortify''s developer surface includes pricing, API reference, CLI, authentication, developer portal, documentation, getting-started guide, and 49 more developer resources.'
plans:
- name: Fortify Plans Pricing
  plan_count: 0
  slug: fortify-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Fortify Rate Limits
  slug: fortify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fortify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fortify-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Fortify API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: fortify-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.7
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 72.7
    discoverability: 78.6
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fortify/fortify-2026-08-17T123433.png
security:
- kind: authentication
  name: Fortify Authentication
  slug: fortify-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Fortify Domain Security
  slug: fortify-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Fortify Vulnerability Disclosure
  slug: fortify-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: fcli-common
  slug: fcli-common
- name: fortify-cicd-integration
  slug: fortify-cicd-integration
- name: fortify-create-app
  slug: fortify-create-app
- name: fortify-exploitability-analysis
  slug: fortify-exploitability-analysis
- name: fortify-fod
  slug: fortify-fod
- name: fortify-remediate
  slug: fortify-remediate
- name: fortify-ssc
  slug: fortify-ssc
slug: fortify
tags:
- Application Security
- DAST
- DevSecOps
- SAST
- Software Composition Analysis
- Security Testing
- Vulnerability Scanning
website: https://www.opentext.com/products/fortify-on-demand
---
