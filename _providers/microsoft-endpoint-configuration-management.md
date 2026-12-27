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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 2
  name: Microsoft Endpoint Configuration Management Agentic Access
  operation_count: 71
  slug: microsoft-endpoint-configuration-management-agentic-access
  summary_line: 71 operations · 25 acting · 2 human-in-the-loop
api_count: 4
apis:
- description: PowerShell module for Configuration Manager automation and scripting, providing over 1100 cmdlets for all major management tasks including device collections, software deployment, and compliance setti
  name: Configuration Manager PowerShell Cmdlets
  slug: configuration-manager-powershell-cmdlets
- description: Software Development Kit for extending and integrating with Configuration Manager, including WMI providers, class schemas, and programming interfaces for custom solutions.
  name: Configuration Manager SDK
  slug: configuration-manager-sdk
- description: SDKs for iOS and Android that enable mobile apps to support Intune app protection policies. Allows developers to integrate mobile application management features into line-of-business and partner apps
  name: Intune App SDK
  slug: intune-app-sdk
- description: Command-line tools for iOS and Android that enable existing line-of-business apps to be managed by Intune app protection policies without requiring source code changes.
  name: Intune App Wrapping Tool
  slug: intune-app-wrapping-tool
- description: PowerShell module providing native cmdlet support for invoking the Microsoft Intune Graph API. Enables IT administrators to automate device management, app deployment, and compliance policy operations
  name: Intune PowerShell SDK
  slug: intune-powershell-sdk
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Manage device and user collections.
  name: Microsoft Endpoint Configuration Management Collections API
  phrasing_intents:
  - id: listCollections
    intent: List device and user collections (WMI)
    question: What device and user collections exist in Configuration Manager?
  - id: createCollection
    intent: Create a device or user collection
    question: How do I create a new user collection?
  - id: getCollection
    intent: Get a collection by ID
    question: What type and member count does a specific collection have?
  - id: listCollectionsV1
    intent: List collections via the v1.0 route
    question: Can I list collections through the versioned v1.0 OData route?
  phrasing_ops: 4
  slug: microsoft-endpoint-configuration-management-collections-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Manage compliance baselines and settings.
  name: Microsoft Endpoint Configuration Management Compliance API
  phrasing_intents:
  - id: listBaselineAssignments
    intent: List compliance baseline assignments
    question: Which devices have compliance baselines assigned to them?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-compliance-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Manage device compliance policies.
  name: Microsoft Endpoint Configuration Management Compliance Policies API
  phrasing_intents:
  - id: listDeviceCompliancePolicies
    intent: List device compliance policies
    question: Which compliance policies are defined for my devices?
  - id: createDeviceCompliancePolicy
    intent: Create a device compliance policy
    question: How do I create a new compliance policy for devices?
  - id: getDeviceCompliancePolicy
    intent: Get a device compliance policy
    question: What settings does a particular compliance policy have?
  - id: updateDeviceCompliancePolicy
    intent: Update a device compliance policy
    question: Can I rename an existing compliance policy?
  - id: deleteDeviceCompliancePolicy
    intent: Delete a device compliance policy
    question: How do I remove a compliance policy I no longer use?
  - id: assignDeviceCompliancePolicy
    intent: Assign a compliance policy to groups
    question: How do I apply a compliance policy to a group of devices?
  - id: getDeviceCompliancePolicyDeviceStateSummary
    intent: Summarize device compliance states
    question: What is the overall compliance state of devices across the tenant?
  phrasing_ops: 7
  slug: microsoft-endpoint-configuration-management-compliance-policies-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Manage device configuration profiles.
  name: Microsoft Endpoint Configuration Management Configuration Profiles API
  phrasing_intents:
  - id: listDeviceConfigurations
    intent: List device configuration profiles
    question: Which device configuration profiles are deployed in my Intune tenant?
  - id: createDeviceConfiguration
    intent: Create a device configuration profile
    question: How do I create a new device configuration profile?
  - id: getDeviceConfiguration
    intent: Get a device configuration profile
    question: What settings does a specific device configuration profile contain?
  - id: updateDeviceConfiguration
    intent: Update a device configuration profile
    question: How do I change the description of an existing device configuration?
  - id: deleteDeviceConfiguration
    intent: Delete a device configuration profile
    question: How do I remove a device configuration profile?
  - id: assignDeviceConfiguration
    intent: Assign a device configuration to groups
    question: How do I deploy a device configuration profile to a group of devices?
  phrasing_ops: 6
  slug: microsoft-endpoint-configuration-management-configuration-profiles-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Date dimension for time-based reporting.
  name: Microsoft Endpoint Configuration Management Dates API
  phrasing_intents:
  - id: listDates
    intent: List date dimension records for time correlation
    question: What date keys are available for correlating Intune facts over time?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-dates-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: View and manage application deployments.
  name: Microsoft Endpoint Configuration Management Deployments API
  phrasing_intents:
  - id: listDeployments
    intent: List application deployments
    question: Which applications are deployed to devices in Configuration Manager?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-deployments-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Remote device actions such as wipe, retire, sync, and lock.
  name: Microsoft Endpoint Configuration Management Device Actions API
  phrasing_intents:
  - id: retireManagedDevice
    intent: Retire a managed device
    question: How do I retire a device so its corporate data is removed but personal data stays?
  - id: wipeManagedDevice
    intent: Wipe a managed device
    question: How do I factory reset a stolen device?
  - id: syncManagedDevice
    intent: Sync a managed device
    question: How do I force a managed device to sync its policies right now?
  - id: remoteLockManagedDevice
    intent: Remotely lock a managed device
    question: How do I lock a lost device so no one can use it?
  - id: resetPasscode
    intent: Reset a managed device's passcode
    question: How do I reset the passcode on a managed device?
  - id: rebootManagedDevice
    intent: Reboot a managed device
    question: How do I reboot a managed device remotely?
  phrasing_ops: 6
  slug: microsoft-endpoint-configuration-management-device-actions-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Manage asynchronous report export jobs. Create export jobs, poll for completion, and download exported report files.
  name: Microsoft Endpoint Configuration Management Export Jobs API
  phrasing_intents:
  - id: listExportJobs
    intent: List report export jobs
    question: Which report export jobs have been created in my tenant?
  - id: createExportJob
    intent: Export a report as a file
    question: How do I export the compliance report as a CSV file?
  - id: getExportJob
    intent: Check a report export job's status
    question: Has my report export finished yet?
  - id: deleteExportJob
    intent: Delete a report export job
    question: How do I clean up an old report export job?
  phrasing_ops: 4
  slug: microsoft-endpoint-configuration-management-export-jobs-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Intune management extension activities.
  name: Microsoft Endpoint Configuration Management Extensions API
  phrasing_intents:
  - id: listIntuneManagementExtensions
    intent: List Intune management extension activity
    question: Did my Intune management extensions run successfully?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-management-extensions-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Manage legacy software packages.
  name: Microsoft Endpoint Configuration Management Packages API
  phrasing_intents:
  - id: listPackages
    intent: List legacy Configuration Manager packages
    question: What legacy packages are defined in Configuration Manager?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-packages-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Policy records and compliance activities.
  name: Microsoft Endpoint Configuration Management Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List compliance and configuration policies
    question: Which compliance policies are configured in Intune?
  - id: listPolicyDeviceActivities
    intent: List device compliance against policies over time
    question: How has each device's compliance with policies changed over time?
  - id: listPolicyUserActivities
    intent: List user compliance against policies over time
    question: How are users doing against compliance policies over time?
  phrasing_ops: 3
  slug: microsoft-endpoint-configuration-management-policies-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Retrieve inline Intune reports for device compliance, configuration policy status, and historical data.
  name: Microsoft Endpoint Configuration Management Reports API
  phrasing_intents:
  - id: getDeviceNonComplianceReport
    intent: List devices not compliant with policies
    question: Which devices are failing compliance policies right now?
  - id: getCompliancePolicyNonComplianceReport
    intent: Report non-compliance grouped by policy
    question: How many devices are non-compliant under each compliance policy?
  - id: getComplianceSettingNonComplianceReport
    intent: Report non-compliance grouped by compliance setting
    question: Which compliance settings are devices failing most often?
  - id: getConfigurationPolicyNonComplianceReport
    intent: Report non-compliance grouped by configuration policy
    question: Which configuration policies are devices failing?
  - id: getHistoricalReport
    intent: Get a historical compliance report for a time range
    question: Can I get a compliance report for a past date range?
  - id: getCachedReport
    intent: Get a previously cached report
    question: How do I fetch the cached data from an old report session?
  phrasing_ops: 6
  slug: microsoft-endpoint-configuration-management-reports-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Manage and execute PowerShell scripts.
  name: Microsoft Endpoint Configuration Management Scripts API
  phrasing_intents:
  - id: listScripts
    intent: List PowerShell scripts for remote execution
    question: Which PowerShell scripts can I run remotely on my devices?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-scripts-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Site configuration and administration.
  name: Microsoft Endpoint Configuration Management Site Administration API
  phrasing_intents:
  - id: listSites
    intent: List Configuration Manager sites
    question: Which Configuration Manager sites exist in my hierarchy?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-site-administration-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Query software update information.
  name: Microsoft Endpoint Configuration Management Software Updates API
  phrasing_intents:
  - id: listSoftwareUpdates
    intent: List software updates in Configuration Manager
    question: Which software updates are known to Configuration Manager?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-software-updates-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Manage OS deployment task sequences.
  name: Microsoft Endpoint Configuration Management Task Sequences API
  phrasing_intents:
  - id: listTaskSequences
    intent: List task sequences
    question: Which task sequences are available for OS deployment?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-task-sequences-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: User-to-device mapping records.
  name: Microsoft Endpoint Configuration Management User Device Associations API
  phrasing_intents:
  - id: listUserDeviceAssociations
    intent: List user-device associations
    question: Which devices are assigned to each user in Intune?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-user-device-associations-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: User dimension records.
  name: Microsoft Endpoint Configuration Management Users API
  phrasing_intents:
  - id: listUsers
    intent: List user records from the Intune data warehouse
    question: Which users are enrolled in Intune, according to the data warehouse?
  phrasing_ops: 1
  slug: microsoft-endpoint-configuration-management-users-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Manage Configuration Manager applications.
  name: Microsoft Endpoint Configuration Management Applications API
  phrasing_intents:
  - id: listApplications
    intent: List Configuration Manager applications
    question: Which applications are defined in Configuration Manager with their deployment types?
  - id: createApplication
    intent: Create a Configuration Manager application
    question: How do I add a new application to Configuration Manager?
  - id: getApplication
    intent: Get a Configuration Manager application
    question: What deployment types and content does a specific application have?
  - id: listApplications
    intent: List mobile app inventory from the data warehouse
    question: Which discovered and managed applications are in the Configuration Manager data warehouse?
  - id: listMobileAppInstallStatuses
    intent: List mobile app installation statuses
    question: Which devices have installed a given mobile app?
  - id: listMobileApps
    intent: List mobile apps
    question: What mobile apps are available in the tenant?
  - id: createMobileApp
    intent: Create a mobile app
    question: How do I add a mobile app to the tenant?
  - id: getMobileApp
    intent: Get a mobile app
    question: What are the properties of one mobile app?
  phrasing_ops: 12
  slug: microsoft-endpoint-configuration-management-applications-api
- baseURL: https://{siteserver}/AdminService
  baseurl_source: declared
  description: Query and manage device resources.
  name: Microsoft Endpoint Configuration Management Devices API
  phrasing_intents:
  - id: listDevicesWmi
    intent: List Configuration Manager devices via WMI
    question: How do I pull Configuration Manager devices through the WMI route?
  - id: listSystems
    intent: List discovered systems
    question: Which computers and devices have Configuration Manager discovered?
  - id: listDevicesV1
    intent: List devices via the v1.0 route
    question: How do I list devices through the versioned v1.0 route?
  - id: getDeviceV1
    intent: Get a device via the v1.0 route
    question: How do I fetch one device by ID through the v1.0 route?
  - id: listDevices
    intent: List device records from the Data Warehouse
    question: How do I see historical device records from the Data Warehouse?
  - id: listDevicePropertyHistories
    intent: List device property histories
    question: How do I get daily snapshots of device-level property changes?
  - id: listManagedDevices
    intent: List devices enrolled in Intune
    question: Which devices are enrolled in Intune?
  - id: createManagedDevice
    intent: Enroll a new device in Intune
    question: How do I enroll a new device into Intune?
  phrasing_ops: 12
  slug: microsoft-endpoint-configuration-management-devices-api
arazzos:
- description: Create a Configuration Manager application and confirm it within the application inventory.
  name: Microsoft Endpoint Configuration Management ConfigMgr Create Application
  slug: microsoft-endpoint-configuration-management-configmgr-create-application-workflow
- description: Create a Configuration Manager collection, read it back, and review application deployments targeting collections.
  name: Microsoft Endpoint Configuration Management ConfigMgr Create Collection and Review Deployments
  slug: microsoft-endpoint-configuration-management-configmgr-create-collection-review-deployments-workflow
- description: Find a Configuration Manager device by name and read its full record and discovered system.
  name: Microsoft Endpoint Configuration Management ConfigMgr Device Lookup
  slug: microsoft-endpoint-configuration-management-configmgr-device-lookup-workflow
- description: Review pending software updates, configuration baseline assignments, and target collections.
  name: Microsoft Endpoint Configuration Management ConfigMgr Update Compliance Review
  slug: microsoft-endpoint-configuration-management-configmgr-update-compliance-review-workflow
- description: Create a device compliance policy in Intune and assign it to a target group.
  name: Microsoft Endpoint Configuration Management Create and Assign Compliance Policy
  slug: microsoft-endpoint-configuration-management-create-assign-compliance-policy-workflow
- description: Create a device configuration profile in Intune and assign it to a target group.
  name: Microsoft Endpoint Configuration Management Create and Assign Device Configuration
  slug: microsoft-endpoint-configuration-management-create-assign-device-configuration-workflow
- description: Confirm a managed device, factory wipe it, and remove it from Intune.
  name: Microsoft Endpoint Configuration Management Decommission Device
  slug: microsoft-endpoint-configuration-management-decommission-device-workflow
- description: Create a mobile app in Intune, assign it to a group, and inspect its install status.
  name: Microsoft Endpoint Configuration Management Deploy Mobile App
  slug: microsoft-endpoint-configuration-management-deploy-mobile-app-workflow
- description: Inspect a managed device and branch on its compliance state to either sync or retire it.
  name: Microsoft Endpoint Configuration Management Device Compliance Triage
  slug: microsoft-endpoint-configuration-management-device-compliance-triage-workflow
- description: Locate a managed device, remotely lock it, and reset its passcode.
  name: Microsoft Endpoint Configuration Management Lost Device Lockdown
  slug: microsoft-endpoint-configuration-management-lost-device-lockdown-workflow
- description: Pull the device, policy, and setting non-compliance reports inline in one pass.
  name: Microsoft Endpoint Configuration Management Non-Compliance Report Drilldown
  slug: microsoft-endpoint-configuration-management-noncompliance-report-drilldown-workflow
- description: Create an Intune report export job, poll it, and capture the download URL when complete.
  name: Microsoft Endpoint Configuration Management Report Export Job
  slug: microsoft-endpoint-configuration-management-report-export-job-workflow
- description: Inspect a mobile app and delete it only when it is still unpublished.
  name: Microsoft Endpoint Configuration Management Retire Unpublished App
  slug: microsoft-endpoint-configuration-management-retire-unpublished-app-workflow
- description: Read the tenant compliance summary and, when devices are non-compliant, enumerate them.
  name: Microsoft Endpoint Configuration Management Tenant Compliance Posture
  slug: microsoft-endpoint-configuration-management-tenant-compliance-posture-workflow
- description: Read an existing compliance policy, update its metadata, and reassign it to a group.
  name: Microsoft Endpoint Configuration Management Update and Reassign Compliance Policy
  slug: microsoft-endpoint-configuration-management-update-reassign-compliance-policy-workflow
- description: List a user's Azure AD owned devices and correlate them with their Intune managed devices.
  name: Microsoft Endpoint Configuration Management User Device Inventory
  slug: microsoft-endpoint-configuration-management-user-device-inventory-workflow
- description: Correlate Data Warehouse application inventory with install statuses and user-device associations.
  name: Microsoft Endpoint Configuration Management Data Warehouse App Install Analytics
  slug: microsoft-endpoint-configuration-management-warehouse-app-install-analytics-workflow
- description: Correlate Data Warehouse policies with their device activity and the device population.
  name: Microsoft Endpoint Configuration Management Data Warehouse Policy Compliance Analytics
  slug: microsoft-endpoint-configuration-management-warehouse-policy-compliance-analytics-workflow
artifact_total: 126
collections:
- collection_type: postman
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService)
  slug: postman-microsoft-endpoint-configuration-management-configmgr-rest-api
- collection_type: postman
  name: Microsoft Endpoint Configuration Management Intune Data Warehouse API
  slug: postman-microsoft-endpoint-configuration-management-intune-data-warehouse-api
- collection_type: postman
  name: Microsoft Endpoint Configuration Management Microsoft Intune Graph API
  slug: postman-microsoft-endpoint-configuration-management-intune-graph-api
- collection_type: postman
  name: Microsoft Endpoint Configuration Management Intune Reporting Export API
  slug: postman-microsoft-endpoint-configuration-management-intune-reporting-export-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications API
  slug: open-microsoft-endpoint-configuration-management-applications-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Collections API
  slug: open-microsoft-endpoint-configuration-management-collections-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Compliance API
  slug: open-microsoft-endpoint-configuration-management-compliance-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Compliance Policies API
  slug: open-microsoft-endpoint-configuration-management-compliance-policies-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService)
  slug: open-microsoft-endpoint-configuration-management-configmgr-rest-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Configuration Profiles API
  slug: open-microsoft-endpoint-configuration-management-configuration-profiles-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Dates API
  slug: open-microsoft-endpoint-configuration-management-dates-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Deployments API
  slug: open-microsoft-endpoint-configuration-management-deployments-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Device Actions API
  slug: open-microsoft-endpoint-configuration-management-device-actions-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Devices API
  slug: open-microsoft-endpoint-configuration-management-devices-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Export Jobs API
  slug: open-microsoft-endpoint-configuration-management-export-jobs-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Intune Data Warehouse API
  slug: open-microsoft-endpoint-configuration-management-intune-data-warehouse-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Microsoft Intune Graph API
  slug: open-microsoft-endpoint-configuration-management-intune-graph-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Intune Reporting Export API
  slug: open-microsoft-endpoint-configuration-management-intune-reporting-export-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Management Extensions API
  slug: open-microsoft-endpoint-configuration-management-management-extensions-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Packages API
  slug: open-microsoft-endpoint-configuration-management-packages-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Policies API
  slug: open-microsoft-endpoint-configuration-management-policies-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Reports API
  slug: open-microsoft-endpoint-configuration-management-reports-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Scripts API
  slug: open-microsoft-endpoint-configuration-management-scripts-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Site Administration API
  slug: open-microsoft-endpoint-configuration-management-site-administration-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Software Updates API
  slug: open-microsoft-endpoint-configuration-management-software-updates-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Task Sequences API
  slug: open-microsoft-endpoint-configuration-management-task-sequences-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications User Device Associations API
  slug: open-microsoft-endpoint-configuration-management-user-device-associations-api
- collection_type: open
  name: Microsoft Endpoint Configuration Management Configuration Manager REST API (AdminService) Applications Users API
  slug: open-microsoft-endpoint-configuration-management-users-api
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/overlays/microsoft-endpoint-configuration-management-applications-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-endpoint-configuration-management-applications-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/packages/microsoft-endpoint-configuration-management-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-endpoint-configuration-management-packages.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/rules/microsoft-endpoint-configuration-management-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-endpoint-configuration-management-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/rules/microsoft-endpoint-configuration-management-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-endpoint-configuration-management-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/vocabulary/microsoft-endpoint-configuration-management-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-endpoint-configuration-management-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/data-model/microsoft-endpoint-configuration-management-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-endpoint-configuration-management-data-model.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/intune/configmgr/core/servers/manage/current-branch-versions-supported
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/lifecycle/microsoft-endpoint-configuration-management-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-endpoint-configuration-management-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/errors/microsoft-endpoint-configuration-management-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-endpoint-configuration-management-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/conformance/microsoft-endpoint-configuration-management-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-endpoint-configuration-management-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/llms/microsoft-endpoint-configuration-management-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-endpoint-configuration-management-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/well-known/microsoft-endpoint-configuration-management-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-endpoint-configuration-management-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/well-known/microsoft-endpoint-configuration-management-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-endpoint-configuration-management-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/hosts/microsoft-endpoint-configuration-management-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/microsoft-endpoint-configuration-management-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/vendors/microsoft-endpoint-configuration-management-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/microsoft-endpoint-configuration-management-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: commercial
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/plans/microsoft-endpoint-configuration-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-endpoint-configuration-management-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/rate-limits/microsoft-endpoint-configuration-management-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-endpoint-configuration-management-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/finops/microsoft-endpoint-configuration-management-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-endpoint-configuration-management-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/capabilities/microsoft-endpoint-configuration-management-capability-edges.yml
  title: Microsoft Endpoint Configuration Management Business Capability Map
  type: X-CapabilityMap
  url: capabilities/microsoft-endpoint-configuration-management-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/agentic-access/microsoft-endpoint-configuration-management-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-endpoint-configuration-management-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/security/microsoft-endpoint-configuration-management-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-endpoint-configuration-management-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/security/microsoft-endpoint-configuration-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-endpoint-configuration-management-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://learn.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/authentication/microsoft-endpoint-configuration-management-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-endpoint-configuration-management-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/scopes/microsoft-endpoint-configuration-management-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-endpoint-configuration-management-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-endpoint-configuration-management/overview
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-configmgr-create-application-workflow.yml
  title: Microsoft Endpoint Configuration Management ConfigMgr Create Application
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-configmgr-create-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-configmgr-create-collection-review-deployments-workflow.yml
  title: Microsoft Endpoint Configuration Management ConfigMgr Create Collection and Review Deployments
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-configmgr-create-collection-review-deployments-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-configmgr-device-lookup-workflow.yml
  title: Microsoft Endpoint Configuration Management ConfigMgr Device Lookup
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-configmgr-device-lookup-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-configmgr-update-compliance-review-workflow.yml
  title: Microsoft Endpoint Configuration Management ConfigMgr Update Compliance Review
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-configmgr-update-compliance-review-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-create-assign-compliance-policy-workflow.yml
  title: Microsoft Endpoint Configuration Management Create and Assign Compliance Policy
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-create-assign-compliance-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-create-assign-device-configuration-workflow.yml
  title: Microsoft Endpoint Configuration Management Create and Assign Device Configuration
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-create-assign-device-configuration-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-decommission-device-workflow.yml
  title: Microsoft Endpoint Configuration Management Decommission Device
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-decommission-device-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-deploy-mobile-app-workflow.yml
  title: Microsoft Endpoint Configuration Management Deploy Mobile App
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-deploy-mobile-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-device-compliance-triage-workflow.yml
  title: Microsoft Endpoint Configuration Management Device Compliance Triage
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-device-compliance-triage-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-lost-device-lockdown-workflow.yml
  title: Microsoft Endpoint Configuration Management Lost Device Lockdown
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-lost-device-lockdown-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-noncompliance-report-drilldown-workflow.yml
  title: Microsoft Endpoint Configuration Management Non-Compliance Report Drilldown
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-noncompliance-report-drilldown-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-report-export-job-workflow.yml
  title: Microsoft Endpoint Configuration Management Report Export Job
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-report-export-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-retire-unpublished-app-workflow.yml
  title: Microsoft Endpoint Configuration Management Retire Unpublished App
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-retire-unpublished-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-tenant-compliance-posture-workflow.yml
  title: Microsoft Endpoint Configuration Management Tenant Compliance Posture
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-tenant-compliance-posture-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-update-reassign-compliance-policy-workflow.yml
  title: Microsoft Endpoint Configuration Management Update and Reassign Compliance Policy
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-update-reassign-compliance-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-user-device-inventory-workflow.yml
  title: Microsoft Endpoint Configuration Management User Device Inventory
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-user-device-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-warehouse-app-install-analytics-workflow.yml
  title: Microsoft Endpoint Configuration Management Data Warehouse App Install Analytics
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-warehouse-app-install-analytics-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/arazzo/microsoft-endpoint-configuration-management-warehouse-policy-compliance-analytics-workflow.yml
  title: Microsoft Endpoint Configuration Management Data Warehouse Policy Compliance Analytics
  type: Arazzo
  url: arazzo/microsoft-endpoint-configuration-management-warehouse-policy-compliance-analytics-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://endpoint.microsoft.com/
- group: start
  title: ''
  type: Console
  url: https://intune.microsoft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/intune/intune-service/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/intune/configmgr/core/understand/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/intune/intune-service/developer/intune-graph-apis
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/microsoft-endpoint-manager-blog/bg-p/MicrosoftEndpointManagerBlog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/security/business/microsoft-intune-pricing
- group: start
  title: ''
  type: Signup
  url: https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/free-trial-sign-up
- group: start
  title: ''
  type: Login
  url: https://intune.microsoft.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/licensing/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoftgraph
- group: operate
  title: ''
  type: Community
  url: https://techcommunity.microsoft.com/category/microsoftintune/blog/microsoftintuneblog
- group: company
  title: ''
  type: Website
  url: https://learn.microsoft.com/en-us/intune/configmgr/
- group: commercial
  href: https://artifacts.apis.io/microsoft-endpoint-configuration-management/terms/microsoft-endpoint-configuration-management-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-endpoint-configuration-management-terms-of-service.yml
coverage:
  checked: '2026-12-24'
  detail: Documentation is publicly available but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved.
  evidence:
  - status: 200
    url: https://learn.microsoft.com/en-us/intune/configmgr/
  reason: no-machine-readable-spec
  state: unreadable
created: '2024'
description: Microsoft Endpoint Configuration Management (formerly System Center Configuration Manager) provides comprehensive management of devices and applications across enterprises. It enables IT administrators to manage PCs, servers, and mobile devices, deploy software, enforce compliance policies, protect data, and integrate with Microsoft Intune for modern management scenarios, offering both on-premises and cloud-attached capabilities.
finops:
- has_sources: true
  method: derived
  name: Microsoft Endpoint Configuration Management Finops
  primary_unit: user
  service_category: ''
  slug: microsoft-endpoint-configuration-management-finops
  template: false
image: https://docs.microsoft.com/en-us/mem/configmgr/core/media/configmgr-logo.png
json_schemas:
- name: Mobile Application
  property_count: 16
  slug: microsoft-endpoint-configuration-management-application
- name: Device Compliance Policy
  property_count: 13
  slug: microsoft-endpoint-configuration-management-compliance-policy
- name: Device Configuration Profile
  property_count: 12
  slug: microsoft-endpoint-configuration-management-configuration-profile
- name: DateEntity
  property_count: 9
  slug: microsoft-endpoint-configuration-management-dateentity
- name: DevicePropertyHistory
  property_count: 9
  slug: microsoft-endpoint-configuration-management-device-property-history
- name: Managed Device
  property_count: 51
  slug: microsoft-endpoint-configuration-management-device
- name: DeviceCompliancePolicy
  property_count: 6
  slug: microsoft-endpoint-configuration-management-devicecompliancepolicy
- name: DeviceCompliancePolicyAssignment
  property_count: 2
  slug: microsoft-endpoint-configuration-management-devicecompliancepolicyassignment
- name: DeviceConfiguration
  property_count: 6
  slug: microsoft-endpoint-configuration-management-deviceconfiguration
- name: DeviceConfigurationAssignment
  property_count: 2
  slug: microsoft-endpoint-configuration-management-deviceconfigurationassignment
- name: DeviceManagementExportJob
  property_count: 11
  slug: microsoft-endpoint-configuration-management-devicemanagementexportjob
- name: DeviceManagementExportJobCreate
  property_count: 6
  slug: microsoft-endpoint-configuration-management-devicemanagementexportjobcreate
- name: DevicePropertyHistory
  property_count: 9
  slug: microsoft-endpoint-configuration-management-devicepropertyhistory
- name: IntuneManagementExtension
  property_count: 8
  slug: microsoft-endpoint-configuration-management-intunemanagementextension
- name: ManagedDevice
  property_count: 37
  slug: microsoft-endpoint-configuration-management-managed-device
- name: ManagedDevice
  property_count: 37
  slug: microsoft-endpoint-configuration-management-manageddevice
- name: MobileAppAssignment
  property_count: 4
  slug: microsoft-endpoint-configuration-management-mobile-app-assignment
- name: MobileAppInstallStatus
  property_count: 6
  slug: microsoft-endpoint-configuration-management-mobile-app-install-status
- name: MobileApp
  property_count: 14
  slug: microsoft-endpoint-configuration-management-mobile-app
- name: MobileApp
  property_count: 14
  slug: microsoft-endpoint-configuration-management-mobileapp
- name: MobileAppAssignment
  property_count: 4
  slug: microsoft-endpoint-configuration-management-mobileappassignment
- name: MobileAppInstallStatus
  property_count: 6
  slug: microsoft-endpoint-configuration-management-mobileappinstallstatus
- name: ODataError
  property_count: 1
  slug: microsoft-endpoint-configuration-management-odataerror
- name: Policy
  property_count: 7
  slug: microsoft-endpoint-configuration-management-policy
- name: PolicyDeviceActivity
  property_count: 6
  slug: microsoft-endpoint-configuration-management-policydeviceactivity
- name: PolicyUserActivity
  property_count: 6
  slug: microsoft-endpoint-configuration-management-policyuseractivity
- name: ReportRequest
  property_count: 8
  slug: microsoft-endpoint-configuration-management-reportrequest
- name: ReportResponse
  property_count: 3
  slug: microsoft-endpoint-configuration-management-reportresponse
- name: SMS_Application
  property_count: 13
  slug: microsoft-endpoint-configuration-management-sms-application
- name: SMS_ApplicationDeployment
  property_count: 9
  slug: microsoft-endpoint-configuration-management-sms-applicationdeployment
- name: SMS_Collection
  property_count: 9
  slug: microsoft-endpoint-configuration-management-sms-collection
- name: SMS_Device
  property_count: 10
  slug: microsoft-endpoint-configuration-management-sms-device
- name: SMS_Package
  property_count: 7
  slug: microsoft-endpoint-configuration-management-sms-package
- name: SMS_R_System
  property_count: 11
  slug: microsoft-endpoint-configuration-management-sms-r-system
- name: SMS_Site
  property_count: 7
  slug: microsoft-endpoint-configuration-management-sms-site
- name: SMS_SoftwareUpdate
  property_count: 12
  slug: microsoft-endpoint-configuration-management-sms-softwareupdate
- name: SMS_TaskSequence
  property_count: 6
  slug: microsoft-endpoint-configuration-management-sms-tasksequence
- name: User
  property_count: 9
  slug: microsoft-endpoint-configuration-management-user
- name: UserDeviceAssociation
  property_count: 4
  slug: microsoft-endpoint-configuration-management-userdeviceassociation
json_structures:
- name: Microsoft Endpoint Configuration Management Structure
  property_count: 0
  slug: microsoft-endpoint-configuration-management-structure
jsonld:
- class_count: 0
  name: Microsoft Endpoint Configuration Management Context
  property_count: 7
  slug: microsoft-endpoint-configuration-management-context
layout: provider
modified: '2026-09-16'
name: Microsoft Endpoint Configuration Management
nav: Providers
network: true
overview: 'Microsoft Endpoint Configuration Management publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Collections API, Compliance API, Compliance Policies API, and 22 more. Tagged areas include Compliance, Configuration Management, Device Management, Endpoint Management, and Mobile Device Management.


  The Microsoft Endpoint Configuration Management catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Microsoft Endpoint Configuration Management''s developer surface includes authentication, developer portal, developer console, documentation, getting-started guide, engineering blog, changelog, and 56 more developer resources.'
plans:
- name: Microsoft Endpoint Configuration Management Plans Pricing
  plan_count: 12
  slug: microsoft-endpoint-configuration-management-plans-pricing
- name: Microsoft Endpoint Configuration Management Price Estimates
  plan_count: 0
  slug: microsoft-endpoint-configuration-management-price-estimates
random_paper: 35
rate_limits:
- limit_count: 3
  name: Microsoft Endpoint Configuration Management Rate Limits
  slug: microsoft-endpoint-configuration-management-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Microsoft Endpoint Configuration Management — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-endpoint-configuration-management-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Microsoft Endpoint Configuration Management API Rules
  rule_count: 70
  severity_counts:
    error: 60
    hint: 0
    info: 4
    warn: 6
  slug: microsoft-endpoint-configuration-management-rules
scopes:
- name: Microsoft Endpoint Configuration Management Scopes
  scope_count: 7
  slug: microsoft-endpoint-configuration-management-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 15.1
      score: 42.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.6
  coverage:
    artifact_dirs: 42
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 71.3
    developer_ergonomics: 76.2
    discoverability: 80.4
    operational_transparency: 57.1
  previous_composite: 70.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-endpoint-configuration-management/microsoft-endpoint-configuration-management-2026-06-20T185457.png
security:
- kind: authentication
  name: Microsoft Endpoint Configuration Management Authentication
  slug: microsoft-endpoint-configuration-management-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Microsoft Endpoint Configuration Management Domain Security
  slug: microsoft-endpoint-configuration-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Endpoint Configuration Management Vulnerability Disclosure
  slug: microsoft-endpoint-configuration-management-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: microsoft-endpoint-configuration-management-create-and-assig
  slug: microsoft-endpoint-configuration-management-create-and-assig
  url: https://artifacts.apis.io/microsoft-endpoint-configuration-management/skills/microsoft-endpoint-configuration-management-create-and-assig.md
- name: microsoft-endpoint-configuration-management-export-jobs
  slug: microsoft-endpoint-configuration-management-export-jobs
  url: https://artifacts.apis.io/microsoft-endpoint-configuration-management/skills/microsoft-endpoint-configuration-management-export-jobs.md
- name: microsoft-endpoint-configuration-management-list-and-get-dev
  slug: microsoft-endpoint-configuration-management-list-and-get-dev
  url: https://artifacts.apis.io/microsoft-endpoint-configuration-management/skills/microsoft-endpoint-configuration-management-list-and-get-dev.md
slug: microsoft-endpoint-configuration-management
tags:
- Compliance
- Configuration Management
- Device Management
- Endpoint Management
- Mobile Device Management
- Patch Management
- Software Deployment
website: https://learn.microsoft.com/
---
