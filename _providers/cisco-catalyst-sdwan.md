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
  - sandbox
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1616
  human_in_the_loop: 33
  name: Cisco Catalyst SD-WAN Agentic Access
  operation_count: 4163
  slug: cisco-catalyst-sdwan-agentic-access
  summary_line: 4163 operations · 1616 acting · 33 human-in-the-loop
api_count: 13
apis:
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Administration - Audit Log API from Cisco Catalyst SD-WAN — 8 operation(s) for administration - audit log.
  name: Cisco Catalyst SD-WAN Administration - Audit Log API
  phrasing_intents:
  - id: getRawPropertyData
    intent: Get audit log entries with a POST
    question: Can I fetch audit log entries using a POST request?
  - id: getStatDataRawAuditLogData
    intent: Get vManage audit log entries
    question: What has been logged in vManage recently?
  - id: getPostPropertyAggregationData
    intent: Aggregate audit log entries with a POST
    question: Can I post a query to get aggregated audit log data?
  - id: getPropertyAggregationData
    intent: Aggregate audit log entries
    question: How do I get aggregated audit log data?
  - id: getCountPost_AdministrationAuditLog_1804
    intent: Count audit log entries with a POST
    question: Can I post a query to count audit log entries?
  - id: getCount_AdministrationAuditLog_1803
    intent: Count audit log entries
    question: How many audit log entries match a query?
  - id: getStatDataFields_AdministrationAuditLog_1603
    intent: List audit log fields and types
    question: Which fields and types are available in the audit log?
  - id: getStatBulkRawPropertyData
    intent: Get audit log entries in bulk
    question: Can I fetch many audit log entries at once?
  phrasing_ops: 12
  slug: cisco-catalyst-sdwan-administration-audit-log-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Administration - User and Group API from Cisco Catalyst SD-WAN — 23 operation(s) for administration - user and group.
  name: Cisco Catalyst SD-WAN Administration - User and Group API
  phrasing_intents:
  - id: getAaaConfig
    intent: Get the AAA authentication configuration
    question: Which authentication methods does AAA currently use for user login?
  - id: createAaaConfig
    intent: Create the AAA authentication configuration
    question: How do I set up AAA authentication for the first time?
  - id: updateAaaConfig
    intent: Update AAA authentication configuration
    question: How do I change the authentication order for administrative users?
  - id: deleteAaaConfig
    intent: Delete the AAA authentication configuration
    question: Can I remove the AAA configuration entirely?
  - id: listenAuthEvents
    intent: Listen to authentication events
    question: Can I stream authentication events in real time?
  - id: deleteRadiusConfig
    intent: Delete the RADIUS configuration
    question: Can I remove the RADIUS configuration?
  - id: createRadiusConfig
    intent: Create the RADIUS configuration
    question: How do I set up RADIUS authentication for the first time?
  - id: updateRadiusConfig
    intent: Update the RADIUS configuration
    question: How do I change the RADIUS server timeout?
  phrasing_ops: 38
  slug: cisco-catalyst-sdwan-administration-user-and-group-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The CCI Authorization Service - CCI Registration API from Cisco Catalyst SD-WAN — 1 operation(s) for cci authorization service - cci registration.
  name: Cisco Catalyst SD-WAN CCI Authorization Service  - CCI Registration API
  phrasing_intents:
  - id: cciAuthorize
    intent: Log in to Cloud Container Instance
    question: How do I authenticate to Cloud Container Instance?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-cci-authorization-service-cci-registration-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The CCI Authorization Service - CCI Token API from Cisco Catalyst SD-WAN — 1 operation(s) for cci authorization service - cci token.
  name: Cisco Catalyst SD-WAN CCI Authorization Service - CCI Token API
  phrasing_intents:
  - id: cciToken
    intent: Get a CCI token after completing CCI login
    question: How do I exchange a device code for a CCI token?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-cci-authorization-service-cci-token-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Certificate Management - Device API from Cisco Catalyst SD-WAN — 50 operation(s) for certificate management - device.
  name: Cisco Catalyst SD-WAN Certificate Management - Device API
  phrasing_intents:
  - id: getCertAutoRenewalAllowed
    intent: Check whether certificate auto renewal is allowed
    question: Is certificate auto renewal enabled on the vManage controller?
  - id: getCertDetails
    intent: Get certificate details for a device
    question: What certificate details are stored for a device?
  - id: generateCSRforAllController
    intent: Generate a CSR for all controllers
    question: How do I generate a certificate signing request for every vManage controller at once?
  - id: getControllerCertStatus
    intent: Check certificate status on controllers
    question: What is the certificate status of the vManage controllers?
  - id: downloadControllerCSR
    intent: Download a controller's CSR
    question: How do I download the certificate signing request for a vManage controller?
  - id: getCSRViewRightMenus
    intent: Get the CSR detail view
    question: What CSR detail view is available for certificate requests?
  - id: getCertificateControllerListData
    intent: List certificate data for controllers
    question: Which vManage controllers have certificates in a given state?
  - id: getCertificateVedgeListData
    intent: List certificate data for vEdge devices
    question: Which vEdge devices have certificates in a particular state?
  phrasing_ops: 53
  slug: cisco-catalyst-sdwan-certificate-management-device-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Certificate Management - vManage API from Cisco Catalyst SD-WAN — 10 operation(s) for certificate management - vmanage.
  name: Cisco Catalyst SD-WAN Certificate Management - vManage API
  phrasing_intents:
  - id: enterpriseESTClientGenCSR
    intent: Generate a CSR for an EST proxy client
    question: How do I generate a certificate signing request for an enterprise EST proxy client?
  - id: enterpriseESTClientGetCSR
    intent: Get an EST proxy client's CSR
    question: Where can I retrieve the CSR I generated for an EST proxy client?
  - id: enterpriseESTClientInstallCertificate
    intent: Install a signed EST proxy client certificate
    question: How do I install a signed certificate on an EST proxy client?
  - id: getOrgNameFromConfig
    intent: Get the organization name from ConfD
    question: What organization name is stored in ConfD?
  - id: showInfo
    intent: Get details of the web server certificate
    question: What are the details of the signed certificate installed on the web server?
  - id: importCertificate
    intent: Import a signed web server certificate
    question: How do I import a signed certificate onto the web server?
  - id: getCSR_CertificateManagementVmanage_4404
    intent: Generate a web server certificate signing request
    question: How do I generate a certificate signing request for the web server?
  - id: getGeneratedAsync
    intent: Get a generated web server CSR
    question: Where can I retrieve the web server certificate signing request I generated?
  phrasing_ops: 12
  slug: cisco-catalyst-sdwan-certificate-management-vmanage-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Cisco Software API from Cisco Catalyst SD-WAN — 6 operation(s) for cisco software.
  name: Cisco Catalyst SD-WAN Cisco Software API
  phrasing_intents:
  - id: fetchEulaStatus
    intent: Check my Cisco Software EULA acceptance
    question: Have I accepted the Cisco Software End User License Agreement?
  - id: getImageMetadataFromCCO
    intent: Get software image metadata from Cisco
    question: Where can I get the metadata for a Cisco software image?
  - id: getCiscoSoftwareUser
    intent: Get my Cisco Software user profile
    question: What user profile is linked to my Cisco Software account?
  - id: getAuthUrl
    intent: Get the device authorization URL
    question: How do I start device authorization for Cisco Software?
  - id: getAuthToken
    intent: Exchange a device code for a token
    question: How do I turn a device code into an access token?
  - id: getTokenValidity
    intent: Check a device token's validity
    question: Is my device authorization token still valid?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-cisco-software-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Client - Security API from Cisco Catalyst SD-WAN — 1 operation(s) for client - security.
  name: Cisco Catalyst SD-WAN Client - Security API
  phrasing_intents:
  - id: getCsrfToken
    intent: Get a CSRF token
    question: How do I get a CSRF token for client security?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-client-security-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Client - UI API from Cisco Catalyst SD-WAN — 1 operation(s) for client - ui.
  name: Cisco Catalyst SD-WAN Client - UI API
  phrasing_intents:
  - id: createServerInfo_ClientUi_1403
    intent: Get vManage server information
    question: What version and build is the vManage server running?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-client-ui-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Cloud Sourced Application Compliance API from Cisco Catalyst SD-WAN — 2 operation(s) for cloud sourced application compliance.
  name: Cisco Catalyst SD-WAN Cloud Sourced Application Compliance API
  phrasing_intents:
  - id: complianceWithExtendedApplications
    intent: Check cloud-sourced application compliance
    question: Are my cloud-sourced applications compliant with extended applications?
  - id: applicationComplianceWithExtendedApplications
    intent: Check application compliance with extended applications
    question: Is a specific application compliant with extended applications?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-cloud-sourced-application-compliance-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Cloud Sourced Application Maintenance API from Cisco Catalyst SD-WAN — 3 operation(s) for cloud sourced application maintenance.
  name: Cisco Catalyst SD-WAN Cloud Sourced Application Maintenance API
  phrasing_intents:
  - id: getExtendedApplications
    intent: List cloud-sourced applications
    question: Which cloud-sourced applications are known to the SD-WAN cloud?
  - id: saveExtendedApplications
    intent: Save cloud-sourced application changes
    question: How do I save changes to cloud-sourced applications?
  - id: getDeviceComplianceStatus_CloudSourcedApplicationMaintenance_4003
    intent: Check a cloud-sourced app apply task
    question: Has the cloud-sourced application apply task finished?
  - id: approveExtendedApplications
    intent: Approve cloud-sourced applications
    question: How do I approve cloud-sourced applications?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-cloud-sourced-application-maintenance-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Cluster Management API from Cisco Catalyst SD-WAN — 20 operation(s) for cluster management.
  name: Cisco Catalyst SD-WAN Cluster Management API
  phrasing_intents:
  - id: checkIfClusterLocked
    intent: Check whether the cluster is locked
    question: Is the vManage cluster currently locked?
  - id: getClusterWorkflowVersion
    intent: Get the cluster workflow version
    question: Which workflow version is my vManage cluster on?
  - id: configureVmanage
    intent: Configure vManage cluster settings
    question: How do I configure the vManage cluster settings?
  - id: getConnectedDevices
    intent: List devices connected to a vManage
    question: Which devices are connected to a particular vManage?
  - id: healthDetails
    intent: Get detailed vManage cluster health checks
    question: What are the detailed health check results for my vManage cluster?
  - id: healthStatusInfo
    intent: Get vManage cluster health status
    question: Is my vManage cluster healthy right now?
  - id: healthSummary
    intent: Get a vManage cluster health summary
    question: What is the overall health summary of my vManage cluster?
  - id: hostHealthStatus
    intent: Get vManage cluster host health
    question: Are the vManage cluster hosts healthy right now?
  phrasing_ops: 22
  slug: cisco-catalyst-sdwan-cluster-management-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Colocation API from Cisco Catalyst SD-WAN — 6 operation(s) for colocation.
  name: Cisco Catalyst SD-WAN Colocation API
  phrasing_intents:
  - id: getvnfByDeviceId
    intent: List VNFs attached to a device
    question: Which virtual network functions are running on a colocation device?
  - id: vnfActions
    intent: Start, stop or restart a VNF
    question: How do I restart a virtual network function on a colocation device?
  - id: getVNFEventsCountDetail
    intent: Count VNF events for a user group
    question: How many VNF events are there for my user group?
  - id: getVNFAlarmCount
    intent: Count VNF alarms for a user group
    question: How many VNF alarms are raised for my user group?
  - id: getVNFEventsDetail
    intent: List events for a VNF
    question: What events have been logged for a virtual network function?
  - id: getVNFInterfaceDetail
    intent: Get interface details of a VNF
    question: Which interfaces does a virtual network function have?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-colocation-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Compliance - Device Details API from Cisco Catalyst SD-WAN — 3 operation(s) for compliance - device details.
  name: Cisco Catalyst SD-WAN Compliance - Device Details API
  phrasing_intents:
  - id: getTenantsDevicesAndSites
    intent: List devices and sites for all tenants
    question: Which devices and sites exist across every tenant?
  - id: getComplianceDetails
    intent: Get compliance details for devices
    question: Which devices are non-compliant and why?
  - id: getComplianceSummary
    intent: Get a compliance summary for devices
    question: What is the overall compliance status of all devices?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-compliance-device-details-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Advanced Inspection Profile Definition API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - advanced inspection profile definition.
  name: Cisco Catalyst SD-WAN Configuration - Advanced Inspection Profile Definition API
  phrasing_intents:
  - id: getDefinitions_ConfigurationAdvancedInspectionProfileDefinition_5303
    intent: List advanced inspection policy definitions
    question: What advanced inspection profiles are defined for policy templates?
  - id: createPolicyDefinition_ConfigurationAdvancedInspectionProfileDefinition_5304
    intent: Create an advanced inspection policy definition
    question: How do I define a new application inspection profile?
  - id: savePolicyDefinitionInBulk_ConfigurationAdvancedInspectionProfileDefinition_5803
    intent: Create or edit inspection profiles in bulk
    question: Can I create several inspection profiles at once?
  - id: editMultiplePolicyDefinition_ConfigurationAdvancedInspectionProfileDefinition_6703
    intent: Edit several inspection profiles at once
    question: Can I update several inspection profiles in one request?
  - id: previewPolicyDefinition_ConfigurationAdvancedInspectionProfileDefinition_6104
    intent: Preview an inspection profile before saving
    question: Can I preview an inspection profile before creating it?
  - id: previewPolicyDefinitionById_ConfigurationAdvancedInspectionProfileDefinition_6603
    intent: Preview an inspection profile by ID
    question: Can I preview a specific inspection profile by its ID?
  - id: editPolicyDefinition_ConfigurationAdvancedInspectionProfileDefinition_5803
    intent: Edit an inspection profile definition
    question: Can I change an existing inspection profile?
  - id: getPolicyDefinition_ConfigurationAdvancedInspectionProfileDefinition_5803
    intent: Get an inspection profile definition
    question: How do I read one inspection profile definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-advanced-inspection-profile-definition-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - App Registry API from Cisco Catalyst SD-WAN — 9 operation(s) for configuration - app registry.
  name: Cisco Catalyst SD-WAN Configuration - App Registry API
  phrasing_intents:
  - id: getAllAppList
    intent: List application registry entries
    question: Which applications are registered in the app registry?
  - id: editAppInBulkByUuid
    intent: Edit several applications at once
    question: How do I update multiple applications by their UUIDs in one request?
  - id: getAppListCategory
    intent: Get stats for each app category
    question: How many applications are in each category of the app registry?
  - id: getNetworkDiscoveredApps
    intent: List applications discovered on the network
    question: Which applications has the network discovered?
  - id: getAttributeMappingForApps
    intent: Get the filters available for the app list
    question: What filters can I use to narrow the app registry list?
  - id: getAppByUuid
    intent: Get an application by UUID
    question: How do I look up one application by its UUID?
  - id: getActiveSaasFeeds
    intent: List active SaaS feeds
    question: Which SaaS feeds are currently active?
  - id: disableorEnableSaasFeedForSelectedApp
    intent: Enable or disable a SaaS feed for an app
    question: How do I turn a SaaS feed on or off for an application?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-app-registry-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Azure Connect API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - azure connect.
  name: Cisco Catalyst SD-WAN Configuration - Azure Connect API
  phrasing_intents:
  - id: getCortexStatus
    intent: Check the Cortex status
    question: Is Cortex running on my SD-WAN template?
  - id: authenticateAzureConnectCredAndAdd
    intent: Authenticate Azure cloud credentials
    question: How do I connect my Azure cloud account to Cortex?
  - id: getMappedWanResourceGroups
    intent: List mapped WAN resource groups
    question: Which Azure resource groups are mapped to my WAN template?
  - id: syncWanResourceGroups
    intent: Sync WAN resource groups
    question: How do I refresh the mapped Azure resource groups?
  - id: getWanResourceGroups
    intent: List WAN resource groups
    question: What Azure resource groups are available for WAN?
  - id: saveWanResourceGroups
    intent: Create WAN resource groups
    question: How do I save new WAN resource groups?
  - id: editWanResourceGroups
    intent: Edit WAN resource groups
    question: Can I change the WAN resource groups after saving them?
  - id: deleteWanResourceGroups
    intent: Delete WAN resource groups
    question: Can I remove WAN resource groups I no longer use?
  phrasing_ops: 8
  slug: cisco-catalyst-sdwan-configuration-azure-connect-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Circuits API from Cisco Catalyst SD-WAN — 2 operation(s) for configuration - circuits.
  name: Cisco Catalyst SD-WAN Configuration - Circuits API
  phrasing_intents:
  - id: getCircuits
    intent: List network circuits
    question: Which circuits are defined in my network design?
  - id: createCircuit
    intent: Create a network circuit
    question: How do I add a new circuit to the network design?
  - id: deleteCircuit
    intent: Delete a network circuit
    question: How do I remove a circuit from the network design?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-configuration-circuits-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Cloud On Ramp API from Cisco Catalyst SD-WAN — 25 operation(s) for configuration - cloud on ramp.
  name: Cisco Catalyst SD-WAN Configuration - Cloud On Ramp API
  phrasing_intents:
  - id: createAndMap
    intent: Map a host to a transit VPC
    question: How do I connect a host to a transit VPC for Cloud On Ramp?
  - id: getCORStatus
    intent: Check Cloud On Ramp status
    question: Is Cloud On Ramp enabled for my account?
  - id: removeTransitVPC
    intent: Delete a transit VPC
    question: How do I delete a transit VPC from Cloud On Ramp?
  - id: acquireResourcePool
    intent: Acquire an IP from a resource pool
    question: How do I reserve an IP address from a resource pool?
  - id: getAmiList
    intent: List AMIs for Cloud On Ramp
    question: Which AMIs are available for Cloud On Ramp in a region?
  - id: getCloudList
    intent: List cloud types for Cloud On Ramp
    question: Which cloud providers does Cloud On Ramp support?
  - id: getCloudAccounts
    intent: List cloud accounts for Cloud On Ramp
    question: Which cloud accounts are connected to Cloud On Ramp?
  - id: authenticateCredAndUpdate
    intent: Update cloud account credentials
    question: How do I rotate the credentials on a cloud account?
  phrasing_ops: 31
  slug: cisco-catalyst-sdwan-configuration-cloud-on-ramp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Cloud On Ramp SaaS API from Cisco Catalyst SD-WAN — 9 operation(s) for configuration - cloud on ramp saas.
  name: Cisco Catalyst SD-WAN Configuration - Cloud On Ramp SaaS API
  phrasing_intents:
  - id: getCloudOnRampSaasStatus
    intent: Get Cloud On Ramp for SaaS status
    question: Is Cloud On Ramp for SaaS enabled on my devices?
  - id: getCorSaasAppSettingsStatus
    intent: Get Cloud On Ramp for SaaS app settings
    question: What traffic steering settings are applied to my SaaS apps?
  - id: putCorSaasAppSettingsStatus
    intent: Set Cloud On Ramp for SaaS app settings
    question: How do I change the traffic steering settings for my SaaS apps?
  - id: getCloudTunnelList
    intent: List Cloud On Ramp tunnels
    question: Which secure internet gateway tunnels are configured for Cloud On Ramp?
  - id: getPolicyGroupsWithCorSaasApps
    intent: List policy groups using Cloud On Ramp for SaaS
    question: Which policy groups have Cloud On Ramp for SaaS intent?
  - id: getCorSitesPerDevice
    intent: Get sites and roles for Cloud On Ramp devices
    question: Which sites and roles are deployed on my Cloud On Ramp devices?
  - id: getInactiveCorSaasSites
    intent: List inactive Cloud On Ramp for SaaS sites
    question: Which Cloud On Ramp for SaaS sites are inactive?
  - id: getLegacyDeviceList
    intent: List legacy Cloud On Ramp devices
    question: Which devices are still on the legacy Cloud On Ramp configuration?
  phrasing_ops: 10
  slug: cisco-catalyst-sdwan-configuration-cloud-on-ramp-saas-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Configuration Group API from Cisco Catalyst SD-WAN — 8 operation(s) for configuration - configuration group.
  name: Cisco Catalyst SD-WAN Configuration - Configuration Group API
  phrasing_intents:
  - id: GetConfigGroupBySolution
    intent: Find a config group by solution
    question: Which config group is set up for SD-WAN or SD-Routing?
  - id: CreateConfigGroup
    intent: Create a config group
    question: How do I create a new config group for SD-WAN devices?
  - id: EditConfigGroup
    intent: Edit a config group
    question: Can I change the topology or profiles of an existing config group?
  - id: GetConfigGroup
    intent: Get a config group
    question: What topology and profiles are in a config group?
  - id: DeleteConfigGroup
    intent: Delete a config group
    question: How do I delete a config group?
  - id: GetConfigGroupAssociation
    intent: List devices in a config group
    question: Which devices are associated with a config group?
  - id: UpdateConfigGroupAssociation
    intent: Move devices between config groups
    question: How do I move devices from one config group to another?
  - id: CreateConfigGroupAssociation
    intent: Associate devices with a config group
    question: How do I add devices to a config group?
  phrasing_ops: 16
  slug: cisco-catalyst-sdwan-configuration-configuration-group-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Control Component Setting API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - control component setting.
  name: Cisco Catalyst SD-WAN Configuration - Control Component Setting API
  phrasing_intents:
  - id: deployControlComponentSettingsToDevice
    intent: Deploy control component settings to devices
    question: How do I push control component settings to several control components at once?
  - id: createControlComponentDeviceSpecificSettings
    intent: Create device-specific settings for a control component
    question: How do I set device-specific settings on one control component?
  - id: getControlComponentDeviceSpecificSettings
    intent: Get a control component's device-specific settings
    question: What device-specific settings are configured on a control component?
  - id: deleteControlComponentDeviceSpecificSettings
    intent: Delete a control component's device-specific settings
    question: How do I remove device-specific settings from a control component?
  - id: controlComponentRunningConfigToDeviceSpecificSettings
    intent: Generate settings from a device's running config
    question: How can I auto-generate system, VPN static route and interface settings from a device's running config?
  - id: getPreviewCliForControlComponent
    intent: Preview CLI for a control component
    question: What CLI configuration would a control component have with my settings?
  - id: getControlComponentCommonSettings
    intent: Get control component network settings
    question: What network settings apply to all control components?
  - id: deleteControlComponentCommonSettings
    intent: Delete control component network settings
    question: How do I remove the network settings that apply to all control components?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-control-component-setting-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Dashboard Status API from Cisco Catalyst SD-WAN — 7 operation(s) for configuration - dashboard status.
  name: Cisco Catalyst SD-WAN Configuration - Dashboard Status API
  phrasing_intents:
  - id: cancelPendingTasks
    intent: Cancel a pending task
    question: How do I cancel a task that is still waiting to run?
  - id: cleanStatus
    intent: Delete task status vertices
    question: Is there a way to clear out task and status vertices?
  - id: deleteStatus
    intent: Delete an action's status
    question: How do I clear the status of an action?
  - id: findRunningTasks
    intent: List running tasks
    question: Which tasks are currently running on the device?
  - id: getActiveTaskCount
    intent: Count active tasks
    question: How many action tasks are active right now?
  - id: getCleanStatus
    intent: Start a clean of task and status vertex
    question: How do I delete task and status vertex records?
  - id: findStatus
    intent: Get the status of an action
    question: What is the current status of an action?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-configuration-dashboard-status-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Device Actions API from Cisco Catalyst SD-WAN — 32 operation(s) for configuration - device actions.
  name: Cisco Catalyst SD-WAN Configuration - Device Actions API
  phrasing_intents:
  - id: processCancelTask
    intent: Cancel a pending task
    question: How do I cancel a task that is still pending on a device?
  - id: generateChangePartitionInfo
    intent: Get change partition info for a device
    question: What does a device need before I change its partition?
  - id: processChangePartition
    intent: Change a device's partition
    question: How do I switch a device to a different partition?
  - id: generateDeactivateInfo
    intent: Get deactivate partition info for a device
    question: What does a device need before I deactivate its partition?
  - id: processDeactivateSmu
    intent: Deactivate a software maintenance update image
    question: How do I deactivate a software maintenance update image?
  - id: processDefaultPartition
    intent: Mark a partition as default
    question: How do I make a partition the default on a device?
  - id: createFilterVPNList
    intent: List VPNs for a site or device
    question: Which VPNs are configured on a site?
  - id: initiateImageDownload
    intent: Download a software image to a device
    question: How do I download a software image onto a device?
  phrasing_ops: 40
  slug: cisco-catalyst-sdwan-configuration-device-actions-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Device Config History API from Cisco Catalyst SD-WAN — 10 operation(s) for configuration - device config history.
  name: Cisco Catalyst SD-WAN Configuration - Device Config History API
  phrasing_intents:
  - id: getStatDataRawData_ConfigurationDeviceConfigHistory_1503
    intent: Browse device config history records
    question: How do I browse raw device config history records with paging and sorting?
  - id: getStatsRawData_ConfigurationDeviceConfigHistory_1504
    intent: Browse config history records using a request body query
    question: Can I send a request body query to fetch raw config history records?
  - id: getPostAggregationDataByQuery_ConfigurationDeviceConfigHistory_2704
    intent: Aggregate config history with a request body query
    question: Can I send an aggregation query in a request body for config history?
  - id: getAggregationDataByQuery_ConfigurationDeviceConfigHistory_2703
    intent: Aggregate config history with a query filter
    question: How can I get aggregated config history data for a time range?
  - id: getLastThousandConfigList
    intent: List the last 1,000 configs for a device
    question: What were the last 1,000 configurations applied to a device?
  - id: getConfigDiff
    intent: Compare two device configurations
    question: How do I see the difference between two device configs?
  - id: getDeviceConfig
    intent: Get one device configuration
    question: Can I fetch a single device configuration by its ID?
  - id: getStatDataRawDataAsCSV_ConfigurationDeviceConfigHistory_1903
    intent: Export config history as CSV
    question: How do I download device config history as a CSV file?
  phrasing_ops: 14
  slug: cisco-catalyst-sdwan-configuration-device-config-history-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Device Firmware Update API from Cisco Catalyst SD-WAN — 9 operation(s) for configuration - device firmware update.
  name: Cisco Catalyst SD-WAN Configuration - Device Firmware Update API
  phrasing_intents:
  - id: processFirmwareImage
    intent: Upload a firmware image package
    question: How do I upload a new firmware image package to the repository?
  - id: getFirmwareImages
    intent: List firmware images in the repository
    question: Which firmware images are available to install on my devices?
  - id: remoteFirmwareImageUpgrade
    intent: Remotely upgrade firmware on a device
    question: Can I upgrade a device's firmware remotely over the network?
  - id: getFirmwareDevices
    intent: List devices that support firmware upgrades
    question: Which devices can receive a firmware upgrade?
  - id: getFirmwareRemoteImage
    intent: Get the remote firmware image package
    question: Where do I download the remote firmware image package?
  - id: processFirmwareRemoteImage
    intent: Process a remote firmware image package
    question: How do I prepare a remote firmware image for upgrade?
  - id: activateFirmwareImage
    intent: Activate firmware on a device
    question: How do I activate a firmware image on a device?
  - id: getDevicesFWUpgrade
    intent: List devices eligible for firmware upgrade
    question: Which devices support a firmware upgrade?
  phrasing_ops: 12
  slug: cisco-catalyst-sdwan-configuration-device-firmware-update-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Device Inventory API from Cisco Catalyst SD-WAN — 32 operation(s) for configuration - device inventory.
  name: Cisco Catalyst SD-WAN Configuration - Device Inventory API
  phrasing_intents:
  - id: createDevice
    intent: Create a new vEdge device
    question: How do I add a new vEdge device to vManage?
  - id: generateBootstrapConfigForVedge
    intent: Generate a bootstrap config for a vEdge
    question: How do I generate a bootstrap config for one vEdge device?
  - id: generateBootstrapConfigForVedges
    intent: Generate bootstrap configs for several vEdges
    question: Can I generate bootstrap configs for a batch of vEdge devices at once?
  - id: getBootstrapConfigZip
    intent: Download a vEdge bootstrap config zip
    question: How do I download the bootstrap config zip for a vEdge device?
  - id: generateGenericBootstrapConfigForVedges
    intent: Generate a generic bootstrap config for vEdges
    question: How do I generate a bootstrap config for a software vEdge?
  - id: claimDevices
    intent: Claim unclaimed devices
    question: How do I claim devices that are still unclaimed?
  - id: getControllerVEdgeSyncStatus_ConfigurationDeviceInventory_3903
    intent: Check vEdge controller sync status
    question: Are my vEdge devices in sync with the vManage controller?
  - id: decommissionVedgeCloud
    intent: Decommission a vEdge device
    question: How do I decommission a vEdge device?
  phrasing_ops: 33
  slug: cisco-catalyst-sdwan-configuration-device-inventory-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Device Software Update API from Cisco Catalyst SD-WAN — 10 operation(s) for configuration - device software update.
  name: Cisco Catalyst SD-WAN Configuration - Device Software Update API
  phrasing_intents:
  - id: editFirmwareUpgardeRemoteImage
    intent: Edit a firmware upgrade image
    question: How do I edit the remote firmware upgrade image on a device?
  - id: deleteFirmwareUpgardeRemoteImage
    intent: Delete a firmware upgrade image
    question: How do I remove a firmware upgrade image from a device?
  - id: installPkg
    intent: Install a software package
    question: How do I install a software package on a device?
  - id: getUploadImagesCount
    intent: Count software images in the vManage repository
    question: How many software images are stored in the vManage repository?
  - id: generateUtdImageData
    intent: Get UTD signature images
    question: Where do I get the UTD signature images for a software image?
  - id: addUtdRemoteImage
    intent: Add a UTD image automatically
    question: How do I add a UTD image to a device automatically?
  - id: uploadUtdImage
    intent: Upload a UTD image manually
    question: How do I upload a UTD image file manually?
  - id: downloadPackageFile
    intent: Download a software package file
    question: How do I download a software package file from vManage?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-configuration-device-software-update-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Device SSL Proxy Certificate Management API from Cisco Catalyst SD-WAN — 18 operation(s) for configuration - device ssl proxy certificate management.
  name: Cisco Catalyst SD-WAN Configuration - Device SSL Proxy Certificate Management API
  phrasing_intents:
  - id: getProxyCertOfEdge
    intent: Get the SSL proxy certificate of an edge device
    question: How do I download the SSL proxy certificate from a specific edge device?
  - id: updateCertificate
    intent: Upload a new device certificate
    question: How do I upload a new certificate to an edge device?
  - id: addWANEdge
    intent: Add a WAN edge to SSL proxy
    question: How do I add a new WAN edge to the SSL proxy certificate management?
  - id: uploadCertificiates
    intent: Upload device certificates
    question: How do I upload SSL certificates for several devices at once?
  - id: getSslProxyCSR
    intent: Get the SSL proxy CSR for an edge
    question: How do I generate a certificate signing request for an edge device?
  - id: getAllDeviceCertificates
    intent: Get certificates for all cEdges
    question: What certificates are installed on every cEdge in the network?
  - id: getAllDeviceCSR
    intent: Get CSRs for all cEdges
    question: How do I get certificate signing requests for all cEdges?
  - id: generateSslProxyCSR
    intent: Generate a CSR for the SSL proxy
    question: How do I generate a certificate signing request for the SSL proxy itself?
  phrasing_ops: 23
  slug: cisco-catalyst-sdwan-configuration-device-ssl-proxy-certificate-management-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Device Template API from Cisco Catalyst SD-WAN — 19 operation(s) for configuration - device template.
  name: Cisco Catalyst SD-WAN Configuration - Device Template API
  phrasing_intents:
  - id: pushMasterTemplate_ConfigurationDeviceTemplate_3904
    intent: Attach device template 3904 to a bootstrap
    question: How do I attach device template 3904 to a bootstrap configuration?
  - id: pushCLITemplate
    intent: Attach a CLI device template
    question: How do I attach a CLI template to a device template?
  - id: editCloudxConfig
    intent: Edit enabled CloudX gateways, clients and dias
    question: How do I edit the CloudX configuration of gateways, clients and dias?
  - id: pushCloudxConfig
    intent: Enable CloudX gateways, clients and dias
    question: How do I enable gateways, clients and dias through CloudX?
  - id: getAttachedDeviceList
    intent: List devices attached to a master template
    question: Which devices are attached to a given master template?
  - id: getAttachedConfigToDevice
    intent: Get the config attached to a device
    question: What configuration is attached to a specific device?
  - id: pushMasterTemplate_ConfigurationDeviceTemplate_3704
    intent: Attach device template 3704 to a feature template
    question: How do I attach device template 3704 to a feature template?
  - id: attachDeviceTemplate
    intent: Attach a device template to devices
    question: Can I push a device template out to my SD-WAN devices from the provider view?
  phrasing_ops: 20
  slug: cisco-catalyst-sdwan-configuration-device-template-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Disaster Recovery API from Cisco Catalyst SD-WAN — 30 operation(s) for configuration - disaster recovery.
  name: Cisco Catalyst SD-WAN Configuration - Disaster Recovery API
  phrasing_intents:
  - id: activate
    intent: Activate the disaster recovery cluster
    question: How do I make the disaster recovery cluster primary?
  - id: getClusterInfo
    intent: Get disaster recovery cluster info
    question: What is the current disaster recovery cluster configuration?
  - id: getConfigDBRestoreStatus
    intent: Check config DB restore status
    question: Has the configuration database finished restoring?
  - id: deleteLocalDC
    intent: Delete the local data center
    question: How do I remove the local data center from DR?
  - id: deleteDC
    intent: Delete the remote data center
    question: How do I remove the remote data center from DR?
  - id: deleteDr
    intent: Delete remote DR details
    question: How do I clear the remote disaster recovery details?
  - id: delete
    intent: Deregister disaster recovery
    question: How do I deregister disaster recovery entirely?
  - id: getDetails
    intent: Get disaster recovery details
    question: What are the current disaster recovery settings?
  phrasing_ops: 31
  slug: cisco-catalyst-sdwan-configuration-disaster-recovery-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Downloaded Images API from Cisco Catalyst SD-WAN — 1 operation(s) for configuration - downloaded images.
  name: Cisco Catalyst SD-WAN Configuration - Downloaded Images API
  phrasing_intents:
  - id: createSoftwareList
    intent: List software images downloaded on a device
    question: Which software images are downloaded on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-configuration-downloaded-images-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Feature Certificate API from Cisco Catalyst SD-WAN — 4 operation(s) for configuration - feature certificate.
  name: Cisco Catalyst SD-WAN Configuration - Feature Certificate API
  phrasing_intents:
  - id: getDeviceCertificate
    intent: Get a cEdge feature certificate
    question: How do I fetch the feature certificate from a cEdge device?
  - id: installFeatureCertificate
    intent: Install a feature certificate on a cEdge device
    question: How do I upload a feature certificate to a cEdge device?
  - id: genDeviceCsr
    intent: Generate a certificate signing request for a cEdge device
    question: How do I generate a CSR for a cEdge device?
  - id: getDeviceCsr
    intent: Get a cEdge device's certificate signing request
    question: How do I retrieve the CSR a cEdge device generated?
  - id: revokeFeatureCertificate
    intent: Revoke a cEdge feature certificate
    question: How do I revoke a feature certificate from a cEdge device?
  - id: getFeatureCaState
    intent: Get the feature CA state
    question: What is the current state of the feature certificate authority?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-configuration-feature-certificate-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Feature Profile (Mobility) API from Cisco Catalyst SD-WAN — 29 operation(s) for configuration - feature profile (mobility).
  name: Cisco Catalyst SD-WAN Configuration - Feature Profile (Mobility) API
  phrasing_intents:
  - id: GetMobilityCliFeatureProfile
    intent: List CLI feature profiles for mobility
    question: Which CLI feature profiles are configured for mobility?
  - id: GetMobilityCliFeatureProfileByCliId
    intent: Get one CLI feature profile for mobility
    question: What configuration does a specific mobility CLI feature profile contain?
  - id: GetAllConfigFeatureForMobility
    intent: List config features of a CLI mobility profile
    question: Which configuration features are set on a mobility CLI profile?
  - id: CreateConfigFeatureForMobility
    intent: Add a config feature to a CLI mobility profile
    question: How do I add a new configuration parcel to a mobility CLI profile?
  - id: GetConfigFeatureForMobilityByParcelId
    intent: Get one config feature of a CLI mobility profile
    question: What data does a specific config parcel on a mobility CLI profile hold?
  - id: EditConfigFeatureForMobility
    intent: Update a config feature of a CLI mobility profile
    question: Can I change the data of a config parcel on a mobility CLI profile?
  - id: DeleteConfigFeatureForMobility
    intent: Delete a config feature from a CLI mobility profile
    question: Can I remove a config parcel from a mobility CLI profile?
  - id: GetMobilityGlobalFeatureProfile
    intent: List global feature profiles for mobility
    question: Which global feature profiles are configured for mobility?
  phrasing_ops: 65
  slug: cisco-catalyst-sdwan-configuration-feature-profile-mobility-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Feature Profile (NFVirtual) API from Cisco Catalyst SD-WAN — 35 operation(s) for configuration - feature profile (nfvirtual).
  name: Cisco Catalyst SD-WAN Configuration - Feature Profile (NFVirtual) API
  phrasing_intents:
  - id: CreateNfvirtualCLIFeatureProfile
    intent: Create an NFV CLI feature profile
    question: How do I create a CLI feature profile for NFV?
  - id: GetAllNfvirtualCLIFeatureProfiles
    intent: List CLI feature profiles for NFV
    question: Which CLI feature profiles exist for NFV solutions?
  - id: GetNfvirtualCLIFeatureProfileByid
    intent: Get an NFV CLI feature profile
    question: What is configured in a specific NFV CLI feature profile?
  - id: DeleteNfvirtualCLIFeatureProfile
    intent: Delete an NFV CLI feature profile
    question: How do I remove an NFV CLI feature profile?
  - id: EditNfvirtualCLIFeatureProfile
    intent: Edit an NFV CLI feature profile
    question: How do I rename or redescribe an NFV CLI feature profile?
  - id: CreateNfvirtualCLIParcel
    intent: Add a CLI parcel to an NFV CLI profile
    question: How do I add a CLI configuration parcel to an NFV CLI feature profile?
  - id: getNfvirtualCLIParcel
    intent: Get a CLI parcel from an NFV CLI profile
    question: What does a specific CLI parcel in an NFV CLI feature profile contain?
  - id: EditNfvirtualCLIParcel
    intent: Edit a CLI parcel in an NFV CLI profile
    question: How do I change the CLI configuration in an NFV CLI feature profile?
  phrasing_ops: 72
  slug: cisco-catalyst-sdwan-configuration-feature-profile-nfvirtual-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Feature Profile (SD-Routing) API from Cisco Catalyst SD-WAN — 175 operation(s) for configuration - feature profile (sd-routing).
  name: Cisco Catalyst SD-WAN Configuration - Feature Profile (SD-Routing) API
  slug: cisco-catalyst-sdwan-configuration-feature-profile-sd-routing-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - FQDN List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - fqdn list builder.
  name: Cisco Catalyst SD-WAN Configuration - FQDN List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationFqdnListBuilder_2603
    intent: List FQDN policy lists
    question: Which FQDN lists are configured for policy lists?
  - id: createPolicyList_ConfigurationFqdnListBuilder_2604
    intent: Create an FQDN policy list
    question: How do I create a new FQDN policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationFqdnListBuilder_2606
    intent: Delete FQDN policy lists by info tag
    question: Can I delete FQDN policy lists that carry a specific info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationFqdnListBuilder_3503
    intent: Find FQDN policy lists by info tag
    question: Which FQDN policy lists carry a particular info tag?
  - id: previewPolicyList_ConfigurationFqdnListBuilder_3404
    intent: Preview an FQDN policy list
    question: Can I preview a policy list of FQDNs before saving it?
  - id: previewPolicyListById_ConfigurationFqdnListBuilder_3903
    intent: Preview one FQDN policy list entry
    question: Can I preview a single FQDN list entry by its ID?
  - id: editPolicyList_ConfigurationFqdnListBuilder_3103
    intent: Edit an FQDN policy list
    question: Can I change the domains in an existing FQDN policy list?
  - id: deletePolicyList_ConfigurationFqdnListBuilder_3106
    intent: Delete an FQDN policy list
    question: How do I delete a single FQDN policy list entry?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-fqdn-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - General Template API from Cisco Catalyst SD-WAN — 17 operation(s) for configuration - general template.
  name: Cisco Catalyst SD-WAN Configuration - General Template API
  phrasing_intents:
  - id: generateFeatureTemplateList
    intent: List feature templates
    question: What feature templates are available for SD-WAN?
  - id: createFeatureTemplate
    intent: Create an SD-WAN feature template
    question: How do I create a feature template for SD-WAN template configuration?
  - id: cloneTemplate
    intent: Clone a feature template
    question: How do I copy an existing feature template?
  - id: getNetworkInterface
    intent: Get a device's default network interface
    question: What default network interface does a device model use?
  - id: getDefaultNetworks
    intent: Get a device's default networks
    question: Which default networks are configured for a device model?
  - id: getTemplateDefinition
    intent: Get a feature template's definition
    question: What exactly is configured in a feature template?
  - id: getDeviceTemplatesAttachedToFeature
    intent: List device templates using a feature template
    question: Which device templates use a given feature template?
  - id: createLITemplate
    intent: Create an SD-WAN link interface template
    question: How do I create a link interface template for SD-WAN devices?
  phrasing_ops: 20
  slug: cisco-catalyst-sdwan-configuration-general-template-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Maintenance window flag API from Cisco Catalyst SD-WAN — 1 operation(s) for configuration - maintenance window flag.
  name: Cisco Catalyst SD-WAN Configuration - Maintenance window flag API
  phrasing_intents:
  - id: getMaintenanceWindowFlag
    intent: Get the maintenance window flag status
    question: Is the maintenance window flag currently set for vManage upgrades?
  - id: updateMaintenanceWindowFlag
    intent: Set the maintenance window flag
    question: How do I turn on the maintenance window flag for a vManage upgrade?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-configuration-maintenance-window-flag-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Multi Cloud API from Cisco Catalyst SD-WAN — 41 operation(s) for configuration - multi cloud.
  name: Cisco Catalyst SD-WAN Configuration - Multi Cloud API
  phrasing_intents:
  - id: validateEdgeAccountAdd
    intent: Authenticate credentials for a new edge account
    question: How do I check that the credentials for a new edge account actually work before adding it?
  - id: getEdgeAccounts
    intent: List multi-cloud edge accounts
    question: Which multi-cloud edge accounts are connected to my interconnect gateways?
  - id: getEdgeAccountDetails
    intent: Get details of a multi-cloud edge account
    question: What are the details of one multi-cloud edge account?
  - id: updateEdgeAccount
    intent: Update a multi-cloud edge account
    question: How do I change the details of an existing multi-cloud edge account?
  - id: deleteEdgeAccount
    intent: Delete a multi-cloud edge account
    question: How do I remove an edge account from my multi-cloud setup?
  - id: validateEdgeAccountUpdateCredentials
    intent: Test credentials for an existing edge account
    question: How do I check that the credentials on an existing edge account still work?
  - id: getEdgeBillingAccounts
    intent: Get billing accounts for an edge account
    question: Which billing accounts are linked to a given edge account?
  - id: getCloudRoutersAndAttachments
    intent: List cloud routers and their attachments
    question: What cloud routers and attachments exist in my multi-cloud setup?
  phrasing_ops: 57
  slug: cisco-catalyst-sdwan-configuration-multi-cloud-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Multidomain Policy API from Cisco Catalyst SD-WAN — 10 operation(s) for configuration - multidomain policy.
  name: Cisco Catalyst SD-WAN Configuration - Multidomain Policy API
  phrasing_intents:
  - id: updateAttachedDevices
    intent: Edit attached devices on an MDP
    question: How do I change which devices are attached to an MDP?
  - id: getMappedDevices
    intent: List devices attached to an MDP
    question: Which devices are attached to my multidomain policy?
  - id: attachDevices
    intent: Share devices with an MDP
    question: How do I share devices with a multidomain policy?
  - id: detachDevices
    intent: Disconnect devices from an MDP
    question: How do I disconnect devices from a multidomain policy?
  - id: getDevices_ConfigurationMultidomainPolicy_2003
    intent: List devices supported by an MDP
    question: Which devices does my multidomain policy support?
  - id: disconnectMDP
    intent: Disconnect from an MDP controller
    question: How do I disconnect from a multidomain policy controller?
  - id: onboardMDP
    intent: Start multidomain policy onboarding
    question: How do I onboard a multidomain policy controller?
  - id: getOnboardingPayload
    intent: Get MDP onboarding status
    question: Is my multidomain policy controller still onboarding?
  phrasing_ops: 14
  slug: cisco-catalyst-sdwan-configuration-multidomain-policy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Network Design API from Cisco Catalyst SD-WAN — 13 operation(s) for configuration - network design.
  name: Cisco Catalyst SD-WAN Configuration - Network Design API
  phrasing_intents:
  - id: getNetworkDesign
    intent: Get the network design
    question: What does the current network design look like?
  - id: editNetworkDesign
    intent: Edit a network segment
    question: How do I edit a segment of the network design?
  - id: createNetworkDesign
    intent: Create a network design
    question: How do I create a new network design?
  - id: pushNetworkDesign
    intent: Attach a network design to a device profile
    question: How do I attach a network design to a device profile?
  - id: getGlobalParameters
    intent: Get global parameter templates
    question: What global parameter templates are available?
  - id: acquireEditLock
    intent: Acquire an edit lock on the network design
    question: How do I lock the network design for editing?
  - id: runMyTest
    intent: Run a test on a feature template
    question: How do I run a test on a feature template?
  - id: pushDeviceProfileTemplate
    intent: Attach a device profile template
    question: How do I attach a device profile template to a profile?
  phrasing_ops: 15
  slug: cisco-catalyst-sdwan-configuration-network-design-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Network Design Templates API from Cisco Catalyst SD-WAN — 4 operation(s) for configuration - network design templates.
  name: Cisco Catalyst SD-WAN Configuration - Network Design Templates API
  phrasing_intents:
  - id: getGlobalTemplate
    intent: Get a global network design template
    question: How do I read a global template by its ID?
  - id: editGlobalTemplate
    intent: Edit a global network design template
    question: How do I update a global template?
  - id: getDeviceProfileFeatureTemplateList
    intent: List device profile feature templates
    question: Which feature templates can I attach to device profiles?
  - id: generateProfileTemplateList
    intent: Generate a list of device profile templates
    question: How do I generate a list of device profile templates?
  - id: editDeviceProfileTemplate
    intent: Edit a device profile template
    question: How do I update a device profile template?
  - id: getDeviceProfileTemplate
    intent: Get a device profile template
    question: How do I read a device profile template by its ID?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-configuration-network-design-templates-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Access List Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy access list definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Access List Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyAccessListDefinitionBuilder_3103
    intent: List access list policy definitions
    question: What access list policy definitions are available for SD-WAN ACLs?
  - id: createPolicyDefinition_ConfigurationPolicyAccessListDefinitionBuilder_3104
    intent: Create an access list policy definition
    question: How do I create a new access list policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyAccessListDefinitionBuilder_3603
    intent: Create or edit ACL policy definitions in bulk
    question: Can I create or edit several access list policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyAccessListDefinitionBuilder_4503
    intent: Edit multiple access list policy definitions
    question: How do I update several ACL policy definitions in one template at once?
  - id: previewPolicyDefinition_ConfigurationPolicyAccessListDefinitionBuilder_3904
    intent: Preview an access list policy definition
    question: Can I preview an access list policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyAccessListDefinitionBuilder_4403
    intent: Preview a policy definition
    question: How can I see what a policy definition will look like before saving it?
  - id: getPolicyDefinition_ConfigurationPolicyAccessListDefinitionBuilder_3603
    intent: Get an access list policy definition
    question: How do I read one access list policy definition?
  - id: deletePolicyDefinition_ConfigurationPolicyAccessListDefinitionBuilder_3606
    intent: Delete an access list policy definition
    question: How do I delete an access list policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-access-list-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy AMP Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy amp definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy AMP Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyAmpDefinitionBuilder_5303
    intent: List advanced malware protection policy definitions
    question: Which advanced malware protection policy definitions are configured?
  - id: createPolicyDefinition_ConfigurationPolicyAmpDefinitionBuilder_5304
    intent: Create an advanced malware protection policy definition
    question: How do I create a new advanced malware protection policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyAmpDefinitionBuilder_5803
    intent: Create or edit AMP policy definitions in bulk
    question: Can I create or edit several advanced malware protection policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyAmpDefinitionBuilder_6703
    intent: Edit several AMP policy definitions at once
    question: Can I edit several advanced malware protection policy definitions in one request?
  - id: previewPolicyDefinition_ConfigurationPolicyAmpDefinitionBuilder_6104
    intent: Preview an AMP policy definition before saving
    question: Can I preview an advanced malware protection policy definition before creating it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyAmpDefinitionBuilder_6603
    intent: Preview an advanced malware protection policy
    question: Can I preview an AMP policy before applying it?
  - id: getPolicyDefinition_ConfigurationPolicyAmpDefinitionBuilder_5803
    intent: Get an advanced malware protection policy
    question: How do I read the full configuration of an AMP policy?
  - id: editPolicyDefinition_ConfigurationPolicyAmpDefinitionBuilder_5803
    intent: Edit an AMP policy definition
    question: How do I change an existing advanced malware protection policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-amp-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy App Probe Class List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy app probe class list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy App Probe Class List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyAppProbeClassListBuilder_3003
    intent: List application probe class lists
    question: What application probe class lists are configured?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyAppProbeClassListBuilder_3006
    intent: Delete app probe class lists by info tag
    question: Can I delete app probe class lists tagged with a specific info tag?
  - id: createPolicyList_ConfigurationPolicyAppProbeClassListBuilder_3004
    intent: Create an application probe class list
    question: How do I create a new app probe class list?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyAppProbeClassListBuilder_3903
    intent: List app probe class lists by info tag
    question: Which app probe class lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyAppProbeClassListBuilder_3804
    intent: Preview an app probe class list
    question: Can I preview an app probe class list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyAppProbeClassListBuilder_4303
    intent: Preview an app probe class list entry
    question: Can I preview one entry of an app probe class list?
  - id: getListsById_ConfigurationPolicyAppProbeClassListBuilder_3503
    intent: Get an app probe class list
    question: How do I see the application probe class list used for policy?
  - id: editPolicyList_ConfigurationPolicyAppProbeClassListBuilder_3503
    intent: Edit an app probe class list
    question: Can I edit an existing app probe class list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-app-probe-class-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy App Registry API from Cisco Catalyst SD-WAN — 2 operation(s) for configuration - policy app registry.
  name: Cisco Catalyst SD-WAN Configuration - Policy App Registry API
  phrasing_intents:
  - id: getAppList
    intent: List applications in the app registry
    question: Which applications are registered in the app registry?
  - id: editAppDetails
    intent: Edit app details for all applications
    question: How do I update the details of every application in the registry at once?
  - id: editAppDetailsWithUUID
    intent: Edit one application's details by ID
    question: How do I change the details of a single application by its ID?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-configuration-policy-app-registry-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Application List Builder API from Cisco Catalyst SD-WAN — 10 operation(s) for configuration - policy application list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Application List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyApplicationListBuilder_2503
    intent: List application policy lists
    question: Which application policy lists are configured in my template?
  - id: createPolicyList_ConfigurationPolicyApplicationListBuilder_2504
    intent: Create an application policy list
    question: How do I add a new application policy list to the template?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyApplicationListBuilder_2506
    intent: Delete application policy lists by info tag
    question: Can I remove all application policy lists tagged with a specific info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyApplicationListBuilder_3403
    intent: Find app policy lists by info tag
    question: Which policy lists in the filtered application list view match a particular info tag?
  - id: previewPolicyList_ConfigurationPolicyApplicationListBuilder_3304
    intent: Preview a new application policy list
    question: Can I preview a new local app policy list before creating it?
  - id: previewPolicyListById_ConfigurationPolicyApplicationListBuilder_3803
    intent: Preview an application policy list entry
    question: How do I see the configuration of one application policy list entry?
  - id: getListsById_ConfigurationPolicyApplicationListBuilder_3003
    intent: Get an application policy list by id
    question: What entries are in a specific application policy list?
  - id: deletePolicyList_ConfigurationPolicyApplicationListBuilder_3006
    intent: Delete an application policy list
    question: How do I remove an application policy list?
  phrasing_ops: 18
  slug: cisco-catalyst-sdwan-configuration-policy-application-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy AppRoute Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy approute definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy AppRoute Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyApprouteDefinitionBuilder_3603
    intent: List application route policy definitions
    question: Which application route policy definitions are available?
  - id: createPolicyDefinition_ConfigurationPolicyApprouteDefinitionBuilder_3604
    intent: Create an application route policy definition
    question: How do I create a new application route policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyApprouteDefinitionBuilder_4103
    intent: Create or edit app route policy definitions in bulk
    question: Can I create or edit several application route policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyApprouteDefinitionBuilder_5003
    intent: Edit several app route policy definitions
    question: How do I edit multiple application route policy definitions at once?
  - id: previewPolicyDefinition_ConfigurationPolicyApprouteDefinitionBuilder_4404
    intent: Preview an app route policy definition
    question: Can I preview an application route policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyApprouteDefinitionBuilder_4903
    intent: Preview an app route policy definition by ID
    question: How do I preview an existing application route policy definition?
  - id: getPolicyDefinition_ConfigurationPolicyApprouteDefinitionBuilder_4103
    intent: Get an app route policy definition
    question: What does a specific application route policy definition contain?
  - id: editPolicyDefinition_ConfigurationPolicyApprouteDefinitionBuilder_4103
    intent: Edit an app route policy definition
    question: How do I change an existing application route policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-approute-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy ASPath List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy aspath list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy ASPath List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyAspathListBuilder_2803
    intent: List AS path access list policy lists
    question: Which AS path access list policy lists are configured?
  - id: createPolicyList_ConfigurationPolicyAspathListBuilder_2804
    intent: Create an AS path access list policy list
    question: How do I create a new AS path access list policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyAspathListBuilder_2806
    intent: Delete AS path lists by info tag
    question: Can I delete AS path lists that share an info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyAspathListBuilder_3703
    intent: List AS path access-list policy objects by info tag
    question: Can I find the AS path lists that bear a specific info tag?
  - id: previewPolicyList_ConfigurationPolicyAspathListBuilder_3604
    intent: Preview an AS path list before saving
    question: Can I preview an AS path list before committing it?
  - id: previewPolicyListById_ConfigurationPolicyAspathListBuilder_4103
    intent: Preview one AS path list entry
    question: Can I preview a single AS path list entry by id?
  - id: editPolicyList_ConfigurationPolicyAspathListBuilder_3303
    intent: Edit an AS path list
    question: How do I change an existing AS path policy list?
  - id: deletePolicyList_ConfigurationPolicyAspathListBuilder_3306
    intent: Delete an AS path list
    question: How do I delete an AS path policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-aspath-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Cflowd Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy cflowd definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Cflowd Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyCflowdDefinitionBuilder_3403
    intent: List cFlowd policy definitions
    question: What cFlowd policy definitions are available?
  - id: createPolicyDefinition_ConfigurationPolicyCflowdDefinitionBuilder_3404
    intent: Create a cFlowd policy definition
    question: How do I create a new cFlowd policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyCflowdDefinitionBuilder_3903
    intent: Create or edit cFlowd policy definitions in bulk
    question: Can I create several cFlowd policy definitions in one request?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyCflowdDefinitionBuilder_4803
    intent: Edit several cFlowd policy definitions
    question: Can I edit multiple cFlowd policy definitions by id?
  - id: previewPolicyDefinition_ConfigurationPolicyCflowdDefinitionBuilder_4204
    intent: Preview a cFlowd policy definition
    question: Can I preview a cFlowd policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyCflowdDefinitionBuilder_4703
    intent: Preview a cFlowd policy definition by id
    question: Can I preview a cFlowd policy definition by its id?
  - id: deletePolicyDefinition_ConfigurationPolicyCflowdDefinitionBuilder_3906
    intent: Delete a cFlowd policy definition
    question: How do I remove a cFlowd policy definition?
  - id: editPolicyDefinition_ConfigurationPolicyCflowdDefinitionBuilder_3903
    intent: Edit a cFlowd policy definition
    question: How do I change an existing cFlowd policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-cflowd-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Cloud Application Builder API from Cisco Catalyst SD-WAN — 1 operation(s) for configuration - policy cloud application builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Cloud Application Builder API
  phrasing_intents:
  - id: getCloudDiscoveredApps
    intent: List cloud discovered applications
    question: Which cloud applications were discovered on my SD-WAN network?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-configuration-policy-cloud-application-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Color List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy color list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Color List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyColorListBuilder_2703
    intent: List color policy lists
    question: Which color policy lists are defined in my template policy?
  - id: createPolicyList_ConfigurationPolicyColorListBuilder_2704
    intent: Create a color policy list
    question: How do I add a new color list to a policy template?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyColorListBuilder_2706
    intent: Delete color lists by info tag
    question: Can I remove all color lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyColorListBuilder_3603
    intent: List color lists by info tag
    question: Which color lists carry a particular info tag?
  - id: previewPolicyList_ConfigurationPolicyColorListBuilder_3504
    intent: Preview a color policy list
    question: Can I preview a color list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyColorListBuilder_4003
    intent: Preview a color list entry
    question: Can I preview one entry of a color list by its id?
  - id: editPolicyList_ConfigurationPolicyColorListBuilder_3203
    intent: Edit a color list
    question: Can I change the entries of an existing color list?
  - id: getListsById_ConfigurationPolicyColorListBuilder_3203
    intent: Get a color list
    question: How do I read one color policy list by id?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-color-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Community List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy community list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Community List Builder API
  phrasing_intents:
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyCommunityListBuilder_3106
    intent: Delete community policy lists by info tag
    question: Can I remove all community lists tagged with a certain info tag?
  - id: createPolicyList_ConfigurationPolicyCommunityListBuilder_3104
    intent: Create a community policy list
    question: How do I create a new community list for a policy template?
  - id: getPolicyLists_ConfigurationPolicyCommunityListBuilder_3103
    intent: List community policy lists
    question: Which community lists are configured on my templates?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyCommunityListBuilder_4003
    intent: List community policy lists tagged with an info tag
    question: Which community policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyCommunityListBuilder_3904
    intent: Preview a community policy list
    question: Can I see what a community list template would look like before saving it?
  - id: previewPolicyListById_ConfigurationPolicyCommunityListBuilder_4403
    intent: Preview a community list template by ID
    question: What does a specific community list template contain?
  - id: deletePolicyList_ConfigurationPolicyCommunityListBuilder_3606
    intent: Delete a community policy list
    question: How do I remove a community list template?
  - id: getListsById_ConfigurationPolicyCommunityListBuilder_3603
    intent: Get a community policy list by ID
    question: What are the entries in a single community list template?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-community-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Control Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy control definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Control Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyControlDefinitionBuilder_3503
    intent: List control policy definitions
    question: What control policy definitions are available for SD-WAN templates?
  - id: createPolicyDefinition_ConfigurationPolicyControlDefinitionBuilder_3504
    intent: Create a control policy definition
    question: How do I create a new control policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyControlDefinitionBuilder_4003
    intent: Create or edit policy definitions in bulk
    question: Can I create or edit several policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyControlDefinitionBuilder_4903
    intent: Edit several policy definitions at once
    question: Can I edit several policy definitions in one request?
  - id: previewPolicyDefinition_ConfigurationPolicyControlDefinitionBuilder_4304
    intent: Preview a policy definition
    question: How do I preview a policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyControlDefinitionBuilder_4803
    intent: Preview a policy definition by ID
    question: Can I preview a specific policy definition by its ID?
  - id: deletePolicyDefinition_ConfigurationPolicyControlDefinitionBuilder_4006
    intent: Delete a policy definition
    question: How do I delete a policy definition?
  - id: editPolicyDefinition_ConfigurationPolicyControlDefinitionBuilder_4003
    intent: Edit a policy definition
    question: How do I edit an existing policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-control-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Custom Application Builder API from Cisco Catalyst SD-WAN — 3 operation(s) for configuration - policy custom application builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Custom Application Builder API
  phrasing_intents:
  - id: MapTrafficProfiles
    intent: Set SLA class for cloud discovered apps
    question: How do I set the SLA class for applications discovered in the cloud?
  - id: getCustomApps
    intent: List custom applications
    question: What custom applications have I defined?
  - id: createCustomApplication
    intent: Create a custom application
    question: How do I add a custom application to a policy?
  - id: getCustomAppById
    intent: Get a custom application
    question: How do I look up one custom application by ID?
  - id: deleteCustomApp
    intent: Delete a custom application template
    question: How do I remove a custom application from my templates?
  - id: updateCustomApplication
    intent: Update a custom application template
    question: How do I change the definition of a custom application?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-configuration-policy-custom-application-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Data Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy data definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Data Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyDataDefinitionBuilder_3203
    intent: List policy data definitions
    question: What policy data definitions are available for building policy templates?
  - id: createPolicyDefinition_ConfigurationPolicyDataDefinitionBuilder_3204
    intent: Create a policy data definition
    question: How do I create a new policy data definition for a template?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyDataDefinitionBuilder_3703
    intent: Create or edit policy data definitions in bulk
    question: Can I create or edit several policy data definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyDataDefinitionBuilder_4603
    intent: Edit several policy data definitions at once
    question: Can I edit multiple policy data definitions in one request?
  - id: previewPolicyDefinition_ConfigurationPolicyDataDefinitionBuilder_4004
    intent: Preview a policy data definition
    question: Can I preview a policy data definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyDataDefinitionBuilder_4503
    intent: Preview a policy data definition by id
    question: Can I preview a policy data definition using its id?
  - id: getPolicyDefinition_ConfigurationPolicyDataDefinitionBuilder_3703
    intent: Get a policy data definition
    question: How do I read one policy data definition by id?
  - id: deletePolicyDefinition_ConfigurationPolicyDataDefinitionBuilder_3706
    intent: Delete a policy data definition
    question: How do I delete a policy data definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-data-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Data IPV6 Prefix List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy data ipv6 prefix list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Data IPV6 Prefix List Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicyDataIpv6PrefixListBuilder_3604
    intent: Create an IPv6 prefix list
    question: How do I add an IPv6 prefix list for policy data?
  - id: getPolicyLists_ConfigurationPolicyDataIpv6PrefixListBuilder_3603
    intent: List IPv6 prefix lists
    question: Which IPv6 prefix lists are configured for policy data?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyDataIpv6PrefixListBuilder_3606
    intent: Delete IPv6 prefix lists by info tag
    question: Can I remove all IPv6 prefix lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyDataIpv6PrefixListBuilder_4503
    intent: List IPv6 prefix lists by info tag
    question: Which IPv6 prefix lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyDataIpv6PrefixListBuilder_4404
    intent: Preview an IPv6 prefix list
    question: Can I preview an IPv6 prefix list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyDataIpv6PrefixListBuilder_4903
    intent: Preview an IPv6 prefix list entry
    question: Can I preview one entry in an IPv6 prefix list?
  - id: editPolicyList_ConfigurationPolicyDataIpv6PrefixListBuilder_4103
    intent: Edit an IPv6 prefix list
    question: Can I change an existing IPv6 prefix list?
  - id: deletePolicyList_ConfigurationPolicyDataIpv6PrefixListBuilder_4106
    intent: Delete an IPv6 prefix list
    question: How do I delete an IPv6 prefix list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-data-ipv6-prefix-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Data Prefix All Types Of Lists Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy data prefix all types of lists builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Data Prefix All Types Of Lists Builder API
  phrasing_intents:
  - id: getListsForAllDataPrefixes
    intent: List all data prefix policy lists
    question: Which data prefix policy lists exist across my templates?
  - id: createPolicyList_ConfigurationPolicyDataPrefixAllTypesOfListsBuilder_3504
    intent: Create a data prefix policy list
    question: How do I create a new policy list for data prefixes?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyDataPrefixAllTypesOfListsBuilder_3506
    intent: Delete data prefix policy lists by info tag
    question: Can I remove all data prefix policy lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyDataPrefixAllTypesOfListsBuilder_4403
    intent: Find data prefix policy lists by info tag
    question: Which data prefix policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyDataPrefixAllTypesOfListsBuilder_4304
    intent: Preview a data prefix policy list
    question: Can I preview a data prefix policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyDataPrefixAllTypesOfListsBuilder_4803
    intent: Preview one data prefix policy list entry
    question: Can I preview a single data prefix policy list entry by id?
  - id: deletePolicyList_ConfigurationPolicyDataPrefixAllTypesOfListsBuilder_4006
    intent: Delete a data prefix policy list entry
    question: Can I delete one entry from a data prefix policy list?
  - id: getListsById_ConfigurationPolicyDataPrefixAllTypesOfListsBuilder_4003
    intent: Get a data prefix policy list by id
    question: Can I fetch one data prefix policy list by its id?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-data-prefix-all-types-of-lists-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Data Prefix and FQDN All Types Of Lists Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy data prefix and fqdn all types of lists builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Data Prefix and FQDN All Types Of Lists Builder API
  phrasing_intents:
  - id: getAllDataPrefixAndFQDNLists
    intent: List all data prefix and FQDN lists
    question: What IPv4 prefix and FQDN lists are defined in my policy templates?
  - id: createPolicyList_ConfigurationPolicyDataPrefixFqdnAllTypesOfListsBuilder_3604
    intent: Create a data prefix or FQDN list
    question: How do I add a new IPv4 prefix list to a policy template?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyDataPrefixFqdnAllTypesOfListsBuilder_3606
    intent: Delete data prefix and FQDN lists by info tag
    question: Can I delete all data prefix and FQDN lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyDataPrefixFqdnAllTypesOfListsBuilder_4503
    intent: Find data prefix and FQDN lists by info tag
    question: Which data prefix and FQDN lists carry a particular info tag?
  - id: previewPolicyList_ConfigurationPolicyDataPrefixFqdnAllTypesOfListsBuilder_4404
    intent: Preview a data prefix or FQDN list
    question: Can I preview a new data prefix or FQDN list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyDataPrefixFqdnAllTypesOfListsBuilder_4903
    intent: Preview a data prefix or FQDN list entry
    question: Can I see what one entry in a data prefix or FQDN list contains?
  - id: getListsById_ConfigurationPolicyDataPrefixFqdnAllTypesOfListsBuilder_4103
    intent: Get a data prefix or FQDN list
    question: What does a specific data prefix or FQDN list contain?
  - id: deletePolicyList_ConfigurationPolicyDataPrefixFqdnAllTypesOfListsBuilder_4106
    intent: Delete a data prefix or FQDN list
    question: How do I remove a data prefix or FQDN list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-data-prefix-and-fqdn-all-types-of-lists-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Data Prefix List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy data prefix list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Data Prefix List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyDataPrefixListBuilder_3203
    intent: List data prefix policy lists
    question: Which data prefix lists are configured on my templates?
  - id: createPolicyList_ConfigurationPolicyDataPrefixListBuilder_3204
    intent: Create a data prefix policy list
    question: How do I create a new prefix list for a policy template?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyDataPrefixListBuilder_3206
    intent: Delete data prefix lists by info tag
    question: Can I remove all prefix lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyDataPrefixListBuilder_4103
    intent: List policy prefix lists tagged with info
    question: Which prefix lists have a given info tag?
  - id: previewPolicyList_ConfigurationPolicyDataPrefixListBuilder_4004
    intent: Preview a new policy prefix list
    question: How can I test a prefix list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyDataPrefixListBuilder_4503
    intent: Preview one policy prefix list entry
    question: What is inside a specific prefix list entry?
  - id: getListsById_ConfigurationPolicyDataPrefixListBuilder_3703
    intent: Get one policy prefix list
    question: What prefixes are in a named policy list?
  - id: editPolicyList_ConfigurationPolicyDataPrefixListBuilder_3703
    intent: Edit a policy prefix list
    question: Can I change the entries of a prefix list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-data-prefix-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Device Access Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy device access definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Device Access Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyDeviceAccessDefinitionBuilder_4603
    intent: List device access policy definitions
    question: What device access policy definitions are available?
  - id: createPolicyDefinition_ConfigurationPolicyDeviceAccessDefinitionBuilder_4604
    intent: Create a device access policy definition
    question: How do I create a new device access policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyDeviceAccessDefinitionBuilder_5103
    intent: Create or edit device access policies in bulk
    question: Can I create several device access policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyDeviceAccessDefinitionBuilder_6003
    intent: Edit several device access policy definitions
    question: Can I edit multiple device access policy definitions at once?
  - id: previewPolicyDefinition_ConfigurationPolicyDeviceAccessDefinitionBuilder_5404
    intent: Preview a device access policy definition
    question: How do I preview a device access policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyDeviceAccessDefinitionBuilder_5903
    intent: Preview a device access policy definition
    question: Can I see how a device access policy would apply before saving it?
  - id: editPolicyDefinition_ConfigurationPolicyDeviceAccessDefinitionBuilder_5103
    intent: Edit a device access policy definition
    question: How do I change an existing device access policy definition?
  - id: deletePolicyDefinition_ConfigurationPolicyDeviceAccessDefinitionBuilder_5106
    intent: Delete a device access policy definition
    question: How do I delete a device access policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-device-access-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy DialPeer Definition Builder API from Cisco Catalyst SD-WAN — 12 operation(s) for configuration - policy dialpeer definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy DialPeer Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyDialpeerDefinitionBuilder_3603
    intent: List dial peer policy definitions
    question: What dial peer policy definitions are available?
  - id: createPolicyDefinition_ConfigurationPolicyDialpeerDefinitionBuilder_3604
    intent: Create a dial peer policy definition
    question: How do I create a new dial peer policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyDialpeerDefinitionBuilder_4103
    intent: Create or edit dial peer policy definitions in bulk
    question: Can I save many dial peer policy definitions in one request?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyDialpeerDefinitionBuilder_5003
    intent: Edit several dial peer policy definitions
    question: How do I edit multiple dial peer policy definitions at once?
  - id: previewPolicyDefinition_ConfigurationPolicyDialpeerDefinitionBuilder_4404
    intent: Preview a dial peer policy definition
    question: Can I preview a dial peer policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyDialpeerDefinitionBuilder_4903
    intent: Preview a dial peer policy definition
    question: Can I see how a dial peer policy would be rendered before saving it?
  - id: deletePolicyDefinition_ConfigurationPolicyDialpeerDefinitionBuilder_4106
    intent: Delete a dial peer policy definition
    question: How do I delete a dial peer policy definition?
  - id: getPolicyDefinition_ConfigurationPolicyDialpeerDefinitionBuilder_4103
    intent: Get a dial peer policy definition
    question: How do I read one dial peer policy definition?
  phrasing_ops: 18
  slug: cisco-catalyst-sdwan-configuration-policy-dialpeer-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Expanded Community List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy expanded community list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Expanded Community List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyExpEdCommunityListBuilder_3903
    intent: List expanded community policy lists
    question: Which expanded community lists are configured for policy lists?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyExpEdCommunityListBuilder_3906
    intent: Delete expanded community lists by info tag
    question: Can I remove all expanded community policy lists tagged with a certain info tag?
  - id: createPolicyList_ConfigurationPolicyExpEdCommunityListBuilder_3904
    intent: Create an expanded community policy list
    question: How do I add a new expanded community list to policy lists?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyExpEdCommunityListBuilder_4803
    intent: Find expanded community lists by info tag
    question: Which expanded community policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyExpEdCommunityListBuilder_4704
    intent: Preview an expanded community policy list
    question: Can I preview how an expanded community policy list will render before saving?
  - id: previewPolicyListById_ConfigurationPolicyExpEdCommunityListBuilder_5203
    intent: Preview one expanded community policy list entry
    question: Can I see what one expanded community policy list entry contains?
  - id: editPolicyList_ConfigurationPolicyExpEdCommunityListBuilder_4403
    intent: Edit an expanded community policy list entry
    question: Can I change the entries in an expanded community policy list?
  - id: deletePolicyList_ConfigurationPolicyExpEdCommunityListBuilder_4406
    intent: Delete an expanded community policy list entry
    question: Can I remove one expanded community policy list entry?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-expanded-community-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Extended Community List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy extended community list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Extended Community List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyExtendedCommunityListBuilder_3403
    intent: List extended community policy lists
    question: Which extended community lists are configured for SD-WAN policy?
  - id: createPolicyList_ConfigurationPolicyExtendedCommunityListBuilder_3404
    intent: Create an extended community policy list
    question: How do I create a new extended community list for SD-WAN policy?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyExtendedCommunityListBuilder_3406
    intent: Delete extended community lists by info tag
    question: Can I remove extended community lists tagged with a specific info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyExtendedCommunityListBuilder_4303
    intent: List extended community policy lists tagged with info
    question: Which extended community policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyExtendedCommunityListBuilder_4204
    intent: Preview an extended community policy list
    question: Can I preview the extended community list template before saving it?
  - id: previewPolicyListById_ConfigurationPolicyExtendedCommunityListBuilder_4703
    intent: Preview a policy list entry by id
    question: How do I inspect one extended community list entry before editing it?
  - id: getListsById_ConfigurationPolicyExtendedCommunityListBuilder_3903
    intent: Get an extended community policy list
    question: What does one extended community policy list contain?
  - id: deletePolicyList_ConfigurationPolicyExtendedCommunityListBuilder_3906
    intent: Delete an extended community policy list
    question: Can I delete an extended community policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-extended-community-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Fax Protocol List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy fax protocol list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Fax Protocol List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyFaxProtocolListBuilder_3303
    intent: List fax protocol policy lists
    question: What fax protocol policy lists are configured?
  - id: createPolicyList_ConfigurationPolicyFaxProtocolListBuilder_3304
    intent: Create a fax protocol policy list
    question: How do I add a new fax protocol policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyFaxProtocolListBuilder_3306
    intent: Delete fax protocol policy lists by info tag
    question: Can I delete fax protocol policy lists that carry a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyFaxProtocolListBuilder_4203
    intent: List fax protocol policy lists tagged with info
    question: Which fax protocol policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyFaxProtocolListBuilder_4104
    intent: Preview a fax protocol policy list
    question: What would a new fax protocol policy list look like before I save it?
  - id: previewPolicyListById_ConfigurationPolicyFaxProtocolListBuilder_4603
    intent: Preview one fax protocol policy list entry
    question: How do I see the details of a single fax protocol policy list entry?
  - id: editPolicyList_ConfigurationPolicyFaxProtocolListBuilder_3803
    intent: Edit a fax protocol policy list
    question: How do I change the entries in a fax protocol policy list?
  - id: getListsById_ConfigurationPolicyFaxProtocolListBuilder_3803
    intent: Get one fax protocol policy list
    question: What's in a specific fax protocol policy list entry?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-fax-protocol-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Forwarding Class List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy forwarding class list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Forwarding Class List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyForwardingClassListBuilder_2703
    intent: List forwarding class policy lists
    question: Which forwarding class lists are configured on my templates?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyForwardingClassListBuilder_2706
    intent: Delete forwarding class lists by info tag
    question: Can I remove all class lists tagged with a certain info tag?
  - id: createPolicyList_ConfigurationPolicyForwardingClassListBuilder_2704
    intent: Create a forwarding class policy list
    question: How do I create a new class-based policy list for templates?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyForwardingClassListBuilder_3603
    intent: Find forwarding class lists by info tag
    question: Which class lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyForwardingClassListBuilder_3504
    intent: Preview a forwarding class policy list
    question: Can I preview a class list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyForwardingClassListBuilder_4003
    intent: Preview a forwarding class list entry
    question: Can I preview one entry of a class list?
  - id: editPolicyList_ConfigurationPolicyForwardingClassListBuilder_3203
    intent: Edit a forwarding class list
    question: Can I change the entries of a class list?
  - id: getListsById_ConfigurationPolicyForwardingClassListBuilder_3203
    intent: Get a class list by id
    question: How do I get a forwarding class list by its id?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-forwarding-class-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy FXO Port Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy fxo port definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy FXO Port Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyFxoPortDefinitionBuilder_3503
    intent: List FXO port policy definitions
    question: What FXO port policy definitions are available for FXO port templates?
  - id: createPolicyDefinition_ConfigurationPolicyFxoPortDefinitionBuilder_3504
    intent: Create an FXO port policy definition
    question: How do I create a new FXO port policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyFxoPortDefinitionBuilder_4003
    intent: Save FXO port policy definitions in bulk
    question: How do I create or edit FXO port policy definitions for analog FXO ports in bulk?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyFxoPortDefinitionBuilder_4903
    intent: Edit several FXO port policy definitions
    question: Can I edit multiple FXO port policy definitions at once?
  - id: previewPolicyDefinition_ConfigurationPolicyFxoPortDefinitionBuilder_4304
    intent: Preview an FXO port policy definition
    question: Can I preview an FXO port policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyFxoPortDefinitionBuilder_4803
    intent: Preview an FXO port policy definition
    question: What would an FXO port policy definition look like before I save it?
  - id: editPolicyDefinition_ConfigurationPolicyFxoPortDefinitionBuilder_4003
    intent: Edit an FXO port policy definition
    question: How do I change an existing FXO port policy definition?
  - id: deletePolicyDefinition_ConfigurationPolicyFxoPortDefinitionBuilder_4006
    intent: Delete an FXO port policy definition
    question: How do I delete an FXO port policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-fxo-port-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy FXS Port Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy fxs port definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy FXS Port Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyFxsPortDefinitionBuilder_3503
    intent: List FXS port policy definitions
    question: What FXS port policy definitions are available for FXS port templates?
  - id: createPolicyDefinition_ConfigurationPolicyFxsPortDefinitionBuilder_3504
    intent: Create an FXS port policy definition
    question: How do I create a new FXS port policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyFxsPortDefinitionBuilder_4003
    intent: Create or edit FXS port policy definitions in bulk
    question: Can I create several FXS port policy definitions in one request?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyFxsPortDefinitionBuilder_4903
    intent: Edit several FXS port policy definitions
    question: Can I edit multiple FXS port policy definitions in one call?
  - id: previewPolicyDefinition_ConfigurationPolicyFxsPortDefinitionBuilder_4304
    intent: Preview an FXS port policy definition
    question: Can I preview an FXS port policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyFxsPortDefinitionBuilder_4803
    intent: Preview an FXS port policy definition
    question: Can I see what an FXS port policy definition will become before pushing it?
  - id: getPolicyDefinition_ConfigurationPolicyFxsPortDefinitionBuilder_4003
    intent: Get an FXS port policy definition
    question: How do I read one FXS port policy definition by ID?
  - id: editPolicyDefinition_ConfigurationPolicyFxsPortDefinitionBuilder_4003
    intent: Edit an FXS port policy definition
    question: How do I change an existing FXS port policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-fxs-port-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy FXSDID Port Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy fxsdid port definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy FXSDID Port Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyFxsdidPortDefinitionBuilder_3803
    intent: List FXS-DID port policy definitions
    question: Which FXS-DID port definitions are available for policy templates?
  - id: createPolicyDefinition_ConfigurationPolicyFxsdidPortDefinitionBuilder_3804
    intent: Create an FXS-DID port policy definition
    question: How do I add a new FXS-DID port policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyFxsdidPortDefinitionBuilder_4303
    intent: Create or edit FXS-DID port policy definitions in bulk
    question: Can I create many FXS-DID port policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyFxsdidPortDefinitionBuilder_5203
    intent: Edit several FXS-DID port policy definitions
    question: Can I edit multiple FXS-DID port policy definitions in one call?
  - id: previewPolicyDefinition_ConfigurationPolicyFxsdidPortDefinitionBuilder_4604
    intent: Preview an FXS-DID port policy definition
    question: Can I preview an FXS-DID port policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyFxsdidPortDefinitionBuilder_5103
    intent: Preview a FXS policy definition
    question: Can I preview an FXS policy before applying it?
  - id: deletePolicyDefinition_ConfigurationPolicyFxsdidPortDefinitionBuilder_4306
    intent: Delete an FXS-DID port policy definition
    question: How do I remove an FXS-DID port policy definition?
  - id: getPolicyDefinition_ConfigurationPolicyFxsdidPortDefinitionBuilder_4303
    intent: Get an FXS-DID port policy definition
    question: What does one FXS-DID port policy definition contain?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-fxsdid-port-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Geo Location List Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy geo location list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Geo Location List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyGeoLocationListBuilder_3303
    intent: List geo location policy lists
    question: Which geo location policy lists are available for SD-WAN?
  - id: createPolicyList_ConfigurationPolicyGeoLocationListBuilder_3304
    intent: Create a geo location policy list
    question: How do I create a geo location policy list for SD-WAN?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyGeoLocationListBuilder_3306
    intent: Delete geo location policy lists by info tag
    question: How do I remove geo location policy lists that carry a specific info tag?
  - id: getGeoLocationLists
    intent: List countries and continents for geo location
    question: Which countries and continents can I use in geo location policy lists?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyGeoLocationListBuilder_4203
    intent: List location policy lists tagged with an info tag
    question: Which location-based policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyGeoLocationListBuilder_4104
    intent: Preview a new geo location policy list
    question: How do I preview a new location-based policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyGeoLocationListBuilder_4603
    intent: Preview a location policy list entry by id
    question: Can I see what one geo policy list entry would look like before saving it?
  - id: editPolicyList_ConfigurationPolicyGeoLocationListBuilder_3803
    intent: Edit a location policy list
    question: How do I change the entries in a geo policy list?
  phrasing_ops: 10
  slug: cisco-catalyst-sdwan-configuration-policy-geo-location-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Hub and Spoke Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy hub and spoke definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Hub and Spoke Definition Builder API
  phrasing_intents:
  - id: createPolicyDefinition_ConfigurationPolicyHubSpokeDefinitionBuilder_3904
    intent: Create a hub-and-spoke policy definition
    question: How do I create a new hub-and-spoke policy template?
  - id: getDefinitions_ConfigurationPolicyHubSpokeDefinitionBuilder_3903
    intent: List hub-and-spoke policy definitions
    question: Which hub-and-spoke policy definitions exist in my template library?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyHubSpokeDefinitionBuilder_4403
    intent: Save hub-and-spoke policy definitions in bulk
    question: Can I create or edit several hub-and-spoke templates in one request?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyHubSpokeDefinitionBuilder_5303
    intent: Save a hub-and-spoke policy template
    question: How do I edit a hub-and-spoke policy template by its id?
  - id: previewPolicyDefinition_ConfigurationPolicyHubSpokeDefinitionBuilder_4704
    intent: Preview a hub-and-spoke policy definition
    question: Can I preview a hub-and-spoke template before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyHubSpokeDefinitionBuilder_5203
    intent: Preview a hub-and-spoke policy template
    question: What would a hub-and-spoke policy template look like before I save it?
  - id: getPolicyDefinition_ConfigurationPolicyHubSpokeDefinitionBuilder_4403
    intent: Read a hub-and-spoke policy template
    question: What does a specific hub-and-spoke policy template contain?
  - id: editPolicyDefinition_ConfigurationPolicyHubSpokeDefinitionBuilder_4403
    intent: Edit a hub-and-spoke policy definition
    question: How do I change an existing hub-and-spoke policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-hub-and-spoke-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Identity List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy identity list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Identity List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyIdentityListBuilder_3003
    intent: List identity policy lists
    question: Which identity policy lists are configured in the template policy list builder?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyIdentityListBuilder_3006
    intent: Delete identity policy lists by info tag
    question: Can I delete identity lists that carry a particular info tag?
  - id: createPolicyList_ConfigurationPolicyIdentityListBuilder_3004
    intent: Create an identity policy list
    question: How do I create a new identity policy list?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyIdentityListBuilder_3903
    intent: List identity policy lists by info tag
    question: Which identity policy lists have a specific info tag?
  - id: previewPolicyList_ConfigurationPolicyIdentityListBuilder_3804
    intent: Preview an identity policy list
    question: Can I preview an identity policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyIdentityListBuilder_4303
    intent: Preview an identity policy list entry
    question: Can I preview one entry of an identity policy list?
  - id: getListsById_ConfigurationPolicyIdentityListBuilder_3503
    intent: Get an identity policy list
    question: How do I read one identity policy list by its ID?
  - id: editPolicyList_ConfigurationPolicyIdentityListBuilder_3503
    intent: Edit an identity policy list
    question: Can I change the entries of an existing identity policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-identity-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Intrusion Prevention Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy intrusion prevention definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Intrusion Prevention Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyIntrusionPreventionDefinitionBuilder_4703
    intent: List intrusion prevention policy definitions
    question: What intrusion prevention policy definitions are available?
  - id: createPolicyDefinition_ConfigurationPolicyIntrusionPreventionDefinitionBuilder_4704
    intent: Create an intrusion prevention policy definition
    question: How do I create a new IPS policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyIntrusionPreventionDefinitionBuilder_5203
    intent: Create or edit IPS policy definitions in bulk
    question: Can I create or edit many intrusion prevention policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyIntrusionPreventionDefinitionBuilder_6103
    intent: Edit several IPS policy definitions at once
    question: Can I edit several intrusion prevention policy definitions in one request?
  - id: previewPolicyDefinition_ConfigurationPolicyIntrusionPreventionDefinitionBuilder_5504
    intent: Preview an IPS policy definition
    question: Can I preview an intrusion prevention policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyIntrusionPreventionDefinitionBuilder_6003
    intent: Preview an intrusion prevention policy
    question: What would an intrusion prevention policy look like before I push it to devices?
  - id: getPolicyDefinition_ConfigurationPolicyIntrusionPreventionDefinitionBuilder_5203
    intent: Get an IPS policy definition
    question: How do I read one intrusion prevention policy definition?
  - id: deletePolicyDefinition_ConfigurationPolicyIntrusionPreventionDefinitionBuilder_5206
    intent: Delete an IPS policy definition
    question: How do I delete an intrusion prevention policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-intrusion-prevention-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy IPS Signature List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy ips signature list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy IPS Signature List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyIpsSignatureListBuilder_3403
    intent: List IPS signature policy lists
    question: Which IPS signature lists are configured for my policy templates?
  - id: createPolicyList_ConfigurationPolicyIpsSignatureListBuilder_3404
    intent: Create an IPS signature policy list
    question: How do I add a new IPS signature list to a policy template?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyIpsSignatureListBuilder_3406
    intent: Delete IPS signature lists by info tag
    question: Can I remove all IPS signature lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyIpsSignatureListBuilder_4303
    intent: List IPS signature policy lists by info tag
    question: Which IPS signature lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyIpsSignatureListBuilder_4204
    intent: Preview an IPS signature policy list
    question: How do I preview an IPS signature policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyIpsSignatureListBuilder_4703
    intent: Preview one IPS signature policy list entry
    question: What exactly does one IPS signature policy list entry contain?
  - id: getListsById_ConfigurationPolicyIpsSignatureListBuilder_3903
    intent: Get an IPS signature policy list
    question: What signatures are in a particular IPS signature policy list?
  - id: editPolicyList_ConfigurationPolicyIpsSignatureListBuilder_3903
    intent: Edit an IPS signature policy list
    question: How do I change the signatures in an existing IPS policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-ips-signature-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy IPv6 Access Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy ipv6 access definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy IPv6 Access Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyIpv6AccessDefinitionBuilder_3303
    intent: List IPv6 access policy definitions
    question: What IPv6 access control list policy definitions exist?
  - id: createPolicyDefinition_ConfigurationPolicyIpv6AccessDefinitionBuilder_3304
    intent: Create an IPv6 access policy definition
    question: How do I create a new IPv6 access control policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyIpv6AccessDefinitionBuilder_3803
    intent: Create or edit IPv6 access policy definitions in bulk
    question: Can I create several IPv6 access policy definitions in one request?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyIpv6AccessDefinitionBuilder_4703
    intent: Edit several IPv6 access control policies
    question: Can I edit several IPv6 access policies at once?
  - id: previewPolicyDefinition_ConfigurationPolicyIpv6AccessDefinitionBuilder_4104
    intent: Preview an IPv6 access policy definition
    question: How would a new IPv6 access policy definition look before I save it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyIpv6AccessDefinitionBuilder_4603
    intent: Preview an IPv6 access policy by id
    question: Can I preview a saved IPv6 access policy by its id?
  - id: getPolicyDefinition_ConfigurationPolicyIpv6AccessDefinitionBuilder_3803
    intent: Get an IPv6 access policy definition
    question: What source and destination IPv6 addresses does an ACL policy allow?
  - id: editPolicyDefinition_ConfigurationPolicyIpv6AccessDefinitionBuilder_3803
    intent: Edit one IPv6 access policy
    question: How do I change the rules of a single IPv6 access list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-ipv6-access-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy IPv6 Device Access Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy ipv6 device access definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy IPv6 Device Access Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyIpv6DeviceAccessDefinitionBuilder_4803
    intent: List IPv6 device access policy definitions
    question: What IPv6 device access policy definitions are available?
  - id: createPolicyDefinition_ConfigurationPolicyIpv6DeviceAccessDefinitionBuilder_4804
    intent: Create an IPv6 device access policy definition
    question: How do I create a new IPv6 device access policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyIpv6DeviceAccessDefinitionBuilder_5303
    intent: Create or edit device access policy definitions in bulk
    question: Can I create or edit several device access policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyIpv6DeviceAccessDefinitionBuilder_6203
    intent: Edit several device access policy definitions
    question: How do I edit multiple device access policy definitions at once?
  - id: previewPolicyDefinition_ConfigurationPolicyIpv6DeviceAccessDefinitionBuilder_5604
    intent: Preview a device access policy definition
    question: Can I preview a device access policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyIpv6DeviceAccessDefinitionBuilder_6103
    intent: Preview an IPv6 device access policy
    question: Can I preview an IPv6 device access policy before applying it?
  - id: getPolicyDefinition_ConfigurationPolicyIpv6DeviceAccessDefinitionBuilder_5303
    intent: Get an IPv6 device access policy
    question: What are the rules of an IPv6 device access policy?
  - id: editPolicyDefinition_ConfigurationPolicyIpv6DeviceAccessDefinitionBuilder_5303
    intent: Edit a device access policy definition
    question: How do I change an existing device access policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-ipv6-device-access-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy IPv6 Prefix List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy ipv6 prefix list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy IPv6 Prefix List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyIpv6PrefixListBuilder_3203
    intent: List IPv6 prefix lists
    question: Which IPv6 prefix lists are configured in my policy templates?
  - id: createPolicyList_ConfigurationPolicyIpv6PrefixListBuilder_3204
    intent: Create an IPv6 prefix list
    question: How do I add a new IPv6 prefix list to a policy template?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyIpv6PrefixListBuilder_3206
    intent: Delete IPv6 prefix lists by info tag
    question: Can I remove all IPv6 prefix lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyIpv6PrefixListBuilder_4103
    intent: List IPv6 prefix lists tagged with an info tag
    question: Which IPv6 prefix lists match a given info tag?
  - id: previewPolicyList_ConfigurationPolicyIpv6PrefixListBuilder_4004
    intent: Preview an IPv6 prefix list before saving it
    question: Can I preview how a new IPv6 prefix list will look before committing it?
  - id: previewPolicyListById_ConfigurationPolicyIpv6PrefixListBuilder_4503
    intent: Preview an existing IPv6 prefix list entry
    question: What does a specific IPv6 prefix list entry contain?
  - id: getListsById_ConfigurationPolicyIpv6PrefixListBuilder_3703
    intent: Get an IPv6 prefix list
    question: What IP ranges does a given IPv6 prefix list cover?
  - id: deletePolicyList_ConfigurationPolicyIpv6PrefixListBuilder_3706
    intent: Delete an IPv6 prefix list
    question: Can I delete an IPv6 prefix list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-ipv6-prefix-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy List Builder API from Cisco Catalyst SD-WAN — 3 operation(s) for configuration - policy list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy List Builder API
  phrasing_intents:
  - id: getAllPolicyLists
    intent: List policy lists
    question: What policy lists are available for templates?
  - id: createWebexPrefixLists_ConfigurationPolicyListBuilder_2704
    intent: Create Webex prefix lists
    question: How do I generate Webex prefix lists from a Webex configuration?
  - id: createWebexPrefixLists_ConfigurationPolicyListBuilder_3404
    intent: Update Webex prefix lists from config
    question: Can I update Webex prefix lists from the Webex configuration?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-configuration-policy-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Local Domain Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy local domain definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Local Domain Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyLocalDomainDefinitionBuilder_3903
    intent: List DNS security policy definitions
    question: What DNS security policy definitions are available?
  - id: createPolicyDefinition_ConfigurationPolicyLocalDomainDefinitionBuilder_3904
    intent: Create a DNS security policy definition
    question: How do I create a DNS security policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyLocalDomainDefinitionBuilder_4403
    intent: Save DNS security policy definitions in bulk
    question: Can I create or edit several DNS security policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyLocalDomainDefinitionBuilder_5303
    intent: Edit several DNS security policy definitions
    question: Can I edit multiple DNS security policy definitions at once?
  - id: previewPolicyDefinition_ConfigurationPolicyLocalDomainDefinitionBuilder_4704
    intent: Preview a DNS security policy definition
    question: How do I preview a DNS security policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyLocalDomainDefinitionBuilder_5203
    intent: Preview a DNS security policy definition
    question: Can I see what a DNS security policy will look like before applying it?
  - id: getPolicyDefinition_ConfigurationPolicyLocalDomainDefinitionBuilder_4403
    intent: Get a DNS security policy definition
    question: How do I read one DNS security policy definition?
  - id: editPolicyDefinition_ConfigurationPolicyLocalDomainDefinitionBuilder_4403
    intent: Edit a DNS security policy definition
    question: How do I edit an existing DNS security policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-local-domain-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Local Domain Name List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy local domain name list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Local Domain Name List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyLocalDomainNameListBuilder_3303
    intent: List local domain name policy lists
    question: Which local domain name lists are configured for policy lists?
  - id: createPolicyList_ConfigurationPolicyLocalDomainNameListBuilder_3304
    intent: Create a local domain name policy list
    question: How do I create a policy list for local domain names?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyLocalDomainNameListBuilder_3306
    intent: Delete local domain name policy lists by info tag
    question: Can I delete local domain name policy lists that share an info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyLocalDomainNameListBuilder_4203
    intent: List local-dns domain lists with an info tag
    question: Which local-dns domain name lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyLocalDomainNameListBuilder_4104
    intent: Preview a local-dns domain list
    question: Can I run a dry-run of a local-dns domain list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyLocalDomainNameListBuilder_4603
    intent: Preview a local-dns domain list entry
    question: Can I see the contents of one local-dns domain list entry before editing it?
  - id: getListsById_ConfigurationPolicyLocalDomainNameListBuilder_3803
    intent: Get a local-dns domain list
    question: How do I read the entries of a local-dns domain list by its ID?
  - id: deletePolicyList_ConfigurationPolicyLocalDomainNameListBuilder_3806
    intent: Delete a local-dns domain list
    question: Can I remove a local-dns domain list I no longer use?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-local-domain-name-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Media Profile List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy media profile list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Media Profile List Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicyMediaProfileListBuilder_3404
    intent: Create a media profile policy list
    question: How do I create a media profile policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyMediaProfileListBuilder_3406
    intent: Delete media profile policy lists by info tag
    question: Can I delete media profile policy lists that carry a certain info tag?
  - id: getPolicyLists_ConfigurationPolicyMediaProfileListBuilder_3403
    intent: List media profile policy lists
    question: Which media profile policy lists are configured?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyMediaProfileListBuilder_4303
    intent: List media policy lists tagged with an info tag
    question: Which media policy lists carry a particular info tag?
  - id: previewPolicyList_ConfigurationPolicyMediaProfileListBuilder_4204
    intent: Preview a media policy list configuration before saving
    question: How do I preview what a new media policy list will look like before I save it?
  - id: previewPolicyListById_ConfigurationPolicyMediaProfileListBuilder_4703
    intent: Preview a media policy list entry by ID
    question: Can I see how one specific media policy list entry looks before saving it?
  - id: deletePolicyList_ConfigurationPolicyMediaProfileListBuilder_3906
    intent: Delete a media policy list
    question: Can I delete a media policy list I no longer use?
  - id: getListsById_ConfigurationPolicyMediaProfileListBuilder_3903
    intent: Get a media profile policy list by ID
    question: How do I fetch a single media profile policy list by its ID?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-media-profile-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Mesh Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy mesh definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Mesh Definition Builder API
  phrasing_intents:
  - id: createPolicyDefinition_ConfigurationPolicyMeshDefinitionBuilder_3204
    intent: Create a policy mesh definition
    question: How do I create a new policy mesh definition?
  - id: getDefinitions_ConfigurationPolicyMeshDefinitionBuilder_3203
    intent: List policy mesh definitions
    question: What policy mesh definitions are configured?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyMeshDefinitionBuilder_3703
    intent: Save policy mesh definitions in bulk
    question: Can I create or edit many policy mesh definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyMeshDefinitionBuilder_4603
    intent: Edit several policy mesh definitions
    question: How do I edit multiple policy mesh definitions at once?
  - id: previewPolicyDefinition_ConfigurationPolicyMeshDefinitionBuilder_4004
    intent: Preview a policy mesh definition
    question: Can I preview a policy mesh definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyMeshDefinitionBuilder_4503
    intent: Preview a mesh policy definition
    question: Can I preview a mesh policy before applying it?
  - id: editPolicyDefinition_ConfigurationPolicyMeshDefinitionBuilder_3703
    intent: Edit a policy mesh definition
    question: How do I edit an existing policy mesh definition?
  - id: getPolicyDefinition_ConfigurationPolicyMeshDefinitionBuilder_3703
    intent: Get a policy mesh definition
    question: How do I read one policy mesh definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-mesh-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Mirror List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy mirror list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Mirror List Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicyMirrorListBuilder_2804
    intent: Create a mirror policy list
    question: How do I create a mirror policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyMirrorListBuilder_2806
    intent: Delete mirror lists by info tag
    question: Can I delete mirror lists that have a certain info tag?
  - id: getPolicyLists_ConfigurationPolicyMirrorListBuilder_2803
    intent: List mirror policy lists
    question: Which mirror policy lists are configured?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyMirrorListBuilder_3703
    intent: Find mirror lists by info tag
    question: Which mirror lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyMirrorListBuilder_3604
    intent: Preview a mirror policy list
    question: Can I preview a mirror policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyMirrorListBuilder_4103
    intent: Preview a mirror policy list
    question: How would a mirror policy list look before I save it?
  - id: getListsById_ConfigurationPolicyMirrorListBuilder_3303
    intent: Get a mirror policy list
    question: What entries are in a mirror policy list?
  - id: deletePolicyList_ConfigurationPolicyMirrorListBuilder_3306
    intent: Delete a mirror policy list
    question: How do I remove a mirror policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-mirror-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Modem Passthrough List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy modem passthrough list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Modem Passthrough List Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicyModemPassthroughListBuilder_3804
    intent: Create a modem passthrough policy list
    question: How do I create a modem passthrough policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyModemPassthroughListBuilder_3806
    intent: Delete modem passthrough policy lists by info tag
    question: Can I delete modem passthrough policy lists tagged with a certain info tag?
  - id: getPolicyLists_ConfigurationPolicyModemPassthroughListBuilder_3803
    intent: List modem passthrough policy lists
    question: Which modem passthrough policy lists are defined?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyModemPassthroughListBuilder_4703
    intent: Find modem passthrough policy lists by info tag
    question: Which modem passthrough policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyModemPassthroughListBuilder_4604
    intent: Preview a modem passthrough policy list
    question: Can I preview a modem passthrough policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyModemPassthroughListBuilder_5103
    intent: Preview one modem passthrough policy list entry
    question: Can I preview a single modem passthrough policy list entry?
  - id: getListsById_ConfigurationPolicyModemPassthroughListBuilder_4303
    intent: Get a modem passthrough policy list
    question: Can I fetch one modem passthrough list by its ID?
  - id: deletePolicyList_ConfigurationPolicyModemPassthroughListBuilder_4306
    intent: Delete a modem passthrough policy list
    question: Can I delete a modem passthrough policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-modem-passthrough-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Policer Class List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy policer class list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Policer Class List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyPolicerClassListBuilder_2903
    intent: List policer class lists
    question: Which policer class lists are defined in my policy templates?
  - id: createPolicyList_ConfigurationPolicyPolicerClassListBuilder_2904
    intent: Create a policer class list
    question: How do I define a new class-based policing list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyPolicerClassListBuilder_2906
    intent: Delete policer class lists by info tag
    question: Can I remove all policer class lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyPolicerClassListBuilder_3803
    intent: List policer class lists by info tag
    question: Which policer class lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyPolicerClassListBuilder_3704
    intent: Preview a policer class list policy
    question: How will a policer class list look before I apply it to templates?
  - id: previewPolicyListById_ConfigurationPolicyPolicerClassListBuilder_4203
    intent: Preview a policer class list by id
    question: Can I preview one policer class list entry by its id?
  - id: getListsById_ConfigurationPolicyPolicerClassListBuilder_3403
    intent: Get a policer class list
    question: Can I fetch one policer class list by id?
  - id: editPolicyList_ConfigurationPolicyPolicerClassListBuilder_3403
    intent: Edit a policer class list
    question: How do I change an existing policer class list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-policer-class-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Port List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy port list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Port List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyPortListBuilder_2603
    intent: List port policy lists
    question: Which port lists are configured in my policy port list builder?
  - id: createPolicyList_ConfigurationPolicyPortListBuilder_2604
    intent: Create a port policy list
    question: How do I create a new port policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyPortListBuilder_2606
    intent: Delete port policy lists by info tag
    question: Can I delete port policy lists that share an info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyPortListBuilder_3503
    intent: List port policy lists by info tag
    question: Which port policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyPortListBuilder_3404
    intent: Preview a port policy list
    question: Can I preview a port policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyPortListBuilder_3903
    intent: Preview a port policy list entry
    question: Can I preview one entry in a port policy list?
  - id: getListsById_ConfigurationPolicyPortListBuilder_3103
    intent: Get a port policy list
    question: How do I view one port policy list by its ID?
  - id: editPolicyList_ConfigurationPolicyPortListBuilder_3103
    intent: Edit a port policy list
    question: How do I change the entries in a port policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-port-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Prefix for All Types of Lists Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy prefix for all types of lists builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Prefix for All Types of Lists Builder API
  phrasing_intents:
  - id: getListsForAllPrefixes
    intent: List all prefix lists
    question: What IP prefix lists are configured for all types of lists?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyPrefixForAllTypesOfListsBuilder_3306
    intent: Delete prefix lists by info tag
    question: How do I remove all prefix lists tagged with a certain info tag?
  - id: createPolicyList_ConfigurationPolicyPrefixForAllTypesOfListsBuilder_3304
    intent: Create a prefix list for all types
    question: How do I create a prefix list that applies to all types of lists?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyPrefixForAllTypesOfListsBuilder_4203
    intent: List prefix lists tagged with an info tag
    question: Which prefix lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyPrefixForAllTypesOfListsBuilder_4104
    intent: Preview a prefix list before saving
    question: Can I preview a prefix list before committing it?
  - id: previewPolicyListById_ConfigurationPolicyPrefixForAllTypesOfListsBuilder_4603
    intent: Preview one prefix list entry
    question: Can I see the details of a single prefix list entry before saving?
  - id: getListsById_ConfigurationPolicyPrefixForAllTypesOfListsBuilder_3803
    intent: Get a prefix list entry
    question: What prefixes are in a specific prefix list entry?
  - id: editPolicyList_ConfigurationPolicyPrefixForAllTypesOfListsBuilder_3803
    intent: Edit a prefix list entry
    question: How do I change the prefixes in an existing prefix list entry?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-prefix-for-all-types-of-lists-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Prefix List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy prefix list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Prefix List Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicyPrefixListBuilder_2804
    intent: Create a prefix list
    question: How do I create a new prefix list for policy routing?
  - id: getPolicyLists_ConfigurationPolicyPrefixListBuilder_2803
    intent: List prefix lists
    question: Which prefix lists are configured for policy lists?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyPrefixListBuilder_2806
    intent: Delete prefix lists by info tag
    question: Can I remove all prefix lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyPrefixListBuilder_3703
    intent: Find prefix lists by info tag
    question: Which prefix lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyPrefixListBuilder_3604
    intent: Preview a prefix list
    question: Can I preview a prefix list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyPrefixListBuilder_4103
    intent: Preview one prefix list entry
    question: Can I see the details of a single prefix list entry?
  - id: getListsById_ConfigurationPolicyPrefixListBuilder_3303
    intent: Get a prefix list
    question: How do I read one prefix list by its id?
  - id: deletePolicyList_ConfigurationPolicyPrefixListBuilder_3306
    intent: Delete a prefix list
    question: How do I delete a prefix list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-prefix-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy PRI ISDN Port Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy pri isdn port definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy PRI ISDN Port Definition Builder API
  phrasing_intents:
  - id: createPolicyDefinition_ConfigurationPolicyPriIsdnPortDefinitionBuilder_3904
    intent: Create a PRI ISDN port policy definition
    question: How do I create a new ISDN port policy definition?
  - id: getDefinitions_ConfigurationPolicyPriIsdnPortDefinitionBuilder_3903
    intent: List PRI ISDN port policy definitions
    question: Which PRI ISDN port policy definitions are available?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyPriIsdnPortDefinitionBuilder_4403
    intent: Save PRI ISDN port policy definitions in bulk
    question: Can I create or edit several ISDN port policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyPriIsdnPortDefinitionBuilder_5303
    intent: Edit several PRI ISDN port policy definitions
    question: Can I edit several ISDN port policy definitions in one request?
  - id: previewPolicyDefinition_ConfigurationPolicyPriIsdnPortDefinitionBuilder_4704
    intent: Preview a PRI ISDN port policy definition
    question: Can I preview an ISDN port policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyPriIsdnPortDefinitionBuilder_5203
    intent: Preview a PRI ISDN port policy
    question: Can I see what a PRI ISDN port policy will configure before applying it?
  - id: getPolicyDefinition_ConfigurationPolicyPriIsdnPortDefinitionBuilder_4403
    intent: Get a PRI ISDN port policy definition
    question: What are the settings of one ISDN port policy definition?
  - id: editPolicyDefinition_ConfigurationPolicyPriIsdnPortDefinitionBuilder_4403
    intent: Edit a PRI ISDN port policy definition
    question: How do I change an existing ISDN port policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-pri-isdn-port-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Protocol Name List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy protocol name list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Protocol Name List Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicyProtocolNameListBuilder_3404
    intent: Create a protocol name policy list
    question: How do I create a protocol name policy list?
  - id: getPolicyLists_ConfigurationPolicyProtocolNameListBuilder_3403
    intent: List protocol name policy lists
    question: Which protocol name policy lists are configured?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyProtocolNameListBuilder_3406
    intent: Delete protocol name lists by info tag
    question: Can I delete protocol name policy lists that carry a specific info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyProtocolNameListBuilder_4303
    intent: List protocol name policy lists tagged with an info tag
    question: Which policy lists use a given info tag?
  - id: previewPolicyList_ConfigurationPolicyProtocolNameListBuilder_4204
    intent: Preview a new protocol name policy list
    question: Can I preview a policy list builder configuration before saving it?
  - id: previewPolicyListById_ConfigurationPolicyProtocolNameListBuilder_4703
    intent: Preview a protocol name policy list entry
    question: Can I see the settings of one policy list entry before editing it?
  - id: getListsById_ConfigurationPolicyProtocolNameListBuilder_3903
    intent: Get a protocol name policy list
    question: What protocols does a policy list include?
  - id: editPolicyList_ConfigurationPolicyProtocolNameListBuilder_3903
    intent: Edit a protocol name policy list
    question: Can I change the protocols in a policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-protocol-name-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Qos Map Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy qos map definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Qos Map Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyQosMapDefinitionBuilder_3403
    intent: List QoS map policy definitions
    question: What QoS map policy definitions are available for SD-WAN templates?
  - id: createPolicyDefinition_ConfigurationPolicyQosMapDefinitionBuilder_3404
    intent: Create a QoS map policy definition
    question: How do I define a new class-of-service mapping for QoS?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyQosMapDefinitionBuilder_3903
    intent: Create or edit QoS map definitions in bulk
    question: Can I create several QoS map policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyQosMapDefinitionBuilder_4803
    intent: Edit several QoS map definitions at once
    question: Can I edit several QoS map policy definitions in one request?
  - id: previewPolicyDefinition_ConfigurationPolicyQosMapDefinitionBuilder_4204
    intent: Preview a QoS map definition
    question: Can I preview a QoS map policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyQosMapDefinitionBuilder_4703
    intent: Preview a QoS map definition by ID
    question: How do I preview one QoS map policy definition by its ID?
  - id: getPolicyDefinition_ConfigurationPolicyQosMapDefinitionBuilder_3903
    intent: Get a QoS map definition
    question: What does one QoS map policy definition contain?
  - id: deletePolicyDefinition_ConfigurationPolicyQosMapDefinitionBuilder_3906
    intent: Delete a QoS map definition
    question: How do I remove a QoS map policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-qos-map-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Region List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy region list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Region List Builder API
  phrasing_intents:
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyRegionListBuilder_2806
    intent: Delete region policy lists by info tag
    question: Can I delete all region policy lists tagged with a certain info tag?
  - id: createPolicyList_ConfigurationPolicyRegionListBuilder_2804
    intent: Create a region policy list
    question: How do I create a new region policy list?
  - id: getPolicyLists_ConfigurationPolicyRegionListBuilder_2803
    intent: List region policy lists
    question: Which region policy lists are available in the template policy list builder?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyRegionListBuilder_3703
    intent: List region policy lists by info tag
    question: Which region policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyRegionListBuilder_3604
    intent: Preview a region policy list
    question: Can I preview a region policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyRegionListBuilder_4103
    intent: Preview a region policy list entry
    question: Can I preview one entry of a region policy list?
  - id: editPolicyList_ConfigurationPolicyRegionListBuilder_3303
    intent: Edit a region policy list
    question: How do I change the entries of a region policy list?
  - id: getListsById_ConfigurationPolicyRegionListBuilder_3303
    intent: Get a region policy list
    question: How do I fetch a single region policy list by id?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-region-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Rewrite Rule Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy rewrite rule definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Rewrite Rule Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyRewriteRuleDefinitionBuilder_3903
    intent: List rewrite rule policy definitions
    question: Which rewrite rule policy definitions are configured?
  - id: createPolicyDefinition_ConfigurationPolicyRewriteRuleDefinitionBuilder_3904
    intent: Create a rewrite rule policy definition
    question: How do I add a new policy rewrite rule definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyRewriteRuleDefinitionBuilder_4403
    intent: Create or edit rewrite rule definitions in bulk
    question: Can I create or edit several rewrite rule policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyRewriteRuleDefinitionBuilder_5303
    intent: Edit several rewrite rule definitions at once
    question: Can I edit multiple rewrite rule policy definitions in one request?
  - id: previewPolicyDefinition_ConfigurationPolicyRewriteRuleDefinitionBuilder_4704
    intent: Preview a rewrite rule definition
    question: Can I preview a rewrite rule definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyRewriteRuleDefinitionBuilder_5203
    intent: Preview a configuration policy rewrite rule definition
    question: How do I see what a policy definition with rewrite rules would look like before applying it?
  - id: getPolicyDefinition_ConfigurationPolicyRewriteRuleDefinitionBuilder_4403
    intent: Get a rewrite rule definition
    question: What does a particular rewrite rule policy definition contain?
  - id: editPolicyDefinition_ConfigurationPolicyRewriteRuleDefinitionBuilder_4403
    intent: Edit a rewrite rule definition
    question: How do I change an existing rewrite rule policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-rewrite-rule-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Scalable Group Tag List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy scalable group tag list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Scalable Group Tag List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyScalableGroupTagListBuilder_3803
    intent: List scalable group tag policy lists
    question: Which scalable group tag policy lists exist?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyScalableGroupTagListBuilder_3806
    intent: Delete scalable group tag lists by info tag
    question: Can I delete scalable group tag lists that carry a particular info tag?
  - id: createPolicyList_ConfigurationPolicyScalableGroupTagListBuilder_3804
    intent: Create a scalable group tag policy list
    question: How do I create a scalable group tag policy list?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyScalableGroupTagListBuilder_4703
    intent: List scalable group tag lists by info tag
    question: Which scalable group tag lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyScalableGroupTagListBuilder_4604
    intent: Preview a scalable group tag policy list
    question: Can I preview a scalable group tag policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyScalableGroupTagListBuilder_5103
    intent: Preview one scalable group tag list entry
    question: Can I preview a single scalable group tag list entry by id?
  - id: deletePolicyList_ConfigurationPolicyScalableGroupTagListBuilder_4306
    intent: Delete a scalable group tag list entry
    question: Can I delete a single scalable group tag list entry?
  - id: editPolicyList_ConfigurationPolicyScalableGroupTagListBuilder_4303
    intent: Edit a scalable group tag policy list entry
    question: How do I edit an existing scalable group tag list entry?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-scalable-group-tag-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Security Assembler API from Cisco Catalyst SD-WAN — 2 operation(s) for configuration - policy security assembler.
  name: Cisco Catalyst SD-WAN Configuration - Policy Security Assembler API
  phrasing_intents:
  - id: preview_ConfigurationPolicySecurityAssembler_3404
    intent: Preview a security policy assembly
    question: Can I preview a security policy assembly before applying it?
  - id: previewById_ConfigurationPolicySecurityAssembler_3903
    intent: Preview a security policy assembly by ID
    question: Can I preview a feature policy assembly by its ID?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-configuration-policy-security-assembler-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Site List Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy site list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Site List Builder API
  phrasing_intents:
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicySiteListBuilder_2606
    intent: Delete site lists by info tag
    question: Can I delete site lists that share an info tag?
  - id: getPolicyLists_ConfigurationPolicySiteListBuilder_2603
    intent: List site policy lists
    question: Which site policy lists are defined in the template policy?
  - id: createPolicyList_ConfigurationPolicySiteListBuilder_2604
    intent: Create a site policy list
    question: How do I create a new site list for policy templates?
  - id: createDefaultSiteList
    intent: Create a default site list
    question: How do I create a default site list for sites missing from policy?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicySiteListBuilder_3503
    intent: List site lists by info tag
    question: Which site lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicySiteListBuilder_3404
    intent: Preview a site list
    question: How do I preview a site list before saving it?
  - id: previewPolicyListById_ConfigurationPolicySiteListBuilder_3903
    intent: Preview a site list entry
    question: Can I preview one entry of a site list by its id?
  - id: getListsById_ConfigurationPolicySiteListBuilder_3103
    intent: Get a site list
    question: How do I read one site list by its id?
  phrasing_ops: 10
  slug: cisco-catalyst-sdwan-configuration-policy-site-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy SLA Class List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy sla class list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy SLA Class List Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicySlaClassListBuilder_2504
    intent: Create an SLA class policy list
    question: How do I add a new SLA class policy list to a template?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicySlaClassListBuilder_2506
    intent: Delete SLA class policy lists by info tag
    question: Can I remove all SLA class policy lists tagged with a given info tag?
  - id: getPolicyLists_ConfigurationPolicySlaClassListBuilder_2503
    intent: List SLA class policy lists
    question: Which SLA class policy lists are configured on my templates?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicySlaClassListBuilder_3403
    intent: Find SLA class policy lists by info tag
    question: Which SLA class policy lists carry a particular info tag?
  - id: previewPolicyList_ConfigurationPolicySlaClassListBuilder_3304
    intent: Preview an SLA class policy list
    question: Can I preview a new SLA class policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicySlaClassListBuilder_3803
    intent: Preview one SLA class policy list entry
    question: Can I preview a single SLA class policy list entry by its ID?
  - id: getListsById_ConfigurationPolicySlaClassListBuilder_3003
    intent: Get an SLA class list by ID
    question: How do I fetch an SD-WAN SLA class list by its ID?
  - id: editPolicyList_ConfigurationPolicySlaClassListBuilder_3003
    intent: Edit an SLA class policy list
    question: How do I change the settings of an existing SLA class policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-sla-class-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Supervisory Disc List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy supervisory disc list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Supervisory Disc List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicySupervisoryDiscListBuilder_3703
    intent: List supervisory discard policy lists
    question: What supervisory discard lists are defined in my policy templates?
  - id: createPolicyList_ConfigurationPolicySupervisoryDiscListBuilder_3704
    intent: Create a supervisory discard policy list
    question: How do I add a new supervisory discard list to a policy template?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicySupervisoryDiscListBuilder_3706
    intent: Delete supervisory discard lists by info tag
    question: Can I remove all supervisory discard lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicySupervisoryDiscListBuilder_4603
    intent: Find supervisory discard lists by info tag
    question: Which supervisory discard lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicySupervisoryDiscListBuilder_4504
    intent: Preview a supervisory discard policy list
    question: Can I preview a supervisory discard policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicySupervisoryDiscListBuilder_5003
    intent: Preview a supervisory discard list entry
    question: Can I preview one supervisory discard list entry by its id?
  - id: editPolicyList_ConfigurationPolicySupervisoryDiscListBuilder_4203
    intent: Edit a supervisory discard list
    question: Can I change the entries of an existing supervisory discard list?
  - id: getListsById_ConfigurationPolicySupervisoryDiscListBuilder_4203
    intent: Get a supervisory discard list
    question: How do I read one supervisory discard list by id?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-supervisory-disc-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Threat Grid Api Key List API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy threat grid api key list.
  name: Cisco Catalyst SD-WAN Configuration - Policy Threat Grid Api Key List API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyThreatGridApiKeyList_3003
    intent: List threat grid API key policy lists
    question: Which threat grid API key lists are configured?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyThreatGridApiKeyList_3006
    intent: Delete threat grid API key policy lists by info tag
    question: Can I delete threat grid API key policy lists tagged with a certain info tag?
  - id: createPolicyList_ConfigurationPolicyThreatGridApiKeyList_3004
    intent: Create a threat grid API key policy list
    question: How do I add a new threat grid API key policy list?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyThreatGridApiKeyList_3903
    intent: Find threat grid API key policy lists by info tag
    question: Which threat grid API key policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyThreatGridApiKeyList_3804
    intent: Preview a threat grid API key policy list
    question: Can I preview a threat grid API key policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyThreatGridApiKeyList_4303
    intent: Preview a threat grid API key policy list entry
    question: Can I preview one threat grid API key policy list entry by ID?
  - id: editPolicyList_ConfigurationPolicyThreatGridApiKeyList_3503
    intent: Edit a threat grid API key policy list
    question: How do I change an existing threat grid API key policy list?
  - id: deletePolicyList_ConfigurationPolicyThreatGridApiKeyList_3506
    intent: Delete a threat grid API key policy list
    question: How do I remove a threat grid API key policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-threat-grid-api-key-list-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy TLOC List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy tloc list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy TLOC List Builder API
  phrasing_intents:
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyTlocListBuilder_2606
    intent: Delete policy TLOC lists by info tag
    question: Can I remove all policy TLOC lists tagged with a given info tag?
  - id: getPolicyLists_ConfigurationPolicyTlocListBuilder_2603
    intent: List policy TLOC lists
    question: Which TLOC lists are configured for policy lists?
  - id: createPolicyList_ConfigurationPolicyTlocListBuilder_2604
    intent: Create a policy TLOC list
    question: How do I create a TLOC list for a policy?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyTlocListBuilder_3503
    intent: Find policy TLOC lists by info tag
    question: Which policy TLOC lists carry a particular info tag?
  - id: previewPolicyList_ConfigurationPolicyTlocListBuilder_3404
    intent: Preview a policy TLOC list
    question: Can I preview a policy TLOC list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyTlocListBuilder_3903
    intent: Preview one policy TLOC list entry
    question: Can I see the details of a single TLOC list entry?
  - id: getListsById_ConfigurationPolicyTlocListBuilder_3103
    intent: Get a policy TLOC list
    question: How do I read one policy TLOC list by id?
  - id: editPolicyList_ConfigurationPolicyTlocListBuilder_3103
    intent: Edit a policy TLOC list
    question: How do I change an existing policy TLOC list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-tloc-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy TranslationProfile List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy translationprofile list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy TranslationProfile List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyTranslationprofileListBuilder_4003
    intent: List translation profile policy lists
    question: Which translation profile policy lists are available?
  - id: createPolicyList_ConfigurationPolicyTranslationprofileListBuilder_4004
    intent: Create a translation profile policy list
    question: How do I create a new policy list for translation profiles?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyTranslationprofileListBuilder_4006
    intent: Delete translation profile policy lists by info tag
    question: Can I delete all translation profile policy lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyTranslationprofileListBuilder_4903
    intent: Find translation profile policy lists by info tag
    question: Which translation profile policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyTranslationprofileListBuilder_4804
    intent: Preview a translation profile policy list
    question: Can I preview a translation profile policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyTranslationprofileListBuilder_5303
    intent: Preview one translation profile policy list entry
    question: Can I preview a single policy list entry for translation profiles by its id?
  - id: getListsById_ConfigurationPolicyTranslationprofileListBuilder_4503
    intent: Get a translation profile policy list entry
    question: What are the details of one translation profile policy list entry?
  - id: editPolicyList_ConfigurationPolicyTranslationprofileListBuilder_4503
    intent: Edit a translation profile policy list entry
    question: How do I change an existing policy list entry for translation profiles?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-translationprofile-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy TranslationRules List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy translationrules list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy TranslationRules List Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicyTranslationrulesListBuilder_3804
    intent: Create a policy translation rule list
    question: How do I add a new policy translation rule list?
  - id: getPolicyLists_ConfigurationPolicyTranslationrulesListBuilder_3803
    intent: List policy translation rule lists
    question: What translation rule lists are configured for policy lists?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyTranslationrulesListBuilder_3806
    intent: Delete policy translation rule lists by info tag
    question: Can I delete policy translation rule lists that carry a particular info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyTranslationrulesListBuilder_4703
    intent: Find policy translation rule lists by info tag
    question: Which policy translation rule lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyTranslationrulesListBuilder_4604
    intent: Preview a policy translation rule list
    question: Can I preview a policy translation rule list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyTranslationrulesListBuilder_5103
    intent: Preview one policy translation rule list entry
    question: Can I preview a single policy translation rule list entry by id?
  - id: deletePolicyList_ConfigurationPolicyTranslationrulesListBuilder_4306
    intent: Delete a policy translation rule list
    question: Can I delete a policy translation rule list?
  - id: editPolicyList_ConfigurationPolicyTranslationrulesListBuilder_4303
    intent: Edit a policy translation rule list
    question: Can I edit an existing policy translation rule list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-translationrules-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Trunk Group List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy trunk group list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Trunk Group List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyTrunkGroupListBuilder_3203
    intent: List trunk group policy lists
    question: Which trunk group policy lists are configured?
  - id: createPolicyList_ConfigurationPolicyTrunkGroupListBuilder_3204
    intent: Create a trunk group policy list
    question: How do I create a trunk group policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyTrunkGroupListBuilder_3206
    intent: Delete trunk group policy lists by info tag
    question: How do I delete trunk group policy lists tagged with a specific info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyTrunkGroupListBuilder_4103
    intent: List trunk group policy lists by info tag
    question: Which trunk group policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyTrunkGroupListBuilder_4004
    intent: Preview a trunk group policy list
    question: How do I preview a trunk group policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyTrunkGroupListBuilder_4503
    intent: Preview one trunk group policy list entry
    question: How do I preview a single trunk group policy list entry?
  - id: getListsById_ConfigurationPolicyTrunkGroupListBuilder_3703
    intent: Get a trunk group policy list
    question: How do I fetch a trunk group policy list by id?
  - id: deletePolicyList_ConfigurationPolicyTrunkGroupListBuilder_3706
    intent: Delete a trunk group policy list
    question: How do I delete a trunk group policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-trunk-group-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Umbrella Data List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy umbrella data list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Umbrella Data List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyUmbrellaDataListBuilder_3403
    intent: List umbrella data policy lists
    question: Which umbrella data policy lists are configured?
  - id: createPolicyList_ConfigurationPolicyUmbrellaDataListBuilder_3404
    intent: Create an umbrella data policy list
    question: How do I create a new umbrella data policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyUmbrellaDataListBuilder_3406
    intent: Delete umbrella data policy lists by info tag
    question: Can I remove umbrella data policy lists tagged with a specific info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyUmbrellaDataListBuilder_4303
    intent: List umbrella data policy lists by info tag
    question: Which umbrella data policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyUmbrellaDataListBuilder_4204
    intent: Preview an umbrella data policy list
    question: Can I preview a new umbrella data policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyUmbrellaDataListBuilder_4703
    intent: Preview one umbrella data policy list entry
    question: Can I preview a single umbrella data policy list entry by its id?
  - id: getListsById_ConfigurationPolicyUmbrellaDataListBuilder_3903
    intent: Get one umbrella data policy list
    question: Can I fetch a single umbrella data policy list by id?
  - id: editPolicyList_ConfigurationPolicyUmbrellaDataListBuilder_3903
    intent: Edit an umbrella data policy list
    question: How do I change the entries in an umbrella data policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-umbrella-data-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy URL BlackList Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy url blacklist builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy URL BlackList Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyUrlBlacklistBuilder_3403
    intent: List URL blacklist policy lists
    question: Which URL blacklist policy lists are configured?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyUrlBlacklistBuilder_3406
    intent: Delete URL blacklist policy lists by info tag
    question: Can I remove URL blacklist policy lists that share an info tag?
  - id: createPolicyList_ConfigurationPolicyUrlBlacklistBuilder_3404
    intent: Create a URL blacklist policy list
    question: How do I create a new policy list for blacklisting URLs?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyUrlBlacklistBuilder_4303
    intent: List URL blacklists tagged with an info tag
    question: Which URL blacklists carry a particular info tag?
  - id: previewPolicyList_ConfigurationPolicyUrlBlacklistBuilder_4204
    intent: Preview a URL blacklist policy list
    question: How will a URL blacklist list render before I commit it?
  - id: previewPolicyListById_ConfigurationPolicyUrlBlacklistBuilder_4703
    intent: Preview a URL blacklist policy list entry
    question: What does one URL blacklisted entry look like rendered?
  - id: editPolicyList_ConfigurationPolicyUrlBlacklistBuilder_3903
    intent: Edit a URL blacklist policy list
    question: Can I replace the entries in a URL blacklist list?
  - id: getListsById_ConfigurationPolicyUrlBlacklistBuilder_3903
    intent: Retrieve a URL blacklist policy list by id
    question: Can I fetch the saved contents of one URL blacklist policy list when I know its id?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-url-blacklist-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy URL Filtering Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy url filtering definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy URL Filtering Definition Builder API
  phrasing_intents:
  - id: createPolicyDefinition_ConfigurationPolicyUrlFilteringDefinitionBuilder_4004
    intent: Create a URL filtering policy definition
    question: How do I create a new URL filtering policy definition?
  - id: getDefinitions_ConfigurationPolicyUrlFilteringDefinitionBuilder_4003
    intent: List URL filtering policy definitions
    question: Which URL filtering policy definitions are configured?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyUrlFilteringDefinitionBuilder_4503
    intent: Create or edit URL filtering definitions in bulk
    question: Can I create several URL filtering policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyUrlFilteringDefinitionBuilder_5403
    intent: Edit several URL filtering policy definitions
    question: Can I edit multiple URL filtering policy definitions at once?
  - id: previewPolicyDefinition_ConfigurationPolicyUrlFilteringDefinitionBuilder_4804
    intent: Preview a URL filtering policy definition
    question: Can I preview a URL filtering policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyUrlFilteringDefinitionBuilder_5303
    intent: Preview a URL filtering policy definition
    question: Can I preview a URL filtering policy definition before pushing it to devices?
  - id: getPolicyDefinition_ConfigurationPolicyUrlFilteringDefinitionBuilder_4503
    intent: Get a URL filtering policy definition
    question: Where can I fetch the definition of a URL filtering policy?
  - id: editPolicyDefinition_ConfigurationPolicyUrlFilteringDefinitionBuilder_4503
    intent: Edit a URL filtering policy definition
    question: Can I edit an existing URL filtering policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-url-filtering-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy URL WhiteList Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy url whitelist builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy URL WhiteList Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicyUrlWhitelistBuilder_3404
    intent: Create a URL whitelist policy list
    question: How do I create a new URL whitelist policy list?
  - id: getPolicyLists_ConfigurationPolicyUrlWhitelistBuilder_3403
    intent: List URL whitelist policy lists
    question: Which URL whitelist policy lists are configured?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyUrlWhitelistBuilder_3406
    intent: Delete URL whitelist policy lists by info tag
    question: Can I delete URL whitelist policy lists that share an info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyUrlWhitelistBuilder_4303
    intent: List URL whitelist policy lists by info tag
    question: Which URL whitelist policy lists have a given info tag?
  - id: previewPolicyList_ConfigurationPolicyUrlWhitelistBuilder_4204
    intent: Preview a URL whitelist policy list
    question: Can I preview a URL whitelist policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyUrlWhitelistBuilder_4703
    intent: Preview one URL whitelist policy list entry
    question: How do I see the details of a single URL whitelist policy list entry?
  - id: editPolicyList_ConfigurationPolicyUrlWhitelistBuilder_3903
    intent: Edit a URL whitelist policy list
    question: How do I add or remove hosts from a URL whitelist policy list?
  - id: deletePolicyList_ConfigurationPolicyUrlWhitelistBuilder_3906
    intent: Delete a URL whitelist policy list
    question: Can I delete a URL whitelist policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-url-whitelist-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy vEdge Assembler API from Cisco Catalyst SD-WAN — 2 operation(s) for configuration - policy vedge assembler.
  name: Cisco Catalyst SD-WAN Configuration - Policy vEdge Assembler API
  phrasing_intents:
  - id: preview_ConfigurationPolicyVedgeAssembler_3104
    intent: Preview vEdge policy assembly
    question: Can I preview how a vEdge policy assembles before applying it?
  - id: previewById_ConfigurationPolicyVedgeAssembler_3603
    intent: Preview a vEdge policy assembly by ID
    question: Can I preview a vEdge policy assembly by its policy ID?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-configuration-policy-vedge-assembler-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy vEdge Route Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy vedge route definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy vEdge Route Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyVedgeRouteDefinitionBuilder_3803
    intent: List vEdge route policy definitions
    question: Which vEdge route policy definitions exist in my template policy?
  - id: createPolicyDefinition_ConfigurationPolicyVedgeRouteDefinitionBuilder_3804
    intent: Create a vEdge route policy definition
    question: How do I create a new vEdge route policy definition?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyVedgeRouteDefinitionBuilder_4303
    intent: Save vEdge route policy definitions in bulk
    question: Can I create or edit many vEdge route policy definitions in one request?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyVedgeRouteDefinitionBuilder_5203
    intent: Edit several vEdge route policy definitions
    question: Can I edit several vEdge route policy definitions together?
  - id: previewPolicyDefinition_ConfigurationPolicyVedgeRouteDefinitionBuilder_4604
    intent: Preview a vEdge route policy definition
    question: Can I preview a vEdge route policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyVedgeRouteDefinitionBuilder_5103
    intent: Preview a vEdge route policy definition by ID
    question: Can I preview a vEdge route policy definition using its ID?
  - id: getPolicyDefinition_ConfigurationPolicyVedgeRouteDefinitionBuilder_4303
    intent: Get a vEdge route policy definition
    question: How do I read one vEdge route policy definition?
  - id: editPolicyDefinition_ConfigurationPolicyVedgeRouteDefinitionBuilder_4303
    intent: Edit a vEdge route policy definition
    question: How do I edit an existing vEdge route policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-vedge-route-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Voice Assembler API from Cisco Catalyst SD-WAN — 2 operation(s) for configuration - policy voice assembler.
  name: Cisco Catalyst SD-WAN Configuration - Policy Voice Assembler API
  phrasing_intents:
  - id: preview_ConfigurationPolicyVoiceAssembler_3104
    intent: Preview a voice policy assembly
    question: Can I preview a voice policy before applying it?
  - id: previewById_ConfigurationPolicyVoiceAssembler_3603
    intent: Preview a feature policy assembly
    question: Can I preview a feature policy by its ID?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-configuration-policy-voice-assembler-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy VPN List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy vpn list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy VPN List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPolicyVpnListBuilder_2503
    intent: List VPN policy lists
    question: Which VPN policy lists are defined for my templates?
  - id: createPolicyList_ConfigurationPolicyVpnListBuilder_2504
    intent: Create a VPN policy list
    question: How do I create a new VPN policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyVpnListBuilder_2506
    intent: Delete VPN policy lists by info tag
    question: Can I delete all VPN policy lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyVpnListBuilder_3403
    intent: Find VPN policy lists tagged with an info tag
    question: Which VPN policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyVpnListBuilder_3304
    intent: Preview a VPN policy list
    question: Can I preview a VPN policy list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyVpnListBuilder_3803
    intent: Preview a VPN policy list entry
    question: Can I see what one entry in a VPN policy list would look like?
  - id: getListsById_ConfigurationPolicyVpnListBuilder_3003
    intent: Get a VPN policy list
    question: How do I read one VPN policy list by id?
  - id: editPolicyList_ConfigurationPolicyVpnListBuilder_3003
    intent: Edit a VPN policy list
    question: How do I change an existing VPN policy list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-vpn-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy VPN Membership Group Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy vpn membership group definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy VPN Membership Group Definition Builder API
  phrasing_intents:
  - id: createPolicyDefinition_ConfigurationPolicyVpnMembershipGroupDefinitionBuilder_4604
    intent: Create a VPN membership group policy definition
    question: How do I create a new policy definition for VPN membership groups?
  - id: getDefinitions_ConfigurationPolicyVpnMembershipGroupDefinitionBuilder_4603
    intent: List VPN membership group policy definitions
    question: Which VPN membership group policy definitions are available?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyVpnMembershipGroupDefinitionBuilder_5103
    intent: Save VPN membership group definitions in bulk
    question: Can I create or edit several VPN membership group definitions in one call?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyVpnMembershipGroupDefinitionBuilder_6003
    intent: Edit several VPN membership group policy definitions
    question: Can I edit several membership group policy definitions at once?
  - id: previewPolicyDefinition_ConfigurationPolicyVpnMembershipGroupDefinitionBuilder_5404
    intent: Preview a VPN membership group policy definition
    question: Can I preview a membership group policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyVpnMembershipGroupDefinitionBuilder_5903
    intent: Preview a VPN membership group policy definition
    question: Can I preview a membership group policy definition by its ID?
  - id: deletePolicyDefinition_ConfigurationPolicyVpnMembershipGroupDefinitionBuilder_5106
    intent: Delete a VPN membership group policy definition
    question: How do I delete a membership group policy definition?
  - id: getPolicyDefinition_ConfigurationPolicyVpnMembershipGroupDefinitionBuilder_5103
    intent: Get a VPN membership group policy definition
    question: What does one VPN membership group policy definition contain?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-vpn-membership-group-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy VPN-Qos Map Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy vpn-qos map definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy VPN-Qos Map Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyVpnQosMapDefinitionBuilder_3703
    intent: List VPN QoS map policy definitions
    question: Which QoS map policy definitions are available for VPNs?
  - id: createPolicyDefinition_ConfigurationPolicyVpnQosMapDefinitionBuilder_3704
    intent: Create a VPN QoS map policy definition
    question: How do I create a new QoS map policy definition for a VPN?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyVpnQosMapDefinitionBuilder_4203
    intent: Create or edit QoS map policy definitions in bulk
    question: Can I create or edit several QoS map policy definitions at once?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyVpnQosMapDefinitionBuilder_5103
    intent: Edit several QoS map policy definitions at once
    question: Can I edit more than one QoS map policy definition in a single request?
  - id: previewPolicyDefinition_ConfigurationPolicyVpnQosMapDefinitionBuilder_4504
    intent: Preview a QoS map policy definition
    question: What would a new QoS map policy definition look like before I save it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyVpnQosMapDefinitionBuilder_5003
    intent: Preview a VPN QoS mapping policy
    question: Can I see what a VPN QoS policy will look like before applying it?
  - id: getPolicyDefinition_ConfigurationPolicyVpnQosMapDefinitionBuilder_4203
    intent: Get a VPN QoS mapping policy
    question: Where can I read back a single VPN QoS policy definition?
  - id: deletePolicyDefinition_ConfigurationPolicyVpnQosMapDefinitionBuilder_4206
    intent: Delete a QoS map policy definition
    question: How do I delete a QoS map policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-vpn-qos-map-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy vSmart Assembler API from Cisco Catalyst SD-WAN — 2 operation(s) for configuration - policy vsmart assembler.
  name: Cisco Catalyst SD-WAN Configuration - Policy vSmart Assembler API
  phrasing_intents:
  - id: preview_ConfigurationPolicyVsmartAssembler_3204
    intent: Preview vSmart policy assembly
    question: Can I preview a vSmart policy assembly before applying it?
  - id: previewById_ConfigurationPolicyVsmartAssembler_3703
    intent: Preview a vSmart policy assembly
    question: How do I preview the vSmart policy assembly before applying it?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-configuration-policy-vsmart-assembler-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Zone Based Firewall Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - policy zone based firewall definition builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Zone Based Firewall Definition Builder API
  phrasing_intents:
  - id: getDefinitions_ConfigurationPolicyZoneBasedFirewallDefinitionBuilder_3903
    intent: List zone-based firewall policy definitions
    question: What zone-based firewall policy definitions are available to build templates from?
  - id: createPolicyDefinition_ConfigurationPolicyZoneBasedFirewallDefinitionBuilder_3904
    intent: Create a zone-based firewall policy definition
    question: How do I create a new firewall policy definition for zone-based firewall templates?
  - id: savePolicyDefinitionInBulk_ConfigurationPolicyZoneBasedFirewallDefinitionBuilder_4403
    intent: Save firewall policy definitions in bulk
    question: Can I create or edit several firewall policy definitions in one request?
  - id: editMultiplePolicyDefinition_ConfigurationPolicyZoneBasedFirewallDefinitionBuilder_5303
    intent: Edit several firewall policy definitions at once
    question: Can I edit multiple firewall policy definitions in one call?
  - id: previewPolicyDefinition_ConfigurationPolicyZoneBasedFirewallDefinitionBuilder_4704
    intent: Preview a firewall policy definition
    question: Can I preview a firewall policy definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationPolicyZoneBasedFirewallDefinitionBuilder_5203
    intent: Preview a zone-based firewall policy
    question: Can I see what a zone-based firewall policy would look like before using it?
  - id: deletePolicyDefinition_ConfigurationPolicyZoneBasedFirewallDefinitionBuilder_4406
    intent: Delete a firewall policy definition
    question: How do I delete a zone-based firewall policy definition?
  - id: editPolicyDefinition_ConfigurationPolicyZoneBasedFirewallDefinitionBuilder_4403
    intent: Edit a firewall policy definition
    question: How do I change an existing zone-based firewall policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-zone-based-firewall-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Policy Zone List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - policy zone list builder.
  name: Cisco Catalyst SD-WAN Configuration - Policy Zone List Builder API
  phrasing_intents:
  - id: createPolicyList_ConfigurationPolicyZoneListBuilder_2604
    intent: Create a zone policy list
    question: How do I add a new zone list to a policy template?
  - id: getPolicyLists_ConfigurationPolicyZoneListBuilder_2603
    intent: List zone policy lists
    question: Which zone policy lists are defined in my template policy?
  - id: deletePolicyListsWithInfoTag_ConfigurationPolicyZoneListBuilder_2606
    intent: Delete zone lists by info tag
    question: Can I remove all zone lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPolicyZoneListBuilder_3503
    intent: List zone lists by info tag
    question: Which zone lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPolicyZoneListBuilder_3404
    intent: Preview a zone list
    question: Can I preview a zone list before saving it?
  - id: previewPolicyListById_ConfigurationPolicyZoneListBuilder_3903
    intent: Preview a zone list entry
    question: Can I see one zone list entry before saving it?
  - id: getListsById_ConfigurationPolicyZoneListBuilder_3103
    intent: Get a zone list
    question: How do I view one zone list by its ID?
  - id: deletePolicyList_ConfigurationPolicyZoneListBuilder_3106
    intent: Delete a zone list
    question: How do I remove a zone list?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-policy-zone-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Preferred Color Group List Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - preferred color group list builder.
  name: Cisco Catalyst SD-WAN Configuration - Preferred Color Group List Builder API
  phrasing_intents:
  - id: getPolicyLists_ConfigurationPreferredColorGroupListBuilder_4103
    intent: List preferred color group policy lists
    question: Which preferred color groups are defined for policy lists?
  - id: createPolicyList_ConfigurationPreferredColorGroupListBuilder_4104
    intent: Create a preferred color group policy list
    question: How do I add a new preferred color group to a policy list?
  - id: deletePolicyListsWithInfoTag_ConfigurationPreferredColorGroupListBuilder_4106
    intent: Delete preferred color group policy lists by info tag
    question: Can I remove all preferred color group policy lists tagged with a certain info tag?
  - id: getPolicyListsWithInfoTag_ConfigurationPreferredColorGroupListBuilder_5003
    intent: Get preferred color group policy lists by info tag
    question: Which preferred color group policy lists carry a given info tag?
  - id: previewPolicyList_ConfigurationPreferredColorGroupListBuilder_4904
    intent: Preview a preferred color group policy list
    question: Can I preview a preferred color group policy list before saving it?
  - id: previewPolicyListById_ConfigurationPreferredColorGroupListBuilder_5403
    intent: Preview a preferred color group policy list entry
    question: Can I preview one entry of a preferred color group policy list?
  - id: editPolicyList_ConfigurationPreferredColorGroupListBuilder_4603
    intent: Edit a preferred color group policy list
    question: Can I change the entries in a preferred color group policy list?
  - id: getListsById_ConfigurationPreferredColorGroupListBuilder_4603
    intent: Get a preferred color group policy list
    question: How do I fetch one preferred color group policy list by its ID?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-preferred-color-group-list-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Quick Connect API from Cisco Catalyst SD-WAN — 1 operation(s) for configuration - quick connect.
  name: Cisco Catalyst SD-WAN Configuration - Quick Connect API
  phrasing_intents:
  - id: submitDay0Config
    intent: Bootstrap day0 devices with a quick connect config
    question: How do I push a bootstrap config onto a day0 device with Quick Connect?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-configuration-quick-connect-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Rule Set Definition API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - rule set definition.
  name: Cisco Catalyst SD-WAN Configuration - Rule Set Definition API
  phrasing_intents:
  - id: getDefinitions_ConfigurationRuleSetDefinition_3503
    intent: List policy rule set definitions
    question: Which policy rule sets are defined in my template policy?
  - id: createPolicyDefinition_ConfigurationRuleSetDefinition_3504
    intent: Create a policy rule set definition
    question: How do I add a new rule set definition to a policy template?
  - id: savePolicyDefinitionInBulk_ConfigurationRuleSetDefinition_4003
    intent: Create or edit policy rule sets in bulk
    question: Can I create or edit several policy rule sets at once?
  - id: editMultiplePolicyDefinition_ConfigurationRuleSetDefinition_4903
    intent: Edit several policy rule sets at once
    question: Can I edit multiple policy rule sets in a single call?
  - id: previewPolicyDefinition_ConfigurationRuleSetDefinition_4304
    intent: Preview a policy rule set definition
    question: Can I preview a policy rule set definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationRuleSetDefinition_4803
    intent: Preview a saved rule set definition by ID
    question: What will an existing rule set definition look like when previewed by its policy ID?
  - id: deletePolicyDefinition_ConfigurationRuleSetDefinition_4006
    intent: Delete a policy rule set definition
    question: How do I delete a policy rule set definition?
  - id: getPolicyDefinition_ConfigurationRuleSetDefinition_4003
    intent: Get a policy rule set definition
    question: How do I read one policy rule set definition by ID?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-rule-set-definition-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Secure Internet Gateway API from Cisco Catalyst SD-WAN — 4 operation(s) for configuration - secure internet gateway.
  name: Cisco Catalyst SD-WAN Configuration - Secure Internet Gateway API
  phrasing_intents:
  - id: getSigDynamicDataCenterList
    intent: List dynamic data centers for a tunnel type
    question: Which dynamic data centers are available for a given provider type and tunnel type?
  - id: getSigDataCenterList
    intent: List data centers for a provider and device type
    question: What data centers are available for Zscaler or Umbrella on a vEdge device?
  - id: getSigGlobalCredentials
    intent: Get global credentials for a feature template
    question: What global credentials are configured for a feature template type?
  - id: getChildOrgs
    intent: List child organization IDs for Umbrella
    question: Which child organization IDs exist under an Umbrella management organization?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-configuration-secure-internet-gateway-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Secure Internet Gateway Tunnels API from Cisco Catalyst SD-WAN — 1 operation(s) for configuration - secure internet gateway tunnels.
  name: Cisco Catalyst SD-WAN Configuration - Secure Internet Gateway Tunnels API
  phrasing_intents:
  - id: getSigTunnelList_ConfigurationSecureInternetGatewayTunnels_2803
    intent: List secure internet gateway tunnels
    question: Which secure internet gateway tunnels are configured on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-configuration-secure-internet-gateway-tunnels-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Security Group Definition API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - security group definition.
  name: Cisco Catalyst SD-WAN Configuration - Security Group Definition API
  phrasing_intents:
  - id: createPolicyDefinition_ConfigurationSecurityGroupDefinition_4104
    intent: Create a security group policy definition
    question: How do I create a new security group policy definition?
  - id: getDefinitions_ConfigurationSecurityGroupDefinition_4103
    intent: List security group policy definitions
    question: Which security group policy definitions are configured?
  - id: savePolicyDefinitionInBulk_ConfigurationSecurityGroupDefinition_4603
    intent: Create or edit security group definitions in bulk
    question: Can I create many security group definitions in one request?
  - id: editMultiplePolicyDefinition_ConfigurationSecurityGroupDefinition_5503
    intent: Edit several security group definitions at once
    question: Can I edit multiple security group definitions in one call?
  - id: previewPolicyDefinition_ConfigurationSecurityGroupDefinition_4904
    intent: Preview a security group definition
    question: Can I preview a security group definition before saving it?
  - id: previewPolicyDefinitionById_ConfigurationSecurityGroupDefinition_5403
    intent: Preview a security group definition by ID
    question: Can I preview one security group definition by its ID?
  - id: editPolicyDefinition_ConfigurationSecurityGroupDefinition_4603
    intent: Edit a security group definition
    question: How do I edit an existing security group policy definition?
  - id: getPolicyDefinition_ConfigurationSecurityGroupDefinition_4603
    intent: Get a security group definition
    question: How do I read one security group policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-security-group-definition-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Security Template Policy API from Cisco Catalyst SD-WAN — 8 operation(s) for configuration - security template policy.
  name: Cisco Catalyst SD-WAN Configuration - Security Template Policy API
  phrasing_intents:
  - id: generateSecurityTemplateList
    intent: List security templates
    question: Which security templates are available for my SD-WAN devices?
  - id: createSecurityTemplate
    intent: Create a security template
    question: How do I create a new security template for my devices?
  - id: getSecurityTemplate
    intent: Get a security template
    question: What does a specific security template contain?
  - id: getSecurityPolicyDeviceList_ConfigurationSecurityTemplatePolicy_3303
    intent: List devices using a security template
    question: Which devices are using a particular security template?
  - id: getDeviceListById
    intent: List devices for a security template
    question: Which devices are assigned to a given security template?
  - id: editTemplateWithLenientLock
    intent: Edit a security template in staging
    question: How do I edit a security template without a strict lock?
  - id: generateSecurityPolicySummary
    intent: Summarize security templates
    question: Can I get a summary of all security templates?
  - id: getSecurityTemplatesForDevice
    intent: List security templates for a device model
    question: Which security templates apply to a given device model?
  phrasing_ops: 10
  slug: cisco-catalyst-sdwan-configuration-security-template-policy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Segments API from Cisco Catalyst SD-WAN — 2 operation(s) for configuration - segments.
  name: Cisco Catalyst SD-WAN Configuration - Segments API
  phrasing_intents:
  - id: getSegments
    intent: List network segments
    question: Which network segments are configured on my SD-WAN?
  - id: createSegment
    intent: Create a network segment
    question: How do I create a new network segment?
  - id: deleteSegment
    intent: Delete a network segment
    question: How do I remove a segment from the SD-WAN?
  - id: getSegment
    intent: Get a network segment
    question: What are the details of one segment?
  - id: editSegment
    intent: Edit a network segment
    question: How do I change an existing segment's configuration?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-configuration-segments-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Settings API from Cisco Catalyst SD-WAN — 11 operation(s) for configuration - settings.
  name: Cisco Catalyst SD-WAN Configuration - Settings API
  phrasing_intents:
  - id: getBanner
    intent: Get the login banner text
    question: What text appears on the login screen for SD-WAN Manager?
  - id: getSessionTimout
    intent: Get the client session timeout
    question: How long does a user stay logged in before timing out?
  - id: createAnalyticsDataFile
    intent: Create an analytics data file
    question: Can I generate a file of analytics data for export?
  - id: getCertConfiguration
    intent: Get a certificate configuration value
    question: What is the current certificate configuration for a given type?
  - id: editCertConfiguration
    intent: Update a certificate configuration
    question: Can I change an existing certificate configuration value?
  - id: newCertConfiguration
    intent: Add a new certificate configuration
    question: Can I add a new certificate configuration for a type?
  - id: getCloudxConfiguration
    intent: Get the CloudX configuration
    question: What is the current CloudX configuration value?
  - id: editCloudxConfiguration
    intent: Update the CloudX configuration
    question: Can I change the CloudX configuration setting?
  phrasing_ops: 21
  slug: cisco-catalyst-sdwan-configuration-settings-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Software Actions API from Cisco Catalyst SD-WAN — 12 operation(s) for configuration - software actions.
  name: Cisco Catalyst SD-WAN Configuration - Software Actions API
  phrasing_intents:
  - id: getRemoteServerList
    intent: List remote servers
    question: Which remote servers are configured for software downloads?
  - id: addRemoteServer
    intent: Add a remote server
    question: How do I add a new remote server for software images?
  - id: getRemoteServerById
    intent: Get a remote server
    question: What are the details of one remote server?
  - id: deleteRemoteServer
    intent: Delete a remote server
    question: How do I remove a remote server from the device?
  - id: updateRemoteServer
    intent: Update a remote server
    question: How do I change an existing remote server?
  - id: findSoftwareImages
    intent: List software images
    question: Which software images are available?
  - id: createImageURL
    intent: Create a software image URL
    question: How do I create a URL for a software image?
  - id: getImageProperties
    intent: Get software image properties
    question: What properties does a software image have?
  phrasing_ops: 18
  slug: cisco-catalyst-sdwan-configuration-software-actions-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - SSL Decryption Policy Definition Builder API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - ssl decryption policy definition builder.
  name: Cisco Catalyst SD-WAN Configuration - SSL Decryption Policy Definition Builder API
  phrasing_intents:
  - id: createPolicyDefinition_ConfigurationSslDecryptionPolicyDefinitionBuilder_4104
    intent: Create an SSL decryption policy definition
    question: How do I define a new SSL decryption policy for my SD-WAN template?
  - id: getDefinitions_ConfigurationSslDecryptionPolicyDefinitionBuilder_4103
    intent: List SSL decryption policy definitions
    question: Which SSL decryption policies are defined in my SD-WAN template?
  - id: savePolicyDefinitionInBulk_ConfigurationSslDecryptionPolicyDefinitionBuilder_4603
    intent: Save SSL decryption policy definitions in bulk
    question: Can I create or edit several SSL decryption policies at once?
  - id: editMultiplePolicyDefinition_ConfigurationSslDecryptionPolicyDefinitionBuilder_5503
    intent: Edit several SSL decryption policies at once
    question: Can I edit multiple SSL decryption policies in one request?
  - id: previewPolicyDefinition_ConfigurationSslDecryptionPolicyDefinitionBuilder_4904
    intent: Preview an SSL decryption policy definition
    question: Can I preview an SSL decryption policy before saving it?
  - id: previewPolicyDefinitionById_ConfigurationSslDecryptionPolicyDefinitionBuilder_5403
    intent: Preview an SSL decryption policy by ID
    question: Can I preview a saved SSL decryption policy by its ID?
  - id: getPolicyDefinition_ConfigurationSslDecryptionPolicyDefinitionBuilder_4603
    intent: Get an SSL decryption policy definition
    question: How do I read one SSL decryption policy definition?
  - id: editPolicyDefinition_ConfigurationSslDecryptionPolicyDefinitionBuilder_4603
    intent: Edit an SSL decryption policy definition
    question: How do I change an existing SSL decryption policy definition?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-ssl-decryption-policy-definition-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - SSL Decryption UTD Profile Definition API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - ssl decryption utd profile definition.
  name: Cisco Catalyst SD-WAN Configuration - SSL Decryption UTD Profile Definition API
  phrasing_intents:
  - id: getDefinitions_ConfigurationSslDecryptionUtdProfileDefinition_4103
    intent: List SSL decryption UTD profiles
    question: Which SSL decryption UTD profiles are defined?
  - id: createPolicyDefinition_ConfigurationSslDecryptionUtdProfileDefinition_4104
    intent: Create an SSL decryption UTD profile
    question: How do I create a new URL filtering decryption profile?
  - id: savePolicyDefinitionInBulk_ConfigurationSslDecryptionUtdProfileDefinition_4603
    intent: Save SSL decryption UTD profiles in bulk
    question: Can I create or edit several SSL decryption UTD profiles at once?
  - id: editMultiplePolicyDefinition_ConfigurationSslDecryptionUtdProfileDefinition_5503
    intent: Edit several SSL decryption UTD profiles
    question: Can I edit multiple URL filtering decryption profiles together?
  - id: previewPolicyDefinition_ConfigurationSslDecryptionUtdProfileDefinition_4904
    intent: Preview an SSL decryption UTD profile
    question: Can I preview a URL filtering decryption profile before saving it?
  - id: previewPolicyDefinitionById_ConfigurationSslDecryptionUtdProfileDefinition_5403
    intent: Preview an SSL UTD profile policy
    question: Can I see how an SSL decryption UTD profile policy would render before saving?
  - id: getPolicyDefinition_ConfigurationSslDecryptionUtdProfileDefinition_4603
    intent: Get an SSL UTD profile policy
    question: How do I fetch the full configuration of an SSL decryption UTD profile policy?
  - id: editPolicyDefinition_ConfigurationSslDecryptionUtdProfileDefinition_4603
    intent: Edit an SSL UTD profile policy
    question: Can I change an existing SSL decryption UTD profile policy?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-ssl-decryption-utd-profile-definition-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Template Configuration API from Cisco Catalyst SD-WAN — 9 operation(s) for configuration - template configuration.
  name: Cisco Catalyst SD-WAN Configuration - Template Configuration API
  phrasing_intents:
  - id: uploadConfig
    intent: Upload a device configuration template
    question: How do I upload a configuration template for a device?
  - id: getAttachedConfig
    intent: Get the config template attached to a device
    question: Which config template is attached to a device?
  - id: generateCLIModeDevices
    intent: List devices that can be pushed to CLI mode
    question: Which devices can be pushed to CLI mode?
  - id: updateDeviceToCLIMode
    intent: Push devices to CLI mode
    question: How do I push devices to CLI mode?
  - id: generatevManageModeDevices
    intent: List devices that can be pushed to vManage mode
    question: Which devices can be pushed to vManage mode?
  - id: getDeviceDiff
    intent: Show the configuration diff for a device
    question: What changed in a device's configuration?
  - id: getCompatibleDevices
    intent: Find devices compatible with an old device
    question: Which devices are compatible with my old device?
  - id: rmaUpdate
    intent: Update a new device after an RMA
    question: How do I update a new device after a replacement?
  phrasing_ops: 10
  slug: cisco-catalyst-sdwan-configuration-template-configuration-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Template Lock API from Cisco Catalyst SD-WAN — 1 operation(s) for configuration - template lock.
  name: Cisco Catalyst SD-WAN Configuration - Template Lock API
  phrasing_intents:
  - id: removeLock
    intent: Release a template lock
    question: How do I release a template lock?
  - id: updateLeaseTime
    intent: Extend a template lock lease
    question: Can I extend the lease on a template lock?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-configuration-template-lock-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Template Master API from Cisco Catalyst SD-WAN — 11 operation(s) for configuration - template master.
  name: Cisco Catalyst SD-WAN Configuration - Template Master API
  phrasing_intents:
  - id: generateMasterTemplateList
    intent: List device templates for a feature
    question: Which device templates exist for a given feature?
  - id: createCLITemplate
    intent: Create a CLI template
    question: How do I create a new CLI template for device templates?
  - id: createMasterTemplate
    intent: Create a device template from feature templates
    question: How do I build a master device template from feature templates?
  - id: generateTemplateForMigration
    intent: List templates needing migration
    question: Which device templates need to be migrated?
  - id: migrateTemplates
    intent: Migrate device templates
    question: How do I migrate device templates to a new version?
  - id: migrationInfo
    intent: Get old-to-migrated template mappings
    question: What is the mapping between old and migrated templates?
  - id: getMasterTemplateDefinition
    intent: Get a device template's definition
    question: What does a specific device template contain?
  - id: changeTemplateResourceGroup_ConfigurationTemplateMaster_6404
    intent: Move a template to another resource group
    question: How do I move a device template to a different resource group?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-configuration-template-master-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - vEdge Template Policy API from Cisco Catalyst SD-WAN — 6 operation(s) for configuration - vedge template policy.
  name: Cisco Catalyst SD-WAN Configuration - vEdge Template Policy API
  phrasing_intents:
  - id: createVEdgeTemplate
    intent: Create a vEdge policy template
    question: How do I create a new vEdge policy template?
  - id: generatePolicyTemplateList
    intent: List vEdge policy templates
    question: Which vEdge policy templates are available?
  - id: getVEdgeTemplate
    intent: Get a vEdge policy template
    question: How do I view the configuration of one vEdge policy template?
  - id: getVEdgePolicyDeviceList
    intent: List devices using vEdge policy templates
    question: Which devices are using vEdge policy templates?
  - id: getDeviceListByPolicy
    intent: List devices assigned to a vEdge policy
    question: Which devices are assigned to a particular vEdge policy?
  - id: editVEdgeTemplate
    intent: Edit a vEdge policy template
    question: How do I change the configuration of an existing vEdge policy template?
  - id: deleteVEdgeTemplate
    intent: Delete a vEdge policy template
    question: How do I delete a vEdge policy template?
  - id: changePolicyResourceGroup
    intent: Move a vEdge policy template to a resource group
    question: How do I move a vEdge policy template to a different resource group?
  phrasing_ops: 8
  slug: cisco-catalyst-sdwan-configuration-vedge-template-policy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Voice Template Policy API from Cisco Catalyst SD-WAN — 7 operation(s) for configuration - voice template policy.
  name: Cisco Catalyst SD-WAN Configuration - Voice Template Policy API
  phrasing_intents:
  - id: createVoiceTemplate
    intent: Create a voice template
    question: How do I create a new voice template for a device model?
  - id: generateVoiceTemplateList
    intent: List voice templates
    question: Which voice templates are available for SD-WAN devices?
  - id: getTemplateById
    intent: Get a voice template by ID
    question: What does a specific voice template contain?
  - id: getVoicePolicyDeviceList
    intent: List devices using voice templates
    question: Which devices are using voice policy templates?
  - id: getDeviceListByPolicyId
    intent: List devices for a voice template
    question: Which devices are assigned to a particular voice template?
  - id: generateVoicePolicySummary
    intent: Summarize voice templates by device model
    question: Which device models have voice templates mapped to them?
  - id: getVoiceTemplatesForDevice
    intent: List voice templates for a device model
    question: What voice templates apply to a specific device model?
  - id: editVoiceTemplate
    intent: Edit a voice template
    question: How do I change an existing voice template?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-configuration-voice-template-policy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - vSmart Template Policy API from Cisco Catalyst SD-WAN — 9 operation(s) for configuration - vsmart template policy.
  name: Cisco Catalyst SD-WAN Configuration - vSmart Template Policy API
  phrasing_intents:
  - id: generateVSmartPolicyTemplateList
    intent: List vSmart policy templates
    question: Which vSmart policy templates are available to apply?
  - id: createVSmartTemplate
    intent: Create a vSmart policy template
    question: How do I create a new vSmart policy template?
  - id: activatePolicyForCloudServices
    intent: Activate a vSmart policy for cloud services
    question: How do I activate a vSmart policy for cloud services?
  - id: activatePolicy
    intent: Activate a vSmart policy
    question: How do I activate a vSmart policy on a device?
  - id: editTemplateWithoutLockChecks
    intent: Edit a vSmart template without lock checks
    question: Can I edit a vSmart template without lock checks?
  - id: checkVSmartConnectivityStatus
    intent: Check vSmart connectivity status
    question: Is vSmart connectivity working?
  - id: deActivatePolicy
    intent: Deactivate a vSmart policy
    question: How do I deactivate a vSmart policy?
  - id: getTemplateByPolicyId
    intent: Get a vSmart policy template
    question: Which vSmart policy template defines a given policy ID?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-configuration-vsmart-template-policy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Data Collection Agent API from Cisco Catalyst SD-WAN — 21 operation(s) for data collection agent.
  name: Cisco Catalyst SD-WAN Data Collection Agent API
  phrasing_intents:
  - id: createStats
    intent: Update the vAnalytics collection time
    question: How do I refresh the vAnalytics collection time for the data collection agent?
  - id: getAllStatsDataDCA
    intent: Get all vAnalytics statistics settings
    question: What statistics settings does the data collection agent report?
  - id: getAccessToken
    intent: Get the data collection agent access token
    question: Where do I get the access token the data collection agent uses?
  - id: storeAccessToken
    intent: Set the data collection agent access token
    question: How do I store a new access token for the data collection agent?
  - id: generateAlarm
    intent: Generate a data collection agent alarm
    question: Can I trigger an alarm from the data collection agent?
  - id: getIdToken
    intent: Get the data collection agent ID token
    question: Where do I get the ID token the data collection agent uses?
  - id: storeIdToken
    intent: Store a data collection agent ID token
    question: How do I set the identity token for the data collection agent?
  - id: getTelemetrySettings
    intent: Get data collection agent telemetry settings
    question: What telemetry settings does the data collection agent have?
  phrasing_ops: 23
  slug: cisco-catalyst-sdwan-data-collection-agent-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Deployment Mode API from Cisco Catalyst SD-WAN — 7 operation(s) for deployment mode.
  name: Cisco Catalyst SD-WAN Deployment Mode API
  phrasing_intents:
  - id: requesDNSSecActions
    intent: Request DNSSEC actions
    question: What DNSSEC actions are available for FedRAMP?
  - id: configureDNSSec
    intent: Configure DNSSEC
    question: How do I enable DNSSEC on my FedRAMP network?
  - id: getDNSSecStatus
    intent: Get DNSSEC status
    question: Is DNSSEC currently enabled on my FedRAMP network?
  - id: configFedrampMode
    intent: Set FedRAMP deployment mode
    question: How do I set the network deployment mode to FedRAMP?
  - id: requestWazuhActions
    intent: Request Wazuh agent actions
    question: What Wazuh agent actions can I request?
  - id: configureWazuhClient
    intent: Configure the Wazuh agent
    question: How do I configure the Wazuh agent on my network?
  - id: getWazuhAgentStatus
    intent: Get Wazuh agent status
    question: Is the Wazuh agent running on my network?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-deployment-mode-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The developers API from Cisco Catalyst SD-WAN — 1 operation(s) for developers.
  name: Cisco Catalyst SD-WAN Developers API
  phrasing_intents:
  - id: getAutonomousSoftwareVersion
    intent: Get the autonomous software version of a device
    question: What version of autonomous software is running on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-developers-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Device - Messaging API from Cisco Catalyst SD-WAN — 1 operation(s) for device - messaging.
  name: Cisco Catalyst SD-WAN Device - Messaging API
  phrasing_intents:
  - id: createDeviceVmanageConnectionList
    intent: Create a device vManage connection list
    question: How do I create a list of devices connected to vManage?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-device-messaging-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Device - Network API from Cisco Catalyst SD-WAN — 4 operation(s) for device - network.
  name: Cisco Catalyst SD-WAN Device - Network API
  phrasing_intents:
  - id: getVmanageControlStatus
    intent: Get vManage control status
    question: Is vManage in control of my network?
  - id: getRebootCount
    intent: Get device reboot count
    question: How many times has a device rebooted?
  - id: getNetworkIssuesSummary
    intent: Summarize network issues
    question: What network issues are currently open?
  - id: getNetworkStatusSummary
    intent: Summarize network status
    question: Is my network up and healthy?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-device-network-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The File based RealTime Data Collection - Device notification - File generation status API from Cisco Catalyst SD-WAN — 1 operation(s) for file based realtime data collection - device notification - f
  name: Cisco Catalyst SD-WAN File based RealTime Data Collection - Device notification - File generation status API
  phrasing_intents:
  - id: handleFileGenerationStatusResponseFromDevice
    intent: Handle a file generation status from a device
    question: When a device finishes generating a file, how does vManage know?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-file-based-realtime-data-collection-device-notification-file-generation-status-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The File based RealTime Data Collection - Download Generated File API from Cisco Catalyst SD-WAN — 1 operation(s) for file based realtime data collection - download generated file.
  name: Cisco Catalyst SD-WAN File based RealTime Data Collection - Download Generated File API
  phrasing_intents:
  - id: downloadGeneratedFile
    intent: Download a generated file
    question: How do I download a file generated for realtime data collection?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-file-based-realtime-data-collection-download-generated-file-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The File based RealTime Data Collection - Get Data Collection status for a Request UUID API from Cisco Catalyst SD-WAN — 1 operation(s) for file based realtime data collection - get data collection st
  name: Cisco Catalyst SD-WAN File based RealTime Data Collection - Get Data Collection status for a Request UUID API
  phrasing_intents:
  - id: getDataCollectionStatusForUUID
    intent: Check a file-based data collection request
    question: Has my file-based data collection request finished?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-file-based-realtime-data-collection-get-data-collection-status-for-a-request-uuid-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The File based RealTime Data Collection - Get Data Collection status for Device UUID API from Cisco Catalyst SD-WAN — 1 operation(s) for file based realtime data collection - get data collection statu
  name: Cisco Catalyst SD-WAN File based RealTime Data Collection - Get Data Collection status for Device UUID API
  phrasing_intents:
  - id: getDataCollectionStatusForDevice
    intent: Get file-based data collection status for a device
    question: Is file-based data collection enabled on a particular device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-file-based-realtime-data-collection-get-data-collection-status-for-device-uuid-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The File based RealTime Data Collection - Get Supported Commands List for a Device UUID API from Cisco Catalyst SD-WAN — 1 operation(s) for file based realtime data collection - get supported commands
  name: Cisco Catalyst SD-WAN File based RealTime Data Collection - Get Supported Commands List for a Device UUID API
  phrasing_intents:
  - id: getSupportedCommandsList
    intent: List file-based data collection commands for a device
    question: Which file-based data collection commands can I run on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-file-based-realtime-data-collection-get-supported-commands-list-for-a-device-uuid-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The File based RealTime Data Collection - Initiate File Generation API from Cisco Catalyst SD-WAN — 1 operation(s) for file based realtime data collection - initiate file generation.
  name: Cisco Catalyst SD-WAN File based RealTime Data Collection - Initiate File Generation API
  phrasing_intents:
  - id: initiateFileGenerationRequestToDevice
    intent: Request realtime data collection as a file
    question: How do I get a device to prepare realtime stats as a file?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-file-based-realtime-data-collection-initiate-file-generation-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The HSEC API from Cisco Catalyst SD-WAN — 5 operation(s) for hsec.
  name: Cisco Catalyst SD-WAN HSEC API
  phrasing_intents:
  - id: fetchDeviceDetails
    intent: List devices eligible for HSEC license fetch
    question: Which devices can I fetch an HSEC license for?
  - id: InstallDeviceDetails
    intent: List devices with HSEC fetched
    question: Which devices have already had HSEC fetched?
  - id: downloadSlacRequestFile
    intent: Download the SLAC request file
    question: How do I download the SLAC request file for CSSM?
  - id: fetchSAVAAccounts
    intent: Authenticate and sync SAVA licenses
    question: How do I authenticate a user and sync SAVA licenses?
  - id: fetchAccounts_Hsec_1904
    intent: Authenticate and sync HSEC licenses (v1.9.04)
    question: How do I authenticate and sync HSEC licenses with the v1.9.04 endpoint?
  - id: testbedMode
    intent: Check staging or production testbed mode
    question: Is the HSEC service currently in staging or production mode?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-hsec-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The IDP Certificate Management API from Cisco Catalyst SD-WAN — 4 operation(s) for idp certificate management.
  name: Cisco Catalyst SD-WAN IDP Certificate Management API
  phrasing_intents:
  - id: getCertificateDetails
    intent: Get the IDP certificate details
    question: What are the details of the IDP certificate?
  - id: renewCSR
    intent: Renew the SD-WAN IDP certificate signing request
    question: How do I renew the SD-WAN Identity Provider certificate signing request?
  - id: genCSR
    intent: Generate a new IDP certificate signing request
    question: How do I generate the certificate signing request for an SD-WAN Identity Provider certificate?
  - id: getCSR_IdpCertificateManagement_1903
    intent: Get the IDP certificate signing request
    question: How do I get the certificate signing request for the IDP certificate?
  - id: renewIDPCertificate
    intent: Renew the IDP self-signed certificate
    question: How do I renew the self-signed IDP certificate?
  - id: importIDPCertificate
    intent: Import a signed IDP certificate
    question: How do I import a signed certificate for SSO configuration?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-idp-certificate-management-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The IPS Signature - Comment API from Cisco Catalyst SD-WAN — 2 operation(s) for ips signature - comment.
  name: Cisco Catalyst SD-WAN IPS Signature - Comment API
  phrasing_intents:
  - id: getCommentOnRule
    intent: List comments on an IPS rule
    question: What comments have been added to a specific IPS rule?
  - id: createCommentOnRule
    intent: Comment on an IPS rule
    question: How do I annotate a suspicious IPS rule with a note?
  - id: updateCommentOnRule
    intent: Edit a comment on an IPS rule
    question: Can I edit an existing comment on an IPS rule?
  - id: deleteCommentOnRule
    intent: Delete a comment on an IPS rule
    question: How do I remove a comment from an IPS rule?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-ips-signature-comment-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The IPS Signature - Custom Rule API from Cisco Catalyst SD-WAN — 2 operation(s) for ips signature - custom rule.
  name: Cisco Catalyst SD-WAN IPS Signature - Custom Rule API
  phrasing_intents:
  - id: createCustomSignature
    intent: Create a custom IPS signature rule
    question: How do I add a custom intrusion prevention signature to a signature set?
  - id: updateCustomSignature
    intent: Update a custom IPS signature rule
    question: How do I change an existing custom IPS signature rule?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-ips-signature-custom-rule-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The IPS Signature - Rule API from Cisco Catalyst SD-WAN — 4 operation(s) for ips signature - rule.
  name: Cisco Catalyst SD-WAN IPS Signature - Rule API
  phrasing_intents:
  - id: getAllBaseRules
    intent: List base IPS signature rules
    question: What base IPS rules are in a signature set?
  - id: getRuleMetadata
    intent: Count IPS rules by action
    question: How many IPS rules have each action in a signature set?
  - id: getAllOverriddenRules
    intent: List overridden IPS rules
    question: Which IPS rules have been overridden in a signature set?
  - id: editRuleAction
    intent: Change the action of IPS rules
    question: How do I change the action of several IPS rules at once?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-ips-signature-rule-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The IPS Signature - Rule Group API from Cisco Catalyst SD-WAN — 3 operation(s) for ips signature - rule group.
  name: Cisco Catalyst SD-WAN IPS Signature - Rule Group API
  phrasing_intents:
  - id: createRuleGroup
    intent: Create a custom IPS rule group
    question: How do I create a custom IPS rule group?
  - id: getAllCustomRuleGroup
    intent: List custom IPS rule groups
    question: Which custom IPS rule groups have I created?
  - id: editRuleGroupSeclevel
    intent: Change the security level of a rule group
    question: Can I raise the security level of a rule group?
  - id: getRuleGroup
    intent: Get IPS rule group data for a profile
    question: What rules are in a rule group of an IPS profile?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-ips-signature-rule-group-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Jobs - Batch API from Cisco Catalyst SD-WAN — 1 operation(s) for jobs - batch.
  name: Cisco Catalyst SD-WAN Jobs - Batch API
  phrasing_intents:
  - id: batchExecute
    intent: Run a batch of REST API calls
    question: How do I run several REST API calls in one job?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-jobs-batch-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Kubernetes Services API from Cisco Catalyst SD-WAN — 3 operation(s) for kubernetes services.
  name: Cisco Catalyst SD-WAN Kubernetes Services API
  phrasing_intents:
  - id: getKubernetesServices
    intent: List Kubernetes services across clusters
    question: Which Kubernetes services are deployed across my clusters?
  - id: postCluster
    intent: Upload a Kubernetes cluster's kubeConfig
    question: How do I manually add a Kubernetes cluster by uploading its kubeConfig?
  - id: getKubernetesCluster
    intent: List Kubernetes clusters with cloud accounts
    question: Which Kubernetes clusters are registered with their cloud accounts?
  - id: editKubernetesCluster
    intent: Change a cluster's discovery status
    question: Can I mark a discovered Kubernetes cluster as discovered or not?
  - id: deleteKubernetesCluster
    intent: Delete a manually uploaded Kubernetes cluster
    question: How do I remove a Kubernetes cluster I uploaded manually?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-kubernetes-services-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Licensing - Next Generation API from Cisco Catalyst SD-WAN — 6 operation(s) for licensing - next generation.
  name: Cisco Catalyst SD-WAN Licensing - Next Generation API
  phrasing_intents:
  - id: assignMSLALicenses
    intent: Assign MSLA licenses to devices
    question: How do I assign base and tenant MSLA licenses to my devices?
  - id: getMSLADevices_LicensingNextGeneration_2103
    intent: List devices with license details
    question: Which devices have licenses assigned, and what are their details?
  - id: getLicenseByUuid_LicensingNextGeneration_3403
    intent: Edit a device's licenses
    question: How do I edit the licenses on one device by its UUID?
  - id: getMSLALicenses
    intent: Get applicable MSLA licenses
    question: What MSLA licenses apply to my platform class?
  - id: releaseLicenses_LicensingNextGeneration_3003
    intent: Release licenses from devices
    question: How do I release licenses from devices I no longer need?
  - id: getSAVADistribution
    intent: Get Smart Account and Virtual Account license distribution
    question: How are my selected licenses distributed between Smart Account and Virtual Account?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-licensing-next-generation-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Locale API from Cisco Catalyst SD-WAN — 1 operation(s) for locale.
  name: Cisco Catalyst SD-WAN Locale API
  phrasing_intents:
  - id: getSupportedLocales
    intent: List supported locales
    question: Which locales are supported for localization?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-locale-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Management API from Cisco Catalyst SD-WAN — 2 operation(s) for management.
  name: Cisco Catalyst SD-WAN Management API
  phrasing_intents:
  - id: getCategory
    intent: Get the vManage resource category
    question: Which categories of vManage resources exist?
  - id: getvManageResourceUtilization
    intent: Get vManage resource utilization
    question: How much CPU and memory is my vManage using?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-management-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Manual Onboard Device API from Cisco Catalyst SD-WAN — 3 operation(s) for manual onboard device.
  name: Cisco Catalyst SD-WAN Manual Onboard Device API
  phrasing_intents:
  - id: deleteDevices
    intent: Delete manually onboarded devices
    question: How do I remove devices I onboarded manually?
  - id: addDevices
    intent: Add devices to manual onboard list
    question: How do I add devices to the manual onboard list?
  - id: getDevices_ManualOnboardDevice_1603
    intent: List manually onboarded devices
    question: Which devices are in the manual onboard list?
  - id: manualOnboardDevices
    intent: Manually onboard devices
    question: How do I onboard new devices manually instead of by automation?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-manual-onboard-device-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Alarms Details API from Cisco Catalyst SD-WAN — 29 operation(s) for monitoring - alarms details.
  name: Cisco Catalyst SD-WAN Monitoring - Alarms Details API
  phrasing_intents:
  - id: postRawAlarmData
    intent: Search alarms with a POST body
    question: Can I search alarms using a POST body with a query?
  - id: getRawAlarmData
    intent: Get raw alarm data
    question: How do I pull the latest alarm data for a site?
  - id: getAggregationData_MonitoringAlarmsDetails_1903
    intent: Count alarms matching a query
    question: How many alarms match a given query?
  - id: postAggregationData_MonitoringAlarmsDetails_1904
    intent: Count alarms with a POST body
    question: Can I count alarms using a POST body with a query?
  - id: clearStaleAlarm
    intent: Clear a stale alarm by UUID
    question: How do I clear an alarm that has been stale for a long time?
  - id: postCount
    intent: Count alarms for a site
    question: How many alarms are there for a particular site?
  - id: getNonViewedActiveAlarmsCount
    intent: Count active alarms not viewed
    question: How many active alarms have I not acknowledged?
  - id: disableEnableAlarm
    intent: Enable or disable an alarm by event name
    question: How do I temporarily disable an alarm by its event name?
  phrasing_ops: 36
  slug: cisco-catalyst-sdwan-monitoring-alarms-details-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Alarms Notification API from Cisco Catalyst SD-WAN — 2 operation(s) for monitoring - alarms notification.
  name: Cisco Catalyst SD-WAN Monitoring - Alarms Notification API
  phrasing_intents:
  - id: updateNotificationRule
    intent: Update a notification rule
    question: How do I change an existing notification rule?
  - id: createNotificationRule
    intent: Create a notification rule
    question: How do I get notified when an alarm is raised on my Catalyst SD-WAN devices?
  - id: getNotificationRule
    intent: List or get notification rules
    question: Which notification rules are configured?
  - id: deleteNotificationRule
    intent: Delete a notification rule
    question: How do I remove a notification rule?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-monitoring-alarms-notification-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - App Hosting API from Cisco Catalyst SD-WAN — 14 operation(s) for monitoring - app hosting.
  name: Cisco Catalyst SD-WAN Monitoring - App Hosting API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringAppHosting_2203
    intent: Get raw app hosting stats (v2203)
    question: How do I pull raw statistics for hosted apps with the v2203 endpoint?
  - id: getStatsRawData_MonitoringAppHosting_2204
    intent: Post raw app hosting stats (v2204)
    question: Can I post a query to get raw app hosting stats with the v2204 endpoint?
  - id: getPostAggregationDataByQuery_MonitoringAppHosting_3404
    intent: Post aggregated app hosting stats (v3404)
    question: Can I post a query to get aggregated app hosting stats with the v3404 endpoint?
  - id: getAggregationDataByQuery_MonitoringAppHosting_3403
    intent: Get aggregated app hosting stats (v3403)
    question: How do I get aggregated app hosting statistics for a time range?
  - id: getStatDataRawDataAsCSV_MonitoringAppHosting_2603
    intent: Export raw app hosting stats as CSV (v2603)
    question: How do I export raw app hosting statistics as a CSV?
  - id: getCount_MonitoringAppHosting_3103
    intent: Count app hosting docs (v3103)
    question: How many app hosting documents match a query?
  - id: getCountPost_MonitoringAppHosting_3104
    intent: Count app hosting docs (v3104)
    question: Can I post a query to count app hosting documents with the v3104 endpoint?
  - id: getStatDataFields_MonitoringAppHosting_2903
    intent: List app hosting stat fields (v2903)
    question: What fields and types are available for app hosting statistics?
  phrasing_ops: 22
  slug: cisco-catalyst-sdwan-monitoring-app-hosting-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Application Aware Routing API from Cisco Catalyst SD-WAN — 18 operation(s) for monitoring - application aware routing.
  name: Cisco Catalyst SD-WAN Monitoring - Application Aware Routing API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringApplicationAwareRouting_2003
    intent: Get raw application-aware routing stats (GET)
    question: Can I pull raw application-aware routing statistics with a GET request?
  - id: getStatsRawData_MonitoringApplicationAwareRouting_2004
    intent: Get raw application-aware routing stats (POST)
    question: Can I POST a query to get application-aware routing statistics?
  - id: getAggregationDataByQuery_MonitoringApplicationAwareRouting_3203
    intent: Get aggregated app route stats by query (GET)
    question: Can I get aggregated application-aware routing statistics for a time range?
  - id: getPostAggregationDataByQuery_MonitoringApplicationAwareRouting_3204
    intent: Run an aggregation query on app route stats
    question: How do I run an aggregation query against application-aware routing statistics?
  - id: getPostAggregationAppDataByQuery9
    intent: Get app-level aggregated app route stats
    question: Can I get application-level aggregated statistics for app route traffic?
  - id: getStatDataRawDataAsCSV_MonitoringApplicationAwareRouting_2403
    intent: Export raw app route stats as CSV
    question: Can I export raw application-aware routing statistics as CSV?
  - id: getStatsAppRouteDeviceTunnelSummary
    intent: Get app route stats per tunnel (device)
    question: Can I see application-aware routing statistics per tunnel on a device?
  - id: getStatsAppRouteDeviceTunnels
    intent: Show top apps per tunnel
    question: Which applications use each tunnel and how many packets and bytes?
  phrasing_ops: 22
  slug: cisco-catalyst-sdwan-monitoring-application-aware-routing-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - ART API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - art.
  name: Cisco Catalyst SD-WAN Monitoring - ART API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringArt_1503
    intent: Get raw ART statistics data (GET)
    question: How do I pull raw application telemetry data from Cisco Catalyst SD-WAN with a GET request?
  - id: getStatsRawData_MonitoringArt_1504
    intent: Get raw ART statistics data (POST)
    question: Can I POST a query to get raw application telemetry data?
  - id: getPostAggregationDataByQuery_MonitoringArt_2704
    intent: Get aggregated ART statistics (POST)
    question: Can I POST a time range to get aggregated application telemetry?
  - id: getAggregationDataByQuery_MonitoringArt_2703
    intent: Get aggregated ART statistics (GET)
    question: How do I get aggregated application telemetry data for a time range?
  - id: getStatDataRawDataAsCSV_MonitoringArt_1903
    intent: Export raw ART statistics as CSV
    question: How do I export raw application telemetry data as a CSV file?
  - id: getCountPost_MonitoringArt_2404
    intent: Count matching ART statistics (POST)
    question: Can I POST a time range to count ART statistics records?
  - id: getCount_MonitoringArt_2403
    intent: Count matching ART statistics (GET)
    question: How many ART statistics records match a given query?
  - id: getStatDataFields_MonitoringArt_2203
    intent: List fields available in ART statistics
    question: Which fields are available in application telemetry statistics?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-art-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - BFD API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - bfd.
  name: Cisco Catalyst SD-WAN Monitoring - BFD API
  phrasing_intents:
  - id: getStatsRawData_MonitoringBfd_1504
    intent: Get BFD statistics raw data (POST)
    question: Can I POST a BFD stats query to get raw data?
  - id: getStatDataRawData_MonitoringBfd_1503
    intent: Get BFD statistics raw data (GET)
    question: How do I pull BFD statistics raw data with a GET request?
  - id: getPostAggregationDataByQuery_MonitoringBfd_2704
    intent: Aggregate BFD statistics (POST)
    question: Can I POST a BFD aggregation query to get grouped stats?
  - id: getAggregationDataByQuery_MonitoringBfd_2703
    intent: Aggregate BFD statistics (GET)
    question: How do I get aggregated BFD statistics for a time range?
  - id: getStatDataRawDataAsCSV_MonitoringBfd_1903
    intent: Export BFD statistics as CSV
    question: How do I export BFD statistics to a CSV file?
  - id: getCountPost_MonitoringBfd_2404
    intent: Count BFD statistics (POST)
    question: Can I POST a BFD query to get a doc count?
  - id: getCount_MonitoringBfd_2403
    intent: Count BFD statistics (GET)
    question: How many BFD statistics match a given query?
  - id: getStatDataFields_MonitoringBfd_2203
    intent: List BFD statistics fields
    question: What fields and types are available in BFD statistics?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-bfd-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - BootUp Time API from Cisco Catalyst SD-WAN — 1 operation(s) for monitoring - bootup time.
  name: Cisco Catalyst SD-WAN Monitoring - BootUp Time API
  phrasing_intents:
  - id: getBootUpTime
    intent: Get vManage reboot time
    question: How long did it take vManage to reboot?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-monitoring-bootup-time-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Bridge API from Cisco Catalyst SD-WAN — 14 operation(s) for monitoring - bridge.
  name: Cisco Catalyst SD-WAN Monitoring - Bridge API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringBridge_2703
    intent: Get raw bridge interface statistics
    question: How do I pull raw statistics for a bridge interface?
  - id: getStatsRawData_MonitoringBridge_2704
    intent: Page through bridge interface raw stats
    question: What raw bridge interface stats can I get from the 2704 monitoring endpoint?
  - id: getAggregationDataByQuery_MonitoringBridge_3903
    intent: Aggregate bridge interface statistics
    question: How do I get aggregated bridge interface stats for a time range?
  - id: getPostAggregationDataByQuery_MonitoringBridge_3904
    intent: Post an aggregation of bridge interface stats
    question: Can I POST a bridge interface stats aggregation query?
  - id: getStatDataRawDataAsCSV_MonitoringBridge_3103
    intent: Export bridge interface stats as CSV
    question: How do I export bridge interface statistics as a CSV file?
  - id: getCountPost_MonitoringBridge_3604
    intent: Count bridge interface stats with a POST
    question: Can I POST a bridge interface stats count query?
  - id: getCount_MonitoringBridge_3603
    intent: Count bridge interface statistics
    question: How many bridge interface statistics match a given query?
  - id: getStatDataFields_MonitoringBridge_3403
    intent: List fields of bridge interface stats
    question: Which fields and types are available in bridge interface statistics?
  phrasing_ops: 22
  slug: cisco-catalyst-sdwan-monitoring-bridge-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Cedge Cflowd API from Cisco Catalyst SD-WAN — 3 operation(s) for monitoring - cedge cflowd.
  name: Cisco Catalyst SD-WAN Monitoring - Cedge Cflowd API
  phrasing_intents:
  - id: createAppFwdCflowdFlowsList
    intent: List application-forwarded cFlowd flows
    question: Which applications are sending flow records from a device?
  - id: createAppFwdCflowdV6FlowsList
    intent: List IPv6 application-forwarded cFlowd flows
    question: What IPv6 flows are being forwarded for an application?
  - id: getRedundancyGroupAppGroup
    intent: Get redundancy group application group info
    question: What redundancy group information is available for a device?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-monitoring-cedge-cflowd-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Cellular-EIOLTE API from Cisco Catalyst SD-WAN — 9 operation(s) for monitoring - cellular-eiolte.
  name: Cisco Catalyst SD-WAN Monitoring - Cellular-EIOLTE API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringCellularEiolte_1803
    intent: Get raw cellular eIoLTE stats
    question: How do I pull raw eIoLTE statistics for LTE cellular performance?
  - id: getStatsRawData_MonitoringCellularEiolte_1804
    intent: Get raw cellular eIoLTE statistics
    question: How do I pull raw eIoLTE cell quality statistics for real-time monitoring?
  - id: getAggregationDataByQuery_MonitoringCellularEiolte_3003
    intent: Get eIoLTE stats aggregated by query
    question: How do I get eIoLTE stats aggregated by a time range or other filter?
  - id: getPostAggregationDataByQuery_MonitoringCellularEiolte_3004
    intent: Post a query for aggregated eIoLTE stats
    question: Is there a POST version of the eIoLTE aggregation call?
  - id: cellularAggregation
    intent: Aggregate LTE cellular stats
    question: How do I get LTE cellular stats aggregated by a category?
  - id: getStatDataRawDataAsCSV_MonitoringCellularEiolte_2203
    intent: Export raw eIoLTE stats as CSV
    question: Can I export LTE cellular stats as a CSV file?
  - id: getCount_MonitoringCellularEiolte_2703
    intent: Count LTE cellular stats matching a query
    question: How many LTE cellular records match my query?
  - id: getCountPost_MonitoringCellularEiolte_2704
    intent: Count LTE stats with a POST body
    question: Is there a POST call that returns the number of LTE stats?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-monitoring-cellular-eiolte-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Cflowd API from Cisco Catalyst SD-WAN — 19 operation(s) for monitoring - cflowd.
  name: Cisco Catalyst SD-WAN Monitoring - Cflowd API
  phrasing_intents:
  - id: getCflowdDPIDeviceFieldJSON
    intent: Get the cFlowd DPI device field JSON
    question: What does the cFlowd DPI device field JSON contain?
  - id: createCflowdCollectorList
    intent: List cFlowd collectors on a device
    question: Which cFlowd collectors are configured on a device?
  - id: getCflowdDPIFieldJSON
    intent: Get Cflowd DPI query field JSON
    question: What flow data fields can I query for Cflowd DPI?
  - id: createCflowCollectorList
    intent: List Cflowd flows from a device
    question: Which flows is a device currently reporting through Cflowd?
  - id: createCflowdFlowsCountList
    intent: Count cFlowd flows on a device
    question: How many cFlowd flows does a device report?
  - id: getFnFCacheStats
    intent: Get cFlowd FnF cache stats
    question: What does the cFlowd FnF cache statistics show?
  - id: getFnFExportClientStats
    intent: Get cFlowd FnF export client stats
    question: What does the cFlowd FnF export client statistics show?
  - id: getFnFExportStats
    intent: Get flow record export stats
    question: How many flow records has Cflowd exported?
  phrasing_ops: 23
  slug: cisco-catalyst-sdwan-monitoring-cflowd-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - CloudExpress API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - cloudexpress.
  name: Cisco Catalyst SD-WAN Monitoring - CloudExpress API
  phrasing_intents:
  - id: getStatsRawData_MonitoringCloudexpress_1804
    intent: Get raw statistics data (POST)
    question: Can I POST a query to get raw Cloud Express statistics data?
  - id: getStatDataRawData_MonitoringCloudexpress_1803
    intent: Get raw statistics data (GET)
    question: How do I pull raw statistics data for Cloud Express with a GET request?
  - id: getAggregationDataByQuery_MonitoringCloudexpress_3003
    intent: Get aggregated statistics data (GET)
    question: How do I get aggregated Cloud Express statistics for a time range?
  - id: getPostAggregationDataByQuery_MonitoringCloudexpress_3004
    intent: Get aggregated statistics data (POST)
    question: Can I POST a query to get aggregated Cloud Express statistics?
  - id: getStatDataRawDataAsCSV_MonitoringCloudexpress_2203
    intent: Export raw statistics data as CSV
    question: How do I export raw Cloud Express statistics data as CSV?
  - id: getCount_MonitoringCloudexpress_2703
    intent: Count matching statistics documents (GET)
    question: How many Cloud Express statistics documents match a query?
  - id: getCountPost_MonitoringCloudexpress_2704
    intent: Count matching statistics documents (POST)
    question: Can I POST a query to count Cloud Express statistics documents?
  - id: getStatDataFields_MonitoringCloudexpress_2503
    intent: List fields and types of statistics data
    question: Which fields and types are available in Cloud Express statistics data?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-cloudexpress-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Crypto VPN API from Cisco Catalyst SD-WAN — 2 operation(s) for monitoring - crypto vpn.
  name: Cisco Catalyst SD-WAN Monitoring - Crypto VPN API
  phrasing_intents:
  - id: getPostCryptoDataByQuery
    intent: Get common crypto VPN statistics
    question: What are the common crypto VPN statistics for my SD-WAN network?
  - id: getPostCryptoDMVPNDataByQuery
    intent: Get DMVPN crypto VPN statistics
    question: What DMVPN crypto VPN statistics are available for my hub and spoke?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-monitoring-crypto-vpn-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Device Configuration Security Advisories API from Cisco Catalyst SD-WAN — 2 operation(s) for monitoring - device configuration security advisories.
  name: Cisco Catalyst SD-WAN Monitoring - Device Configuration Security Advisories API
  phrasing_intents:
  - id: getDeviceAdvisories
    intent: List security advisories across devices
    question: Which devices have security advisories?
  - id: getDeviceInsecureConfig
    intent: Get insecure config for one device
    question: What insecure configurations are found on a specific device?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-monitoring-device-configuration-security-advisories-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Device Details API from Cisco Catalyst SD-WAN — 37 operation(s) for monitoring - device details.
  name: Cisco Catalyst SD-WAN Monitoring - Device Details API
  phrasing_intents:
  - id: generateDeviceStateData
    intent: Get a device's state data
    question: How do I pull the state data for a device type?
  - id: generateDeviceStateDataFields
    intent: List fields of a device state type
    question: What fields make up a device state type?
  - id: generateDeviceStateDataWithQueryString
    intent: Query device state data with a string
    question: Can I query device state data with a query string?
  - id: listAllDevices
    intent: List all devices
    question: Which devices are in my SD-WAN fabric?
  - id: setBlockSync
    intent: Block or unblock sync collection
    question: How do I stop the collection manager from syncing devices?
  - id: getDeviceRunningConfig
    intent: Get a device's running configuration
    question: What is the current running configuration of a device?
  - id: getDeviceRunningConfigHTML
    intent: Get a device's running config as HTML
    question: Can I get a device's running config rendered as HTML?
  - id: getDeviceCounters
    intent: Get device counters
    question: What counters are available for my devices?
  phrasing_ops: 38
  slug: cisco-catalyst-sdwan-monitoring-device-details-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Device Health API from Cisco Catalyst SD-WAN — 2 operation(s) for monitoring - device health.
  name: Cisco Catalyst SD-WAN Monitoring - Device Health API
  phrasing_intents:
  - id: getDeviceHealthHistory
    intent: Get device health history
    question: How has my network device health changed over the last few hours?
  - id: getDeviceHealthOverview
    intent: Get device health overview
    question: What is the overall health of my SD-WAN devices right now?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-monitoring-device-health-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Device Statistics API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - device statistics.
  name: Cisco Catalyst SD-WAN Monitoring - Device Statistics API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringDeviceStatistics_1803
    intent: Get raw device statistics as JSON
    question: Can I pull raw device statistics as JSON with a GET request?
  - id: getStatsRawData_MonitoringDeviceStatistics_1804
    intent: Get real-time device statistics raw data
    question: Is there a raw data feed of device statistics for real-time monitoring?
  - id: getPostAggregationDataByQuery_MonitoringDeviceStatistics_3004
    intent: Get aggregated device statistics with a POST body
    question: Can I POST a body to get aggregated device statistics?
  - id: getAggregationDataByQuery_MonitoringDeviceStatistics_3003
    intent: Get aggregated device statistics by query
    question: Can I get aggregated device statistics for a time range?
  - id: getStatDataRawDataAsCSV_MonitoringDeviceStatistics_2203
    intent: Get raw device statistics as CSV
    question: Can I export raw device statistics as a CSV file?
  - id: getCountPost_MonitoringDeviceStatistics_2704
    intent: Count device statistics with a POST body
    question: Can I POST a body to count device statistics?
  - id: getCount_MonitoringDeviceStatistics_2703
    intent: Count device statistics matching a query
    question: How many device statistics documents match a query?
  - id: getStatDataFields_MonitoringDeviceStatistics_2503
    intent: List fields and types of device statistics
    question: What fields and types are available in device statistics?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-device-statistics-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Device Statistics Details API from Cisco Catalyst SD-WAN — 5 operation(s) for monitoring - device statistics details.
  name: Cisco Catalyst SD-WAN Monitoring - Device Statistics Details API
  phrasing_intents:
  - id: getStatisticsType
    intent: List device statistics types
    question: Which statistics types can I request for my devices?
  - id: getActiveAlarms
    intent: List active alarms
    question: What alarms are currently active on my devices?
  - id: generateDeviceStatisticsData
    intent: Get device statistics data
    question: How do I fetch device statistics for a given state data type?
  - id: getCountWithStateDataType
    intent: Count device statistics documents
    question: How many device statistics documents match a query?
  - id: getStatDataFieldsByStateDataType
    intent: List fields for a statistics type
    question: What fields and types does a statistics type have?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-monitoring-device-statistics-details-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Device Statistics Details V2 API from Cisco Catalyst SD-WAN — 3 operation(s) for monitoring - device statistics details v2.
  name: Cisco Catalyst SD-WAN Monitoring - Device Statistics Details V2 API
  phrasing_intents:
  - id: generateDeviceInterfaceStatisticsData
    intent: Get interface statistics for devices
    question: How do I pull interface statistics for my SD-WAN devices over a date range?
  - id: getCountWithInterfaceStatistics
    intent: Count interface statistics for devices
    question: How many device interface statistics records match a date range?
  - id: getStatDataFieldsByInterfaceStatistics
    intent: List interface statistics fields
    question: Which fields and types make up device interface statistics?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-monitoring-device-statistics-details-v2-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - DPI API from Cisco Catalyst SD-WAN — 15 operation(s) for monitoring - dpi.
  name: Cisco Catalyst SD-WAN Monitoring - DPI API
  phrasing_intents:
  - id: getDPIStatsRawData
    intent: Get raw DPI statistics
    question: Can I pull raw DPI statistics for a time window?
  - id: getDPIStatsRawDataPost
    intent: Get raw DPI stats via POST
    question: Can I send a DPI stats query in a POST body?
  - id: getAggAppDataPost
    intent: Get top-utilization apps for a site
    question: Which applications use the most bandwidth on a site?
  - id: getDPIStatsAggregationData
    intent: Get aggregated DPI stats
    question: Can I get aggregated DPI stats for a time range?
  - id: getDPIStatsAggregationDataPost
    intent: Get aggregated DPI stats via POST
    question: Is there a POST call that returns aggregated DPI stats?
  - id: getAggAppFlows
    intent: List DPI application flows
    question: Which applications are sending the most flows?
  - id: getAggAppFlowsSummary
    intent: Summarize DPI application flows
    question: Can I get a summary of DPI application flows?
  - id: getDPIStatsRawDataAsCSV
    intent: Export raw DPI stats as CSV
    question: Can I export raw DPI statistics as CSV?
  phrasing_ops: 19
  slug: cisco-catalyst-sdwan-monitoring-dpi-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - DPI - On-demand troubleshooting API from Cisco Catalyst SD-WAN — 3 operation(s) for monitoring - dpi - on-demand troubleshooting.
  name: Cisco Catalyst SD-WAN Monitoring - DPI - On-demand troubleshooting API
  phrasing_intents:
  - id: getQueueEntries
    intent: List on-demand troubleshooting queue entries
    question: What on-demand troubleshooting requests are currently queued?
  - id: createQueueEntry
    intent: Add an on-demand troubleshooting request
    question: How do I queue a troubleshooting request on demand?
  - id: getQueueProperties
    intent: Get on-demand queue size and limits
    question: How big is the on-demand troubleshooting queue right now?
  - id: deleteQueueEntry
    intent: Remove an on-demand troubleshooting request
    question: How do I remove a queued troubleshooting request?
  - id: updateQueueEntry
    intent: Update an on-demand troubleshooting request
    question: Can I change an existing on-demand troubleshooting request?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-monitoring-dpi-on-demand-troubleshooting-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Endpoint Tracker Status API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - endpoint tracker status.
  name: Cisco Catalyst SD-WAN Monitoring - Endpoint Tracker Status API
  phrasing_intents:
  - id: getStatsRawData_MonitoringEndpointTrackerStatus_2704
    intent: Get raw endpoint tracker status data (POST)
    question: Can I POST a query to get raw endpoint tracker status data?
  - id: getStatDataRawData_MonitoringEndpointTrackerStatus_2703
    intent: Get raw endpoint tracker status data (GET)
    question: How do I pull raw endpoint tracker status data with a GET request?
  - id: getAggregationDataByQuery_MonitoringEndpointTrackerStatus_3903
    intent: Get aggregated endpoint tracker status data (GET)
    question: How do I get aggregated endpoint tracker status data with a GET request?
  - id: getPostAggregationDataByQuery_MonitoringEndpointTrackerStatus_3904
    intent: Get aggregated endpoint tracker stats
    question: How do I get aggregated statistics for endpoint tracker status?
  - id: getStatDataRawDataAsCSV_MonitoringEndpointTrackerStatus_3103
    intent: Export raw endpoint tracker status data as CSV
    question: How do I export raw endpoint tracker status data as a CSV file?
  - id: getCount_MonitoringEndpointTrackerStatus_3603
    intent: Count matching endpoint tracker status documents (GET)
    question: How many endpoint tracker status documents match a query?
  - id: getCountPost_MonitoringEndpointTrackerStatus_3604
    intent: Count matching endpoint tracker status documents (POST)
    question: Can I POST to count endpoint tracker status documents?
  - id: getStatDataFields_MonitoringEndpointTrackerStatus_3403
    intent: List fields of endpoint tracker status data
    question: Which fields does endpoint tracker status data have?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-endpoint-tracker-status-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Events API from Cisco Catalyst SD-WAN — 14 operation(s) for monitoring - events.
  name: Cisco Catalyst SD-WAN Monitoring - Events API
  phrasing_intents:
  - id: postEvents
    intent: Search events with a POST body
    question: Can I send a query body to search events?
  - id: getEvents_MonitoringEvents_603
    intent: List events matching a query
    question: How do I list events from the last 30 minutes?
  - id: getAggregationData_MonitoringEvents_1803
    intent: Count events matching a query
    question: How many events match a given query?
  - id: postAggregationData_MonitoringEvents_1804
    intent: Count events with a POST body
    question: Can I post a query body to count events?
  - id: getByUuids
    intent: Get events by UUID
    question: How do I fetch events when I already have their UUIDs?
  - id: getComponentsAsKeyValue
    intent: List event component types
    question: What component types can I use to filter events?
  - id: getDocCount_MonitoringEvents_1503
    intent: Count events matching a query string
    question: How many events match a query I pass in the URL?
  - id: postDocCount_MonitoringEvents_1504
    intent: Count events using a posted query body
    question: Can I submit a query body in a POST to get an event doc count?
  phrasing_ops: 18
  slug: cisco-catalyst-sdwan-monitoring-events-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Flowlog API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - flowlog.
  name: Cisco Catalyst SD-WAN Monitoring - Flowlog API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringFlowlog_1903
    intent: Get raw flow log statistics
    question: How do I pull raw flow log data for a site?
  - id: getStatDataRawDataPost
    intent: Get raw flow log statistics with a POST body
    question: Can I send a flow log query in a POST body?
  - id: getAggregationDataByQuery_MonitoringFlowlog_3103
    intent: Get aggregated flow log data
    question: How do I get aggregated flow log statistics for a time range?
  - id: getPostAggregationDataByQuery_MonitoringFlowlog_3104
    intent: Get aggregated flow log data with a POST body
    question: Can I post a flow log aggregation query?
  - id: getStatDataRawDataAsCSV_MonitoringFlowlog_2303
    intent: Export raw flow log data as CSV
    question: How do I export raw flow log data to CSV?
  - id: getFlowlogCountPost
    intent: Count flow log records with a POST body
    question: Can I post a flow log query to get a count?
  - id: getFlowlogCount
    intent: Count flow log records
    question: How many flow log records match a query?
  - id: getFlowlogFields
    intent: List fields available in flow logs
    question: Which fields are available in flow log records?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-flowlog-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Health API from Cisco Catalyst SD-WAN — 2 operation(s) for monitoring - health.
  name: Cisco Catalyst SD-WAN Monitoring - Health API
  phrasing_intents:
  - id: getDevicesHealth
    intent: List device health status
    question: Which of my devices are down or unreachable?
  - id: getDevicesHealthOverview
    intent: Summarize device health by VPN
    question: What is the overall health of each VPN in my network?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-monitoring-health-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Interface Statistics API from Cisco Catalyst SD-WAN — 10 operation(s) for monitoring - interface statistics.
  name: Cisco Catalyst SD-WAN Monitoring - Interface Statistics API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringInterfaceStatistics_2103
    intent: Get raw interface statistics (GET)
    question: How do I pull raw interface statistics with a GET request?
  - id: getStatsRawData_MonitoringInterfaceStatistics_2104
    intent: Get paged raw interface statistics
    question: Can I POST to the interface statistics endpoint and get raw results one page at a time?
  - id: getAggregationDataByQuery_MonitoringInterfaceStatistics_3303
    intent: Get aggregated interface statistics (GET)
    question: How do I get aggregated interface stats for a time range?
  - id: getPostAggregationDataByQuery_MonitoringInterfaceStatistics_3304
    intent: Get aggregated interface statistics (POST)
    question: Is there a POST endpoint for aggregated interface stats?
  - id: getPostAggregationAppDataByQuery_MonitoringInterfaceStatistics_4104
    intent: Get aggregated app interface statistics
    question: How do I get application-layer statistics for interfaces?
  - id: getBandwidthDistribution
    intent: Get interface bandwidth distribution
    question: What is the bandwidth distribution across my interfaces?
  - id: getStatDataRawDataAsCSV_MonitoringInterfaceStatistics_2503
    intent: Export raw interface statistics as CSV
    question: Can I export raw interface statistics to CSV?
  - id: getCount10
    intent: Count matching interface statistics (GET)
    question: How many interface statistics match my query?
  phrasing_ops: 14
  slug: cisco-catalyst-sdwan-monitoring-interface-statistics-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - IPsAlert API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - ipsalert.
  name: Cisco Catalyst SD-WAN Monitoring - IPsAlert API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringIpsalert_2003
    intent: Get raw IPS alert statistics
    question: Can I pull the raw IPS alert data for a time range?
  - id: getStatsRawData_MonitoringIpsalert_2004
    intent: Post a query for IPS alert raw data
    question: Can I send an IPS alert query in a POST body?
  - id: getAggregationDataByQuery_MonitoringIpsalert_3203
    intent: Get aggregated IPS alert data
    question: Can I get IPS alert data aggregated by a field?
  - id: getPostAggregationDataByQuery_MonitoringIpsalert_3204
    intent: Aggregate IPS alert data over time
    question: Can I get IPS alert data aggregated over a time range?
  - id: getStatDataRawDataAsCSV_MonitoringIpsalert_2403
    intent: Export IPS alert raw data as CSV
    question: Can I export IPS alert raw data as a CSV file?
  - id: getCount_MonitoringIpsalert_2903
    intent: Count IPS alert records matching a query
    question: How many IPS alert records match a given filter?
  - id: getCountPost_MonitoringIpsalert_2904
    intent: Count IPS alert records
    question: How many IPS alerts were generated in a query?
  - id: getStatDataFields_MonitoringIpsalert_2703
    intent: List IPS alert raw data fields
    question: What fields are in the IPS alert raw data?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-ipsalert-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Network Availability API from Cisco Catalyst SD-WAN — 3 operation(s) for monitoring - network availability.
  name: Cisco Catalyst SD-WAN Monitoring - Network Availability API
  phrasing_intents:
  - id: getAggregationDataByQuery_MonitoringNetworkAvailability_1504
    intent: Get raw network availability data
    question: How do I pull raw network availability statistics for a device?
  - id: getPostAggregationDataByQuery_MonitoringNetworkAvailability_2704
    intent: Get aggregated network availability data
    question: Can I get aggregated network availability statistics for a device?
  - id: getDetailAggregationDataByQuery
    intent: Get network availability data with details
    question: Can I get network availability data that includes previous values?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-monitoring-network-availability-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Performance Monitor API from Cisco Catalyst SD-WAN — 6 operation(s) for monitoring - performance monitor.
  name: Cisco Catalyst SD-WAN Monitoring - Performance Monitor API
  phrasing_intents:
  - id: getPostAggregationDataByQuery_MonitoringPerformanceMonitor_3104
    intent: Get one application's performance line chart for a site
    question: Can I get a performance line chart for one application at a single site?
  - id: getApplicationHeatMapDetail
    intent: Get one application's health heatmap for a site
    question: How healthy is one application at a site over a time range?
  - id: getApplicationSiteHealth
    intent: Get one application's health at one site
    question: How is a single application performing at one site right now?
  - id: getApplicationSitesHealth
    intent: Get one application's health across all sites
    question: How healthy is one application across every site?
  - id: getApplicationsSiteHealth
    intent: Get all applications' health at a site
    question: Which applications are healthy at one site?
  - id: getApplicationsSitesHealth
    intent: Get all applications' health across sites
    question: What is the health of every application across all sites?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-monitoring-performance-monitor-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Power Consumption Statistics API from Cisco Catalyst SD-WAN — 6 operation(s) for monitoring - power consumption statistics.
  name: Cisco Catalyst SD-WAN Monitoring - Power Consumption Statistics API
  phrasing_intents:
  - id: getStatsRawData_MonitoringPowerConsumptionStatistics_2804
    intent: Get raw power consumption statistics
    question: Can I pull unaggregated power consumption data for a time range?
  - id: getPostAggregationDataByQuery_MonitoringPowerConsumptionStatistics_4004
    intent: Get aggregated power consumption statistics
    question: Can I get aggregated power consumption data for a time window?
  - id: getPowerConsumptionDevice
    intent: Get power consumption per device
    question: How much power does each device consume?
  - id: getPowerConsumptionEnergyMix
    intent: Get the energy mix for power consumption
    question: What mix of energy sources is powering my devices?
  - id: getSupportedDeviceList
    intent: List devices that support power consumption collection
    question: Which devices can report power consumption?
  - id: getPowerConsumptionTotal
    intent: Get total power consumption
    question: What is my total power consumption?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-monitoring-power-consumption-statistics-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - PPL API from Cisco Catalyst SD-WAN — 14 operation(s) for monitoring - ppl.
  name: Cisco Catalyst SD-WAN Monitoring - PPL API
  phrasing_intents:
  - id: getStatsRawData_MonitoringPpl_1904
    intent: Get raw statistics data (legacy POST)
    question: Can I POST a query to get raw statistics data with the legacy endpoint?
  - id: getStatDataRawData_MonitoringPpl_1903
    intent: Get raw statistics data (legacy GET)
    question: How do I pull raw statistics data with the older GET endpoint?
  - id: getPostAggregationDataByQuery_MonitoringPpl_3104
    intent: Get aggregated statistics data (legacy POST)
    question: Can I POST to get aggregated statistics data with the legacy endpoint?
  - id: getAggregationDataByQuery_MonitoringPpl_3103
    intent: Get aggregated statistics data (legacy GET)
    question: How do I get aggregated statistics data with the legacy GET endpoint?
  - id: getStatDataRawDataAsCSV_MonitoringPpl_2303
    intent: Export raw statistics data as CSV (legacy)
    question: How do I export raw statistics data as CSV with the legacy endpoint?
  - id: getCountPost_MonitoringPpl_2804
    intent: Count matching statistics documents (legacy POST)
    question: Can I POST to get a statistics document count with the legacy endpoint?
  - id: getCount_MonitoringPpl_2803
    intent: Count matching statistics documents (legacy)
    question: How many statistics documents match a query with the legacy GET endpoint?
  - id: getStatDataFields_MonitoringPpl_2603
    intent: List fields of raw statistics data
    question: What fields and types does raw statistics data have?
  phrasing_ops: 22
  slug: cisco-catalyst-sdwan-monitoring-ppl-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Qfp API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - qfp.
  name: Cisco Catalyst SD-WAN Monitoring - Qfp API
  phrasing_intents:
  - id: getStatsRawData_MonitoringQfp_1504
    intent: Get raw QFP statistics data (POST)
    question: Can I POST a query to fetch raw QFP statistics data?
  - id: getStatDataRawData_MonitoringQfp_1503
    intent: Get raw QFP statistics data (GET)
    question: How do I fetch raw QFP statistics data with a GET request?
  - id: getAggregationDataByQuery_MonitoringQfp_2703
    intent: Get aggregated QFP statistics (GET)
    question: How do I get aggregated QFP statistics for a time range?
  - id: getPostAggregationDataByQuery_MonitoringQfp_2704
    intent: Get aggregated QFP statistics (POST)
    question: Is there a POST call that returns aggregated QFP statistics?
  - id: getStatDataRawDataAsCSV_MonitoringQfp_1903
    intent: Export raw QFP statistics as CSV
    question: How do I export raw QFP statistics as a CSV file?
  - id: getCount_MonitoringQfp_2403
    intent: Count QFP statistics matching a query (GET)
    question: How many QFP statistics records match a given query?
  - id: getCountPost_MonitoringQfp_2404
    intent: Count QFP statistics matching a query (POST)
    question: Is there a POST endpoint that returns the count of QFP statistics?
  - id: getStatDataFields_MonitoringQfp_2203
    intent: List fields available in QFP statistics
    question: Which fields are available in QFP statistics data?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-qfp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Qfp Drop Statistics API from Cisco Catalyst SD-WAN — 9 operation(s) for monitoring - qfp drop statistics.
  name: Cisco Catalyst SD-WAN Monitoring - Qfp Drop Statistics API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringQfpDropStatistics_1903
    intent: Get raw QFP drop statistics
    question: How many QFP drops have happened on my network?
  - id: getStatsRawData_MonitoringQfpDropStatistics_1904
    intent: Search raw QFP drop statistics
    question: Can I search QFP drop statistics with a POST body?
  - id: getAggregationDataByQuery_MonitoringQfpDropStatistics_3103
    intent: Aggregate QFP drop statistics
    question: How do I get total QFP drops across devices over a time range?
  - id: getPostAggregationDataByQuery_MonitoringQfpDropStatistics_3104
    intent: Post a query to aggregate QFP drop statistics
    question: Can I send a QFP drop aggregation query in a POST body?
  - id: getStatDataRawDataAsCSV_MonitoringQfpDropStatistics_2303
    intent: Export raw QFP drop statistics as CSV
    question: Can I export QFP drop statistics to a CSV file?
  - id: getCount_MonitoringQfpDropStatistics_2803
    intent: Count QFP drop records
    question: How many QFP drop records match a filter?
  - id: getCountPost_MonitoringQfpDropStatistics_2804
    intent: Count QFP drop records matching a query
    question: How many QFP drop records match my query?
  - id: getStatDataFields_MonitoringQfpDropStatistics_2603
    intent: List QFP drop data fields
    question: What fields are in QFP drop statistics?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-monitoring-qfp-drop-statistics-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - QoS API from Cisco Catalyst SD-WAN — 9 operation(s) for monitoring - qos.
  name: Cisco Catalyst SD-WAN Monitoring - QoS API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringQos_1503
    intent: Get raw QoS statistics
    question: How do I pull raw QoS statistics for a device?
  - id: getStatsRawData12
    intent: Get QoS statistics via POST
    question: Is there a POST form of the QoS stats call?
  - id: getPostAggregationDataByQuery_MonitoringQos_2704
    intent: Aggregate QoS stats with a POST body
    question: Can I send a POST body to aggregate QoS statistics?
  - id: getAggregationDataByQuery_MonitoringQos_2703
    intent: Aggregate QoS statistics
    question: How do I get aggregated QoS statistics for a query?
  - id: getPostAggregationAppDataByQuery_MonitoringQos_3504
    intent: Aggregate application QoS statistics
    question: How do I get aggregated application QoS statistics?
  - id: getStatDataRawDataAsCSV12
    intent: Export raw QoS statistics as CSV
    question: Can I export raw QoS statistics as CSV?
  - id: getCount13
    intent: Count QoS statistics matching a query
    question: How many QoS statistics match a given query?
  - id: getCountPost13
    intent: Count QoS statistics with a POST body
    question: Can I count QoS statistics using a POST body?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-monitoring-qos-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - SDRA API from Cisco Catalyst SD-WAN — 2 operation(s) for monitoring - sdra.
  name: Cisco Catalyst SD-WAN Monitoring - SDRA API
  phrasing_intents:
  - id: getSdraHeadendSummary
    intent: Get SD-WAN Remote Access head-end summary
    question: How many SD-WAN Remote Access head-ends are up?
  - id: getSdraSessionSummary
    intent: Get SD-WAN Remote Access session summary
    question: How many SD-WAN Remote Access sessions are active?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-monitoring-sdra-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Search API from Cisco Catalyst SD-WAN — 2 operation(s) for monitoring - search.
  name: Cisco Catalyst SD-WAN Monitoring - Search API
  phrasing_intents:
  - id: search
    intent: Search monitoring data
    question: How do I search SD-WAN monitoring data for a keyword?
  - id: listCategories
    intent: List search categories
    question: Which categories can I search monitoring data by?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-monitoring-search-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - SecureX Integration API from Cisco Catalyst SD-WAN — 4 operation(s) for monitoring - securex integration.
  name: Cisco Catalyst SD-WAN Monitoring - SecureX Integration API
  phrasing_intents:
  - id: getSecureXAccessToken
    intent: Get a SecureX access token
    question: How do I get an access token for SecureX integration?
  - id: deviceAuthorization
    intent: Authorize a user for SecureX integration
    question: How do I authorize a user for the Cisco vManage SecureX integration?
  - id: getSecureXRefreshToken
    intent: Get a SecureX refresh token
    question: How do I get a refresh token for SecureX?
  - id: token
    intent: Get access and refresh tokens for a user
    question: How do I get both an access token and a refresh token for a user?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-monitoring-securex-integration-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Security Policy API from Cisco Catalyst SD-WAN — 5 operation(s) for monitoring - security policy.
  name: Cisco Catalyst SD-WAN Monitoring - Security Policy API
  phrasing_intents:
  - id: getSecurityDeviceHealth
    intent: Get health of security devices
    question: Is my security device healthy right now?
  - id: getSecurityPolicyDeviceList_MonitoringSecurityPolicy_2703
    intent: List devices using a security policy
    question: Which devices are using a given security policy?
  - id: getPostFwallByQuery
    intent: List devices with firewall policy applied
    question: Which devices have the firewall policy applied?
  - id: getPostIPSAlertByQuery
    intent: List devices with IPS policy applied
    question: Which devices have the IPS policy applied?
  - id: getPostUrlFilteringByQuery
    intent: List devices with URL filtering policy applied
    question: Which devices have the URL filtering policy applied?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-monitoring-security-policy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Security Unified Logging Connection Events API from Cisco Catalyst SD-WAN — 9 operation(s) for monitoring - security unified logging connection events.
  name: Cisco Catalyst SD-WAN Monitoring - Security Unified Logging Connection Events API
  phrasing_intents:
  - id: getSulStatDataRawData
    intent: Get raw connection events statistics
    question: Can I pull raw connection events stats for security logging?
  - id: getStatsRawData_MonitoringSecurityUnifiedLoggingConnectionEvents_2704
    intent: Get raw connection event logs
    question: Which connection event entries are in the security unified logging?
  - id: getAggregationDataByQuery_MonitoringSecurityUnifiedLoggingConnectionEvents_3903
    intent: Get aggregated connection events data
    question: Can I aggregate connection events by a query?
  - id: getPostAggregationDataByQuery_MonitoringSecurityUnifiedLoggingConnectionEvents_3904
    intent: Post-aggregate connection events data
    question: Can I post a query to get aggregated connection events data?
  - id: getPostAggregationAppDataByQuery_MonitoringSecurityUnifiedLoggingConnectionEvents_4704
    intent: Post-aggregate application connection events data
    question: Can I post-aggregate application connection events?
  - id: getStatDataRawDataAsCSV_MonitoringSecurityUnifiedLoggingConnectionEvents_3103
    intent: Export connection events as CSV
    question: Can I export connection events as a CSV file?
  - id: getCount_MonitoringSecurityUnifiedLoggingConnectionEvents_3603
    intent: Count connection events matching a query
    question: How many connection events match a given filter?
  - id: getCountPost_MonitoringSecurityUnifiedLoggingConnectionEvents_3604
    intent: Count connection events with a POST body
    question: Can I post a query to count connection events?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-monitoring-security-unified-logging-connection-events-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Server Info API from Cisco Catalyst SD-WAN — 1 operation(s) for monitoring - server info.
  name: Cisco Catalyst SD-WAN Monitoring - Server Info API
  phrasing_intents:
  - id: createServerInfo_MonitoringServerInfo_1203
    intent: Get server information
    question: What is the current server info for monitoring?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-monitoring-server-info-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - SiteHealth Monitor API from Cisco Catalyst SD-WAN — 9 operation(s) for monitoring - sitehealth monitor.
  name: Cisco Catalyst SD-WAN Monitoring - SiteHealth Monitor API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringSitehealthMonitor_2203
    intent: Get raw site health statistics (2203)
    question: How do I pull raw site health statistics with the 2203 endpoint?
  - id: getStatsRawData_MonitoringSitehealthMonitor_2204
    intent: Get raw site health statistics
    question: What are the current site health statistics for all sites?
  - id: getAggregationDataByQuery_MonitoringSitehealthMonitor_3403
    intent: Get aggregated site health stats (3403)
    question: How do I get aggregated site health statistics with the 3403 endpoint?
  - id: getPostAggregationDataByQuery_MonitoringSitehealthMonitor_3404
    intent: Get aggregated site health stats
    question: Can I get aggregated site health data for a time range?
  - id: getSiteHealth
    intent: Get site health summary
    question: What is the overall health of my sites?
  - id: getStatDataRawDataAsCSV_MonitoringSitehealthMonitor_2603
    intent: Export raw site health stats as CSV
    question: Can I export raw site health statistics as a CSV file?
  - id: getCount_MonitoringSitehealthMonitor_3103
    intent: Count matching site health records (3103)
    question: How many site health records match a query?
  - id: getCountPost_MonitoringSitehealthMonitor_3104
    intent: Count site health documents via POST query
    question: What's the document count for a site health query sent as a POST body?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-monitoring-sitehealth-monitor-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Stats Download API from Cisco Catalyst SD-WAN — 3 operation(s) for monitoring - stats download.
  name: Cisco Catalyst SD-WAN Monitoring - Stats Download API
  phrasing_intents:
  - id: fetchList
    intent: List vManage statistics files
    question: Which statistics files are available for a process type?
  - id: download
    intent: Download a statistics file
    question: How do I download a statistics file from vManage?
  - id: downloadList
    intent: Download a list of statistics files
    question: Can I download the list of statistics files for a process type?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-monitoring-stats-download-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Stats Processing API from Cisco Catalyst SD-WAN — 9 operation(s) for monitoring - stats processing.
  name: Cisco Catalyst SD-WAN Monitoring - Stats Processing API
  phrasing_intents:
  - id: getStatisticType
    intent: List statistics types
    question: Which statistics types can I collect from the stats service?
  - id: startStatsCollection
    intent: Start collecting statistics
    question: How do I kick off statistics collection on my Catalyst SD-WAN devices?
  - id: generateStatsCollectThreadReport
    intent: Get the stats collection thread report
    question: What is the status of the stats collection threads?
  - id: resetStatsCollection
    intent: Reset stats collection for a queue
    question: How do I reset stats collection for one process queue?
  - id: enableStatisticsDemoMode
    intent: Enable statistics demo mode
    question: How do I turn on statistics demo mode?
  - id: processStatisticsData
    intent: Process collected statistics data
    question: How do I process the statistics data I collected?
  - id: getStatisticsProcessingCounters
    intent: Get statistics processing counters
    question: What counters track statistics processing progress?
  - id: generateStatsProcessReport
    intent: Get the stats processing report
    question: What is the status of the stats processing run?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-monitoring-stats-processing-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Status API from Cisco Catalyst SD-WAN — 3 operation(s) for monitoring - status.
  name: Cisco Catalyst SD-WAN Monitoring - Status API
  phrasing_intents:
  - id: getDisabledDeviceList
    intent: List devices disabled from statistics
    question: Which devices are excluded from statistics collection?
  - id: updateStatisticsDeviceList
    intent: Update the disabled device list for statistics
    question: How do I add or remove devices from the statistics disabled list?
  - id: updateStatisticsSettings
    intent: Update statistics settings
    question: How do I turn on statistics collection for a device?
  - id: getStatisticsSettings
    intent: Get statistics settings
    question: What statistics settings are currently enabled?
  - id: getEnabledIndexForDevice
    intent: Find which statistics index a device uses
    question: Which statistics index is a given device enabled on?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-monitoring-status-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - System Status Stats API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - system status stats.
  name: Cisco Catalyst SD-WAN Monitoring - System Status Stats API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringSystemStatusStats_2403
    intent: Get raw system status stats
    question: How do I pull the raw system status statistics from the monitoring API?
  - id: getStatsRawData_MonitoringSystemStatusStats_2404
    intent: Get raw system status metrics
    question: How do I pull system status statistics to monitor Catalyst SD-WAN?
  - id: getPostAggregationDataByQuery_MonitoringSystemStatusStats_3604
    intent: Post a query for aggregated system stats
    question: Is there a POST endpoint for aggregated system status statistics?
  - id: getAggregationDataByQuery_MonitoringSystemStatusStats_3603
    intent: Get aggregated system status stats
    question: How do I get aggregated system status statistics for a time window?
  - id: getStatDataRawDataAsCSV_MonitoringSystemStatusStats_2803
    intent: Export raw system status stats as CSV
    question: How do I export system status statistics as a CSV file?
  - id: getCount_MonitoringSystemStatusStats_3303
    intent: Count system status stats matching a query
    question: How many system status statistics match a given filter?
  - id: getCountPost_MonitoringSystemStatusStats_3304
    intent: Count system status stats with a POST body
    question: Can I post a filter to count system status statistics?
  - id: getStatDataFields_MonitoringSystemStatusStats_3103
    intent: List fields of system status stats
    question: Which fields are available in the system status statistics?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-system-status-stats-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Temperature Statistics API from Cisco Catalyst SD-WAN — 8 operation(s) for monitoring - temperature statistics.
  name: Cisco Catalyst SD-WAN Monitoring - Temperature Statistics API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringTemperatureStatistics_2303
    intent: Get temperature statistics raw data (GET)
    question: Can I fetch temperature readings as raw data with a GET request?
  - id: getStatsRawData_MonitoringTemperatureStatistics_2304
    intent: Get temperature statistics raw data (POST)
    question: Can I fetch temperature readings as raw data with a POST request?
  - id: getAggregationDataByQuery_MonitoringTemperatureStatistics_3503
    intent: Get aggregated temperature statistics
    question: What is the average temperature across my SD-WAN devices right now?
  - id: getPostAggregationDataByQuery_MonitoringTemperatureStatistics_3504
    intent: Get aggregated temperature data (POST)
    question: Can I post a query to get aggregated temperature data?
  - id: getStatDataRawDataAsCSV_MonitoringTemperatureStatistics_2703
    intent: Export temperature statistics as CSV
    question: Can I export temperature readings as a CSV file?
  - id: getCount_MonitoringTemperatureStatistics_3203
    intent: Count temperature statistics (GET)
    question: How many temperature readings match a given query?
  - id: getCountPost_MonitoringTemperatureStatistics_3204
    intent: Count temperature statistics (POST)
    question: Can I post a query to count temperature statistics?
  - id: getStatDataFields_MonitoringTemperatureStatistics_3003
    intent: List temperature statistics fields
    question: Which fields are returned in temperature statistics?
  phrasing_ops: 12
  slug: cisco-catalyst-sdwan-monitoring-temperature-statistics-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Tunnel Health API from Cisco Catalyst SD-WAN — 9 operation(s) for monitoring - tunnel health.
  name: Cisco Catalyst SD-WAN Monitoring - Tunnel Health API
  phrasing_intents:
  - id: getStatsRawData_MonitoringTunnelHealth_1104
    intent: Get raw tunnel health statistics
    question: How do I pull raw tunnel health statistics for a site?
  - id: getAggregationDataByQuery_MonitoringTunnelHealth_2303
    intent: Get aggregated tunnel health statistics
    question: Can I pull aggregated tunnel health statistics for a time range using a query filter?
  - id: getPostAggregationDataByQuery_MonitoringTunnelHealth_2304
    intent: Post tunnel health aggregation data
    question: Is there a POST aggregation endpoint for tunnel health stats?
  - id: getStatDataRawDataAsCSV_MonitoringTunnelHealth_1503
    intent: Export raw tunnel health stats as CSV
    question: Can I export tunnel health statistics as a CSV file?
  - id: getCount_MonitoringTunnelHealth_2003
    intent: Count tunnel health records
    question: How many tunnel health records match a query?
  - id: getCountPost_MonitoringTunnelHealth_2004
    intent: Count tunnel health records with a POST body
    question: Is there a POST version of the tunnel health count endpoint?
  - id: getStatDataFields_MonitoringTunnelHealth_1803
    intent: List fields available in tunnel health stats
    question: Which fields are available in tunnel health statistics?
  - id: getStatsPaginationRawData_MonitoringTunnelHealth_1603
    intent: Get tunnel health stats with scroll pagination
    question: Can I page through tunnel health stats with a scroll ID?
  phrasing_ops: 12
  slug: cisco-catalyst-sdwan-monitoring-tunnel-health-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Umbrella API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - umbrella.
  name: Cisco Catalyst SD-WAN Monitoring - Umbrella API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringUmbrella_2003
    intent: Get raw Umbrella statistics
    question: How do I pull raw Umbrella statistics for a time range?
  - id: getStatsRawData_MonitoringUmbrella_2004
    intent: Get raw umbrella statistics
    question: Can I pull the raw Umbrella statistics for a firewall or DNS patrol?
  - id: getPostAggregationDataByQuery_MonitoringUmbrella_3204
    intent: Aggregate Umbrella stats with a POST body
    question: How do I aggregate Umbrella statistics using a POST body?
  - id: getAggregationDataByQuery_MonitoringUmbrella_3203
    intent: Aggregate Umbrella statistics
    question: How do I get aggregated Umbrella stats for a time range?
  - id: getStatDataRawDataAsCSV_MonitoringUmbrella_2403
    intent: Export Umbrella statistics as CSV
    question: How do I export Umbrella statistics to CSV?
  - id: getCountPost_MonitoringUmbrella_2904
    intent: Count Umbrella stats with a POST body
    question: How do I count Umbrella statistics using a POST body?
  - id: getCount_MonitoringUmbrella_2903
    intent: Count Umbrella statistics
    question: How many Umbrella statistics match a query?
  - id: getStatDataFields_MonitoringUmbrella_2703
    intent: List Umbrella statistics fields
    question: Which fields are available in Umbrella statistics?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-umbrella-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Umbrella Patterns API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - umbrella patterns.
  name: Cisco Catalyst SD-WAN Monitoring - Umbrella Patterns API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringUmbrellaPatterns_1703
    intent: Get firewall stats raw data (GET)
    question: Can I fetch firewall statistics raw data with a GET request?
  - id: getStatsRawData_MonitoringUmbrellaPatterns_1704
    intent: Get firewall stats raw data (POST)
    question: Is there a POST endpoint for firewall stats raw data?
  - id: getAggregationDataByQuery_MonitoringUmbrellaPatterns_2903
    intent: Get aggregated firewall stats (GET)
    question: Can I get aggregated firewall statistics with a GET request?
  - id: getPostAggregationDataByQuery_MonitoringUmbrellaPatterns_2904
    intent: Get aggregated firewall stats (POST)
    question: Is there a POST version of the firewall aggregation endpoint?
  - id: getStatDataRawDataAsCSV_MonitoringUmbrellaPatterns_2103
    intent: Export firewall stats as CSV
    question: Can I export firewall statistics as a CSV file?
  - id: getCountPost_MonitoringUmbrellaPatterns_2604
    intent: Count firewall stats (POST)
    question: Is there a POST endpoint to count firewall statistics?
  - id: getCount_MonitoringUmbrellaPatterns_2603
    intent: Count firewall stats (GET)
    question: How many firewall statistics match a given query?
  - id: getStatDataFields_MonitoringUmbrellaPatterns_2403
    intent: List firewall stats fields and types
    question: What fields and types are available in firewall statistics?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-umbrella-patterns-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Underlay Alarms API from Cisco Catalyst SD-WAN — 1 operation(s) for monitoring - underlay alarms.
  name: Cisco Catalyst SD-WAN Monitoring - Underlay Alarms API
  phrasing_intents:
  - id: getUnderlayAlarmsOverview
    intent: Get underlay alarms overview
    question: What underlay alarms are active on my SD-WAN devices?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-monitoring-underlay-alarms-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - URL Filtering API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - url filtering.
  name: Cisco Catalyst SD-WAN Monitoring - URL Filtering API
  phrasing_intents:
  - id: getStatsRawData_MonitoringUrlFiltering_1604
    intent: Get URL filtering raw stats (POST)
    question: Is there a POST form of URL filtering raw stats?
  - id: getStatDataRawData_MonitoringUrlFiltering_1603
    intent: Get raw URL filtering statistics data
    question: How many blocked URL filtering events are logged in each site?
  - id: getAggregationDataByQuery_MonitoringUrlFiltering_2803
    intent: Aggregate URL filtering records
    question: Can I sum URL filtering records by site or time?
  - id: getPostAggregationDataByQuery_MonitoringUrlFiltering_2804
    intent: Get aggregated URL filtering data (POST)
    question: Is there a POST form of URL filtering aggregation?
  - id: getStatDataRawDataAsCSV_MonitoringUrlFiltering_2003
    intent: Export URL filtering raw data as CSV
    question: Can I export URL filtering raw data as CSV?
  - id: getCount_MonitoringUrlFiltering_2503
    intent: Count URL filtering documents (GET)
    question: How many URL filtering documents match a query?
  - id: getCountPost_MonitoringUrlFiltering_2504
    intent: Count URL filtering documents (POST)
    question: Is there a POST form of URL filtering document counting?
  - id: getStatDataFields_MonitoringUrlFiltering_2303
    intent: List URL filtering stat fields
    question: Which fields are available in URL filtering statistics?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-url-filtering-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - VNF Interface Statistics API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - vnf interface statistics.
  name: Cisco Catalyst SD-WAN Monitoring - VNF Interface Statistics API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringVnfInterfaceStatistics_2503
    intent: Get raw VNF interface statistics
    question: How do I pull raw interface statistics for a VNF?
  - id: getStatsRawData_MonitoringVnfInterfaceStatistics_2504
    intent: Get VNF interface statistics raw data
    question: How do I pull raw interface statistics for VNFs?
  - id: getAggregationDataByQuery_MonitoringVnfInterfaceStatistics_3703
    intent: Get aggregated VNF interface statistics
    question: How do I get aggregated VNF interface statistics for a time range?
  - id: getPostAggregationDataByQuery_MonitoringVnfInterfaceStatistics_3704
    intent: Get aggregated VNF stats with a POST body
    question: Is there a POST endpoint that returns aggregated VNF interface statistics?
  - id: getStatDataRawDataAsCSV_MonitoringVnfInterfaceStatistics_2903
    intent: Export raw VNF interface statistics as CSV
    question: How do I export VNF interface statistics as a CSV file?
  - id: getCount_MonitoringVnfInterfaceStatistics_3403
    intent: Count VNF interface statistics matching a query
    question: How many VNF interface statistics match a given filter?
  - id: getCountPost_MonitoringVnfInterfaceStatistics_3404
    intent: Count VNF stats with a POST body
    question: Is there a POST endpoint that returns a VNF stats count?
  - id: getStatDataFields_MonitoringVnfInterfaceStatistics_3203
    intent: List fields of VNF interface statistics
    question: What fields and types are available in VNF interface statistics?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-vnf-interface-statistics-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Monitoring - Wlan Client Info API from Cisco Catalyst SD-WAN — 7 operation(s) for monitoring - wlan client info.
  name: Cisco Catalyst SD-WAN Monitoring - Wlan Client Info API
  phrasing_intents:
  - id: getStatDataRawData_MonitoringWlanClientInfo_2603
    intent: Get raw WLAN client info statistics
    question: How do I pull raw statistics for wireless client info?
  - id: getStatsRawData_MonitoringWlanClientInfo_2604
    intent: Search raw WLAN client info with a POST body
    question: Can I send a complex query body to get raw WLAN client statistics?
  - id: getPostAggregationDataByQuery_MonitoringWlanClientInfo_3804
    intent: Aggregate WLAN client info with a POST body
    question: Can I POST a body to get aggregated WLAN client statistics?
  - id: getAggregationDataByQuery_MonitoringWlanClientInfo_3803
    intent: Aggregate WLAN client info by query
    question: How do I get aggregated WLAN client statistics for a time range?
  - id: getStatDataRawDataAsCSV_MonitoringWlanClientInfo_3003
    intent: Export raw WLAN client info as CSV
    question: Can I export raw WLAN client statistics as a CSV file?
  - id: getCount_MonitoringWlanClientInfo_3503
    intent: Count WLAN client info records
    question: How many WLAN client records match a given query?
  - id: getCountPost_MonitoringWlanClientInfo_3504
    intent: Count WLAN client info with a POST body
    question: Can I POST a body to count WLAN client statistics?
  - id: getStatDataFields_MonitoringWlanClientInfo_3303
    intent: List fields of WLAN client info statistics
    question: What fields are available in WLAN client statistics?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-monitoring-wlan-client-info-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The MSLA API from Cisco Catalyst SD-WAN — 6 operation(s) for msla.
  name: Cisco Catalyst SD-WAN MSLA API
  phrasing_intents:
  - id: releaseLicenses_Msla_1303
    intent: Release MSLA licenses from devices
    question: How do I release MSLA licenses from devices?
  - id: getMSLADevices_Msla_1303
    intent: List devices with MSLA subscriptions
    question: Which devices have an MSLA subscription?
  - id: getLicensesCompliance
    intent: Check MSLA license compliance
    question: Are my MSLA licenses compliant?
  - id: syncLicenses_Msla_1904
    intent: Sync MSLA licenses
    question: How do I sync MSLA subscriptions?
  - id: getAllTemplate
    intent: List MSLA templates
    question: What MSLA templates exist?
  - id: getSubscriptions_Msla_2304
    intent: List MSLA subscriptions for a template
    question: Which MSLA subscriptions apply to a template?
  - id: getSubscriptions_Msla_1603
    intent: List MSLA subscriptions for a virtual account
    question: What MSLA subscriptions does a virtual account have?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-msla-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The MultiCloud - Accounts API from Cisco Catalyst SD-WAN — 3 operation(s) for multicloud - accounts.
  name: Cisco Catalyst SD-WAN MultiCloud - Accounts API
  phrasing_intents:
  - id: getAllCloudAccounts
    intent: List cloud accounts across clouds
    question: Which cloud accounts are connected to my Catalyst SD-WAN?
  - id: validateAccountAdd
    intent: Add a cloud account
    question: How do I connect an AWS or Azure cloud account to Catalyst SD-WAN?
  - id: deleteAccount
    intent: Delete a cloud account
    question: How do I disconnect and remove a cloud account?
  - id: getCloudAccountDetails
    intent: Get a cloud account's details
    question: What credentials and settings are stored for a cloud account?
  - id: updateAccount
    intent: Update a cloud account's settings
    question: Can I rename a cloud account or change its billing ID?
  - id: validateAccountUpdateCredentials
    intent: Update a cloud account's credentials
    question: Can I rotate the AWS IAM or Azure credentials on an existing account?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-multicloud-accounts-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The MultiCloud - BranchConnect API from Cisco Catalyst SD-WAN — 3 operation(s) for multicloud - branchconnect.
  name: Cisco Catalyst SD-WAN MultiCloud - BranchConnect API
  phrasing_intents:
  - id: getCgwAttachedSites
    intent: List sites attached to a cloud gateway
    question: Which branch sites are attached to a given cloud gateway?
  - id: detachSites_MulticloudBranchconnect_4806
    intent: Detach sites from a cloud gateway
    question: How do I detach branch sites from a cloud gateway?
  - id: attachSites
    intent: Attach sites to a cloud gateway
    question: How do I attach branch sites to a cloud gateway?
  - id: tunnelScaling
    intent: Scale tunnels on a cloud gateway
    question: How do I scale the number of tunnels on a cloud gateway?
  - id: getWanInterfaceColors
    intent: List WAN interface colors
    question: What WAN interface colors are available?
  - id: getSites
    intent: List available sites
    question: Which sites are available to attach to a cloud gateway?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-multicloud-branchconnect-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The MultiCloud - CloudGateway API from Cisco Catalyst SD-WAN — 22 operation(s) for multicloud - cloudgateway.
  name: Cisco Catalyst SD-WAN MultiCloud - CloudGateway API
  phrasing_intents:
  - id: createCgw
    intent: Create a cloud gateway
    question: How do I create a cloud gateway for Azure?
  - id: getCgws
    intent: List cloud gateways
    question: Which cloud gateways are connected to my multicloud account?
  - id: getAvailabilityZones
    intent: List AWS availability zones for a cloud gateway
    question: Which AWS availability zones can I deploy my cloud gateway to?
  - id: createCloudGatewayConfigGroup
    intent: Create a config group for a cloud gateway
    question: How do I create a configuration group for a cloud gateway?
  - id: getNvaSecurityRules
    intent: Get a cloud gateway's network virtual appliance rules
    question: What security rules does my cloud gateway's network virtual appliance enforce?
  - id: updateNvaSecurityRules
    intent: Update a cloud gateway's network virtual appliance rules
    question: How do I change the security rules on a cloud gateway's network virtual appliance?
  - id: getAzureNetworkVirtualAppliances
    intent: List Azure VNet virtual appliances for a cloud gateway
    question: Which Azure Network Virtual Appliances are available for a cloud gateway deployment?
  - id: getAzureNvaSkuResources
    intent: List Azure network virtual appliance SKUs
    question: What network virtual appliance SKUs are available for a cloud gateway?
  phrasing_ops: 26
  slug: cisco-catalyst-sdwan-multicloud-cloudgateway-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The MultiCloud - General API from Cisco Catalyst SD-WAN — 13 operation(s) for multicloud - general.
  name: Cisco Catalyst SD-WAN MultiCloud - General API
  phrasing_intents:
  - id: audit
    intent: Run a multicloud audit
    question: How do I run an actual audit across my multicloud sites?
  - id: auditDryRun
    intent: Dry-run a multicloud audit
    question: Can I preview a multicloud audit without applying it?
  - id: getCloudConnectedSites_MulticloudGeneral_3903
    intent: List sites connected to a cloud
    question: Which sites have connectivity to a given cloud type?
  - id: getCwanCoreNetworkPolicy
    intent: Get the AWS Cloud WAN core network policy
    question: What is the core network policy for AWS Cloud WAN?
  - id: getWanDevices
    intent: List available WAN edge devices
    question: Which WAN edge devices are available to connect to?
  - id: getCloudDevices_MulticloudGeneral_3103
    intent: List cloud devices for a cloud type
    question: Which cloud devices does a given cloud type include?
  - id: getCloudRegions
    intent: List supported cloud regions
    question: Which cloud regions does the multicloud API support?
  - id: getSshKeyList
    intent: List SSH keys for a cloud account
    question: Which SSH keys are registered for a cloud account?
  phrasing_ops: 15
  slug: cisco-catalyst-sdwan-multicloud-general-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The MultiCloud - Global Settings API from Cisco Catalyst SD-WAN — 3 operation(s) for multicloud - global settings.
  name: Cisco Catalyst SD-WAN MultiCloud - Global Settings API
  phrasing_intents:
  - id: getSupportedInstanceSize
    intent: List Transit VPC instance sizes for a cloud
    question: Which instance sizes can I use for Transit VPC on AWS?
  - id: getGlobalSettings
    intent: Get multicloud global settings
    question: What global settings are configured for my multicloud deployment?
  - id: updateGlobalSettings
    intent: Update multicloud global settings
    question: How do I change the global settings of my multicloud deployment?
  - id: addGlobalSettings
    intent: Create multicloud global settings
    question: How do I set up global settings for a new multicloud deployment?
  - id: getSupportedSoftwareImageList
    intent: List software images supported for a cloud
    question: Which software images are supported on a cloud?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-multicloud-global-settings-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Accounts API from Cisco Catalyst SD-WAN — 6 operation(s) for multicloud interconnect - accounts.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Accounts API
  phrasing_intents:
  - id: getInterconnectAccounts
    intent: List Interconnect provider accounts
    question: Which Interconnect provider accounts are configured in vManage?
  - id: addInterconnectAccount
    intent: Add an Interconnect provider account
    question: How do I connect an Equinix or Megaport Interconnect account to vManage?
  - id: getInterconnectAccount
    intent: Get an Interconnect provider account
    question: What credentials are stored for one Interconnect provider account?
  - id: deleteInterconnectAccount
    intent: Delete an Interconnect provider account
    question: How do I disconnect an Interconnect provider account from vManage?
  - id: updateInterconnectAccount
    intent: Rename or redescribe an Interconnect account
    question: Can I change the name or description of an Interconnect provider account?
  - id: updateInterconnectAccountCredentials
    intent: Rotate credentials on an Interconnect account
    question: Can I rotate the credentials on an Interconnect provider account?
  - id: getInterconnectBillingAccounts
    intent: List billing accounts for an Interconnect account
    question: Which billing accounts are available for an Interconnect provider account?
  - id: updateInterconnectLocationInfo
    intent: Update Interconnect provider regions
    question: Which regions does an Interconnect provider account have available?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-multicloud-interconnect-accounts-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Cloud Resource Management API from Cisco Catalyst SD-WAN — 8 operation(s) for multicloud interconnect - cloud resource management.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Cloud Resource Management API
  phrasing_intents:
  - id: getGoogleCloudRouterAndAttachments
    intent: List Google Cloud Router and Attachments
    question: Which Google Cloud Router and attachments exist for my multicloud interconnect account?
  - id: getAwsTransitGateways
    intent: List AWS Transit Gateways
    question: What AWS Transit Gateways are available for my multicloud interconnect account?
  - id: getAzVirtualHubs
    intent: List Azure Virtual Hubs
    question: Which Azure Virtual Hubs exist for my multicloud interconnect account?
  - id: getAzVirtualWans
    intent: List Azure Virtual WANs
    question: What Azure Virtual WANs are configured for my multicloud interconnect account?
  - id: createAzVirtualWan
    intent: Create an Azure Virtual WAN
    question: How do I create a new Azure Virtual WAN for my multicloud interconnect account?
  - id: deleteAzVirtualWan
    intent: Delete an Azure Virtual WAN
    question: How do I delete an Azure Virtual WAN from my multicloud interconnect account?
  - id: getCloudConnectivityGateways
    intent: List Cloud Connectivity Gateways
    question: Which cloud connectivity gateways are configured for my multicloud interconnect account?
  - id: addCloudConnectivityGateway
    intent: Create a cloud connectivity gateway
    question: How do I create a Direct Connect Gateway between SD-WAN and AWS?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-multicloud-interconnect-cloud-resource-management-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Connectivity API from Cisco Catalyst SD-WAN — 14 operation(s) for multicloud interconnect - connectivity.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Connectivity API
  phrasing_intents:
  - id: getInterconnectOnRampGatewayConnections
    intent: List Cloud OnRamp gateway connections
    question: Which Cloud OnRamp gateway connections exist for my cloud account?
  - id: createInterconnectOnRampGatewayConnection
    intent: Create a Cloud OnRamp gateway connection
    question: How do I connect my cloud account to an Interconnect OnRamp gateway?
  - id: deleteInterconnectOnRampGatewayConnection
    intent: Delete a Cloud OnRamp gateway connection
    question: How do I remove a Cloud OnRamp gateway connection?
  - id: getInterconnectOnRampGatewayConnection
    intent: Get a Cloud OnRamp gateway connection
    question: What are the details of one Cloud OnRamp gateway connection?
  - id: updateInterconnectOnRampGatewayConnection
    intent: Update a Cloud OnRamp gateway connection
    question: Can I change the settings of an existing Cloud OnRamp gateway connection?
  - id: getInterconnectOnRampGatewayConnectionResources
    intent: List resources used by a Cloud OnRamp connection
    question: Which cloud resources back a Cloud OnRamp gateway connection?
  - id: getInterconnectMappingTags
    intent: Get Interconnect VPC/VNET mapping tags
    question: What VPC or VNET mapping tags are configured for Interconnect?
  - id: getInterconnectDeviceLinks
    intent: List Interconnect device links
    question: Which Interconnect device links are configured in vManage?
  phrasing_ops: 26
  slug: cisco-catalyst-sdwan-multicloud-interconnect-connectivity-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Entitlement API from Cisco Catalyst SD-WAN — 1 operation(s) for multicloud interconnect - entitlement.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Entitlement API
  phrasing_intents:
  - id: getInterconnectLicenses
    intent: Get interconnect licenses
    question: What licenses are available for a multicloud interconnect account?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-multicloud-interconnect-entitlement-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Gateways API from Cisco Catalyst SD-WAN — 11 operation(s) for multicloud interconnect - gateways.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Gateways API
  phrasing_intents:
  - id: getInterconnectGateways
    intent: List Interconnect gateways
    question: Which Interconnect gateways are deployed for a cloud provider?
  - id: createInterconnectGateway
    intent: Create an Interconnect gateway
    question: How do I deploy a new Interconnect gateway for a cloud provider?
  - id: createInterconnectGatewayConfigGroup
    intent: Start a config group for an Interconnect gateway
    question: How do I create a config group for an Interconnect gateway?
  - id: getInterconnectGatewayImageNames
    intent: List Interconnect gateway software images
    question: Which software images can I deploy on an Interconnect gateway?
  - id: getInterconnectGatewayInstanceSizes
    intent: List Interconnect gateway instance sizes
    question: What instance sizes are available for Interconnect gateways?
  - id: pushInterconnectGatewayConfig
    intent: Push configuration to an Interconnect gateway
    question: How do I push a config change to an Interconnect gateway?
  - id: getInterconnetGatewayTypes
    intent: List Interconnect gateway solution types
    question: What Interconnect gateway solution types does a provider support?
  - id: updateInterconnectGateway_MulticloudInterconnectGateways_6103
    intent: Edit an Interconnect gateway (legacy endpoint)
    question: How do I edit an Interconnect gateway using the older vManage endpoint?
  phrasing_ops: 14
  slug: cisco-catalyst-sdwan-multicloud-interconnect-gateways-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - General API from Cisco Catalyst SD-WAN — 5 operation(s) for multicloud interconnect - general.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - General API
  phrasing_intents:
  - id: getInterconnectDashboard
    intent: View the multicloud interconnect dashboard
    question: What does the multicloud interconnect dashboard show?
  - id: getInterconnectIpTransit
    intent: Check interconnect IP transit capacity
    question: How many megabits of IP transit does my interconnect provider support?
  - id: getInterconnectSshKeys
    intent: Get interconnect provider SSH keys
    question: Where do I get the SSH keys for my interconnect provider?
  - id: getInterconnectTypes
    intent: List supported interconnect providers
    question: Which cloud providers can I connect to with multicloud interconnect?
  - id: updateInterconnectConfigGroupTopology
    intent: Update an interconnect config group's topology
    question: How do I change the topology of an interconnect config group?
  - id: getInterconnectConfigGroupTopology
    intent: Get an interconnect config group's topology
    question: What is the current topology of my interconnect config group?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-multicloud-interconnect-general-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Global Settings API from Cisco Catalyst SD-WAN — 2 operation(s) for multicloud interconnect - global settings.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Global Settings API
  phrasing_intents:
  - id: getInterconnectColors
    intent: List colors available for an interconnect tunnel
    question: Which colors can I use for an interconnect loopback tunnel?
  - id: addInterconnectGlobalSettings
    intent: Add Interconnect global settings
    question: How do I provision Interconnect provider settings with a BGP ASN and gateway solution?
  - id: getInterconnectGlobalSettings
    intent: Get the interconnect provider's global settings
    question: What global settings are configured for my interconnect provider?
  - id: updateInterconnectGlobalSettings
    intent: Update Interconnect global settings
    question: How do I change the BGP ASN or instance size for Interconnect provider settings?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-multicloud-interconnect-global-settings-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Monitoring API from Cisco Catalyst SD-WAN — 5 operation(s) for multicloud interconnect - monitoring.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Monitoring API
  phrasing_intents:
  - id: getAllInterconnectWidgets
    intent: List all Interconnect widgets
    question: What Interconnect widgets are available for my multicloud interconnect?
  - id: getMonitoringInterconnectConnectedSites
    intent: List sites connected to an Interconnect
    question: Which sites are connected to my Cloud OnRamp for SaaS interconnect?
  - id: getMonitoringInterconnectDevices
    intent: List devices of an Interconnect
    question: What devices are part of my Cloud OnRamp for SaaS interconnect?
  - id: getMonitoringInterconnectGateways
    intent: List gateways of an Interconnect
    question: Which gateways does my Cloud OnRamp for SaaS interconnect use?
  - id: getInterconnectWidget
    intent: Get an Interconnect widget
    question: Where can I see the widget for my Cloud OnRamp for SaaS interconnect?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-multicloud-interconnect-monitoring-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Resource Audit API from Cisco Catalyst SD-WAN — 1 operation(s) for multicloud interconnect - resource audit.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Resource Audit API
  phrasing_intents:
  - id: getAuditReport
    intent: Generate a multicloud interconnect audit report
    question: Which Cloud OnRamp for SaaS or MultiCloud interconnects are configured?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-multicloud-interconnect-resource-audit-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Service Sw package types API from Cisco Catalyst SD-WAN — 1 operation(s) for multicloud interconnect - service sw package types.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Service Sw package types API
  phrasing_intents:
  - id: getInterconnectServiceSwPkg
    intent: Get interconnect service software package types
    question: What software package types are available for a multicloud interconnect service?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-multicloud-interconnect-service-sw-package-types-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multicloud Interconnect - Services API from Cisco Catalyst SD-WAN — 1 operation(s) for multicloud interconnect - services.
  name: Cisco Catalyst SD-WAN Multicloud Interconnect - Services API
  phrasing_intents:
  - id: getInterconnectServices
    intent: Get multicloud interconnect service info
    question: What is the status of my Cloud OnRamp for SaaS interconnect service?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-multicloud-interconnect-services-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The MultiCloud - Mapping API from Cisco Catalyst SD-WAN — 7 operation(s) for multicloud - mapping.
  name: Cisco Catalyst SD-WAN MultiCloud - Mapping API
  phrasing_intents:
  - id: processMapping
    intent: Enable multicloud mapping
    question: How do I enable a multicloud mapping for a cloud type?
  - id: getMappingMatrix
    intent: Get the multicloud mapping matrix
    question: What does the multicloud mapping matrix look like for a cloud type?
  - id: getDefaultMappingValues
    intent: Get default mapping values for a cloud type
    question: What default values are used for a multicloud mapping?
  - id: getMappingStatus
    intent: Get multicloud mapping status
    question: Is multicloud mapping enabled for my cloud type?
  - id: getMappingSummary
    intent: Summarize multicloud mappings
    question: Which multicloud mappings are enabled?
  - id: getMappingTags
    intent: List cloud gateway types for a cloud type
    question: Which cloud gateway types can I use for a cloud type?
  - id: getMappingVpns
    intent: List multicloud VPN gateways
    question: Which multicloud VPN gateways are configured?
  - id: getCgwAssociatedMappings
    intent: List mappings associated with a cloud gateway
    question: Which multicloud mappings are attached to a cloud gateway?
  phrasing_ops: 8
  slug: cisco-catalyst-sdwan-multicloud-mapping-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The MultiCloud - Tagging API from Cisco Catalyst SD-WAN — 4 operation(s) for multicloud - tagging.
  name: Cisco Catalyst SD-WAN MultiCloud - Tagging API
  phrasing_intents:
  - id: getHostVpcs
    intent: List host VPCs in a multicloud region
    question: Which host VPCs exist in my multicloud account?
  - id: getVpcTags
    intent: List VPC tags
    question: What tags are applied to my multicloud VPCs?
  - id: editTag
    intent: Edit the VPCs a tag covers
    question: How do I change which VPCs a tag applies to?
  - id: hostVpcTagging
    intent: Tag a multi-cloud VPC
    question: How do I tag a VPC in a multi-cloud setup?
  - id: rebalanceVnets
    intent: Rebalance VPCs across a tag
    question: How do I redistribute VPCs under a tag across a region?
  - id: unTag
    intent: Delete a VPC tag
    question: How do I delete a VPC tag I no longer use?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-multicloud-tagging-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Multitenant APIs - Provider API from Cisco Catalyst SD-WAN — 19 operation(s) for multitenant apis - provider.
  name: Cisco Catalyst SD-WAN Multitenant APIs - Provider API
  phrasing_intents:
  - id: createTenant
    intent: Create a tenant
    question: How do I create a new tenant in multitenant vManage?
  - id: updateTenantBulk
    intent: Update many tenants at once
    question: Can I bulk update several tenants in one call?
  - id: getAllTenants
    intent: List all tenants
    question: Which tenants exist in my multitenant vManage?
  - id: createTenantAsync
    intent: Create a tenant asynchronously
    question: Can I create a tenant without waiting for it to finish?
  - id: createTenantAsyncBulk
    intent: Create multiple tenants asynchronously
    question: Can I create dozens of tenants on vManage in one request?
  - id: deleteTenantAsyncBulk
    intent: Delete tenants in bulk asynchronously
    question: Can I delete several tenants without waiting?
  - id: getTenantHostingCapacity
    intent: Check how many tenants vManage can host
    question: What is the maximum number of tenants vManage can host?
  - id: relocateAllTenantsFromVsmart
    intent: Move all tenants off a vSmart
    question: Can I move every tenant off a vSmart to another vSmart?
  phrasing_ops: 25
  slug: cisco-catalyst-sdwan-multitenant-apis-provider-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Network Settings API from Cisco Catalyst SD-WAN — 3 operation(s) for network settings.
  name: Cisco Catalyst SD-WAN Network Settings API
  phrasing_intents:
  - id: getCybervisionCentersForNetworkHierarchyNode
    intent: List CyberVision centers in a hierarchy
    question: Which CyberVision centers are configured in my network hierarchy?
  - id: createCybervisionCenterForNetworkHierarchyNode
    intent: Add a CyberVision center to a hierarchy
    question: How do I add a CyberVision center to a network hierarchy?
  - id: GetCybervisionCenterIDByName
    intent: Look up a CyberVision center ID by name
    question: What is the ID of a CyberVision center given its name?
  - id: deleteCybervisionCenterForNetworkHierarchyNode
    intent: Delete a CyberVision center from a hierarchy
    question: How do I remove a CyberVision center from a network hierarchy?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-network-settings-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Overview - Cellular API from Cisco Catalyst SD-WAN — 4 operation(s) for overview - cellular.
  name: Cisco Catalyst SD-WAN Overview - Cellular API
  phrasing_intents:
  - id: cellularCountDashlet
    intent: Count cellular connections
    question: How many cellular connections are up right now?
  - id: dataUsage
    intent: Show cellular data usage
    question: How much cellular data have my devices used in the last N hours?
  - id: cellularCountDashletDetails
    intent: List cellular connection details
    question: What are the details of each cellular connection?
  - id: cellularHealthDashlet
    intent: Check cellular health
    question: Is the cellular health of my devices good right now?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-overview-cellular-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Overview - PPL API from Cisco Catalyst SD-WAN — 3 operation(s) for overview - ppl.
  name: Cisco Catalyst SD-WAN Overview - PPL API
  phrasing_intents:
  - id: pplDashlet
    intent: Show PPL performance dashlet
    question: How is PPL performing across my network?
  - id: detailList
    intent: Get policy performance list details
    question: How do I see policy performance metrics for the last few hours?
  - id: segmentDetail
    intent: Show PPL segment detail
    question: What PPL segment detail is available for a sender and receiver?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-overview-ppl-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Partner - ACI Policy Builder API from Cisco Catalyst SD-WAN — 5 operation(s) for partner - aci policy builder.
  name: Cisco Catalyst SD-WAN Partner - ACI Policy Builder API
  phrasing_intents:
  - id: getACIDefinitions
    intent: List ACI policy definitions
    question: What ACI policy definitions are available for partner integrations?
  - id: createDscpMappings
    intent: Create DSCP mappings for a partner
    question: How do I add a DSCP mapping for a partner?
  - id: deleteDscpMappings
    intent: Delete DSCP mappings for a partner
    question: Can I remove the DSCP mappings for a partner?
  - id: getDscpMappings
    intent: Get DSCP mappings for a partner
    question: What DSCP mappings exist for my partner?
  - id: getEvents_PartnerAciPolicyBuilder_3803
    intent: Get ACI policy builder events
    question: What events has the ACI policy builder recorded for my partner?
  - id: getDataPrefixMappings
    intent: Get data prefix mappings for a partner
    question: What data prefix mappings exist for my partner?
  - id: setDataPrefixMappings
    intent: Set data prefix mappings for a partner
    question: How do I create data prefix mappings for a partner?
  - id: getDataPrefixSequences
    intent: Get data prefix sequences
    question: What data prefix sequences are available?
  phrasing_ops: 8
  slug: cisco-catalyst-sdwan-partner-aci-policy-builder-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Partner - DNAC SDA API API from Cisco Catalyst SD-WAN — 6 operation(s) for partner - dnac sda api.
  name: Cisco Catalyst SD-WAN Partner - DNAC SDA API
  phrasing_intents:
  - id: createSDAConfig
    intent: Enable SDA on a device
    question: How do I enable SDA on a device for my partner?
  - id: getSDAEnabledDevices
    intent: List SDA-enabled devices for a partner
    question: Which devices have SDA enabled for my partner?
  - id: getDeviceDetails
    intent: Get details of an SDA device
    question: What is the SDA configuration of a specific device?
  - id: createSDAConfigFromNetconf
    intent: Create SDA config from a NetConf device
    question: Can I create an SDA configuration from a device's NetConf config?
  - id: getSitesForPartner
    intent: List SDA sites for a partner
    question: Which SDA sites belong to my partner?
  - id: getOverlayVPNList
    intent: List overlay VPNs
    question: What overlay VPNs are available?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-partner-dnac-sda-api-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Partner - Registration API from Cisco Catalyst SD-WAN — 7 operation(s) for partner - registration.
  name: Cisco Catalyst SD-WAN Partner - Registration API
  phrasing_intents:
  - id: getPartners
    intent: List all NMS partners
    question: Which network management partners are registered?
  - id: getVPNList
    intent: List all VPNs
    question: What VPNs are configured?
  - id: registerPartner
    intent: Register an NMS partner
    question: How do I register a new network management partner?
  - id: getPartnersByPartnerType
    intent: List NMS partners of a type
    question: Which NMS partners are of a given partner type?
  - id: mapDevices
    intent: Map devices to a partner
    question: How do I map devices to a partner's NMS instance?
  - id: getPartnerDevices
    intent: List devices mapped to a partner
    question: Which devices are mapped to a partner's NMS instance?
  - id: unmapDevices
    intent: Unmap all devices from a partner
    question: How do I unmap every device from a partner's NMS instance?
  - id: deleteDeviceMapping
    intent: Unmap specific devices from a partner
    question: How do I unmap only certain devices from a partner?
  phrasing_ops: 12
  slug: cisco-catalyst-sdwan-partner-registration-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Partner - WCM Configs API from Cisco Catalyst SD-WAN — 1 operation(s) for partner - wcm configs.
  name: Cisco Catalyst SD-WAN Partner - WCM Configs API
  phrasing_intents:
  - id: pushNetconfConfigs
    intent: Push NETCONF device configs to an NMS
    question: How do I push NETCONF configuration to a network management system?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-partner-wcm-configs-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Policy - Policy Group API from Cisco Catalyst SD-WAN — 8 operation(s) for policy - policy group.
  name: Cisco Catalyst SD-WAN Policy - Policy Group API
  phrasing_intents:
  - id: CreatePolicyGroup
    intent: Create a policy group
    question: How do I create a new policy group for a solution?
  - id: GetPolicyGroupBySolution
    intent: List policy groups for a solution
    question: Which policy groups exist for a given solution?
  - id: GetPolicyGroup
    intent: Get a policy group
    question: What are the details of one policy group?
  - id: EditPolicyGroup
    intent: Update a policy group
    question: How do I rename or redescribe an existing policy group?
  - id: DeletePolicyGroup
    intent: Delete a policy group
    question: How do I delete a policy group?
  - id: GetPolicyGroupAssociation
    intent: List devices in a policy group
    question: Which devices are associated with a policy group?
  - id: UpdatePolicyGroupAssociation
    intent: Move devices between policy groups
    question: How do I move devices from one policy group to another?
  - id: DeletePolicyGroupAssociation
    intent: Remove devices from a policy group
    question: How do I remove devices from a policy group?
  phrasing_ops: 16
  slug: cisco-catalyst-sdwan-policy-policy-group-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Protocol Pack Compliance API from Cisco Catalyst SD-WAN — 15 operation(s) for protocol pack compliance.
  name: Cisco Catalyst SD-WAN Protocol Pack Compliance API
  phrasing_intents:
  - id: getAllSDAVCDevice
    intent: Get all SDAVC device compliance details
    question: Which devices in my SDAVC network are compliant with the protocol pack?
  - id: getDefaultApplicationComplianceDetails
    intent: Get default application name compliance details
    question: What does the default application name compliance check look for?
  - id: initiateApplicationComplianceCheck
    intent: Start an application name compliance check
    question: How do I kick off a compliance check for application names?
  - id: isApplicationComplianceDetected
    intent: Check if application name compliance is detected
    question: Has any application name compliance been detected in the system?
  - id: getApplicationComplianceStatus
    intent: Get an application name compliance task status
    question: Is my application name compliance check done yet?
  - id: getApplicationComplianceDetails
    intent: Get application name compliance details for a task
    question: What did the application name compliance check find for a specific task?
  - id: getCustomApplicationList
    intent: List custom applications
    question: Which custom applications are defined in my SDAVC network?
  - id: getNonCompliantDevicesForProtocolPack_ProtocolPackCompliance_5104
    intent: Find non-compliant devices for a protocol pack
    question: Which devices fail a protocol pack compliance check for a given protocol pack?
  phrasing_ops: 15
  slug: cisco-catalyst-sdwan-protocol-pack-compliance-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Protocol Pack Maintenance API from Cisco Catalyst SD-WAN — 13 operation(s) for protocol pack maintenance.
  name: Cisco Catalyst SD-WAN Protocol Pack Maintenance API
  phrasing_intents:
  - id: getAllProtocolPacks
    intent: List all protocol packs
    question: Which protocol packs are available on my SDAVC?
  - id: getBaseSystemPack
    intent: Get the base protocol pack
    question: What does the base system protocol pack contain?
  - id: getDefaultSystemPack
    intent: Get the default protocol pack
    question: What is the default system protocol pack?
  - id: getLatestSystemPack
    intent: Get the latest protocol pack
    question: Which protocol pack is the current latest version?
  - id: upgradeProtocolPack
    intent: Deploy a protocol pack to devices
    question: How do I deploy a new protocol pack to my devices?
  - id: cancelScheduledDeployJob
    intent: Cancel a scheduled protocol pack deploy
    question: How do I cancel a protocol pack upgrade that is scheduled?
  - id: getDeployJobStatus_ProtocolPackMaintenance_4703
    intent: Check active protocol pack deploy jobs
    question: Is there an active protocol pack deployment job?
  - id: getDeployJobStatus_ProtocolPackMaintenance_5403
    intent: Check a protocol pack deploy job by UUID
    question: How do I check the upgrade status of a specific protocol pack job?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-protocol-pack-maintenance-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - AAA API from Cisco Catalyst SD-WAN — 7 operation(s) for real-time monitoring - aaa.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - AAA API
  phrasing_intents:
  - id: getAAAservers
    intent: Get AAA servers on a device
    question: Which AAA servers are configured on a vManage device?
  - id: getAAAUsers
    intent: Get users configured for AAA
    question: Who are the users configured for AAA on a device?
  - id: getACLMatchCounterUsers
    intent: Get ACL match counters
    question: How many times has each ACL been matched on a device?
  - id: getLoggingFromDevice
    intent: Get real-time logs from a device
    question: What is the real-time logging output from a device?
  - id: getUnclaimedVedges
    intent: List unclaimed vEdge devices
    question: Which vEdge devices are still unclaimed by a vManage?
  - id: getUsersFromDevice
    intent: Get users on a device
    question: Who are the local users on a device?
  - id: getAllDeviceUsers
    intent: List all users on a device
    question: Can I get a complete list of every user on a device?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-real-time-monitoring-aaa-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - App Hosting API from Cisco Catalyst SD-WAN — 8 operation(s) for real-time monitoring - app hosting.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - App Hosting API
  phrasing_intents:
  - id: getAppHostingAttachedDevices
    intent: List devices attached to app hosting
    question: Which devices are attached to app hosting on a device?
  - id: getAppHostingDetails
    intent: Get app hosting details
    question: What are the details of app hosting on a device?
  - id: getAppHostingGuestRoutes
    intent: List app hosting guest routes
    question: Which guest routes are configured for app hosting?
  - id: getAppHostingNetworkDevices
    intent: List app hosting network interfaces
    question: What network interfaces does app hosting use?
  - id: getAppHostingNetworkUtils
    intent: Get app hosting network utilization
    question: How much network bandwidth is app hosting using?
  - id: getAppHostingProcesses
    intent: List app hosting processes
    question: Which processes are running for app hosting?
  - id: getAppHostingStorageUtils
    intent: Get app hosting storage utilization
    question: How much storage is app hosting using?
  - id: getAppHostingUtilization
    intent: Get overall app hosting resource utilization
    question: What is the overall app hosting resource utilization on a device?
  phrasing_ops: 8
  slug: cisco-catalyst-sdwan-real-time-monitoring-app-hosting-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - App Logs API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - app logs.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - App Logs API
  phrasing_intents:
  - id: getAppLogFlowCount
    intent: Count application log flows on a device
    question: How many application log flows are there on a device right now?
  - id: getAppLogFlows
    intent: List application log flows on a device
    question: What application log flows are coming in from a device?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-app-logs-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Application-Aware Route API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - application-aware route.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Application-Aware Route API
  phrasing_intents:
  - id: createAppRouteSlaClassList
    intent: List application-aware SLA classes
    question: What SLA classes are configured for application-aware routing?
  - id: createAppRouteStatisticsList
    intent: Get application-aware routing statistics
    question: How is application-aware routing performing between two systems?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-application-aware-route-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Appqoe API from Cisco Catalyst SD-WAN — 16 operation(s) for real-time monitoring - appqoe.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Appqoe API
  phrasing_intents:
  - id: createAppqoeActiveFlowIdDetails
    intent: Get active AppQoE flow details
    question: How do I see the active flow details for a flow ID on a device?
  - id: getAppqoeHputStats
    intent: Get AppQoE HPUT statistics
    question: What HPUT statistics does AppQoE report for a device?
  - id: getAppqoeNatStats
    intent: Get AppQoE NAT statistics
    question: What NAT statistics does AppQoE report for a device?
  - id: getAppqoeRmResources
    intent: Get AppQoE Resource Manager resources
    question: Which Resource Manager resources are available on a device?
  - id: getAppqoeRMStats
    intent: Get AppQoE Resource Manager statistics
    question: What Resource Manager statistics does AppQoE report for a device?
  - id: getAppqoeServicesStatus
    intent: Get AppQoE services status
    question: Are the AppQoE services up on a device?
  - id: getAppqoeSppiPipeStats
    intent: Get AppQoE SPPi pipe statistics
    question: What SPPi pipe statistics does AppQoE report for a device?
  - id: getAppqoeSppiQueueStats
    intent: Get AppQoE SPPi queue statistics
    question: What SPPi queue statistics does AppQoE report for a device?
  phrasing_ops: 16
  slug: cisco-catalyst-sdwan-real-time-monitoring-appqoe-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - ARP API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - arp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - ARP API
  phrasing_intents:
  - id: getARPInterface
    intent: Get ARP interfaces in real time
    question: How do I see the ARP table for a device right now?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-arp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - BFD API from Cisco Catalyst SD-WAN — 14 operation(s) for real-time monitoring - bfd.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - BFD API
  phrasing_intents:
  - id: createBFDHistoryList
    intent: Get BFD session history for a device
    question: How do I see the BFD session history for a vManage device?
  - id: createBFDLinkList
    intent: List BFD peer connections on a device
    question: Which BFD neighbors are up on a device?
  - id: createBFDSessions
    intent: Get real-time BFD sessions
    question: What BFD sessions are up right now on a device?
  - id: getBFDSiteStateDetail
    intent: Get detailed BFD state per site
    question: What is the BFD state for each site?
  - id: getBFDSitesSummary
    intent: Summarize BFD state across sites
    question: How are BFD sessions doing across all sites?
  - id: getDeviceBFDStateSummary
    intent: Summarize BFD state for a device
    question: What is the overall BFD state of a device?
  - id: getDeviceBFDStateSummaryTloc
    intent: Summarize BFD state by tloc color
    question: Can I see BFD state broken down by transport location color?
  - id: getDeviceTlocToIntfList
    intent: Map tloc colors to interfaces on a device
    question: Which transport location colors map to which interfaces on a device?
  phrasing_ops: 14
  slug: cisco-catalyst-sdwan-real-time-monitoring-bfd-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - BGP API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring - bgp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - BGP API
  phrasing_intents:
  - id: createBGPNeighborsList
    intent: List BGP neighbors on a device
    question: Which BGP neighbors are up on a specific device?
  - id: createBGPRoutesList
    intent: List BGP routes on a device
    question: What BGP routes does a device have for a given prefix?
  - id: createBGPSummary
    intent: Get BGP summary for a device
    question: What is the BGP summary state for a device?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-bgp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Bridge API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring - bridge.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Bridge API
  phrasing_intents:
  - id: getBridgeInterfaceList
    intent: List bridge interfaces on a device
    question: Which bridge interfaces exist on a Catalyst SD-WAN device?
  - id: getBridgeInterfaceMac
    intent: Look up a bridge interface MAC address
    question: How do I find the MAC address of a bridge interface on a device?
  - id: getBridgeInterfaceTable
    intent: Get the bridge interface table
    question: What is the bridge interface table for a device?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-bridge-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Cellular AON Ipsec Interface API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - cellular aon ipsec interface .
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Cellular AON Ipsec Interface API
  phrasing_intents:
  - id: getAONIpsecInterfaceCountersInfo
    intent: Get IPsec interface counters for a cellular device
    question: How many IPsec packets are being dropped on a cellular LTE interface?
  - id: getAONIpsecInterfaceSessionnfo
    intent: Get IPsec interface session info for a cellular device
    question: What IPsec sessions are active on a cellular LTE interface?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-cellular-aon-ipsec-interface-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Cellular API from Cisco Catalyst SD-WAN — 10 operation(s) for real-time monitoring - cellular.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Cellular API
  phrasing_intents:
  - id: createCellularConnectionList
    intent: List cellular connections on a device
    question: Which cellular connections are active on my SD-WAN device?
  - id: createHardwareList_RealTimeMonitoringCellular_2503
    intent: List cellular hardware on a device
    question: What cellular hardware is installed on my device?
  - id: createModemList
    intent: List cellular modems on a device
    question: Which cellular modems are on my device?
  - id: createNetworkList_RealTimeMonitoringCellular_2403
    intent: List cellular networks on a device
    question: Which cellular networks does my device see?
  - id: createProfileList
    intent: List cellular profiles on a device
    question: What cellular profiles are configured on my device?
  - id: createRadioList_RealTimeMonitoringCellular_2203
    intent: List cellular radio settings on a device
    question: What are the cellular radio settings on my device?
  - id: createSessionsList
    intent: List cellular sessions on a device
    question: Which cellular sessions are active on my device?
  - id: getCellularStatusList
    intent: Get cellular status on a device
    question: What is the current cellular status of my device?
  phrasing_ops: 10
  slug: cisco-catalyst-sdwan-real-time-monitoring-cellular-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Cellular EIOLTE Connection Service API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - cellular eiolte connection service.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Cellular EIOLTE Connection Service API
  phrasing_intents:
  - id: getEiolteConnectionInfo
    intent: Get eIoLTE connection info
    question: How is the eIoLTE connection performing on a device?
  - id: getEiolteRadioInfo
    intent: Get eIoLTE radio info
    question: What radio information does the eIoLTE modem report?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-cellular-eiolte-connection-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Cellular EIOLTE Hardware Service API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - cellular eiolte hardware service .
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Cellular EIOLTE Hardware Service API
  phrasing_intents:
  - id: getEiolteHardwareInfo
    intent: Get eIoT LTE hardware info
    question: What is the hardware information for my eIoT LTE device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-cellular-eiolte-hardware-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Cellular EIOLTE Network Service API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - cellular eiolte network service.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Cellular EIOLTE Network Service API
  phrasing_intents:
  - id: getEiolteNetworkInfo
    intent: Get eIoLTE network info for a device
    question: What LTE network info does a device report for eIoLTE?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-cellular-eiolte-network-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Cellular EIOLTE Sim Service API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - cellular eiolte sim service.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Cellular EIOLTE Sim Service API
  phrasing_intents:
  - id: getEiolteSimInfo
    intent: Get eIoLTE SIM info for a device
    question: What eIoLTE SIM information is available for a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-cellular-eiolte-sim-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - CFM API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - cfm.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - CFM API
  phrasing_intents:
  - id: getMpDatabase
    intent: Get the CFM maintenance point database
    question: What is the CFM maintenance point database on a device?
  - id: getMpLocalMep
    intent: List local MEPs on a device
    question: Which local maintenance endpoints are configured on a device?
  - id: getMpLocalMip
    intent: List local MIPs on a device
    question: What local maintenance intermediate points exist on a device?
  - id: getMpRemoteMep
    intent: List remote MEPs on a device
    question: Which remote maintenance endpoints are reachable from a device?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-cfm-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - CloudExpress API from Cisco Catalyst SD-WAN — 5 operation(s) for real-time monitoring - cloudexpress.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - CloudExpress API
  phrasing_intents:
  - id: createApplicationsDetailList
    intent: List Cloud Express applications with detail
    question: What application traffic is seen on my Cloud Express devices in real time?
  - id: createApplicationsList
    intent: List Cloud Express applications
    question: Is Cloud Express showing any applications on my device right now?
  - id: createGatewayExitsList
    intent: List CloudX gateway exits for a device
    question: Which gateway exits are configured on a CloudX device?
  - id: createLbApplicationsList
    intent: List Cloud Express load balancing applications
    question: Which load balancing applications are Cloud Express traffic shaping?
  - id: createLocalExitsList
    intent: List CloudX local exits for a device
    question: Which local exits are configured on a CloudX device?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-real-time-monitoring-cloudexpress-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Commit List API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - commit list.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Commit List API
  phrasing_intents:
  - id: getDeviceConfigurationCommitList
    intent: List configuration commits for a device
    question: Which configuration commits have been made on a specific device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-commit-list-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Container Lifecycle API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - container lifecycle.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Container Lifecycle API
  phrasing_intents:
  - id: createDeviceContainersInfo
    intent: Get real-time container info for a device
    question: How do I get real-time container information for a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-container-lifecycle-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Crash Log API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - crash log.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Crash Log API
  phrasing_intents:
  - id: getDeviceCrashLogs
    intent: Get crash logs for one device
    question: What crash logs are available on a single device?
  - id: getAllDeviceCrashLogs
    intent: Get crash logs for all devices
    question: Can I collect crash logs from every device at once?
  - id: getDeviceCrashInformation
    intent: Get a device crash log file
    question: How do I download a specific crash log file from a device?
  - id: getDeviceCrashLogsSynced
    intent: Synchronously fetch crash logs for one device
    question: Can I fetch crash logs from a device synchronously?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-crash-log-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Device API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - device.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Device API
  phrasing_intents:
  - id: getIpv6Data
    intent: Get IPv6 neighbor discovery data for a device
    question: How do I see IPv6 neighbor discovery data for a specific device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-device-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Device Control API from Cisco Catalyst SD-WAN — 22 operation(s) for real-time monitoring - device control.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Device Control API
  phrasing_intents:
  - id: getAffinityConfig
    intent: Get a device's affinity config
    question: How do I see the affinity configuration of a vEdge device?
  - id: getAffinityStatus
    intent: Get a device's affinity status
    question: Is a device currently in affinity with its vSmart controller?
  - id: createRealTimeConnectionList_RealTimeMonitoringDeviceControl_2703
    intent: List real-time connections to a peer
    question: Which peers is a device connected to in real time?
  - id: createConnectionHistoryListRealTime
    intent: List a device's connection history
    question: What has a device's connection history looked like over time?
  - id: createRealTimeConnectionList_RealTimeMonitoringDeviceControl_3103
    intent: Get real-time connections to a peer
    question: How do I see a device's current connections to a peer in real time?
  - id: getTotalCountForDeviceStates
    intent: Count devices in control states
    question: How many vEdge and vSmart devices are in each control state?
  - id: createLinkList
    intent: List links in a device state
    question: Which links are up or down on a device?
  - id: createLocalPropertiesListListRealTIme
    intent: Get a device's local properties
    question: What local properties does a device report?
  phrasing_ops: 22
  slug: cisco-catalyst-sdwan-real-time-monitoring-device-control-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Device Feature List API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - device feature list.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Device Feature List API
  phrasing_intents:
  - id: getFeatureList
    intent: Get a device's feature list in real time
    question: Which features are running on a device right now?
  - id: getSyncedFeatureList
    intent: Get a device's feature list synchronously
    question: Can I get a device's feature list in a synchronous call?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-device-feature-list-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Device System Stats API from Cisco Catalyst SD-WAN — 9 operation(s) for real-time monitoring - device system stats.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Device System Stats API
  phrasing_intents:
  - id: getStatsRawData_RealTimeMonitoringDeviceSystemStats_1804
    intent: Get real-time device system stats raw data
    question: Can I pull raw real-time system stats for my SD-WAN devices?
  - id: getStatDataRawData_RealTimeMonitoringDeviceSystemStats_1803
    intent: Get raw system stats via GET
    question: Can I fetch raw system statistics with a GET request and a query filter?
  - id: getAggregationDataByQuery_RealTimeMonitoringDeviceSystemStats_3003
    intent: Get aggregated system stats by query
    question: Can I get aggregated system statistics for a time range?
  - id: getPostAggregationDataByQuery_RealTimeMonitoringDeviceSystemStats_3004
    intent: Get aggregated system stats by POST
    question: Can I post a query to get aggregated system statistics?
  - id: createDeviceSystemCPUStat
    intent: Get CPU stats for a device
    question: Can I pull CPU utilization statistics for a specific device?
  - id: getStatDataRawDataAsCSV_RealTimeMonitoringDeviceSystemStats_2203
    intent: Get raw system stats as CSV
    question: Can I export raw system statistics as CSV?
  - id: getCountPost_RealTimeMonitoringDeviceSystemStats_2704
    intent: Count system stats by POST
    question: Can I post a query to count system statistics?
  - id: getCount_RealTimeMonitoringDeviceSystemStats_2703
    intent: Count system stats matching a query
    question: How many system statistics match a given filter?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-real-time-monitoring-device-system-stats-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - DHCP API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - dhcp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - DHCP API
  phrasing_intents:
  - id: getDHCPClient
    intent: Get DHCP client information for a device
    question: How do I see which DHCP clients a device has?
  - id: getDHCPInterface
    intent: Get DHCP interfaces on a device
    question: Which DHCP interfaces are configured on a device?
  - id: getDHCPServer
    intent: Get DHCP server information for a device
    question: How do I see the DHCP server configuration on a device?
  - id: getDHCPv6Interface
    intent: Get DHCPv6 interfaces on a device
    question: Which DHCPv6 interfaces are configured on a device?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-dhcp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Dns Defense API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - dns defense.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Dns Defense API
  phrasing_intents:
  - id: getDnsDefenseDeviceRegistration
    intent: Check DNS defense device registration
    question: Is a particular device registered for DNS defense?
  - id: getDnsDefenseInfo
    intent: Get DNS defense info for a device
    question: What DNS defense info is available for a device?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-dns-defense-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - DOT1x API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring - dot1x.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - DOT1x API
  phrasing_intents:
  - id: getWLANDOT1xClients
    intent: Get real-time 802.1X clients
    question: Which wireless clients are currently connected with 802.1X authentication?
  - id: getWLANDOT1xInterfaces
    intent: Get real-time 802.1X interfaces
    question: Which interfaces on a device have 802.1X enabled?
  - id: getDOT1xRadius
    intent: Get real-time 802.1X RADIUS statistics
    question: What RADIUS statistics does a device report for 802.1X?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-dot1x-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - DPI API from Cisco Catalyst SD-WAN — 11 operation(s) for real-time monitoring - dpi.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - DPI API
  phrasing_intents:
  - id: getSupportedApplicationList
    intent: List DPI-supported applications
    question: Which applications does DPI support on my SD-WAN devices?
  - id: getDPIDeviceFieldJSON
    intent: Get DPI fields available for device queries
    question: What fields can I query for DPI data on a device?
  - id: createDPICollectorList
    intent: Get real-time DPI application data
    question: How do I see which applications are using a VPN in real time?
  - id: getCommonApplicationList
    intent: List common DPI applications
    question: What applications are common across all DPI devices?
  - id: getDPIFieldJSON
    intent: Get DPI fields for a device
    question: What DPI fields does a specific device expose?
  - id: getDPIDeviceDetailsFieldJSON
    intent: Get DPI device details field list
    question: Which fields are returned in the DPI device details view?
  - id: createDPIFlowsList
    intent: Get real-time DPI flows
    question: How do I see real-time DPI flows on a device?
  - id: getQosmosStaticApplicationList
    intent: List QoSMos static applications
    question: Which applications are in the QoSMos static application list?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-real-time-monitoring-dpi-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - DRE API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - dre.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - DRE API
  phrasing_intents:
  - id: getDreAutoBypassStats
    intent: Get DRE auto-bypass statistics
    question: How many DRE auto-bypass sessions are failing on a device?
  - id: getDreStats
    intent: Get DRE statistics
    question: What are the current DRE statistics for a device?
  - id: getDreStatus
    intent: Get DRE status
    question: Is DRE enabled and working on a device?
  - id: getDrePeerStats
    intent: Get DRE peer statistics
    question: How are DRE peers performing on a device?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-dre-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Dual Static Route Tracker Service API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - dual static route tracker service.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Dual Static Route Tracker Service API
  phrasing_intents:
  - id: getDualStaticRouteTrackerInfo
    intent: Get dual static route tracker info
    question: How do I see dual static route tracker statistics for a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-dual-static-route-tracker-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - EIGRP API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring - eigrp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - EIGRP API
  phrasing_intents:
  - id: createEIGRPInterface
    intent: Get real-time EIGRP interface info
    question: What EIGRP interfaces are up on a device right now?
  - id: createEIGRPRoute
    intent: Get real-time EIGRP route info
    question: Which EIGRP routes are active on a device in real time?
  - id: createEIGRPTopology
    intent: Get real-time EIGRP topology info
    question: What is the EIGRP topology state on a device right now?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-eigrp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Endpoint Tracker Group Service API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - endpoint tracker group service.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Endpoint Tracker Group Service API
  phrasing_intents:
  - id: getEndpointTrackerGroupInfo
    intent: Get endpoint tracker group info
    question: What endpoint tracker groups are configured on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-endpoint-tracker-group-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Endpoint Tracker Service API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - endpoint tracker service.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Endpoint Tracker Service API
  phrasing_intents:
  - id: getEndpointTrackerInfo
    intent: Get endpoint tracker info for a device
    question: How many endpoints are tracked on a device right now?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-endpoint-tracker-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Geo-fencing API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - geo-fencing.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Geo-fencing API
  phrasing_intents:
  - id: getGeofenceStatus
    intent: Get a device's geofencing status
    question: Is geofencing enabled on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-geo-fencing-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Hardware API from Cisco Catalyst SD-WAN — 10 operation(s) for real-time monitoring - hardware.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Hardware API
  phrasing_intents:
  - id: createAlarmList
    intent: List hardware alarms on a device
    question: What hardware alarms are raised on a specific SD-WAN device?
  - id: createEnvironmentList
    intent: List hardware environment readings
    question: What are the hardware environment readings like temperature and voltage on a device?
  - id: createErrorAlarmList
    intent: List hardware error alarms
    question: Which hardware errors have been logged across all devices?
  - id: createInventoryList
    intent: List hardware inventory
    question: What hardware components are in a device's inventory?
  - id: createStatusSummary
    intent: Summarize hardware status
    question: What is the overall hardware status summary of a device?
  - id: createSyncedAlarmList
    intent: Pull a device's live hardware alarms on demand
    question: Can I fetch the current hardware alarms straight from the device instead of the cached list?
  - id: createSyncedEnvironmentList
    intent: Pull a device's live hardware environment readings
    question: Can I query a device directly for its current temperature and power readings?
  - id: createSyncedInventoryList
    intent: Get a device's hardware inventory synchronously
    question: What's currently listed in a device's hardware inventory?
  phrasing_ops: 10
  slug: cisco-catalyst-sdwan-real-time-monitoring-hardware-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - IGMP API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - igmp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - IGMP API
  phrasing_intents:
  - id: createIGMPGroupsList
    intent: List IGMP neighbors on a device
    question: Which multicast groups are my device's IGMP neighbors reporting?
  - id: createIGMPInterfaceList
    intent: List IGMP interfaces on a device
    question: Which interfaces on a device have IGMP enabled?
  - id: createIGMPStatisticsList
    intent: Get IGMP statistics for a device
    question: What IGMP statistics are available for a device?
  - id: createIGMPSummary
    intent: Get an IGMP summary for a device
    question: Can I get a quick IGMP summary for a device?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-igmp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Ignition Status API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - ignition status.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Ignition Status API
  phrasing_intents:
  - id: getIgnitionStatus
    intent: Check a device's ignition status
    question: Is a device's ignition status on or off?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-ignition-status-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Insecure Device Configuration API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - insecure device configuration.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Insecure Device Configuration API
  phrasing_intents:
  - id: getDeviceInsecureConfiguration
    intent: Get a device's insecure configuration
    question: Which firewall rules or settings are considered insecure on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-insecure-device-configuration-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Interface API from Cisco Catalyst SD-WAN — 13 operation(s) for real-time monitoring - interface.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Interface API
  phrasing_intents:
  - id: getDeviceInterface
    intent: Get interface statistics for a device
    question: How do I see interface statistics for one device?
  - id: getDeviceInterfaceARPStats
    intent: Get ARP statistics for a device interface
    question: How do I see ARP statistics for an interface on a device?
  - id: getDeviceInterfaceErrorStats
    intent: Get error statistics for a device interface
    question: How do I see error statistics for an interface on a device?
  - id: getDeviceInterfaceIpv6Stats
    intent: Get IPv6 statistics for a device interface
    question: How do I see IPv6 statistics for an interface on a device?
  - id: getDeviceInterfacePktSizes
    intent: Get interface packet size statistics
    question: How do I see the distribution of packet sizes on an interface?
  - id: getDeviceInterfacePortStats
    intent: Get interface port statistics
    question: How do I see port statistics for an interface?
  - id: getDeviceInterfaceQosStats
    intent: Get QoS statistics for a device interface
    question: How do I see QoS statistics for an interface on a device?
  - id: getDeviceInterfaceQueueStats
    intent: Get interface queue statistics
    question: How do I see queue statistics for an interface?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-real-time-monitoring-interface-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - IP API from Cisco Catalyst SD-WAN — 11 operation(s) for real-time monitoring - ip.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - IP API
  phrasing_intents:
  - id: createFibList
    intent: Get a device's FIB table
    question: How do I see the FIB entries on a vEdge device in real time?
  - id: createIetfRoutingList
    intent: Get a device's IETF routing table
    question: What routes does a vEdge device have in a given routing instance?
  - id: createIPMfibOilList
    intent: Get IP multicast OIL entries
    question: How do I see the multicast outgoing interface list on a device?
  - id: createIPMfibStatsList
    intent: Get IP multicast statistics
    question: What multicast statistics does a vEdge device report?
  - id: createIPMfibSummaryList
    intent: Get IP multicast summary
    question: How do I get a quick multicast summary for a device?
  - id: createNatFilterList
    intent: Get NAT filter list
    question: What NAT filters are configured on a vEdge device?
  - id: createNatInterfaceList
    intent: Get NAT interface list
    question: Which interfaces on a vEdge device have NAT configured?
  - id: createNatInterfaceStatisticsList
    intent: Get NAT interface statistics
    question: What NAT interface statistics does a vEdge device report?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-real-time-monitoring-ip-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - IPsec API from Cisco Catalyst SD-WAN — 12 operation(s) for real-time monitoring - ipsec.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - IPsec API
  phrasing_intents:
  - id: createCryptoIpsecIdentity
    intent: Get an IPsec identity entry
    question: How do I see the IPsec identity entry for a remote TLOC address?
  - id: createIkeInboundList
    intent: List IPsec IKE inbound connections
    question: Which IPsec IKE inbound connections are established on a device?
  - id: createIkeOutboundList
    intent: List IPsec IKE outbound connections
    question: Which IPsec IKE outbound connections exist from a device?
  - id: createIkeSessions
    intent: List IPsec IKE sessions
    question: Which IKE sessions are active on a device?
  - id: createCryptov1LocalSAList
    intent: Get IKEv1 SA entries
    question: How do I see the IKEv1 security associations on a device?
  - id: createCryptov2LocalSAList
    intent: Get IKEv2 SA entries
    question: What IKEv2 security associations does a device have?
  - id: createInBoundList
    intent: List IPsec inbound connections (real time)
    question: Which IPsec inbound connections are active on a device right now?
  - id: createLocalSAList
    intent: List IPsec local SAs on a device
    question: What IPsec local SAs are on a device?
  phrasing_ops: 12
  slug: cisco-catalyst-sdwan-real-time-monitoring-ipsec-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - IPv4 FIB API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - ipv4 fib.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - IPv4 FIB API
  phrasing_intents:
  - id: createIPv4FibList
    intent: Get IPv4 FIB entries in real time
    question: How do I see the IPv4 forwarding table of a vEdge device in real time?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-ipv4-fib-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - IPv6 FIB API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - ipv6 fib.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - IPv6 FIB API
  phrasing_intents:
  - id: createIPv6FibList
    intent: Get IPv6 FIB entries in real time
    question: How do I see the IPv6 forwarding table entries on a vEdge device right now?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-ipv6-fib-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - IPv6 Neighbours API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - ipv6 neighbours.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - IPv6 Neighbours API
  phrasing_intents:
  - id: getIpv6Interface
    intent: Get IPv6 neighbor table entries
    question: How do I see IPv6 neighbors on a Catalyst SD-WAN device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-ipv6-neighbours-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Lacp API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - lacp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Lacp API
  phrasing_intents:
  - id: getLacpInterfaceList
    intent: List LACP port channel info
    question: Which port channels are up on a device right now?
  - id: getLacpMembers
    intent: List LACP port channel members
    question: Which physical ports are members of a LACP port channel?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-lacp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - License Info API from Cisco Catalyst SD-WAN — 6 operation(s) for real-time monitoring - license info.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - License Info API
  phrasing_intents:
  - id: getLicenseEvalInfo
    intent: Get a device's license evaluation info
    question: What license evaluation status does a device report?
  - id: getLicensePAKInfo
    intent: Get a device's PAK license info
    question: Where can I see the PAK license details for a device?
  - id: getLicensePrivacyInfo
    intent: Get a device's license privacy info
    question: What privacy license info does a device report?
  - id: getLicenseRegInfo
    intent: Get a device's license registration info
    question: What registration license info does a device have?
  - id: getLicenseUDIInfo
    intent: Get a device's UDI license info
    question: What UDI license info does a device report?
  - id: getLicenseUsageInfo
    intent: Get a device's license usage info
    question: How much of a device's license is in use?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-real-time-monitoring-license-info-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring -LTE450 Cellular API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring -lte450 cellular.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring -LTE450 Cellular API
  phrasing_intents:
  - id: createHardwareList_RealTimeMonitoringLte450Cellular_3103
    intent: List LTE450 cellular hardware
    question: What LTE450 cellular hardware is on a device?
  - id: createNetworkList_RealTimeMonitoringLte450Cellular_3003
    intent: List LTE450 cellular network
    question: What LTE450 cellular network is on a device?
  - id: createRadioList_RealTimeMonitoringLte450Cellular_2803
    intent: List LTE450 cellular radio
    question: What LTE450 cellular radio is on a device?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-lte450-cellular-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Multicast API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - multicast.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Multicast API
  phrasing_intents:
  - id: createReplicatorList
    intent: Get a device's multicast replicator list
    question: Which multicast replicator entries does a device have?
  - id: createRpfList
    intent: Get a device's multicast RPF list
    question: What RPF entries are configured on a device?
  - id: createTopologyList
    intent: Get a device's multicast topology list
    question: Which multicast topology entries does a device have?
  - id: createPimTunnelList
    intent: Get a device's multicast PIM tunnel list
    question: Which PIM tunnels are configured on a device?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-multicast-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - NetworkHub Resources API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring - networkhub resources.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - NetworkHub Resources API
  phrasing_intents:
  - id: getAllocationInfo
    intent: Get NetworkHub CPU allocation
    question: How much CPU is allocated to my NetworkHub?
  - id: getCPUInfo
    intent: Get NetworkHub CPU usage
    question: What is the current CPU usage of my NetworkHub?
  - id: getVNFInfo
    intent: Get VNF CPU usage on a network hub
    question: Can I see how many VNFs are running on my network hub?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-networkhub-resources-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - NMS API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - nms.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - NMS API
  phrasing_intents:
  - id: getRunning
    intent: Get the NMS running state of a device
    question: Is the network management server running on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-nms-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - NTP API from Cisco Catalyst SD-WAN — 6 operation(s) for real-time monitoring - ntp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - NTP API
  phrasing_intents:
  - id: createAssociationsList
    intent: List NTP peer associations
    question: Which NTP peers are associated with my device?
  - id: createPeerList
    intent: Get the NTP peer list for a device
    question: Which NTP peers has my device been configured to sync time from?
  - id: createNTPStatusList
    intent: Get NTP status
    question: Is NTP working on my device?
  - id: createTeList
    intent: List ThousandEyes applications
    question: Which ThousandEyes applications are running on my device?
  - id: createUtdList
    intent: List Utd applications
    question: What Utd applications are on my device?
  - id: createWaasList
    intent: List WAAS applications
    question: Which WAAS applications are running on my device?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-real-time-monitoring-ntp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - OMP API from Cisco Catalyst SD-WAN — 17 operation(s) for real-time monitoring - omp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - OMP API
  phrasing_intents:
  - id: createOMPCloudXRecv
    intent: List CloudExpress routes received on a device
    question: Which CloudExpress routes has a device received?
  - id: createOMPLinkList
    intent: List OMP connections by state
    question: Which OMP connections are currently in a given state?
  - id: createOMPMcastAutoDiscoverAdvt
    intent: List advertised multicast autodiscover routes
    question: Which multicast autodiscover routes has a device advertised?
  - id: createOMPMcastAutoDiscoverRecv
    intent: List received multicast autodiscover routes
    question: Which multicast autodiscover routes has a device received?
  - id: createOMPMcastRoutesAdvt
    intent: List multicast routes advertised by a device
    question: Which multicast routes has a device advertised to OMP?
  - id: createOMPMcastRoutesRecv
    intent: List multicast routes received by a device
    question: Which multicast routes has a device received from OMP?
  - id: createOMPSessionList
    intent: List real-time OMP sessions
    question: What OMP sessions are established on a device right now?
  - id: createAdvertisedRoutesList
    intent: List advertised OMP routes (IPv4)
    question: Which IPv4 routes has a device advertised over OMP?
  phrasing_ops: 17
  slug: cisco-catalyst-sdwan-real-time-monitoring-omp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Orchestrator API from Cisco Catalyst SD-WAN — 9 operation(s) for real-time monitoring - orchestrator.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Orchestrator API
  phrasing_intents:
  - id: createConnectionListFromDevice
    intent: Get the connection list from a device
    question: What connections are established on a specific device?
  - id: createConnectionHistoryList
    intent: Get a device's connection history
    question: What has been the connection history of a device over time?
  - id: createLocalPropertiesListList
    intent: Get local properties of a device
    question: What local properties does a device report?
  - id: createReverseProxyMappingList
    intent: Get reverse proxy mappings for a device
    question: Which reverse proxy mappings does a device have?
  - id: getStatistics
    intent: Get real-time statistics for a device
    question: What real-time statistics does a device report?
  - id: createConnectionSummary
    intent: Get a device's connection summary
    question: What is the overall connection summary of a device?
  - id: createValidDevicesList
    intent: Get the valid vEdge list for a device
    question: Which vEdge devices are valid for a device?
  - id: getValidVManageId
    intent: Get the valid vManage ID for a device
    question: Which vManage ID is valid for a device?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-real-time-monitoring-orchestrator-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - OSPF API from Cisco Catalyst SD-WAN — 9 operation(s) for real-time monitoring - ospf.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - OSPF API
  phrasing_intents:
  - id: createOSPFDatabaseList
    intent: Get OSPF LSDB entries for a device
    question: How do I see the OSPF link-state database entries on a device?
  - id: createOSPFDatabaseExternal
    intent: Get OSPF external database list
    question: Can I see the OSPF external LSA database on a device in real time?
  - id: createOSPFDatabaseSummaryList
    intent: Get OSPF database summary LSAs from a device
    question: What summary LSAs are in a router's OSPF database right now?
  - id: createOSPFInterface
    intent: Get OSPF interface status
    question: Which OSPF interfaces are up on a device?
  - id: createOSPFNeighbors
    intent: Get OSPF neighbors
    question: Who are the OSPF neighbors of a device?
  - id: createOSPFProcess
    intent: Get OSPF routing process status
    question: What OSPF process is running on a device?
  - id: createOSPFRoutesList
    intent: Get OSPF routes
    question: What OSPF routes does a device have?
  - id: createOSPFv3Interface
    intent: Get OSPFv3 interface status
    question: Which OSPFv3 interfaces are active on a device?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-real-time-monitoring-ospf-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - PIM API from Cisco Catalyst SD-WAN — 5 operation(s) for real-time monitoring - pim.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - PIM API
  phrasing_intents:
  - id: createPIMInterfaceList
    intent: Get PIM interface list
    question: Which PIM interfaces are up on a device?
  - id: createPIMNeighborList
    intent: Get PIM neighbor list
    question: Who are the PIM neighbors of a device?
  - id: createPIMRpMappingList
    intent: Get PIM RP mapping list
    question: Which rendezvous points are mapped to multicast groups on a device?
  - id: createPIMStatisticsList
    intent: Get PIM statistics
    question: What PIM statistics are available for a device?
  - id: createPPPInterfaceList
    intent: Get PPP interface list
    question: Which PPP interfaces are up on a device?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-real-time-monitoring-pim-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Pki Trustpoint API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - pki trustpoint.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Pki Trustpoint API
  phrasing_intents:
  - id: getDevicePkiTrustpoint
    intent: Get a device's PKI trust point
    question: What trust point is a device using for PKI?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-pki-trustpoint-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Policer API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - policer.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Policer API
  phrasing_intents:
  - id: getPolicedInterface
    intent: List interfaces with policers
    question: Which interfaces on a device have policers applied?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-policer-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Policy API from Cisco Catalyst SD-WAN — 25 operation(s) for real-time monitoring - policy.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Policy API
  phrasing_intents:
  - id: createPolicyAccessListAssociations
    intent: Get access list associations for a device
    question: How do I see which access lists are associated with a device?
  - id: createPolicyAccessListCounters
    intent: Get access list counters for a device
    question: How many packets match each access list on a device?
  - id: createPolicyAccessListNames
    intent: Get access list names for a device
    question: Which access list names are configured on a device?
  - id: createPolicyAccessListPolicers
    intent: Get access list policers for a device
    question: Which policers are attached to access lists on a device?
  - id: createPolicyAppRoutePolicyFilter
    intent: Get app route policy filter for a device
    question: What application route policy filter is applied to a device?
  - id: createPolicDataPolicyFilter
    intent: Get data policy filters for a device
    question: Which data policy filters are configured on a device?
  - id: createPolicyFilterMemoryUsage
    intent: Get data policy filter memory usage for a device
    question: How much memory do data policy filters use on a device?
  - id: showVsmartIptoSgtBinding
    intent: Show IP-to-SGT bindings on a vSmart
    question: Which IP addresses are mapped to security group tags on a vSmart?
  phrasing_ops: 25
  slug: cisco-catalyst-sdwan-real-time-monitoring-policy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Power Consumption API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - power consumption.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Power Consumption API
  phrasing_intents:
  - id: getPowerConsumption
    intent: Get power consumption for a device
    question: How much power is a specific device consuming right now?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-power-consumption-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - PPPoE API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - pppoe.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - PPPoE API
  phrasing_intents:
  - id: createPPPoEInterfaceList
    intent: List PPPoE sessions on a device
    question: Which PPPoE sessions are active on a device right now?
  - id: createPPPoENeighborList
    intent: Get PPPoE statistics for a device
    question: What PPPoE statistics are available for a device?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-pppoe-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - QFP API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring - qfp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - QFP API
  phrasing_intents:
  - id: cpustat
    intent: Get QFP CPU utilization
    question: What is the CPU utilization on a QFP device?
  - id: memstat
    intent: Get QFP memory utilization
    question: How much memory is a QFP device using?
  - id: getQfpDrop
    intent: Get QFP drop info
    question: Which QFP packets are being dropped?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-qfp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - QoS API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - qos.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - QoS API
  phrasing_intents:
  - id: getPerTunnelQosDetailedInfo
    intent: Get per-tunnel QoS session details
    question: How do I see detailed QoS session info for a tunnel?
  - id: getPerTunnelQosSummary
    intent: Get per-tunnel QoS session summary
    question: What is the per-tunnel QoS session summary for a device?
  - id: getPerTunnelQosSummaryPost
    intent: Filter per-tunnel QoS summary with a POST body
    question: Can I filter per-tunnel QoS summary with a POST body?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-qos-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real Time Monitoring - Raw Socket API from Cisco Catalyst SD-WAN — 6 operation(s) for real time monitoring - raw socket.
  name: Cisco Catalyst SD-WAN Real Time Monitoring - Raw Socket API
  phrasing_intents:
  - id: getTcpSession
    intent: Get TCP sessions on a device
    question: How do I see the active TCP sessions on a Catalyst SD-WAN device?
  - id: getTcpSessionLocal
    intent: Get local TCP sessions on a device
    question: What local TCP sessions are open on a device?
  - id: getTcpStatistics
    intent: Get TCP statistics for a device
    question: What are the TCP statistics for a device?
  - id: getUdpSession
    intent: Get UDP sessions on a device
    question: How do I see UDP sessions on a Catalyst SD-WAN device?
  - id: getUdpSessionLocal
    intent: Get local UDP sessions on a device
    question: What local UDP sessions are open on a device?
  - id: getUdpStatistics
    intent: Get UDP statistics for a device
    question: What are the UDP statistics for a device?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-real-time-monitoring-raw-socket-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - RBAC API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring - rbac.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - RBAC API
  phrasing_intents:
  - id: getPnicStats
    intent: Get pnic interface statistics
    question: How do I see pnic stats for a device?
  - id: getPNICStatsFromDevice
    intent: Get synced pnic stats from device
    question: Can I get pnic stats that are synced from the device?
  - id: getRBACInterface
    intent: Get RBAC interfaces on a device
    question: Which RBAC interfaces exist on a device?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-rbac-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Reboot History API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring - reboot history.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Reboot History API
  phrasing_intents:
  - id: createRebootHistoryList
    intent: List reboot history for a device
    question: What reboot history does a specific device have?
  - id: getRebootHistoryDetails
    intent: Get detailed reboot history
    question: Can I see the full reboot history details for all devices?
  - id: createSyncedRebootHistoryList
    intent: Get reboot history synchronously
    question: Is there a synchronous call that returns reboot history for a device?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-reboot-history-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - SDWAN Statistics API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - sdwan statistics.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - SDWAN Statistics API
  phrasing_intents:
  - id: getSDWanGlobalDropStatistics
    intent: Get SD-WAN global drop statistics
    question: What percentage of packets are being dropped across my SD-WAN?
  - id: getSDWanStats
    intent: Get SD-WAN statistics for a device
    question: What are the real-time SD-WAN statistics for a device?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-sdwan-statistics-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Security API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - security.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Security API
  phrasing_intents:
  - id: createSessionList
    intent: Get security information from a device
    question: How do I pull security information from a specific device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-security-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - SFP API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - sfp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - SFP API
  phrasing_intents:
  - id: getDetail
    intent: Get SFP detail for an interface
    question: What are the SFP details for a specific interface on a device?
  - id: getDiagnostic
    intent: Get SFP diagnostic data
    question: What SFP diagnostic data is available for an interface?
  - id: getDiagnosticMeasurementAlarm
    intent: Get SFP measurement alarms
    question: Which SFP measurement values are triggering alarms?
  - id: getDiagnosticMeasurementValue
    intent: Get SFP measurement values
    question: What are the current SFP measurement values for an interface?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-sfp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Show On Demand Local API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - show on demand local.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Show On Demand Local API
  phrasing_intents:
  - id: getOnDemandLocal
    intent: Get on-demand local statistics
    question: Can I pull real-time on-demand statistics for a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-show-on-demand-local-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Show On Demand Remote API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - show on demand remote.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Show On Demand Remote API
  phrasing_intents:
  - id: getOnDemandRemote
    intent: Get on-demand remote statistics
    question: Can I pull real-time on-demand remote data for a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-show-on-demand-remote-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - SIG API from Cisco Catalyst SD-WAN — 5 operation(s) for real-time monitoring - sig.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - SIG API
  phrasing_intents:
  - id: getSigTunnelList_RealTimeMonitoringSig_2803
    intent: List Zscaler tunnels for a site
    question: Which Zscaler tunnels are up on a site right now?
  - id: getSigTunnelTotal
    intent: Count Zscaler tunnels
    question: How many Zscaler tunnels are there?
  - id: tunnelDashboard
    intent: Show the Zscaler tunnel dashboard
    question: What does the Zscaler tunnel dashboard show?
  - id: getSigUmbrellaTunnels
    intent: List Umbrella tunnels on a device
    question: Which Umbrella tunnels are on a specific device?
  - id: getSigZscalerTunnels
    intent: List Zscaler tunnels on a device
    question: Which Zscaler tunnels are on a device?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-real-time-monitoring-sig-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Software API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - software.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Software API
  phrasing_intents:
  - id: createSmuList
    intent: Get a device's software list
    question: How do I see which software versions a device has?
  - id: createSyncedSmuList
    intent: Get a device's synced SMU software list
    question: Can I fetch the software list the device has synchronized with its SMU?
  - id: getAAAUcreateSoftwareListsers
    intent: Get a device's software list
    question: Where do I find the software list stored on a specific device by its IP?
  - id: createSyncedSoftwareList
    intent: Get a device's synchronized software list
    question: Can I get the list of software a device synchronized with the controller?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-software-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - SSE API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - sse.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - SSE API
  phrasing_intents:
  - id: getSSETunnel
    intent: Get SSE tunnels on a device
    question: Which SSE tunnels are up on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-sse-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Sslproxy API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - sslproxy.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Sslproxy API
  phrasing_intents:
  - id: getSslProxyStatistics
    intent: Get SSL proxy statistics
    question: How many SSL proxy sessions are active on a device right now?
  - id: getSslProxyStatus
    intent: Get SSL proxy status
    question: Is the SSL proxy service running on a device?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-sslproxy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Static Route Tracker Service API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - static route tracker service.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Static Route Tracker Service API
  phrasing_intents:
  - id: getStaticRouteTrackerInfo
    intent: Get static route tracker info for a device
    question: How do I check the static route tracker status on a Catalyst SD-WAN device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-static-route-tracker-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - System API from Cisco Catalyst SD-WAN — 9 operation(s) for real-time monitoring - system.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - System API
  phrasing_intents:
  - id: createDeviceSystemSettingNativeInfo
    intent: Get a device's native system settings
    question: How do I read the native system settings of a Catalyst SD-WAN device?
  - id: createDeviceSystemProcessList
    intent: Get a device's process list
    question: Which processes are running on a Catalyst SD-WAN device?
  - id: createDeviceSystemSetting
    intent: Get a device's system settings
    question: What system settings does a Catalyst SD-WAN device report?
  - id: createDeviceSystemStatus
    intent: Get a device's system status
    question: What is the current system status of a Catalyst SD-WAN device?
  - id: getDeviceSystemClock
    intent: Get a device's system clock
    question: What time does a Catalyst SD-WAN device report?
  - id: createDeviceInfoList
    intent: Get device information
    question: What information is available about a Catalyst SD-WAN device?
  - id: createDeviceSystemStatsList
    intent: Get real-time system statistics
    question: What real-time system statistics does a Catalyst SD-WAN device report?
  - id: createDeviceSystemStatusList
    intent: Get real-time system status list
    question: What does the real-time system status list show for a device?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-real-time-monitoring-system-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - TCP Optimization API from Cisco Catalyst SD-WAN — 3 operation(s) for real-time monitoring - tcp optimization.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - TCP Optimization API
  phrasing_intents:
  - id: getActiveTCPFlows
    intent: List active TCP flows on a device
    question: Which TCP flows are currently optimized on a device?
  - id: getExpiredTCPFlows
    intent: List expired TCP flows on a device
    question: Which TCP flows have expired on a device?
  - id: getTCPSummary
    intent: Get a TCP optimization summary for a device
    question: What does the TCP optimization summary look like for a device?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-real-time-monitoring-tcp-optimization-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Tcpproxy API from Cisco Catalyst SD-WAN — 2 operation(s) for real-time monitoring - tcpproxy.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Tcpproxy API
  phrasing_intents:
  - id: getTcpProxyStatistics
    intent: Get TCP proxy statistics for a device
    question: How many TCP proxy sessions are active on a device?
  - id: getTcpProxyStatus
    intent: Get TCP proxy status for a device
    question: Is the TCP proxy working on a device?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-real-time-monitoring-tcpproxy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Tools API from Cisco Catalyst SD-WAN — 5 operation(s) for real-time monitoring - tools.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Tools API
  phrasing_intents:
  - id: getDeviceToolsNetstat
    intent: Get a device's netstat
    question: How do I see network statistics for one device?
  - id: getDeviceToolsNSlookup
    intent: Look up a DNS name on a device
    question: How do I resolve a DNS name from a device?
  - id: getRealTimeinfo
    intent: Get real-time hardware info from a device
    question: What is the current CPU and memory usage on a device?
  - id: getDeviceToolsSS
    intent: Get a device's ss output
    question: How do I see open sockets on a device?
  - id: getSystemNetfilter
    intent: Get system netfilter info from a device
    question: How do I see netfilter rules on a device?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-real-time-monitoring-tools-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Transport API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - transport.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Transport API
  phrasing_intents:
  - id: createTransportConnectionList
    intent: Get a device's transport connection list
    question: Which transport connections are up on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-transport-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Trustsec API from Cisco Catalyst SD-WAN — 9 operation(s) for real-time monitoring - trustsec.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Trustsec API
  phrasing_intents:
  - id: getCtsPac
    intent: Get TrustSec PAC information
    question: What PAC (Policy Assignment Card) information does a TrustSec device hold?
  - id: getEnvironmentData
    intent: Get TrustSec environment data
    question: What environment data is stored on a TrustSec device?
  - id: getRadiusServer
    intent: List TrustSec RADIUS servers
    question: Which RADIUS servers are configured on a TrustSec device?
  - id: getRoleBasedCounters
    intent: Get TrustSec role-based counters
    question: What role-based counters does a TrustSec device report?
  - id: getRoleBasedIpv6Counters
    intent: Get TrustSec role-based IPv6 counters
    question: How many packets are counted in each TrustSec role on my devices?
  - id: getRoleBasedIpv6Permissions
    intent: Get TrustSec role-based IPv6 permissions
    question: Which IPv6 permissions are set per TrustSec role?
  - id: getRoleBasedPermissions
    intent: Get TrustSec role-based IPv4 permissions
    question: Which permissions apply between TrustSec roles on a given device?
  - id: getRoleBasedSgtMap
    intent: Get TrustSec role-based SGT map
    question: Which security group tags (SGTs) are mapped per TrustSec role?
  phrasing_ops: 9
  slug: cisco-catalyst-sdwan-real-time-monitoring-trustsec-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Tunnel API from Cisco Catalyst SD-WAN — 6 operation(s) for real-time monitoring - tunnel.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Tunnel API
  phrasing_intents:
  - id: createBfdStatisticsList
    intent: Get BFD statistics for a tunnel
    question: How do I see BFD session statistics for a tunnel on a device?
  - id: createFecStatistics
    intent: Get FEC statistics for a tunnel
    question: What FEC statistics are available for a tunnel?
  - id: createGreKeepalivesList
    intent: Get GRE keep-alive statistics
    question: How do I see GRE keep-alive statistics for a tunnel?
  - id: createIpsecStatisticsList
    intent: Get IPSec statistics for a tunnel
    question: How do I see IPSec statistics for a tunnel?
  - id: createPacketDuplicateStatistics
    intent: Get packet duplication statistics
    question: How do I see packet duplication statistics for a tunnel?
  - id: createStatisticsList
    intent: Get overall tunnel statistics
    question: How do I get overall tunnel statistics for a device?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-real-time-monitoring-tunnel-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Ucse API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - ucse.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Ucse API
  phrasing_intents:
  - id: createUcseStats
    intent: Get UCSE statistics for a device
    question: How do I pull UCSE statistics for a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-ucse-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Umbrella API from Cisco Catalyst SD-WAN — 5 operation(s) for real-time monitoring - umbrella.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Umbrella API
  phrasing_intents:
  - id: getUmbrellaDevReg
    intent: Get Umbrella device registration
    question: Is my device registered with Umbrella?
  - id: getUmbrellaDNSCrypt
    intent: Get Umbrella DNSCrypt status
    question: Is DNSCrypt enabled on my device?
  - id: getUmbrellaDpStats
    intent: Get Umbrella data plane statistics
    question: What are the Umbrella data plane statistics for a device?
  - id: getUmbrellaOverview
    intent: Get Umbrella overview
    question: What does the Umbrella overview look like for my device?
  - id: getUmbrellaConfig
    intent: Get Umbrella configuration
    question: What Umbrella configuration is applied to my device?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-real-time-monitoring-umbrella-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - UTD API from Cisco Catalyst SD-WAN — 13 operation(s) for real-time monitoring - utd.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - UTD API
  phrasing_intents:
  - id: getUTDDataplaneConfig
    intent: Get the device's UTD dataplane config
    question: What is the user traffic dataplane configuration on my device?
  - id: getUTDDataplaneGlobal
    intent: Get the device's UTD dataplane global settings
    question: What are the global UTD dataplane settings on my device?
  - id: getUTDDataplaneStats
    intent: Get UTD dataplane statistics for a device
    question: How is user traffic dataplane performance on my device?
  - id: getUTDDataplaneStatsSummary
    intent: Summarize UDP tunnel dataplane stats for a device
    question: What data plane packet stats are available for a UDP tunnel device?
  - id: getUTDEngineInstanceStatus
    intent: Get UTD engine instance status in real time
    question: Is the UTD engine instance on my device running in real time?
  - id: getUTDEngineStatus
    intent: Get UDP tunnel engine status on a device
    question: Is the UDP tunneling engine running on my device?
  - id: getUTDFileAnalysisStatus
    intent: Get UTD file analysis status in real time
    question: Is file analysis working on my device right now?
  - id: getUTDFileReputationStatus
    intent: Get UTD file reputation status in real time
    question: What is the file reputation status on my device?
  phrasing_ops: 13
  slug: cisco-catalyst-sdwan-real-time-monitoring-utd-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - VDSL Service API from Cisco Catalyst SD-WAN — 7 operation(s) for real-time monitoring - vdsl service.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - VDSL Service API
  phrasing_intents:
  - id: getCoLineSpecificStats
    intent: Get CO line bonding stats
    question: How do I see the bonding stats for the CO lines of a VDSL service?
  - id: getCoStats
    intent: Get CO stats
    question: What CO-level statistics does a VDSL service report?
  - id: getCpeLineSpecificStats
    intent: Get CPE line-specific stats
    question: How do I get per-line stats for the customer premises equipment side?
  - id: getCpeStats
    intent: Get CPE stats
    question: What CPE-level statistics does a VDSL service report?
  - id: getLineBondingStats
    intent: Get VDSL line bonding stats
    question: How do I see the bonding stats for VDSL lines on a device?
  - id: getLineSpecificStats
    intent: Get VDSL line specific statistics
    question: What VDSL line stats can I pull for a device right now?
  - id: getVdslInfo
    intent: Get VDSL service info
    question: What VDSL service information does a device report?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-real-time-monitoring-vdsl-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - VM API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - vm.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - VM API
  phrasing_intents:
  - id: getVbranchVMLifecycleNics
    intent: Get vBranch VM NIC lifecycle state
    question: What is the lifecycle state of the vBranch VM's network interfaces?
  - id: getCloudDockVMLifecycleNics
    intent: Get CloudDock VM lifecycle state
    question: What is the lifecycle state of the CloudDock VM?
  - id: getVbranchVMLifecycle
    intent: Get the vBranch VM lifecycle state
    question: Is the vBranch VM up and running?
  - id: getVMLifeCycleState
    intent: Get the vEdge VM lifecycle state
    question: Is the vEdge VM up and running?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-vm-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Voice API from Cisco Catalyst SD-WAN — 10 operation(s) for real-time monitoring - voice.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Voice API
  phrasing_intents:
  - id: getDspActive
    intent: Get active DSP farms on a device
    question: Which DSP farms are active on a voice device?
  - id: getPhoneInfo
    intent: Get phone registration status on a device
    question: Are phones registered on a voice device?
  - id: getDSPFarmProfiles
    intent: Get DSP farm profiles on a device
    question: What DSP farm profiles are configured on a device?
  - id: getSccpCcmGroups
    intent: Get SCCP CCM groups on a device
    question: Which SCCP call control manager groups are on a device?
  - id: getSccpConnections
    intent: Get SCCP connections on a device
    question: What SCCP connections exist on a voice device?
  - id: getVoiceCalls
    intent: Get voice call info on a device
    question: What voice calls are active on a device?
  - id: getVoipCalls
    intent: Get VoIP call info on a device
    question: What VoIP calls are active on a device?
  - id: getT1e1IsdnStatus
    intent: Get T1/E1 ISDN status on a device
    question: Is the T1/E1 ISDN interface up on a device?
  phrasing_ops: 10
  slug: cisco-catalyst-sdwan-real-time-monitoring-voice-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - VPN API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - vpn.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - VPN API
  phrasing_intents:
  - id: getVPNInstances
    intent: List VPN instances on a device
    question: Which VPN instances are up on a device right now?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-vpn-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - VRRP API from Cisco Catalyst SD-WAN — 1 operation(s) for real-time monitoring - vrrp.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - VRRP API
  phrasing_intents:
  - id: getVRRPInterface
    intent: List VRRP interfaces on a device
    question: Which VRRP interfaces are up on a device?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-real-time-monitoring-vrrp-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - Wireless API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - wireless.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - Wireless API
  phrasing_intents:
  - id: getWirelessClients
    intent: List wireless clients on a device
    question: Which wireless clients are connected to a specific SD-WAN device?
  - id: getWirelessRadios
    intent: Get wireless radio status on a device
    question: What is the radio status of the wireless radios on a device?
  - id: getWirelessSsid
    intent: Get wireless SSID configuration on a device
    question: What wireless SSIDs are configured on a device?
  - id: getWirelessStatus
    intent: Get wireless status summary for a device
    question: Is wireless working on a device right now?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-wireless-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Real-Time Monitoring - WLAN API from Cisco Catalyst SD-WAN — 4 operation(s) for real-time monitoring - wlan.
  name: Cisco Catalyst SD-WAN Real-Time Monitoring - WLAN API
  phrasing_intents:
  - id: getWLANClients
    intent: List wireless clients on a device
    question: Which wireless clients are connected to a specific SD-WAN device?
  - id: getWLANInterfaces
    intent: List wireless interfaces on a device
    question: What wireless interfaces are configured on a device?
  - id: getWLANRadios
    intent: List wireless radios on a device
    question: Which wireless radios are active on a device?
  - id: getWLANRadius
    intent: Get wireless RADIUS settings on a device
    question: How is RADIUS authentication configured for wireless on a device?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-real-time-monitoring-wlan-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Rules API from Cisco Catalyst SD-WAN — 1 operation(s) for rules.
  name: Cisco Catalyst SD-WAN Rules API
  phrasing_intents:
  - id: getPreviewOfBulkRuleAssociation
    intent: Preview rules for all parcels in a topology group
    question: Which rules apply to every parcel in a topology group?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-rules-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Scheduled Backup Restore API from Cisco Catalyst SD-WAN — 10 operation(s) for scheduled backup restore.
  name: Cisco Catalyst SD-WAN Scheduled Backup Restore API
  phrasing_intents:
  - id: deleteSchduledBackup
    intent: Delete a local database backup
    question: How do I delete a specific backup file stored in vManage?
  - id: getLocalBackupInfo
    intent: Get a local database backup record
    question: What are the details of a local database backup task?
  - id: downloadBackupFile
    intent: Download a stored database backup
    question: How do I download a database backup file already stored in vManage?
  - id: exportBackup
    intent: Trigger a database backup
    question: How do I trigger a scheduled or on-demand backup of the config and stats databases?
  - id: listBackup
    intent: List database backups in vManage
    question: Which database backup files does my tenant have stored in vManage?
  - id: importScheduledBackup
    intent: Import a previously backed-up file
    question: How do I restore a configuration database from a backup I already saved?
  - id: remoteImportBackup
    intent: Import a backup from a remote URL
    question: Can I restore a backup by downloading it from a remote URL?
  - id: scheduleBackup
    intent: Schedule a database backup
    question: How do I schedule a backup of the config and stats databases?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-scheduled-backup-restore-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Scheduled Report Management API from Cisco Catalyst SD-WAN — 7 operation(s) for scheduled report management.
  name: Cisco Catalyst SD-WAN Scheduled Report Management API
  phrasing_intents:
  - id: getAllReportTemplates
    intent: List scheduled report templates
    question: Which scheduled reports are configured in my Catalyst SD-WAN?
  - id: createReportTemplate
    intent: Create a scheduled report template
    question: How do I schedule a report to be emailed automatically?
  - id: downloadReportPreviewFile
    intent: Download a report preview
    question: Can I preview a report before scheduling it?
  - id: getReportTemplateById
    intent: Get a scheduled report template
    question: What schedule and recipients does a specific report template have?
  - id: updateReportTemplate
    intent: Update a scheduled report template
    question: How do I change the schedule of an existing report template?
  - id: deleteReportTemplate
    intent: Delete a scheduled report template
    question: How do I remove a scheduled report template?
  - id: ReportAction
    intent: Activate, deactivate or run a report immediately
    question: Can I run a scheduled report right now instead of waiting?
  - id: getAllReportTasksByReportId
    intent: List a report's scheduled tasks
    question: Which scheduled runs have been generated for a report?
  phrasing_ops: 10
  slug: cisco-catalyst-sdwan-scheduled-report-management-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SD AVC Cloud Connector API from Cisco Catalyst SD-WAN — 2 operation(s) for sd avc cloud connector.
  name: Cisco Catalyst SD-WAN SD AVC Cloud Connector API
  phrasing_intents:
  - id: disableCloudConnector
    intent: Disable the SD_AVC cloud connector
    question: How do I turn off the SD_AVC cloud connector?
  - id: getCloudConnector
    intent: Get the SD_AVC cloud connector config
    question: What is the current configuration of the SD_AVC cloud connector?
  - id: enableCloudConnector
    intent: Enable the SD_AVC cloud connector
    question: How do I turn on the SD_AVC cloud connector?
  - id: getCloudConnectorStatus
    intent: Get the SD_AVC cloud connector status
    question: Is the SD_AVC cloud connector enabled?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-sd-avc-cloud-connector-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SD AVC Domain-based App Rules API from Cisco Catalyst SD-WAN — 1 operation(s) for sd avc domain-based app rules.
  name: Cisco Catalyst SD-WAN SD AVC Domain-based App Rules API
  phrasing_intents:
  - id: getCloudConnectorDomainAppRules
    intent: Get domain-based app rules for O365
    question: What domain-based app rules are configured for O365?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-sd-avc-domain-based-app-rules-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SD AVC IP Address based App Rules API from Cisco Catalyst SD-WAN — 1 operation(s) for sd avc ip address based app rules.
  name: Cisco Catalyst SD-WAN SD AVC IP Address based App Rules API
  phrasing_intents:
  - id: getCloudConnectorIpAddressAppRules
    intent: Get SD AVC IP address app rules
    question: Which IP address app rules does SD-AVC use for O365?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-sd-avc-ip-address-based-app-rules-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SD AVC - Reverse Migration API from Cisco Catalyst SD-WAN — 5 operation(s) for sd avc - reverse migration.
  name: Cisco Catalyst SD-WAN SD AVC - Reverse Migration API
  phrasing_intents:
  - id: replayCustomApplications
    intent: Replay custom applications to SDAVC
    question: How do I replay custom applications from an older SDAVC instance?
  - id: replayCustomApplicationsStatus
    intent: Check custom application replay status
    question: Has the replay of custom applications finished?
  - id: replayProtocolPacks
    intent: Replay protocol packs to SDAVC
    question: How do I replay protocol packs to the current SDAVC instance?
  - id: replayProtocolPacksStatus
    intent: Check protocol pack replay status
    question: Has the replay of protocol packs finished?
  - id: validate
    intent: Validate reverse migration of apps and packs
    question: Can I validate the reverse migration of custom applications and protocol packs?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-sd-avc-reverse-migration-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SD AVC Webex App Rules API from Cisco Catalyst SD-WAN — 1 operation(s) for sd avc webex app rules.
  name: Cisco Catalyst SD-WAN SD AVC Webex App Rules API
  phrasing_intents:
  - id: getWebexAppData
    intent: Get Webex app data for SD AVC
    question: What Webex app data does SD AVC collect?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-sd-avc-webex-app-rules-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SDAVC SaaS - Publish Tenants API from Cisco Catalyst SD-WAN — 1 operation(s) for sdavc saas - publish tenants.
  name: Cisco Catalyst SD-WAN SDAVC SaaS - Publish Tenants API
  phrasing_intents:
  - id: publishTenants
    intent: Publish tenant details to SDAVC SaaS
    question: How do I publish my tenant details to SDAVC SaaS?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-sdavc-saas-publish-tenants-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Secure Device Onboarding - Communication Plans API from Cisco Catalyst SD-WAN — 1 operation(s) for secure device onboarding - communication plans.
  name: Cisco Catalyst SD-WAN Secure Device Onboarding - Communication Plans API
  phrasing_intents:
  - id: getCommPlansByAcctId
    intent: List secure device onboarding communication plans
    question: Which communication plans are set up for secure device onboarding in my account?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-secure-device-onboarding-communication-plans-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Secure Device OnBoarding - Provider Credentials API from Cisco Catalyst SD-WAN — 6 operation(s) for secure device onboarding - provider credentials.
  name: Cisco Catalyst SD-WAN Secure Device OnBoarding - Provider Credentials API
  phrasing_intents:
  - id: createProviderCredentials
    intent: Create secure device onboarding credentials
    question: How do I set up service provider credentials for secure device onboarding?
  - id: getAllAccounts
    intent: List provider credentials
    question: Which service provider accounts are registered for secure device onboarding?
  - id: getProvidersInfo
    intent: List registered providers
    question: Which service providers are registered for secure device onboarding?
  - id: deleteProviderCredentials
    intent: Delete provider credentials
    question: How do I remove a provider account's credentials?
  - id: getProviderCredentialsByAccountId
    intent: Get provider credentials for an account
    question: What provider credentials are stored for a given account?
  - id: editProviderCredentials
    intent: Edit provider credentials
    question: How do I change the API key or carrier for a provider account?
  - id: getDeviceDataUsage
    intent: Get a device's data usage
    question: How much data has a device used?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-secure-device-onboarding-provider-credentials-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Secure Device Onboarding - Rate Plans API from Cisco Catalyst SD-WAN — 1 operation(s) for secure device onboarding - rate plans.
  name: Cisco Catalyst SD-WAN Secure Device Onboarding - Rate Plans API
  phrasing_intents:
  - id: getRatePlansByAcctId
    intent: List secure device onboarding rate plans
    question: Which secure device onboarding rate plans are available for my account?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-secure-device-onboarding-rate-plans-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Secure Device OnBoarding - SDO Token API from Cisco Catalyst SD-WAN — 2 operation(s) for secure device onboarding - sdo token.
  name: Cisco Catalyst SD-WAN Secure Device OnBoarding - SDO Token API
  phrasing_intents:
  - id: fetchSdoToken
    intent: Get a token for eSIM device onboarding
    question: How do I get a Secure Device Onboarding token for eSIM activation?
  - id: getUrlForSdoIdentityService
    intent: Get the SDO identity service URL
    question: Where do I get the session ID for secure device onboarding?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-secure-device-onboarding-sdo-token-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Service Chain Mapping API from Cisco Catalyst SD-WAN — 1 operation(s) for service chain mapping.
  name: Cisco Catalyst SD-WAN Service Chain Mapping API
  phrasing_intents:
  - id: serviceChainMapping
    intent: List service chain mappings
    question: Which service chain mappings are defined in my SD-WAN?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-service-chain-mapping-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Setting - Dynamic Scheduler API from Cisco Catalyst SD-WAN — 1 operation(s) for setting - dynamic scheduler.
  name: Cisco Catalyst SD-WAN Setting - Dynamic Scheduler API
  phrasing_intents:
  - id: getDynamicCollection
    intent: Get the dynamic statistics collection setting
    question: Is dynamic statistics collection enabled on the SD-WAN controller?
  - id: setDynamicCollection
    intent: Enable or disable dynamic statistics collection
    question: How do I turn on dynamic statistics collection?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-setting-dynamic-scheduler-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Smart License API from Cisco Catalyst SD-WAN — 6 operation(s) for smart license.
  name: Cisco Catalyst SD-WAN Smart License API
  phrasing_intents:
  - id: sleauthenticate
    intent: Authenticate to smart licensing
    question: How do I log in to the smart licensing service?
  - id: fetchAccounts_SmartLicense_2903
    intent: Fetch smart licensing accounts
    question: Which smart licensing accounts can I see?
  - id: fetchReports_SmartLicense_2603
    intent: Fetch all smart licensing reports
    question: Can I fetch every smart licensing report at once?
  - id: fetchReports_SmartLicense_3303
    intent: Fetch smart licensing reports for a subscription
    question: Can I fetch smart licensing reports for a specific subscription?
  - id: getuserSettings
    intent: Get smart licensing user settings
    question: What user settings are saved for smart licensing?
  - id: syncLicenses_SmartLicense_2804
    intent: Sync smart licensing licenses
    question: How do I sync all smart licensing licenses for a subscription?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-smart-license-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SmartLicensing - Licenses API from Cisco Catalyst SD-WAN — 6 operation(s) for smartlicensing - licenses.
  name: Cisco Catalyst SD-WAN SmartLicensing - Licenses API
  phrasing_intents:
  - id: assignMslaLicensesToDevices
    intent: Assign MSLA licenses to devices
    question: How do I assign a base or tenant license to a device by its UUID?
  - id: getLicenseByUuid_SmartlicensingLicenses_2003
    intent: Get a device's licenses
    question: Which licenses are assigned to a specific device?
  - id: getMslaLicenses
    intent: List MSLA licenses
    question: What MSLA licenses are available?
  - id: getDeviceDetailsForDashboard
    intent: Count licensed devices
    question: How many devices are licensed under MSLA?
  - id: getLicenseDistributionDetails
    intent: Get MSLA license distribution
    question: How are MSLA licenses distributed across devices?
  - id: getPackagingDistributionDetails
    intent: Get MSLA packaging distribution
    question: Which packaging types are used for MSLA licenses?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-smartlicensing-licenses-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SmartLicensing - Sync EA Licenses API from Cisco Catalyst SD-WAN — 4 operation(s) for smartlicensing - sync ea licenses.
  name: Cisco Catalyst SD-WAN SmartLicensing - Sync EA Licenses API
  phrasing_intents:
  - id: fetchEaVirtualAccounts
    intent: List virtual accounts from an EA
    question: Which virtual accounts are available from my Enterprise Agreement?
  - id: fetchEASyncStatus
    intent: Check whether EA licenses are synced
    question: Has my Enterprise Agreement been synced with Smart Licensing yet?
  - id: generateEALicenses
    intent: Generate licenses from the Enterprise Agreement
    question: How do I generate licenses for my Enterprise Agreement?
  - id: syncWithEA
    intent: Sync a virtual account with the Enterprise Agreement
    question: How do I get the details of one virtual account from my Enterprise Agreement?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-smartlicensing-sync-ea-licenses-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SmartLicensing - Sync Licenses API from Cisco Catalyst SD-WAN — 3 operation(s) for smartlicensing - sync licenses.
  name: Cisco Catalyst SD-WAN SmartLicensing - Sync Licenses API
  phrasing_intents:
  - id: license
    intent: Get smart licensing licenses
    question: Which licenses are available in my virtual account?
  - id: syncLicenses_SmartlicensingSyncLicenses_2404
    intent: Sync licenses from CSSM to vManage
    question: How do I sync licenses from CSSM into vManage?
  - id: getUserSettings
    intent: Get smart licensing user settings
    question: What smart licensing settings are configured for my user?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-smartlicensing-sync-licenses-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The SmartLicensing - Templates API from Cisco Catalyst SD-WAN — 3 operation(s) for smartlicensing - templates.
  name: Cisco Catalyst SD-WAN SmartLicensing - Templates API
  phrasing_intents:
  - id: getDevicesForTemplate
    intent: List devices using a license template
    question: Which devices are associated with a given license template?
  - id: saveTemplate
    intent: Create and assign a license template
    question: How do I create a new license template for devices?
  - id: deleteTemplate
    intent: Delete a license template
    question: How do I delete a license template?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-smartlicensing-templates-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The System - Cloud Service API from Cisco Catalyst SD-WAN — 16 operation(s) for system - cloud service.
  name: Cisco Catalyst SD-WAN System - Cloud Service API
  phrasing_intents:
  - id: getAccessTokenforDevice
    intent: Get a device access token
    question: How do I get an access token for a device?
  - id: getAzureToken
    intent: Get an Azure authentication token
    question: How do I get an Azure token for cloud services?
  - id: connect_SystemCloudService_2203
    intent: Connect to the cloud service
    question: How do I connect my system to the cloud service?
  - id: getCloudCredentials
    intent: Get cloud service credentials
    question: What cloud credentials are stored for my account?
  - id: addCloudCredentials
    intent: Add cloud service credentials
    question: How do I add cloud credentials for a service?
  - id: getDeviceCode
    intent: Get an Azure device code
    question: How do I get an Azure device code for login?
  - id: getO365PreferredPathFromVAnalytics
    intent: Get the preferred Office 365 path
    question: What is the preferred path to Office 365 over time?
  - id: isStaging
    intent: Check if the cloud service is staging
    question: Is the cloud service running on the testbed?
  phrasing_ops: 18
  slug: cisco-catalyst-sdwan-system-cloud-service-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The System - Cloud Service CDNA API from Cisco Catalyst SD-WAN — 2 operation(s) for system - cloud service cdna.
  name: Cisco Catalyst SD-WAN System - Cloud Service CDNA API
  phrasing_intents:
  - id: getCdnaSenseService
    intent: Get a Sense service tag
    question: What does a particular Sense service tag return?
  - id: getCdnaServer
    intent: Get CDNA server details
    question: What details are stored for my CDNA server?
  - id: deleteCdnaServer
    intent: Delete the CDNA server record
    question: Can I delete the CDNA server details?
  - id: enrollCdnaServer
    intent: Enroll the CDNA server with an OTP
    question: How do I enroll my CDNA server using an OTP?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-system-cloud-service-cdna-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The System - Cloud Service Webex API from Cisco Catalyst SD-WAN — 5 operation(s) for system - cloud service webex.
  name: Cisco Catalyst SD-WAN System - Cloud Service Webex API
  phrasing_intents:
  - id: webexAccessCode
    intent: Get the Webex access code
    question: What access code do I need to connect to Webex?
  - id: getWebexDataCenters
    intent: Get Webex data centers
    question: Which Webex data centers are configured?
  - id: deleteWebexDataCenters
    intent: Delete Webex data centers
    question: How do I remove Webex data centers from the database?
  - id: updateWebexDataCenters
    intent: Sync Webex data centers from the API
    question: How do I pull the latest Webex data centers from the API?
  - id: getWebexDataCentersSyncStatus
    intent: Get Webex data center sync status
    question: Is the Webex data center sync needed?
  - id: setWebexDataCentersSyncStatus
    intent: Mark Webex data centers as synced
    question: How do I mark Webex data centers as synced?
  - id: redirectWebexDataCenters
    intent: Complete the Webex data center redirect
    question: How do I finish the Webex data center setup redirect?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-system-cloud-service-webex-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The System - Container API from Cisco Catalyst SD-WAN — 2 operation(s) for system - container.
  name: Cisco Catalyst SD-WAN System - Container API
  phrasing_intents:
  - id: getCustomApp
    intent: List user-defined applications
    question: Which user-defined applications are configured on the SD-WAN controller?
  - id: testLoadBalancer
    intent: Test the SD_AVC load balancer
    question: How do I test the SD_AVC load balancer?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-system-container-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The System - Reverse Proxy API from Cisco Catalyst SD-WAN — 1 operation(s) for system - reverse proxy.
  name: Cisco Catalyst SD-WAN System - Reverse Proxy API
  phrasing_intents:
  - id: getReverseProxyMappings
    intent: Get a controller's reverse proxy mappings
    question: Which IP and port does a controller reverse proxy to?
  - id: createReverseProxyMappings
    intent: Create a controller's reverse proxy mappings
    question: How do I add a reverse proxy mapping to a controller?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-system-reverse-proxy-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Tenant Backup Restore API from Cisco Catalyst SD-WAN — 5 operation(s) for tenant backup restore.
  name: Cisco Catalyst SD-WAN Tenant Backup Restore API
  phrasing_intents:
  - id: deleteTenantBackup
    intent: Delete a tenant backup file
    question: How do I delete a single backup file from a tenant?
  - id: downloadExistingBackupFile
    intent: Download a stored tenant backup
    question: How do I download a tenant backup that is already stored?
  - id: exportTenantBackup
    intent: Export a tenant configuration backup
    question: How do I trigger a new backup of a tenant's configuration database?
  - id: importTenantBackup
    intent: Import a tenant backup
    question: How do I restore a tenant's configuration from a backup file?
  - id: listTenantBackup
    intent: List a tenant's stored backups
    question: Which backup files does a tenant have stored in vManage?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-tenant-backup-restore-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Tenant Management API from Cisco Catalyst SD-WAN — 14 operation(s) for tenant management.
  name: Cisco Catalyst SD-WAN Tenant Management API
  phrasing_intents:
  - id: createTenant
    intent: Create a tenant
    question: How do I add a new tenant to vManage?
  - id: updateTenantBulk
    intent: Update many tenants at once
    question: Can I update several tenants in one request?
  - id: getAllTenants
    intent: List all tenants
    question: Which tenants exist on my multitenant vManage?
  - id: createTenantAsync
    intent: Create a tenant asynchronously
    question: Can I create a tenant without waiting for it to finish?
  - id: createTenantAsyncBulk
    intent: Create tenants in bulk asynchronously
    question: Can I bulk-create tenants in vManage without waiting for each to finish?
  - id: deleteTenantAsyncBulk
    intent: Delete tenants asynchronously in bulk
    question: Can I delete many tenants at once without waiting?
  - id: getTenantHostingCapacity
    intent: Check vManage's tenant hosting capacity
    question: How many tenants can vManage host?
  - id: relocateAllTenantsFromVsmart
    intent: Move all tenants off a vSmart
    question: Can I move every tenant off one vSmart to another?
  phrasing_ops: 20
  slug: cisco-catalyst-sdwan-tenant-management-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Tenant Migration API from Cisco Catalyst SD-WAN — 5 operation(s) for tenant migration.
  name: Cisco Catalyst SD-WAN Tenant Migration API
  phrasing_intents:
  - id: downloadTenantData
    intent: Download a tenant data file
    question: How do I download a tenant data file for migration?
  - id: exportTenantData
    intent: Export tenant data for migration
    question: How do I export tenant data for a migration?
  - id: importTenantData
    intent: Import tenant data for a migration
    question: How do I import tenant data into a migration?
  - id: getMigrationToken
    intent: Get a token for a migration
    question: How do I get a token for a network migration?
  - id: reTriggerNetworkMigration
    intent: Re-trigger a network migration
    question: How do I re-run a network migration that failed?
  - id: migrateNetwork
    intent: Migrate a network to a new tenant
    question: How do I migrate a network into a new tenant?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-tenant-migration-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Tools - TAC Cases API from Cisco Catalyst SD-WAN — 2 operation(s) for tools - tac cases.
  name: Cisco Catalyst SD-WAN Tools - TAC Cases API
  phrasing_intents:
  - id: oauthAccess
    intent: Get an access token for SSO login
    question: How do I exchange an authorization code for an access token for SSO login?
  - id: getClientID
    intent: Get the vManage client ID
    question: What client ID do I need to authenticate against vManage?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-tools-tac-cases-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Topology - Topology Group API from Cisco Catalyst SD-WAN — 4 operation(s) for topology - topology group.
  name: Cisco Catalyst SD-WAN Topology - Topology Group API
  phrasing_intents:
  - id: CreateTopologyGroup
    intent: Create a topology group
    question: How do I create a new topology group?
  - id: GetTopologyGroupBySolution
    intent: List topology groups for a solution
    question: Which topology groups exist for a given solution?
  - id: GetTopologyGroup
    intent: Get a topology group
    question: What are the details of one topology group?
  - id: EditTopologyGroup
    intent: Edit a topology group
    question: How do I rename or redescribe an existing topology group?
  - id: DeleteTopologyGroup
    intent: Delete a topology group
    question: How do I delete a topology group?
  - id: deployTopologyGroup
    intent: Deploy a topology group to devices
    question: How do I push a topology group to the devices?
  - id: getTopologyGroupDeviceConfigurationPreview
    intent: Preview a device's config from a topology group
    question: What would a device's configuration look like from a topology group?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-topology-topology-group-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Troubleshooting MRE - Workflow API from Cisco Catalyst SD-WAN — 2 operation(s) for troubleshooting mre - workflow.
  name: Cisco Catalyst SD-WAN Troubleshooting MRE - Workflow API
  phrasing_intents:
  - id: getMreWorkflowStatus
    intent: Check an MRE troubleshooting workflow
    question: Has my MRE workflow finished?
  - id: getMreExecutionId
    intent: Launch an MRE troubleshooting workflow
    question: How do I start an MRE workflow on a device?
  phrasing_ops: 2
  slug: cisco-catalyst-sdwan-troubleshooting-mre-workflow-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Troubleshooting Tools - Device Connectivity API from Cisco Catalyst SD-WAN — 22 operation(s) for troubleshooting tools - device connectivity.
  name: Cisco Catalyst SD-WAN Troubleshooting Tools - Device Connectivity API
  phrasing_intents:
  - id: createAdminTech
    intent: Generate admin tech logs
    question: How do I collect admin tech logs from a device?
  - id: copyAdminTechOnDevice
    intent: Copy admin tech logs to a file
    question: How do I save admin tech logs from a device to a file?
  - id: deleteAdminTechOnDevice
    intent: Delete admin tech logs from a device
    question: How do I remove admin tech logs from a device?
  - id: downloadAdminTechFile
    intent: Download an admin tech log file
    question: How do I download admin tech logs from a device?
  - id: getSupportedAdminTechFeatures
    intent: Check admin tech features supported on a device
    question: Which admin tech commands does a particular device model support?
  - id: deleteAdminTechFile
    intent: Delete an admin tech log request
    question: How do I cancel an admin tech generation request?
  - id: listAdminTechsOnDevice
    intent: List admin tech logs on a device
    question: What admin tech logs exist on a device?
  - id: listAdminTechs
    intent: List admin tech log requests
    question: Which admin tech generation requests have been made?
  phrasing_ops: 22
  slug: cisco-catalyst-sdwan-troubleshooting-tools-device-connectivity-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Troubleshooting Tools - Device Group API from Cisco Catalyst SD-WAN — 5 operation(s) for troubleshooting tools - device group.
  name: Cisco Catalyst SD-WAN Troubleshooting Tools - Device Group API
  phrasing_intents:
  - id: listDeviceGroupList
    intent: List device groups
    question: Which device groups exist in my SD-WAN?
  - id: listDeviceGroups
    intent: List device groups for a site
    question: Which device groups belong to a site?
  - id: listGroupDevices
    intent: List devices in a device group
    question: Which devices are in a device group?
  - id: listGroupDevicesForMap
    intent: List devices in a group for a map
    question: Which devices are part of a group when I look at a map?
  - id: listGroupLinksForMap
    intent: List links between devices in a group
    question: Which links exist between devices in a group?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-troubleshooting-tools-device-group-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Troubleshooting Tools - Diagnostics API from Cisco Catalyst SD-WAN — 42 operation(s) for troubleshooting tools - diagnostics.
  name: Cisco Catalyst SD-WAN Troubleshooting Tools - Diagnostics API
  phrasing_intents:
  - id: getStatDataRawData_TroubleshootingToolsDiagnostics_2103
    intent: Get raw speed test statistics
    question: How do I pull raw speed test results from the diagnostics API?
  - id: getStatsRawData_TroubleshootingToolsDiagnostics_2104
    intent: Post a speed test query and get raw data
    question: Can I send a speed test query in a POST body and get raw results back?
  - id: getPostAggregationDataByQuery_TroubleshootingToolsDiagnostics_3304
    intent: Post an aggregation query and get speed test results
    question: Can I post an aggregation query to get speed test results?
  - id: getAggregationDataByQuery_TroubleshootingToolsDiagnostics_3303
    intent: Aggregate speed test data
    question: How do I get aggregated speed test results for a time range?
  - id: getStatDataRawDataAsCSV_TroubleshootingToolsDiagnostics_2503
    intent: Export speed test raw data as CSV
    question: How do I export speed test raw data as a CSV file?
  - id: getCount_TroubleshootingToolsDiagnostics_3003
    intent: Count speed test results matching a query
    question: How many speed test results match a given query?
  - id: getCountPost_TroubleshootingToolsDiagnostics_3004
    intent: Count speed test results with a POST body
    question: Can I send a speed test query in a POST body to get a count?
  - id: getStatDataFields_TroubleshootingToolsDiagnostics_2803
    intent: List fields available in speed test data
    question: Which fields are returned in the speed test raw data?
  phrasing_ops: 46
  slug: cisco-catalyst-sdwan-troubleshooting-tools-diagnostics-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Troubleshooting Tools - Network Wide Path Insight API from Cisco Catalyst SD-WAN — 11 operation(s) for troubleshooting tools - network wide path insight.
  name: Cisco Catalyst SD-WAN Troubleshooting Tools - Network Wide Path Insight API
  phrasing_intents:
  - id: exportTrace
    intent: Export a network path insight trace
    question: Can I export a NWPI trace for analysis?
  - id: importTrace
    intent: Import a network path trace file
    question: How do I load a saved trace file into path insight for analysis?
  - id: taskCreate
    intent: Create an auto-on network path insight task
    question: Can I schedule a network path insight task that starts automatically?
  - id: taskDelete
    intent: Delete an auto-on network path insight task
    question: Can I stop and delete an auto-on NWPI task?
  - id: taskStop
    intent: Stop an auto-on network path insight task
    question: Can I stop an auto-on NWPI task before it finishes?
  - id: getTaskHistory
    intent: List auto-on network path insight tasks
    question: Which auto-on NWPI tasks have run recently?
  - id: getTaskTrace
    intent: Get traces from an auto-on task
    question: What traces were captured by a scheduled NWPI task?
  - id: traceDelete
    intent: Delete a network path insight trace
    question: Can I delete a network path insight trace?
  phrasing_ops: 11
  slug: cisco-catalyst-sdwan-troubleshooting-tools-network-wide-path-insight-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Troubleshooting Tools - UMTS API from Cisco Catalyst SD-WAN — 4 operation(s) for troubleshooting tools - umts.
  name: Cisco Catalyst SD-WAN Troubleshooting Tools - UMTS API
  phrasing_intents:
  - id: enableSession
    intent: Start a UMTS session for a device
    question: How do I start a UMTS session for a device?
  - id: getUMTSData
    intent: Get UMTS statistics for a device
    question: What UMTS statistics are available for a device?
  - id: saveUMTSData
    intent: Save UMTS results from a device
    question: How does a device save its UMTS results?
  - id: updateUmtsSessionStatus
    intent: Start, stop or download a UMTS session
    question: How do I stop or download a UMTS session?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-troubleshooting-tools-umts-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Umbrella API from Cisco Catalyst SD-WAN — 5 operation(s) for umbrella.
  name: Cisco Catalyst SD-WAN Umbrella API
  phrasing_intents:
  - id: getAllKeysFromUmbrella
    intent: Get all Umbrella keys
    question: Where do I get the Umbrella keys for my integration?
  - id: getManagementKeysFromUmbrella
    intent: Get Umbrella management keys
    question: What management keys does Umbrella use for my integration?
  - id: getNetworkKeysFromUmbrella
    intent: Get Umbrella network device keys
    question: Which network device keys does Umbrella provide?
  - id: getReportingKeysFromUmbrella
    intent: Get Umbrella reporting keys
    question: Where do I get the Umbrella reporting keys?
  - id: sendMetaDataToUmbrella
    intent: Sync metadata to Umbrella
    question: How do I send metadata from my database to Umbrella?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-umbrella-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The url monitor API from Cisco Catalyst SD-WAN — 1 operation(s) for url monitor.
  name: Cisco Catalyst SD-WAN url monitor API
  phrasing_intents:
  - id: getUrlMonitor
    intent: List monitored URLs and alarms
    question: Which URLs are being monitored and are currently alarming?
  - id: createUrlMonitor
    intent: Monitor a URL
    question: How do I start monitoring a new URL?
  - id: updateUrlMonitor
    intent: Update URL monitor configuration
    question: How do I change the monitoring settings for an existing URL?
  - id: deleteUrlMonitor
    intent: Stop monitoring a URL
    question: How do I stop monitoring a URL I no longer care about?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-url-monitor-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Utility - Configuration DB API from Cisco Catalyst SD-WAN — 4 operation(s) for utility - configuration db.
  name: Cisco Catalyst SD-WAN Utility - Configuration DB API
  phrasing_intents:
  - id: returnMetric
    intent: Get a configuration database metric over time
    question: How has a particular configuration metric trended over a date range?
  - id: returnMetricFiles
    intent: Download a tar of configuration metric files
    question: Can I download all the raw metric files for a time window as a tarball?
  - id: getMetricsList
    intent: List enabled configuration database metrics
    question: Which metrics does the configuration database collect?
  - id: getDBSizeOnFile
    intent: Get configuration database disk usage
    question: How much disk space is the configuration database using?
  phrasing_ops: 4
  slug: cisco-catalyst-sdwan-utility-configuration-db-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Utility - Logging API from Cisco Catalyst SD-WAN — 7 operation(s) for utility - logging.
  name: Cisco Catalyst SD-WAN Utility - Logging API
  phrasing_intents:
  - id: listLogFileDetails
    intent: List details of an app server log file
    question: What does the app server log file contain?
  - id: listVManageServerLogLastNLines
    intent: Get the last N lines of the vManage log
    question: How do I see the most recent lines of the vManage server log?
  - id: listConfigurations
    intent: List logger configurations
    question: What logger configurations are currently set?
  - id: debugLog
    intent: Send a test debug log message
    question: How do I test that logging is working?
  - id: setLogLevel
    intent: Set the log level for a logger
    question: How do I turn up the verbosity of a logger?
  - id: listLoggers
    intent: List all loggers
    question: Which loggers are available to configure?
  - id: updateLoggerConfiguration
    intent: Update a logger's rollover settings
    question: How do I change how big a logger's log file can get before it rolls over?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-utility-logging-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Utility - OLAP DB API from Cisco Catalyst SD-WAN — 5 operation(s) for utility - olap db.
  name: Cisco Catalyst SD-WAN Utility - OLAP DB API
  phrasing_intents:
  - id: postStatsMigrationAction
    intent: Start, pause or restart stats migration
    question: How do I pause the stats migration to the OLAP database?
  - id: postStatsMigrationRangeConfig
    intent: Set the stats migration history range
    question: How do I limit how much historical data gets migrated after an upgrade?
  - id: getStatsMigrationRangeConfig
    intent: Get the stats migration historical range
    question: How far back does stats migration cover?
  - id: postStatsMigrationSettings
    intent: Update generic stats migration settings
    question: Can I change the general configuration for stats migration?
  - id: getStatsMigrationSettings
    intent: Get stats migration generic settings
    question: What generic settings control stats migration?
  - id: getStatsMigrationStatsDbInfo
    intent: Get stats database table info
    question: Which tables does stats migration use?
  - id: getStatsMigrationStatus
    intent: Get stats migration status
    question: Is stats migration running or paused?
  phrasing_ops: 7
  slug: cisco-catalyst-sdwan-utility-olap-db-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Utility - Security API from Cisco Catalyst SD-WAN — 1 operation(s) for utility - security.
  name: Cisco Catalyst SD-WAN Utility - Security API
  phrasing_intents:
  - id: checkGivenIpList
    intent: Check a list of IPs for compliance
    question: How do I check a list of IPs against the origin block list?
  phrasing_ops: 1
  slug: cisco-catalyst-sdwan-utility-security-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Wani Recommendations API from Cisco Catalyst SD-WAN — 5 operation(s) for wani recommendations.
  name: Cisco Catalyst SD-WAN Wani Recommendations API
  phrasing_intents:
  - id: applyWaniRecommendation
    intent: Apply a WANI recommendation to a policy
    question: How do I apply a WANI recommendation to a centralized policy?
  - id: getWaniRecommendations
    intent: Get WANI recommendations for a tenant
    question: What WANI recommendations does my tenant have?
  - id: getAppliedWaniRecommendations
    intent: List WANI recommendations applied to the tenant
    question: Which WANI recommendations have already been applied?
  - id: getListActivationStatus
    intent: Check if a WANI list is in an activated policy
    question: Is a particular WANI list part of an activated centralized policy?
  - id: getPolicyActivationStatus
    intent: Check whether a WANI policy is activated
    question: Is my WANI policy currently part of an active centralized policy?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-wani-recommendations-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Workflows - Controllers Upgrade API from Cisco Catalyst SD-WAN — 6 operation(s) for workflows - controllers upgrade.
  name: Cisco Catalyst SD-WAN Workflows - Controllers Upgrade API
  phrasing_intents:
  - id: triggerControllersUpgrade
    intent: Upgrade SD-WAN controllers to a target version
    question: How do I upgrade my SD-WAN controllers to a new image?
  - id: getAvailableVersions
    intent: List controller upgrade versions for an image type
    question: Which versions can I upgrade my SD-WAN controllers to?
  - id: cancelUpgrade
    intent: Cancel a running controller upgrade
    question: How do I stop a controller upgrade that is in progress?
  - id: rescheduleUpgrade
    intent: Reschedule a controller upgrade
    question: Can I move an already scheduled controller upgrade to a different time?
  - id: getUpgradeStatus
    intent: Check the status of a controller upgrade
    question: Is my controller upgrade still running or has it finished?
  - id: getVersionComplianceInfo
    intent: Check controller version compliance across tenants
    question: How many tenants are compliant with a given controller version?
  phrasing_ops: 6
  slug: cisco-catalyst-sdwan-workflows-controllers-upgrade-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - CloudExpress API from Cisco Catalyst SD-WAN — 13 operation(s) for configuration - cloudexpress.
  name: Cisco Catalyst SD-WAN Configuration - CloudExpress API
  phrasing_intents:
  - id: enableWebex_ConfigurationCloudexpress_2403
    intent: Enable Webex on CloudX (24.03)
    question: How do I turn on Webex for CloudX using the 24.03 update?
  - id: deleteWebexPrefixLists
    intent: Delete Webex prefix lists
    question: How do I remove the Webex prefix lists?
  - id: enableWebex_ConfigurationCloudexpress_2404
    intent: Add the Webex app to CloudX
    question: How do I add the Webex app to CloudX?
  - id: getCloudXStatus
    intent: List CloudX features
    question: Which CloudX features are available?
  - id: addCloudxType
    intent: Add a CloudX gateway type
    question: How do I add a CloudX gateway type?
  - id: getAttachedClientList
    intent: List sites attached to CloudX clients
    question: Which sites are attached to CloudX clients?
  - id: getAttachedDiaList
    intent: List sites attached to CloudX DIA
    question: Which sites are attached to CloudX DIA?
  - id: getAttachedGatewayList
    intent: List CloudX gateways
    question: Which gateways are attached to CloudX?
  phrasing_ops: 17
  slug: cisco-catalyst-sdwan-configuration-cloudexpress-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Feature Profile (SDWAN) API from Cisco Catalyst SD-WAN — 271 operation(s) for configuration - feature profile (sdwan).
  name: Cisco Catalyst SD-WAN Configuration - Feature Profile (SDWAN) API
  slug: cisco-catalyst-sdwan-configuration-feature-profile-sdwan-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Ise Server API from Cisco Catalyst SD-WAN — 14 operation(s) for configuration - ise server.
  name: Cisco Catalyst SD-WAN Configuration - Ise Server API
  phrasing_intents:
  - id: connect_ConfigurationIseServer_1203
    intent: Check ISE server reachability
    question: Is the Identity Services Engine server reachable from vManage?
  - id: updateIseServerCredentials
    intent: Update ISE server credentials
    question: How do I change the ISE server IP or password?
  - id: addIseServerCredentials
    intent: Add ISE server credentials
    question: How do I add a new Identity Services Engine server?
  - id: getIseServerCredentials
    intent: Get ISE server credentials
    question: What username, password and IP are configured for the ISE server?
  - id: deleteIseAndPxGridAccount
    intent: Delete ISE and PxGrid account
    question: How do I remove both ISE and PxGrid information from vManage?
  - id: getPxGridAccount
    intent: Get PxGrid account
    question: What PxGrid account is configured on vManage?
  - id: deletePxGrid
    intent: Delete PxGrid account
    question: How do I delete PxGrid account information?
  - id: getPxgridCert
    intent: Get the PxGrid certificate
    question: Where can I download the PxGrid certificate?
  phrasing_ops: 17
  slug: cisco-catalyst-sdwan-configuration-ise-server-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Configuration - Topology API from Cisco Catalyst SD-WAN — 5 operation(s) for configuration - topology.
  name: Cisco Catalyst SD-WAN Configuration - Topology API
  phrasing_intents:
  - id: createFullTopology
    intent: Create the full network topology
    question: How do I generate the complete topology of my SD-WAN network?
  - id: createDeviceTopology
    intent: Create topology for a device
    question: How do I get the topology centered on one device?
  - id: getSiteTopology
    intent: Get a site's topology
    question: How do I see the topology of a single site?
  - id: getSiteTopologyMonitorData
    intent: Get a site's topology monitor data
    question: Where do I get the monitor data for a site's topology?
  - id: createPhysicalTopology
    intent: Create the physical topology
    question: How do I generate the physical topology of the network?
  phrasing_ops: 5
  slug: cisco-catalyst-sdwan-configuration-topology-api
- baseURL: https://{sdwan-manager-host}:8443/dataservice
  baseurl_source: declared
  description: The Resourcepool API from Cisco Catalyst SD-WAN — 1 operation(s) for resourcepool.
  name: Cisco Catalyst SD-WAN Resourcepool API
  phrasing_intents:
  - id: getResources
    intent: Get a tenant's VPN resource pool
    question: Which VPN resource pool is assigned to a tenant?
  - id: deleteResources
    intent: Delete a tenant's VPN resource pool
    question: How do I release a tenant's VPN resource pool?
  - id: createResources
    intent: Create a VPN resource pool
    question: How do I create a new VPN resource pool for a tenant?
  phrasing_ops: 3
  slug: cisco-catalyst-sdwan-resourcepool-api
artifact_total: 407
asyncapis:
- description: ''
  name: Cisco Catalyst Sdwan Webhooks
  slug: cisco-catalyst-sdwan-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/agentic-access/cisco-catalyst-sdwan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-catalyst-sdwan-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/finops/cisco-catalyst-sdwan-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-catalyst-sdwan-finops.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/rules/cisco-catalyst-sdwan-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-catalyst-sdwan-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/vocabulary/cisco-catalyst-sdwan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-catalyst-sdwan-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/scopes/cisco-catalyst-sdwan-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cisco-catalyst-sdwan-scopes.yml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/hosts/cisco-catalyst-sdwan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-catalyst-sdwan-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/vendors/cisco-catalyst-sdwan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-catalyst-sdwan-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: commercial
  title: MIT
  type: License
  url: https://github.com/CiscoDevNet/sastre/blob/master/LICENSE
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/capabilities/cisco-catalyst-sdwan-capability-edges.yml
  title: Cisco Catalyst SD-WAN Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-catalyst-sdwan-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-administration-and-settings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-administration-and-settings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-ux-1-0-configuration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-ux-1-0-configuration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-ux-2-0-configuration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-ux-2-0-configuration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-feature-profiles-sd-wan-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-feature-profiles-sd-wan-system-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-feature-profiles-sd-wan-transport-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-feature-profiles-sd-wan-transport-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-feature-profiles-sd-wan-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-feature-profiles-sd-wan-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-feature-profiles-others-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-feature-profiles-others-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-feature-profiles-sd-routing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-feature-profiles-sd-routing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-feature-profiles-mobility-and-nfv-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-feature-profiles-mobility-and-nfv-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-monitoring-and-troubleshooting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-monitoring-and-troubleshooting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-sd-wan-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-sd-wan-services-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-partner-integrations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-partner-integrations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/overlays/cisco-catalyst-sdwan-others-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-sdwan-others-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/security/cisco-catalyst-sdwan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-catalyst-sdwan-domain-security.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/docs/sdwan/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/sdwan/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/sdwan/
- group: other
  title: ''
  type: Terraform
  url: https://github.com/CiscoDevNet/terraform-provider-sdwan
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/CiscoDevNet/catalyst-sdwan-mcp-community
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/docs/sdwan/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/sdwan/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://developer.cisco.com/docs/sdwan/developer-support/
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/tag/sd-wan
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: start
  title: ''
  type: SignUp
  url: https://id.cisco.com/signin/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: operate
  title: ''
  type: Community
  url: https://community.cisco.com/t5/networking-knowledge-base/cisco-sd-wan-tools-and-resources/ta-p/4862067
- group: learn
  title: ''
  type: Training
  url: https://developer.cisco.com/learning/tracks/sd-wan_programmability/
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/authentication/cisco-catalyst-sdwan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-catalyst-sdwan-authentication.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/conventions/cisco-catalyst-sdwan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-catalyst-sdwan-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/rate-limits/cisco-catalyst-sdwan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-catalyst-sdwan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/plans/cisco-catalyst-sdwan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-catalyst-sdwan-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/lifecycle/cisco-catalyst-sdwan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-catalyst-sdwan-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.cisco.com/docs/sdwan/versioning-and-deprecation/
- group: operate
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/changelog/cisco-catalyst-sdwan-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-catalyst-sdwan-changelog.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/errors/cisco-catalyst-sdwan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-catalyst-sdwan-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/conformance/cisco-catalyst-sdwan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-catalyst-sdwan-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/data-model/cisco-catalyst-sdwan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-catalyst-sdwan-data-model.yml
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/packages/cisco-catalyst-sdwan-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-catalyst-sdwan-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/packages/cisco-catalyst-sdwan-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-catalyst-sdwan-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/cli/cisco-catalyst-sdwan-cli.yml
  title: ''
  type: CLI
  url: cli/cisco-catalyst-sdwan-cli.yml
- group: start
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/sandbox/cisco-catalyst-sdwan-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-catalyst-sdwan-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/mcp/cisco-catalyst-sdwan-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-catalyst-sdwan-mcp.yml
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/mcp/cisco-catalyst-sdwan-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-catalyst-sdwan-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/asyncapi/cisco-catalyst-sdwan-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-catalyst-sdwan-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/llms/cisco-catalyst-sdwan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-catalyst-sdwan-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/security/cisco-catalyst-sdwan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-catalyst-sdwan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/security/cisco-catalyst-sdwan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-catalyst-sdwan-trust-center.yml
- group: other
  title: ''
  type: Terraform
  url: https://registry.terraform.io/providers/CiscoDevNet/sdwan/latest
- group: other
  title: ''
  type: Ansible
  url: https://galaxy.ansible.com/ui/repo/published/cisco/catalystwan
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/CiscoDevNet/sastre
- group: commercial
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/terms/cisco-catalyst-sdwan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cisco-catalyst-sdwan-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/cisco-catalyst-sdwan/deprecation/cisco-catalyst-sdwan-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cisco-catalyst-sdwan-deprecation-policy.yml
created: '2026-08-19'
description: 'Cisco Catalyst SD-WAN, built on the Viptela platform Cisco acquired in 2017, is Cisco''s wide-area network overlay: centralized policy, application-aware routing, and secure transport across MPLS, broadband and LTE. Its controller — SD-WAN Manager, formerly vManage — exposes a REST API of 4,138 published operations across 2,841 paths, documented on Cisco DevNet as thirteen OpenAPI 3.1.0 documents at release 26.1.0. The controller is customer-operated, so the base URL is each customer''s own instance at https://<sdwan-manager-host>:8443/dataservice — but the specification itself is public and anonymously fetchable from the DevNet documentation CDN, and is harvested verbatim here. Authentication is a JWT bearer token (20.18.1+) or a legacy JSESSIONID session, plus an X-XSRF-TOKEN header on writes; authorization is role-based, with every operation declaring the SD-WAN Manager permission it needs. The ecosystem includes a Terraform provider, three Ansible collections, the catalystwan
  Python SDK, the Sastre CLI and two community MCP servers published in the CiscoDevNet GitHub organization.'
finops:
- has_sources: true
  method: derived
  name: Cisco Catalyst SD-WAN Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-catalyst-sdwan-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco.png
json_schemas:
- name: DBQueryRuleObject
  property_count: 0
  slug: cisco-catalyst-sdwan-dbquery-rule-object
- name: DeviceHealthDetails
  property_count: 0
  slug: cisco-catalyst-sdwan-device-health-details
- name: OnDemandSchedule
  property_count: 0
  slug: cisco-catalyst-sdwan-on-demand-schedule
- name: OneTimeSchedule
  property_count: 0
  slug: cisco-catalyst-sdwan-one-time-schedule
- name: ReoccurDailySchedule
  property_count: 0
  slug: cisco-catalyst-sdwan-reoccur-daily-schedule
- name: ReoccurMonthlySchedule
  property_count: 0
  slug: cisco-catalyst-sdwan-reoccur-monthly-schedule
- name: ReoccurWeeklySchedule
  property_count: 0
  slug: cisco-catalyst-sdwan-reoccur-weekly-schedule
- name: ScheduleConfig
  property_count: 0
  slug: cisco-catalyst-sdwan-schedule-config
layout: provider
mcp_servers:
- description: ''
  name: Cisco Catalyst SD-WAN MCP Server
  slug: catalyst-sdwan-mcp-community
modified: '2026-08-19'
name: Cisco Catalyst SD-WAN
nav: Providers
network: true
overview: 'Cisco Catalyst SD-WAN publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 382 APIs, including Administration - Audit Log API, Administration - User and Group API, CCI Authorization Service  - CCI Registration API, and 379 more. Tagged areas include SD-WAN, Networking, WAN, Automation, and Policy.


  The Cisco Catalyst SD-WAN catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cisco Catalyst SD-WAN''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 61 more developer resources.'
plans:
- name: Cisco Catalyst SD-WAN Plans Pricing
  plan_count: 0
  slug: cisco-catalyst-sdwan-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: Cisco Catalyst SD-WAN Rate Limits
  slug: cisco-catalyst-sdwan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Cisco Catalyst SD-WAN API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 17
  slug: cisco-catalyst-sdwan-rules
scopes:
- name: Cisco Catalyst SD-WAN Scopes
  scope_count: 543
  slug: cisco-catalyst-sdwan-scopes
  summary_line: 543 scopes
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.75
  coverage:
    artifact_dirs: 43
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 80.8
    discoverability: 76.7
    operational_transparency: 76.2
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 382
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cisco-catalyst-sdwan/cisco-catalyst-sdwan-2026-09-02T145118.png
security:
- kind: authentication
  name: Cisco Catalyst SD-WAN Authentication
  slug: cisco-catalyst-sdwan-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Cisco Catalyst SD-WAN Domain Security
  slug: cisco-catalyst-sdwan-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cisco Catalyst SD-WAN Vulnerability Disclosure
  slug: cisco-catalyst-sdwan-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Cisco Catalyst SD-WAN Trust Center
  slug: cisco-catalyst-sdwan-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: cisco-catalyst-sdwan-alarm-webhooks
  slug: cisco-catalyst-sdwan-alarm-webhooks
  url: https://artifacts.apis.io/cisco-catalyst-sdwan/skills/cisco-catalyst-sdwan-alarm-webhooks.md
- name: cisco-catalyst-sdwan-config-group-deploy
  slug: cisco-catalyst-sdwan-config-group-deploy
  url: https://artifacts.apis.io/cisco-catalyst-sdwan/skills/cisco-catalyst-sdwan-config-group-deploy.md
- name: cisco-catalyst-sdwan-fabric-inventory
  slug: cisco-catalyst-sdwan-fabric-inventory
  url: https://artifacts.apis.io/cisco-catalyst-sdwan/skills/cisco-catalyst-sdwan-fabric-inventory.md
- name: cisco-catalyst-sdwan-provider-get-sdwan-devices
  slug: cisco-catalyst-sdwan-provider-get-sdwan-devices
  url: https://artifacts.apis.io/cisco-catalyst-sdwan/skills/cisco-catalyst-sdwan-provider-get-sdwan-devices.md
- name: cisco-catalyst-sdwan-tunnel-troubleshooting
  slug: cisco-catalyst-sdwan-tunnel-troubleshooting
  url: https://artifacts.apis.io/cisco-catalyst-sdwan/skills/cisco-catalyst-sdwan-tunnel-troubleshooting.md
slug: cisco-catalyst-sdwan
tags:
- SD-WAN
- Networking
- WAN
- Automation
- Policy
- Enterprise
- Network Management
- Infrastructure as Code
- Observability
- Cisco
website: https://www.cisco.com/
---
