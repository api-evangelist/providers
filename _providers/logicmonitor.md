---
access_model:
  confidence: high
  label: 14-day trial, pricing by quote
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 229
  human_in_the_loop: 3
  name: LogicMonitor Agentic Access
  operation_count: 411
  slug: logicmonitor-agentic-access
  summary_line: 411 operations · 229 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: A Model Context Protocol server over the LogicMonitor REST API v3, published to npm as logicmonitor-api-mcp and hosted in the LogicMonitor GitHub organization, exposing 13 resource-shaped tools for de
  name: LogicMonitor MCP Server
  slug: logicmonitor-mcp
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Access Group API from LogicMonitor — 4 operation(s) for access group.
  name: LogicMonitor Access Group API
  phrasing_intents:
  - id: patchAccessGroup
    intent: Change an access group's name or description
    question: How do I rename an access group without resending its whole definition?
  - id: getAccessGroupById
    intent: Get an access group
    question: How do I look up one access group by ID?
  - id: deleteAccessGroup
    intent: Delete an access group
    question: How do I delete an access group?
  - id: updateAccessGroup
    intent: Replace an access group's definition
    question: How do I overwrite an access group's full definition?
  - id: mapUnMapModuleToAccessGroup
    intent: Map or unmap modules to an access group
    question: How do I give an access group permission to a module?
  - id: addAccessGroup
    intent: Create an access group
    question: How do I create a new access group?
  - id: getAccessGroupList
    intent: List access groups
    question: Which access groups exist in my account?
  phrasing_ops: 7
  slug: logicmonitor-access-group-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Action Chains API from LogicMonitor — 2 operation(s) for action chains.
  name: LogicMonitor Action Chains API
  phrasing_intents:
  - id: addActionChain
    intent: Create an action chain
    question: How do I create a new action chain from stages?
  - id: getActionChainsList
    intent: List action chains
    question: Which action chains are configured in LogicMonitor?
  - id: patchActionChainById
    intent: Change an action chain's stages
    question: Can I change just the stages of an action chain?
  - id: getActionChainById
    intent: Get an action chain
    question: What stages does a specific action chain contain?
  - id: deleteActionChainById
    intent: Delete an action chain
    question: How do I delete an action chain?
  - id: updateActionChainById
    intent: Replace an action chain
    question: How do I overwrite an action chain's stages?
  phrasing_ops: 6
  slug: logicmonitor-action-chains-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Action Rules API from LogicMonitor — 3 operation(s) for action rules.
  name: LogicMonitor Action Rules API
  phrasing_intents:
  - id: patchActionRuleById
    intent: Partially update an action rule
    question: Can I change just the severity levels of an action rule without resending everything?
  - id: getActionRuleById
    intent: Get an action rule
    question: How do I look up one action rule by its ID?
  - id: deleteActionRuleById
    intent: Delete an action rule
    question: How do I remove an action rule I no longer need?
  - id: updateActionRuleById
    intent: Replace an action rule's definition
    question: How do I overwrite an existing action rule's device groups and severity levels?
  - id: patchActionRuleStatusById
    intent: Toggle an action rule's enabled state
    question: Can I flip an action rule's enabled flag without a full update?
  - id: getActionRuleStatusById
    intent: Check an action rule's enabled state
    question: Is a particular action rule currently enabled?
  - id: updateActionRuleStatusById
    intent: Enable or disable an action rule
    question: How do I turn an action rule on or off?
  - id: addActionRule
    intent: Create an action rule
    question: How do I create a new action rule that runs an action chain on a device group?
  phrasing_ops: 9
  slug: logicmonitor-action-rules-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Alert Rules API from LogicMonitor — 2 operation(s) for alert rules.
  name: LogicMonitor Alert Rules API
  phrasing_intents:
  - id: patchAlertRuleById
    intent: Change part of an alert rule
    question: Can I change just the escalation interval on an alert rule without resending the rest?
  - id: getAlertRuleById
    intent: Get an alert rule
    question: How do I look up one alert rule by its ID?
  - id: deleteAlertRuleById
    intent: Delete an alert rule
    question: How do I remove an alert rule I no longer need?
  - id: updateAlertRuleById
    intent: Replace an alert rule
    question: How do I change the escalation chain and priority on an existing alert rule?
  - id: addAlertRule
    intent: Create an alert rule
    question: How do I create a new alert rule for a specific device or datasource?
  - id: getAlertRuleList
    intent: List alert rules
    question: Which alert rules are configured in LogicMonitor?
  phrasing_ops: 6
  slug: logicmonitor-alert-rules-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Alerts API from LogicMonitor — 5 operation(s) for alerts.
  name: LogicMonitor Alerts API
  phrasing_intents:
  - id: getAlertById
    intent: Get one alert
    question: What is the status of a specific alert?
  - id: getAlertList
    intent: List alerts
    question: Which alerts are currently open?
  - id: ackAlertById
    intent: Acknowledge an alert
    question: How do I acknowledge an alert as seen?
  - id: addAlertNoteById
    intent: Add a note to an alert
    question: Can I attach a note to an alert?
  - id: escalatedAlertById
    intent: Escalate an alert
    question: How do I escalate an alert to the next level?
  phrasing_ops: 5
  slug: logicmonitor-alerts-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The API Tokens API from LogicMonitor — 3 operation(s) for api tokens.
  name: LogicMonitor API Tokens API
  phrasing_intents:
  - id: addApiTokenByAdminId
    intent: Create API tokens for a user
    question: How do I generate a new API token for an admin user?
  - id: getApiTokenListByAdminId
    intent: List API tokens for one user
    question: Which API tokens are assigned to a particular admin user?
  - id: patchApiTokenByAdminId
    intent: Disable or enable an API token
    question: Can I disable an admin's API token without deleting it?
  - id: deleteApiTokenById
    intent: Delete an API token
    question: How do I revoke a single admin's API token?
  - id: updateApiTokenByAdminId
    intent: Replace an API token's roles and note
    question: Can I overwrite an existing API token's roles and note?
  - id: getApiTokenList
    intent: List API tokens across all users
    question: Which API tokens exist across every admin user?
  phrasing_ops: 6
  slug: logicmonitor-api-tokens-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The ApiPerfStats API from LogicMonitor — 1 operation(s) for apiperfstats.
  name: LogicMonitor API Perf Stats API
  phrasing_intents:
  - id: getExternalApiStats
    intent: Get external API performance stats
    question: How are my external APIs performing in LogicMonitor?
  phrasing_ops: 1
  slug: logicmonitor-apiperfstats-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The AppliesToFunctions API from LogicMonitor — 3 operation(s) for appliestofunctions.
  name: LogicMonitor Applies To Functions API
  phrasing_intents:
  - id: patchAppliesToFunction
    intent: Patch an applies-to function
    question: How do I change just the description of an applies-to function?
  - id: getAppliesToFunctionById
    intent: Get an applies-to function
    question: How do I read the code and name of one applies-to function?
  - id: deleteAppliesToFunctionById
    intent: Delete an applies-to function
    question: How do I delete an applies-to function?
  - id: updateAppliesToFunction
    intent: Replace an applies-to function
    question: How do I overwrite an applies-to function's code and name?
  - id: addAppliesToFunction
    intent: Create an applies-to function
    question: How do I create a new applies-to function?
  - id: getAppliesToFunctionList
    intent: List applies-to functions
    question: Which applies-to functions are defined in LogicMonitor?
  - id: importAppliesToFunctionJson
    intent: Import applies-to functions from JSON
    question: How do I import applies-to functions from a JSON file?
  phrasing_ops: 7
  slug: logicmonitor-appliestofunctions-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Audit Logs API from LogicMonitor — 2 operation(s) for audit logs.
  name: LogicMonitor Audit Logs API
  phrasing_intents:
  - id: getAuditLogById
    intent: Get one audit log entry
    question: Can I look up a single audit log entry by its id?
  - id: getAuditLogList
    intent: List audit log entries
    question: Who logged in to LogicMonitor and when?
  phrasing_ops: 2
  slug: logicmonitor-audit-logs-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Automated Diagnostic & Remediation API from LogicMonitor — 2 operation(s) for automated diagnostic & remediation.
  name: LogicMonitor Automated Diagnostic & Remediation API
  phrasing_intents:
  - id: getDiagnosticRemediationExecutionResults
    intent: Get diagnostic and remediation results
    question: Did a diagnostic or remediation run on a device or alert?
  - id: getDiagnosticRemediationAssignedSources
    intent: List diagnostic and remediation modules
    question: Which diagnostic and remediation modules are assigned to a device?
  phrasing_ops: 2
  slug: logicmonitor-automated-diagnostic-remediation-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Collector Groups API from LogicMonitor — 3 operation(s) for collector groups.
  name: LogicMonitor Collector Groups API
  phrasing_intents:
  - id: addCollectorGroup
    intent: Create a collector group
    question: How do I create a new collector group?
  - id: getCollectorGroupList
    intent: List collector groups
    question: Which collector groups are defined in LogicMonitor?
  - id: patchCollectorGroupById
    intent: Update a collector group
    question: How do I change just the description of a collector group?
  - id: getCollectorGroupById
    intent: Get a collector group
    question: What auto-balance settings does a collector group have?
  - id: deleteCollectorGroupById
    intent: Delete a collector group
    question: How do I delete a collector group?
  - id: updateCollectorGroupById
    intent: Replace a collector group
    question: How do I overwrite a collector group's settings entirely?
  - id: getCollectorsByGroupId
    intent: List collectors in a collector group
    question: Which collectors are members of a particular collector group?
  phrasing_ops: 7
  slug: logicmonitor-collector-groups-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Collectors API from LogicMonitor — 15 operation(s) for collectors.
  name: LogicMonitor Collectors API
  phrasing_intents:
  - id: addCollector
    intent: Register a new collector
    question: How do I add a new collector to monitor devices?
  - id: getCollectorList
    intent: List collectors
    question: Which collectors are registered in my LogicMonitor account?
  - id: patchCollectorById
    intent: Update a collector's settings
    question: How do I change the hostname or description of a collector?
  - id: getCollectorById
    intent: Get a collector
    question: What is the status and uptime of one collector?
  - id: deleteCollectorById
    intent: Delete a collector
    question: How do I remove a collector from my account?
  - id: updateCollectorById
    intent: Replace a collector's configuration
    question: How do I overwrite a collector's configuration file?
  - id: getCollectorInstaller
    intent: Download a collector installer
    question: How do I download the installer for a collector on a specific OS?
  - id: ackCollectorDownAlertById
    intent: Acknowledge a collector down alert
    question: How do I acknowledge that a collector is down?
  phrasing_ops: 20
  slug: logicmonitor-collectors-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The CollectorVersions API from LogicMonitor — 1 operation(s) for collectorversions.
  name: LogicMonitor Collector Versions API
  phrasing_intents:
  - id: getCollectorVersionList
    intent: List collector versions
    question: Which LogicMonitor collector versions are available?
  phrasing_ops: 1
  slug: logicmonitor-collectorversions-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The ConfigSources API from LogicMonitor — 5 operation(s) for configsources.
  name: LogicMonitor Config Sources API
  phrasing_intents:
  - id: importConfigSource
    intent: Import a config source from XML
    question: How do I load a configuration source into LogicMonitor from an XML file?
  - id: patchConfigSourceById
    intent: Patch a config source's settings
    question: How do I change just the description of a config source?
  - id: getConfigSourceById
    intent: Get a config source by ID
    question: What are the details of one config source?
  - id: deleteConfigSourceById
    intent: Delete a config source
    question: How do I remove a config source?
  - id: updateConfigSourceById
    intent: Update a config source
    question: How do I change the description and collect interval of a config source?
  - id: importConfigSourceJson
    intent: Import a config source from JSON
    question: How do I import a config source using JSON data?
  - id: getUpdateReasonListByConfigSourceId
    intent: List update reasons for a config source
    question: Why was a config source last updated?
  - id: addConfigSource
    intent: Create a config source
    question: How do I create a new config source?
  phrasing_ops: 9
  slug: logicmonitor-configsources-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Cost Optimization Recommendations API from LogicMonitor — 3 operation(s) for cost optimization recommendations.
  name: LogicMonitor Cost Optimization Recommendations API
  phrasing_intents:
  - id: getRecommendationsList
    intent: List cost optimization recommendations
    question: What cost-saving recommendations does LogicMonitor have for my cloud resources?
  - id: getRecommendationCategoriesList
    intent: List cost optimization recommendation categories
    question: Which categories group cost optimization recommendations?
  - id: getRecommendationById
    intent: Get a cost optimization recommendation
    question: What does a specific cost optimization recommendation suggest?
  phrasing_ops: 3
  slug: logicmonitor-cost-optimization-recommendations-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Dashboard Groups API from LogicMonitor — 3 operation(s) for dashboard groups.
  name: LogicMonitor Dashboard Groups API
  phrasing_intents:
  - id: patchDashboardGroupById
    intent: Rename or re-parent a dashboard group
    question: How do I rename a dashboard group?
  - id: getDashboardGroupById
    intent: Get a dashboard group
    question: How do I look up one dashboard group by ID?
  - id: deleteDashboardGroupById
    intent: Delete a dashboard group
    question: How do I delete a dashboard group?
  - id: updateDashboardGroupById
    intent: Replace a dashboard group
    question: How do I overwrite a dashboard group's name and description?
  - id: addDashboardGroup
    intent: Create a dashboard group
    question: How do I create a new dashboard group?
  - id: getDashboardGroupList
    intent: List dashboard groups
    question: Which dashboard groups exist in my account?
  - id: addDashboardGroupAsynchronously
    intent: Clone a dashboard group
    question: How do I clone a dashboard group in the background?
  phrasing_ops: 7
  slug: logicmonitor-dashboard-groups-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Dashboards API from LogicMonitor — 3 operation(s) for dashboards.
  name: LogicMonitor Dashboards API
  phrasing_intents:
  - id: addDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard?
  - id: getDashboardList
    intent: List dashboards
    question: Which dashboards are available in LogicMonitor?
  - id: getWidgetListByDashboardId
    intent: List widgets on a dashboard
    question: What widgets are on a given dashboard?
  - id: patchDashboardById
    intent: Update a dashboard's name or description
    question: How do I rename a dashboard?
  - id: getDashboardById
    intent: Get a dashboard
    question: How do I view one dashboard's details?
  - id: deleteDashboardById
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: updateDashboardById
    intent: Replace a dashboard's configuration
    question: How do I overwrite a dashboard's full configuration?
  phrasing_ops: 7
  slug: logicmonitor-dashboards-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Data API from LogicMonitor — 9 operation(s) for data.
  name: LogicMonitor Data API
  phrasing_intents:
  - id: getDeviceConfigSourceConfigById
    intent: Get a config for a device data source instance
    question: How do I read the configuration of a specific instance of a device data source?
  - id: getDeviceDatasourceInstanceGraphData
    intent: Get graph data for a device instance
    question: How do I pull graph data for a single device data source instance?
  - id: getDeviceDatasourceInstanceGroupOverviewGraphData
    intent: Get overview graph data for a device instance group
    question: How do I get the overview graph for a group of device instances?
  - id: getWebsiteGraphData
    intent: Get website checkpoint graph data
    question: How do I get the graph data for a website checkpoint?
  - id: getDeviceInstanceGraphDataOnlyByInstanceId
    intent: Get graph data for a device instance by id
    question: How do I get a device instance's graph data when I only have its instance id?
  - id: getDeviceDatasourceInstanceData
    intent: Get performance data for a device instance
    question: Can I pull latest metric values for one instance of a device datasource?
  - id: getWidgetDataById
    intent: Get dashboard widget data
    question: How do I fetch the data behind a dashboard widget?
  - id: getWebsiteCheckpointDataById
    intent: Get data for a website checkpoint
    question: How do I get the raw data for a website checkpoint?
  phrasing_ops: 9
  slug: logicmonitor-data-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Datasource Instances API from LogicMonitor — 13 operation(s) for datasource instances.
  name: LogicMonitor Datasource Instances API
  phrasing_intents:
  - id: getDeviceConfigSourceConfigList
    intent: Get detailed config for a device instance
    question: How do I see the detailed configuration of a device instance?
  - id: addDeviceDatasourceInstanceGroup
    intent: Create an instance group for a device datasource
    question: How do I group several instances of a device datasource together?
  - id: getDeviceDatasourceInstanceGroupList
    intent: List instance groups for a device datasource
    question: Which instance groups exist for a device datasource?
  - id: collectDeviceConfigSourceConfig
    intent: Collect config data for a device instance now
    question: How do I force a device instance to collect its configuration right away?
  - id: addDeviceDatasourceInstance
    intent: Add an instance to a device datasource
    question: How do I add a new instance to a device datasource?
  - id: getDeviceDatasourceInstanceList
    intent: List an interface's performance data instances
    question: What historical data instances does a given interface instance expose?
  - id: getDeviceDatasourceInstanceSDTHistory
    intent: Get SDT history for a device instance
    question: What scheduled downtime has been recorded for a device instance?
  - id: patchDeviceDatasourceInstanceGroupById
    intent: Partially update a device instance group
    question: How do I patch the name of an existing instance group on a device datasource?
  phrasing_ops: 20
  slug: logicmonitor-datasource-instances-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Debug API from LogicMonitor — 2 operation(s) for debug.
  name: LogicMonitor Debug API
  phrasing_intents:
  - id: executeDebugCommand
    intent: Run a debug command on a Collector
    question: How do I run a debug command on a LogicMonitor Collector?
  - id: getDebugCommandResult
    intent: Get a Collector debug command result
    question: What did a Collector return from a debug command?
  phrasing_ops: 2
  slug: logicmonitor-debug-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Delta API from LogicMonitor — 2 operation(s) for delta.
  name: LogicMonitor Delta API
  phrasing_intents:
  - id: getDeltaIdWithDevices
    intent: Get the next device delta ID
    question: How do I get the next device delta ID for incremental sync?
  - id: getDeltaDevices
    intent: Get devices matching a delta ID
    question: How do I fetch the devices that changed since a given delta ID?
  phrasing_ops: 2
  slug: logicmonitor-delta-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Device Groups API from LogicMonitor — 19 operation(s) for device groups.
  name: LogicMonitor Device Groups API
  phrasing_intents:
  - id: getImmediateDeviceListByDeviceGroupId
    intent: List devices directly in a device group
    question: Which devices sit directly under a device group without going through its subgroups?
  - id: getDeviceGroupDatasourceList
    intent: List data sources configured for a device group
    question: What data sources are configured on a device group?
  - id: getAwsExternalId
    intent: Get the AWS external ID for cloud integration
    question: Where do I get the external ID LogicMonitor uses to integrate with my AWS account?
  - id: addDeviceGroupProperty
    intent: Add a custom property to a device group
    question: How do I add a custom property to a device group?
  - id: getDeviceGroupPropertyList
    intent: List properties set on a device group
    question: What custom properties are set on a device group?
  - id: patchDeviceGroupById
    intent: Partially update a device group
    question: Can I turn off alerting on a device group without resending all its settings?
  - id: getDeviceGroupById
    intent: Get a device group
    question: What are the details of a device group?
  - id: deleteDeviceGroupById
    intent: Delete a device group
    question: How do I delete a device group?
  phrasing_ops: 29
  slug: logicmonitor-device-groups-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Devices API from LogicMonitor — 20 operation(s) for devices.
  name: LogicMonitor Devices API
  phrasing_intents:
  - id: getDeviceDatasourceList
    intent: List the data sources on a device
    question: Which data sources are configured on a particular device?
  - id: addDevice
    intent: Add a new device
    question: How do I add a new server or network device to LogicMonitor?
  - id: getDeviceList
    intent: List monitored devices
    question: What devices are being monitored in my LogicMonitor account?
  - id: getAlertListByDeviceId
    intent: List alerts on a device
    question: What alerts are firing on a specific device?
  - id: scheduleAutoDiscoveryByDeviceId
    intent: Schedule active discovery for a device
    question: How do I force LogicMonitor to actively discover a device?
  - id: getSDTHistoryByDeviceId
    intent: Get a device's SDT history
    question: What scheduled downtimes has a device had?
  - id: patchDevice
    intent: Patch a device's properties
    question: How do I change just a device's display name without resending everything?
  - id: getDeviceById
    intent: Get a device by ID
    question: What are the details of a specific device?
  phrasing_ops: 28
  slug: logicmonitor-devices-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The DiagnosticSources API from LogicMonitor — 4 operation(s) for diagnosticsources.
  name: LogicMonitor Diagnostic Sources API
  phrasing_intents:
  - id: executeDiagnosticsManually
    intent: Run a diagnostic module on a host
    question: How do I trigger a diagnostic module on a host?
  - id: addDiagnosticSource
    intent: Add a diagnostic source
    question: How do I add a new diagnostic module?
  - id: getDiagnosticSourcesList
    intent: List diagnostic sources
    question: What diagnostic sources are available?
  - id: patchDiagnosticSourceById
    intent: Update a diagnostic source
    question: Can I change just the description of a diagnostic source?
  - id: getDiagnosticSourcesById
    intent: Get a diagnostic source
    question: What script does a diagnostic source run?
  - id: deleteDiagnosticSourceById
    intent: Delete a diagnostic source
    question: How do I remove a diagnostic module?
  - id: updateDiagnosticSourceById
    intent: Replace a diagnostic source
    question: How do I overwrite a diagnostic module's script?
  - id: importDiagnosticSourceJson
    intent: Import diagnostic sources from JSON
    question: How do I bulk import diagnostic modules from a JSON file?
  phrasing_ops: 8
  slug: logicmonitor-diagnosticsources-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The DNS Mapping API from LogicMonitor — 1 operation(s) for dns mapping.
  name: LogicMonitor DNS Mapping API
  phrasing_intents:
  - id: addDNSMapping
    intent: Map an IP range to a DNS server
    question: How do I map a range of IP addresses to a DNS server?
  phrasing_ops: 1
  slug: logicmonitor-dns-mapping-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The DNSMappings API from LogicMonitor — 1 operation(s) for dnsmappings.
  name: LogicMonitor DNS Mappings API
  phrasing_intents:
  - id: importDNSMapping
    intent: Import DNS mappings from a CSV
    question: How do I load a CSV of DNS mappings into LogicMonitor?
  phrasing_ops: 1
  slug: logicmonitor-dnsmappings-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Escalation Chains API from LogicMonitor — 2 operation(s) for escalation chains.
  name: LogicMonitor Escalation Chains API
  phrasing_intents:
  - id: addEscalationChain
    intent: Create an alert escalation chain
    question: How do I create a new escalation chain for alert notifications?
  - id: getEscalationChainList
    intent: List alert escalation chains
    question: Which alert escalation chains are configured in LogicMonitor?
  - id: patchEscalationChainById
    intent: Update an escalation chain
    question: Can I change just the destinations of an escalation chain?
  - id: getEscalationChainById
    intent: Get an alert escalation chain
    question: What destinations and throttling settings does a particular escalation chain have?
  - id: deleteEscalationChainById
    intent: Delete an escalation chain
    question: How do I delete an escalation chain?
  - id: updateEscalationChainById
    intent: Replace an escalation chain
    question: How do I overwrite an existing escalation chain's destinations?
  phrasing_ops: 6
  slug: logicmonitor-escalation-chains-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The IntegrationAuditLogs API from LogicMonitor — 1 operation(s) for integrationauditlogs.
  name: LogicMonitor Integration Audit Logs API
  phrasing_intents:
  - id: getIntegrationAuditLogs
    intent: List integration audit logs
    question: Who created or changed integrations in LogicMonitor recently?
  phrasing_ops: 1
  slug: logicmonitor-integrationauditlogs-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The JobMonitor API from LogicMonitor — 4 operation(s) for jobmonitor.
  name: LogicMonitor Job Monitor API
  phrasing_intents:
  - id: importJobMonitorJson
    intent: Import a JobMonitor from JSON
    question: How do I bulk import JobMonitors using a JSON file?
  - id: patchJobMonitor
    intent: Patch a JobMonitor's settings
    question: Can I change just the cron schedule of a JobMonitor without resending everything?
  - id: getJobMonitorById
    intent: Get a JobMonitor by ID
    question: How do I look up one JobMonitor by its ID?
  - id: deleteJobMonitor
    intent: Delete a JobMonitor
    question: How do I delete a JobMonitor I no longer need?
  - id: updateJobMonitor
    intent: Replace a JobMonitor's settings
    question: How do I overwrite an existing JobMonitor's cron schedule and alert settings?
  - id: importBatchJob
    intent: Import a batch job from XML
    question: How do I import a batch job using an XML file?
  - id: addJobMonitor
    intent: Create a JobMonitor
    question: How do I create a new JobMonitor that alerts if a batch job doesn't start?
  - id: getJobMonitorList
    intent: List JobMonitors
    question: Which batch job monitors are set up in my account?
  phrasing_ops: 8
  slug: logicmonitor-jobmonitor-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The LogAlertGroups API from LogicMonitor — 2 operation(s) for logalertgroups.
  name: LogicMonitor Log Alert Groups API
  phrasing_intents:
  - id: patchLogAlertGroup
    intent: Patch a log alert group
    question: Can I change just the query of a log alert group?
  - id: getLogAlertGroupById
    intent: Get a log alert group
    question: How do I see the partitions and query of one log alert group?
  - id: deleteLogAlertGroup
    intent: Delete a log alert group
    question: How do I delete a log alert group?
  - id: updateLogAlertGroup
    intent: Replace a log alert group
    question: Can I overwrite a whole log alert group's partitions and query at once?
  - id: addLogAlertGroup
    intent: Create a log alert group
    question: How do I create a new log alert group?
  - id: getLogAlertGroupsList
    intent: List log alert groups
    question: Which log alert groups exist in my account?
  phrasing_ops: 6
  slug: logicmonitor-logalertgroups-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The LogAlerts API from LogicMonitor — 3 operation(s) for logalerts.
  name: LogicMonitor Log Alerts API
  phrasing_intents:
  - id: patchLogAlerts
    intent: Change fields of a log alert processor
    question: How do I change just the severity of a log alert?
  - id: getLogAlertsById
    intent: Get one log alert processor
    question: How do I read the settings of a single log alert processor?
  - id: deleteLogAlertsById
    intent: Delete a log alert processor
    question: How do I delete a log alert processor?
  - id: updateLogAlerts
    intent: Replace a log alert processor
    question: How do I overwrite a log alert processor's settings entirely?
  - id: addLogAlerts
    intent: Add a log alert processor
    question: How do I create a new log alert?
  - id: getLogAlerts
    intent: List all log alert processors
    question: Which log alert processors are configured?
  - id: updateDisableLogAlerts
    intent: Enable or disable a log alert processor
    question: How do I disable a log alert without deleting it?
  phrasing_ops: 7
  slug: logicmonitor-logalerts-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The LogicModules API from LogicMonitor — 1 operation(s) for logicmodules.
  name: LogicMonitor Logic Modules API
  phrasing_intents:
  - id: getV4Metadata
    intent: Get logic module metadata
    question: What metadata is available for LogicModules?
  phrasing_ops: 1
  slug: logicmonitor-logicmodules-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The LogPartitions API from LogicMonitor — 4 operation(s) for logpartitions.
  name: LogicMonitor Log Partitions API
  phrasing_intents:
  - id: partitionAction
    intent: Perform an action on a log partition
    question: Can I pause or resume a log partition?
  - id: createLogPartition
    intent: Create a log partition
    question: How do I create a new log partition for a criteria?
  - id: getAllLogPartitions
    intent: List all log partitions
    question: Which log partitions exist in my tenant?
  - id: patchLogPartition
    intent: Patch a log partition
    question: Can I change just the description of a log partition?
  - id: getPartitionById
    intent: Get a log partition
    question: What are the details of one log partition?
  - id: deleteLogPartitionById
    intent: Delete a log partition
    question: How do I delete a log partition?
  - id: updateLogPartition
    intent: Replace a log partition's settings
    question: How do I fully replace a log partition's criteria and name?
  - id: getRetentionList
    intent: List log retention settings
    question: What retention settings are configured for log partitions?
  phrasing_ops: 8
  slug: logicmonitor-logpartitions-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The LogQueryGroups API from LogicMonitor — 6 operation(s) for logquerygroups.
  name: LogicMonitor Log Query Groups API
  phrasing_intents:
  - id: getLogQueriesByGroupId
    intent: List the log queries in a group
    question: Which log queries belong to a particular log query group?
  - id: importLogQueryGroups
    intent: Import log query groups and queries
    question: How do I bulk import log query groups and their queries?
  - id: addLogQueryGroup
    intent: Create a log query group
    question: How do I create a new group to organize my log queries?
  - id: getLogQueryGroupList
    intent: List all log query groups
    question: What log query groups exist in my account?
  - id: getLogQueryGroupListByGroupType
    intent: List log query groups of a type
    question: Which log query groups are of a given type?
  - id: patchLogQueryGroup
    intent: Rename or re-parent a log query group
    question: Can I rename a log query group without resending all its queries?
  - id: getLogQueryGroupById
    intent: Get a log query group
    question: What are the details of one log query group?
  - id: deleteLogQueryGroup
    intent: Delete a log query group
    question: How do I delete a log query group?
  phrasing_ops: 10
  slug: logicmonitor-logquerygroups-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Metrics API from LogicMonitor — 2 operation(s) for metrics.
  name: LogicMonitor Metrics API
  phrasing_intents:
  - id: getMetricsUsage
    intent: Get metrics usage
    question: How many metrics are my account using?
  - id: getMetricsSummary
    intent: Get metrics usage with company settings
    question: How does my metrics usage compare with company settings?
  phrasing_ops: 2
  slug: logicmonitor-metrics-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Netscans API from LogicMonitor — 2 operation(s) for netscans.
  name: LogicMonitor Netscans API
  phrasing_intents:
  - id: addNetscan
    intent: Create a network discovery scan
    question: How do I schedule a network discovery scan with a collector?
  - id: getNetscanList
    intent: List network discovery scans
    question: Which network discovery scans are configured in LogicMonitor?
  - id: patchNetscan
    intent: Update a network discovery scan
    question: Can I change just the schedule of a netscan without resending it?
  - id: getNetscanById
    intent: Get a network discovery scan
    question: What method and schedule does one netscan use?
  - id: deleteNetscanById
    intent: Delete a network discovery scan
    question: How do I remove a netscan I no longer need?
  - id: updateNetscan
    intent: Replace a network discovery scan
    question: How do I change the schedule of an existing netscan?
  phrasing_ops: 6
  slug: logicmonitor-netscans-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The OID API from LogicMonitor — 3 operation(s) for oid.
  name: LogicMonitor OID API
  phrasing_intents:
  - id: patchOID
    intent: Change a sysOID map
    question: Can I change just the OID pattern on a sysOID map without replacing it?
  - id: getOidById
    intent: Get an SNMP sysOID map
    question: How do I look up the OID pattern a sysOID map uses?
  - id: deleteOID
    intent: Delete a sysOID map
    question: How do I remove a sysOID map from the system?
  - id: updateOID
    intent: Replace a sysOID map
    question: How do I overwrite an existing sysOID map with a new OID pattern?
  - id: importOidJson
    intent: Import sysOID maps from JSON
    question: How do I bulk import sysOID maps from a JSON file?
  - id: addOid
    intent: Add a sysOID map
    question: How do I add a new sysOID map for a device manufacturer?
  - id: getOIDList
    intent: List sysOID maps
    question: Which sysOID maps are configured in my account?
  phrasing_ops: 7
  slug: logicmonitor-oid-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Ops Notes API from LogicMonitor — 2 operation(s) for ops notes.
  name: LogicMonitor Ops Notes API
  phrasing_intents:
  - id: addOpsNote
    intent: Post an operational note
    question: How do I post a maintenance note that shows up for everyone?
  - id: getOpsNoteList
    intent: List operational notes
    question: What operational notes have been posted across my account?
  - id: patchOpsNoteById
    intent: Edit an operational note
    question: Can I change just the text of an ops note without resending the rest?
  - id: getOpsNoteById
    intent: Get an operational note
    question: What does a specific ops note say?
  - id: deleteOpsNoteById
    intent: Delete an operational note
    question: How do I remove an ops note?
  - id: updateOpsNoteById
    intent: Replace an operational note
    question: How do I overwrite an ops note's text and tags?
  phrasing_ops: 6
  slug: logicmonitor-ops-notes-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The PropertySource API from LogicMonitor — 3 operation(s) for propertysource.
  name: LogicMonitor Property Source API
  phrasing_intents:
  - id: patchPropertyRule
    intent: Patch a property rule
    question: How do I change just the script of a property rule without a full update?
  - id: getPropertyRulesById
    intent: Get a property rule
    question: How do I fetch one property rule by its ID?
  - id: deletePropertyRule
    intent: Delete a property rule
    question: How do I delete a property rule by its ID?
  - id: updatePropertyRule
    intent: Replace a property rule
    question: How do I overwrite a property rule's script and schedule in one PUT?
  - id: addPropertyRule
    intent: Create a property rule
    question: How do I create a new property rule from a Groovy script?
  - id: getPropertyRulesList
    intent: List property rules
    question: Which property rules exist in my LogicMonitor account?
  - id: importPropertySourceJson
    intent: Import property rules from JSON
    question: How do I bulk import property rules from a JSON file?
  phrasing_ops: 7
  slug: logicmonitor-propertysource-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Recipient Groups API from LogicMonitor — 2 operation(s) for recipient groups.
  name: LogicMonitor Recipient Groups API
  phrasing_intents:
  - id: patchRecipientGroupById
    intent: Change a recipient group's name or recipients
    question: Can I change just the name of a recipient group?
  - id: getRecipientGroupById
    intent: Look up a recipient group
    question: Who is on a particular recipient group?
  - id: deleteRecipientGroupById
    intent: Delete a recipient group
    question: How do I remove a recipient group?
  - id: updateRecipientGroupById
    intent: Replace a recipient group's name and recipients
    question: How do I rename a recipient group and replace its members?
  - id: addRecipientGroup
    intent: Create a recipient group
    question: How do I create a new group of recipients?
  - id: getRecipientGroupList
    intent: List recipient groups
    question: Which recipient groups exist?
  phrasing_ops: 6
  slug: logicmonitor-recipient-groups-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The RemediationSources API from LogicMonitor — 3 operation(s) for remediationsources.
  name: LogicMonitor Remediation Sources API
  phrasing_intents:
  - id: executeRemediationManually
    intent: Trigger a remediation script on a host
    question: How do I run a remediation module on a host manually?
  - id: addRemediationSource
    intent: Add a remediation source
    question: How do I add a new remediation script to LogicMonitor?
  - id: getRemediationSourcesList
    intent: List remediation sources
    question: Which remediation sources are available in LogicMonitor?
  - id: patchRemediationSourceById
    intent: Patch a remediation source
    question: Can I change just the description of a remediation source without resending the script?
  - id: getRemediationSourcesById
    intent: Get a remediation source
    question: How do I view one remediation source by its ID?
  - id: deleteRemediationSourceById
    intent: Delete a remediation source
    question: How do I remove a remediation source I no longer use?
  - id: updateRemediationSourceById
    intent: Replace a remediation source
    question: How do I overwrite an existing remediation source's script?
  phrasing_ops: 7
  slug: logicmonitor-remediationsources-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Report API from LogicMonitor — 4 operation(s) for report.
  name: LogicMonitor Report API
  phrasing_intents:
  - id: addReport
    intent: Create a report
    question: How do I create a new report that runs on a schedule?
  - id: getReportList
    intent: List reports
    question: Which reports are configured in LogicMonitor?
  - id: patchReportById
    intent: Update a report's schedule or recipients
    question: Can I change just a report's schedule without resending its whole definition?
  - id: getReportById
    intent: Get a report
    question: How do I look up one report by its ID?
  - id: deleteReportById
    intent: Delete a report
    question: How do I delete a report I no longer need?
  - id: updateReportById
    intent: Replace a report's definition
    question: How do I overwrite a report's schedule and recipients?
  - id: generateReportById
    intent: Run a report now
    question: How do I generate a report on demand instead of waiting for its schedule?
  - id: fetchReportUsingTaskId
    intent: Get a report by its execution task
    question: How do I fetch a report after its run task completes?
  phrasing_ops: 8
  slug: logicmonitor-report-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Report Groups API from LogicMonitor — 2 operation(s) for report groups.
  name: LogicMonitor Report Groups API
  phrasing_intents:
  - id: addReportGroup
    intent: Create a report group
    question: How do I create a new group of reports?
  - id: getReportGroupList
    intent: List report groups
    question: Which report groups exist in my LogicMonitor account?
  - id: patchReportGroupById
    intent: Update a report group
    question: Can I change just the name of a report group?
  - id: getReportGroupById
    intent: Get a report group
    question: What reports are in a particular report group?
  - id: deleteReportGroupById
    intent: Delete a report group
    question: How do I delete a report group?
  - id: updateReportGroupById
    intent: Replace a report group
    question: How do I overwrite a report group's name and description?
  phrasing_ops: 6
  slug: logicmonitor-report-groups-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Roles API from LogicMonitor — 2 operation(s) for roles.
  name: LogicMonitor Roles API
  phrasing_intents:
  - id: patchRoleById
    intent: Partially update a role
    question: Can I change just the description of a role without resending its privileges?
  - id: getRoleById
    intent: Get a role by ID
    question: How do I look up one role's privileges and description by its ID?
  - id: deleteRoleById
    intent: Delete a role
    question: How do I delete a role I no longer use?
  - id: updateRoleById
    intent: Replace a role's privileges
    question: How do I change the privileges on an existing role?
  - id: addRole
    intent: Create a role
    question: How do I create a new role with a set of privileges?
  - id: getRoleList
    intent: List roles
    question: Which roles exist in my LogicMonitor account?
  phrasing_ops: 6
  slug: logicmonitor-roles-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The SDTs API from LogicMonitor — 2 operation(s) for sdts.
  name: LogicMonitor SD Ts API
  phrasing_intents:
  - id: addSDT
    intent: Create a scheduled downtime window
    question: How do I schedule downtime for a service or collector?
  - id: getSDTList
    intent: List scheduled downtime windows
    question: Which scheduled downtime windows are configured in LogicMonitor?
  - id: patchSDTById
    intent: Change part of a scheduled downtime window
    question: Can I change just the end time of an existing SDT?
  - id: getSDTById
    intent: Get a scheduled downtime window
    question: What are the start and end times of a specific SDT?
  - id: deleteSDTById
    intent: Delete a scheduled downtime window
    question: How do I remove a scheduled downtime window?
  - id: updateSDTById
    intent: Replace a scheduled downtime window
    question: How do I fully replace an existing scheduled downtime window?
  phrasing_ops: 6
  slug: logicmonitor-sdts-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Thresholds API from LogicMonitor — 5 operation(s) for thresholds.
  name: LogicMonitor Thresholds API
  phrasing_intents:
  - id: getDeviceDatasourceInstanceAlertSettingListOfDSI
    intent: List alert settings for a device instance
    question: What alert settings are configured on a specific instance of a device datasource?
  - id: addDeviceGroupClusterAlertConf
    intent: Add a cluster alert config to a device group
    question: How do I create a cluster alert that triggers when a percentage of devices are in alert?
  - id: getDeviceGroupClusterAlertConfList
    intent: List cluster alert configs for a device group
    question: Which cluster alert configurations exist for a device group?
  - id: patchDeviceGroupDatasourceAlertSetting
    intent: Patch a device group's datasource alert settings
    question: Can I change just the alert expression of a device group's datasource alert settings?
  - id: getDeviceGroupDatasourceAlertSetting
    intent: Get a device group's alert settings for a datasource
    question: What alert settings does a device group have for one datasource?
  - id: updateDeviceGroupDatasourceAlertSetting
    intent: Replace a device group's datasource alert settings
    question: How do I overwrite all alert settings for a device group's datasource?
  - id: patchDeviceDatasourceInstanceAlertSettingById
    intent: Patch a device instance's alert setting
    question: Can I change just the thresholds of one alert setting on a device instance?
  - id: getDeviceDatasourceInstanceAlertSettingById
    intent: Get one alert setting of a device instance
    question: What thresholds are set on a specific alert setting of a device instance?
  phrasing_ops: 13
  slug: logicmonitor-thresholds-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The TopologySource API from LogicMonitor — 3 operation(s) for topologysource.
  name: LogicMonitor Topology Source API
  phrasing_intents:
  - id: patchTopologySource
    intent: Patch a topology source
    question: How do I change just the description of a topology source?
  - id: getTopologySourceById
    intent: Get a topology source
    question: How do I look up one topology source by its ID?
  - id: deleteTopologySource
    intent: Delete a topology source
    question: How do I delete a topology source?
  - id: updateTopologySource
    intent: Replace a topology source
    question: How do I overwrite a topology source's collection method and interval?
  - id: importTopologySourceJson
    intent: Import topology sources from JSON
    question: How do I import topology sources from a JSON file?
  - id: addTopologySource
    intent: Create a topology source
    question: How do I create a topology source that builds topology from properties?
  - id: getTopologySourceList
    intent: List topology sources
    question: Which topology sources exist in my account?
  phrasing_ops: 7
  slug: logicmonitor-topologysource-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The TrackQueryGroup API from LogicMonitor — 2 operation(s) for trackquerygroup.
  name: LogicMonitor Track Query Group API
  phrasing_intents:
  - id: createTrackedQueryGroup
    intent: Create a tracked query group
    question: How do I group several queries together so I can track them as one?
  - id: getTrackedQueryGroupList
    intent: List tracked query groups
    question: Which tracked query groups exist in LogicMonitor?
  - id: patchTrackedQueryGroup
    intent: Rename a tracked query group
    question: Can I rename a tracked query group without touching its queries?
  - id: getTrackedQueryGroupById
    intent: Get a tracked query group
    question: What queries are in one tracked query group?
  - id: deleteTrackedQueryGroup
    intent: Delete a tracked query group
    question: How do I stop tracking a group of queries?
  - id: updateTrackedQueryGroup
    intent: Replace a tracked query group
    question: How do I overwrite a tracked query group's name and queries?
  phrasing_ops: 6
  slug: logicmonitor-trackquerygroup-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Usage API V3 API from LogicMonitor — 2 operation(s) for usage api v3.
  name: LogicMonitor Usage API V3 API
  phrasing_intents:
  - id: getContractInfoByCompany
    intent: Get a company's contract info
    question: What contract tier and limits apply to my LogicMonitor company?
  - id: getFocusCostUsage
    intent: Export FOCUS cost and usage data
    question: How much are we spending on LogicMonitor per feature or SKU?
  phrasing_ops: 2
  slug: logicmonitor-usage-api-v3-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Users API from LogicMonitor — 2 operation(s) for users.
  name: LogicMonitor Users API
  phrasing_intents:
  - id: patchAdminById
    intent: Change a user's roles
    question: How do I change a user's roles without resending their password?
  - id: getAdminById
    intent: Get a user
    question: How do I look up a LogicMonitor user by ID?
  - id: deleteAdminById
    intent: Delete a user
    question: How do I delete a user account?
  - id: updateAdminById
    intent: Replace a user's roles and password
    question: How do I change a user's roles and password in one full update?
  - id: addAdmin
    intent: Create a user
    question: How do I create a new user with a username and password?
  - id: getAdminList
    intent: List users
    question: Who are the users in my LogicMonitor account?
  phrasing_ops: 6
  slug: logicmonitor-users-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Website Groups API from LogicMonitor — 5 operation(s) for website groups.
  name: LogicMonitor Website Groups API
  phrasing_intents:
  - id: patchWebsiteGroupById
    intent: Partially update a website group
    question: Can I change just the description of a website group without resending the rest?
  - id: getWebsiteGroupById
    intent: Get a website group
    question: How do I look up a website group by ID?
  - id: deleteWebsiteGroupById
    intent: Delete a website group
    question: How do I delete a website group?
  - id: updateWebsiteGroupById
    intent: Replace a website group
    question: How do I rename a website group or change its description?
  - id: getAllSDTListByWebsiteGroupId
    intent: List scheduled downtimes for a group
    question: What scheduled downtimes are set on a website group?
  - id: getImmediateWebsiteListByWebsiteGroupId
    intent: List websites in a group
    question: Which websites belong to a particular website group?
  - id: getSDTHistoryByWebsiteGroupId
    intent: Get SDT history for a group
    question: What has been recorded in the scheduled downtime history of a group?
  - id: addWebsiteGroup
    intent: Create a website group
    question: How do I create a new website group?
  phrasing_ops: 9
  slug: logicmonitor-website-groups-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Websites API from LogicMonitor — 9 operation(s) for websites.
  name: LogicMonitor Websites API
  phrasing_intents:
  - id: getSDTHistoryByWebsiteId
    intent: List a website's scheduled downtime history
    question: What scheduled downtimes has a website had?
  - id: patchWebsiteById
    intent: Change a website's settings
    question: How do I change a website's polling interval or alert level?
  - id: getWebsiteById
    intent: Get a website's details
    question: How do I look up a website's configuration by its ID?
  - id: deleteWebsiteById
    intent: Delete a website
    question: How do I remove a website from monitoring?
  - id: updateWebsiteById
    intent: Replace a website's configuration
    question: How do I overwrite a website's settings with a full template?
  - id: getWebsitePropertyListByWebsiteId
    intent: List a website's properties
    question: What properties are set on a website?
  - id: getWebsiteAlertListByWebsiteId
    intent: List alerts for a website
    question: Which alerts have fired for a website?
  - id: addWebsite
    intent: Add a website to monitoring
    question: How do I add a new website to monitor?
  phrasing_ops: 13
  slug: logicmonitor-websites-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Widgets API from LogicMonitor — 2 operation(s) for widgets.
  name: LogicMonitor Widgets API
  phrasing_intents:
  - id: patchWidgetById
    intent: Partially update a dashboard widget
    question: Can I change just a widget's refresh interval without resending its whole config?
  - id: getWidgetById
    intent: Get a dashboard widget
    question: How do I fetch one widget's configuration by its ID?
  - id: deleteWidgetById
    intent: Delete a dashboard widget
    question: How do I remove a widget from a dashboard?
  - id: updateWidgetById
    intent: Replace a dashboard widget's configuration
    question: How do I overwrite a widget's entire configuration in one call?
  - id: addWidget
    intent: Add a widget to a dashboard
    question: How do I add a new widget to a dashboard?
  - id: getWidgetList
    intent: List dashboard widgets
    question: Which widgets are on my dashboards?
  phrasing_ops: 6
  slug: logicmonitor-widgets-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Batch Jobs API from LogicMonitor — 1 operation(s) for batch jobs.
  name: LogicMonitor Batch Jobs API
  phrasing_intents:
  - id: importBatchJob
    intent: Import batch jobs from an XML file
    question: How do I bulk import batch jobs into LogicMonitor?
  phrasing_ops: 1
  slug: logicmonitor-batch-jobs-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Data Sources API from LogicMonitor — 8 operation(s) for data sources.
  name: LogicMonitor Data Sources API
  phrasing_intents:
  - id: getDataSourceOverviewGraphById
    intent: Get one overview graph of a data source
    question: How do I fetch a single overview graph for a data source?
  - id: getDataSourceOverviewGraphList
    intent: List overview graphs of a data source
    question: What overview graphs does a data source have?
  - id: getAssociatedDeviceListByDataSourceId
    intent: List devices using a data source
    question: Which devices are using a particular data source?
  - id: getDatasourceList
    intent: List data sources
    question: What data sources are defined in LogicMonitor?
  - id: addDatasourceById
    intent: Create a data source
    question: How do I add a new data source for monitoring?
  - id: getDatasourceById
    intent: Get a data source
    question: How do I view the settings of one data source?
  - id: deleteDatasourceById
    intent: Delete a data source
    question: How do I remove a data source?
  - id: patchDatasourceById
    intent: Change selected settings of a data source
    question: How do I change just the description of a data source?
  phrasing_ops: 12
  slug: logicmonitor-data-sources-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Event Sources API from LogicMonitor — 4 operation(s) for event sources.
  name: LogicMonitor Event Sources API
  phrasing_intents:
  - id: getEventSourceList
    intent: List event sources
    question: Which event sources are configured in LogicMonitor?
  - id: addEventSource
    intent: Create an event source
    question: How do I add a new event source for Windows Event Log?
  - id: importEventSource
    intent: Import event sources from XML
    question: Can I bulk import event sources from an XML file?
  - id: importEventSourceJson
    intent: Import event sources from JSON
    question: Can I import event sources using JSON instead of XML?
  - id: patchEventSourceById
    intent: Update an event source
    question: Can I change just the alert interval on an event source without resending everything?
  - id: getEventSourceById
    intent: Get an event source
    question: How do I view one event source's configuration?
  - id: deleteEventSourceById
    intent: Delete an event source
    question: How do I remove an event source?
  - id: updateEventSourceById
    intent: Replace an event source
    question: How do I overwrite an event source's full configuration?
  phrasing_ops: 8
  slug: logicmonitor-event-sources-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The Log Sources API from LogicMonitor — 3 operation(s) for log sources.
  name: LogicMonitor Log Sources API
  phrasing_intents:
  - id: patchLogSource
    intent: Change a log source's settings
    question: How do I change just the filters on a log source?
  - id: getLogSourceById
    intent: Get a log source
    question: How do I view one log source's settings?
  - id: deleteLogSource
    intent: Delete a log source
    question: How do I remove a log source I no longer collect?
  - id: updateLogSource
    intent: Replace a log source's settings
    question: How do I overwrite a log source's filters and collection method?
  - id: addLogSource
    intent: Add a log source
    question: How do I add a new log source to collect logs?
  - id: getLogSourceList
    intent: List log sources
    question: Which log sources are configured in my account?
  - id: importLogSourceJson
    intent: Import log sources from JSON
    question: How do I bulk import log sources from JSON?
  phrasing_ops: 7
  slug: logicmonitor-log-sources-api
- baseURL: https://{account}.logicmonitor.com/santaba/rest
  baseurl_source: declared
  description: The User Data API from LogicMonitor — 1 operation(s) for user data.
  name: LogicMonitor User Data API
  phrasing_intents:
  - id: patchDefaultDashboard
    intent: Patch a user's default dashboard
    question: Can I change just one field of a user's default dashboard setting?
  - id: updateDefaultDashboard
    intent: Set a user's default dashboard
    question: How do I make a particular dashboard the default for a user?
  phrasing_ops: 2
  slug: logicmonitor-user-data-api
artifact_total: 218
asyncapis:
- description: ''
  name: Logicmonitor Webhooks
  slug: logicmonitor-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/logicmonitor/agentic-access/logicmonitor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logicmonitor-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/logicmonitor/finops/logicmonitor-finops.yml
  title: ''
  type: FinOps
  url: finops/logicmonitor-finops.yml
- group: design
  href: https://artifacts.apis.io/logicmonitor/rules/logicmonitor-rules.yml
  title: ''
  type: Spectral
  url: rules/logicmonitor-rules.yml
- group: design
  href: https://artifacts.apis.io/logicmonitor/json-ld/logicmonitor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/logicmonitor-context.jsonld
- group: design
  href: https://artifacts.apis.io/logicmonitor/vocabulary/logicmonitor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logicmonitor-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/logicmonitor/scopes/logicmonitor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/logicmonitor-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.logicmonitor.com/support/migration-from-logicmonitor-rest-api-v1-to-api-v3
- group: other
  href: https://artifacts.apis.io/logicmonitor/hosts/logicmonitor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logicmonitor-hosts.yml
- group: other
  href: https://artifacts.apis.io/logicmonitor/vendors/logicmonitor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logicmonitor-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.logicmonitor.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.logicmonitor.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.logicmonitor.com/leadership
- group: other
  href: https://artifacts.apis.io/logicmonitor/overlays/logicmonitor-rest-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/logicmonitor-rest-api-v3-overlay.yaml
- group: commercial
  title: MPL-2.0
  type: License
  url: https://github.com/logicmonitor/logicmonitor-api-mcp/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.logicmonitor.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.logicmonitor.com/support
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.logicmonitor.com/support/rest-api-developers-guide/
- group: docs
  title: ''
  type: APIReference
  url: https://www.logicmonitor.com/support/rest-api-v3-swagger-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.logicmonitor.com/support/rest-api-developers-guide/overview/using-logicmonitors-rest-api
- group: operate
  title: ''
  type: Support
  url: https://www.logicmonitor.com/support
- group: operate
  title: ''
  type: Community
  url: https://community.logicmonitor.com/
- group: company
  title: ''
  type: Blog
  url: https://www.logicmonitor.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logicmonitor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/logicmonitor
- group: build
  title: ''
  type: Integrations
  url: https://www.logicmonitor.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.logicmonitor.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.logicmonitor.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.logicmonitor.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.logicmonitor.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.logicmonitor.com/
- group: operate
  href: https://artifacts.apis.io/logicmonitor/changelog/logicmonitor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logicmonitor-changelog.yml
- group: design
  href: https://artifacts.apis.io/logicmonitor/lifecycle/logicmonitor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logicmonitor-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/logicmonitor/plans/logicmonitor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logicmonitor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/logicmonitor/rate-limits/logicmonitor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logicmonitor-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/logicmonitor/packages/logicmonitor-packages.yml
  title: ''
  type: Packages
  url: packages/logicmonitor-packages.yml
- group: build
  href: https://artifacts.apis.io/logicmonitor/packages/logicmonitor-packages.yml
  title: ''
  type: SDKs
  url: packages/logicmonitor-packages.yml
- group: build
  href: https://artifacts.apis.io/logicmonitor/cli/logicmonitor-cli.yml
  title: ''
  type: CLI
  url: cli/logicmonitor-cli.yml
- group: design
  href: https://artifacts.apis.io/logicmonitor/conformance/logicmonitor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logicmonitor-conformance.yml
- group: auth
  href: https://artifacts.apis.io/logicmonitor/security/logicmonitor-trust-center.yml
  title: ''
  type: Compliance
  url: security/logicmonitor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/logicmonitor/security/logicmonitor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/logicmonitor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/logicmonitor/security/logicmonitor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logicmonitor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/logicmonitor/authentication/logicmonitor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logicmonitor-authentication.yml
- group: agent
  href: https://artifacts.apis.io/logicmonitor/llms/logicmonitor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logicmonitor-llms.txt
- group: agent
  href: https://artifacts.apis.io/logicmonitor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/logicmonitor/asyncapi/logicmonitor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/logicmonitor-webhooks.yml
- group: other
  href: https://artifacts.apis.io/logicmonitor/capabilities/logicmonitor-capability-edges.yml
  title: LogicMonitor Business Capability Map
  type: CapabilityMap
  url: capabilities/logicmonitor-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/logicmonitor/terms/logicmonitor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/logicmonitor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/logicmonitor/privacy/logicmonitor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logicmonitor-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/logicmonitor/deprecation/logicmonitor-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/logicmonitor-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/logicmonitor/compliance/logicmonitor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/logicmonitor-compliance.yml
- group: other
  href: https://artifacts.apis.io/logicmonitor/eligibility/logicmonitor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/logicmonitor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/logicmonitor/ai-preferences/logicmonitor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/logicmonitor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/logicmonitor/data-license/logicmonitor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/logicmonitor-data-license.yml
created: '2026-03-27'
description: LogicMonitor is an AI-powered hybrid observability and AIOps platform that monitors infrastructure, cloud and multi-cloud estates, containers, networks, databases, storage, logs, traces, websites and internet performance from a single SaaS portal, with an agentic AIOps layer (Edwin AI) for event correlation and governed remediation. Everything the portal does is addressable through the LogicMonitor REST API v3 — a published Swagger 2.0 contract of 220 paths and 403 operations covering devices, device groups, collectors, alerts, scheduled downtime, dashboards, websites, reports, log pipelines, cost optimization and user administration, with per-operation x-minimum-permissions metadata. First-party Python, Go, PowerShell and Terraform tooling wraps it, and telemetry can be pushed in over OpenTelemetry OTLP, OpenMetrics/Prometheus exposition, and the Push Metrics and LM Logs ingestion APIs.
finops:
- has_sources: true
  method: derived
  name: LogicMonitor Finops
  primary_unit: hybrid unit
  service_category: ''
  slug: logicmonitor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/logicmonitor.png
json_schemas:
- name: AccessGroupPaginationResponse
  property_count: 1
  slug: logicmonitor-access-group-pagination-response
- name: AccessGroup
  property_count: 7
  slug: logicmonitor-access-group
- name: AccessLogPaginationResponse
  property_count: 3
  slug: logicmonitor-access-log-pagination-response
- name: ActionChainPaginationResponse
  property_count: 1
  slug: logicmonitor-action-chain-pagination-response
- name: ActionChain
  property_count: 4
  slug: logicmonitor-action-chain
- name: ActionRulePaginationResponse
  property_count: 1
  slug: logicmonitor-action-rule-pagination-response
- name: ActionRule
  property_count: 12
  slug: logicmonitor-action-rule
- name: ActionRuleStatus
  property_count: 1
  slug: logicmonitor-action-rule-status
- name: AdminPaginationResponse
  property_count: 3
  slug: logicmonitor-admin-pagination-response
- name: Admin
  property_count: 27
  slug: logicmonitor-admin
- name: AdrOutputList
  property_count: 5
  slug: logicmonitor-adr-output-list
- name: AlertAck
  property_count: 1
  slug: logicmonitor-alert-ack
- name: AlertPaginationResponse
  property_count: 3
  slug: logicmonitor-alert-pagination-response
- name: AlertRulePaginationResponse
  property_count: 3
  slug: logicmonitor-alert-rule-pagination-response
- name: AlertRule
  property_count: 14
  slug: logicmonitor-alert-rule
- name: Alert
  property_count: 41
  slug: logicmonitor-alert
- name: ApiPerfMetrics
  property_count: 8
  slug: logicmonitor-api-perf-metrics
- name: ApiTokenPaginationResponse
  property_count: 3
  slug: logicmonitor-api-token-pagination-response
- name: APIToken
  property_count: 11
  slug: logicmonitor-apitoken
- name: AppliesToFunction_2
  property_count: 11
  slug: logicmonitor-applies-to-function-2
- name: AppliesToFunction
  property_count: 4
  slug: logicmonitor-applies-to-function
- name: AuditLog
  property_count: 6
  slug: logicmonitor-audit-log
- name: BatchJobPaginationResponse
  property_count: 3
  slug: logicmonitor-batch-job-pagination-response
- name: BatchJob
  property_count: 23
  slug: logicmonitor-batch-job
- name: CollectorGroupPaginationResponse
  property_count: 3
  slug: logicmonitor-collector-group-pagination-response
- name: CollectorGroup
  property_count: 10
  slug: logicmonitor-collector-group
- name: CollectorPaginationResponse
  property_count: 3
  slug: logicmonitor-collector-pagination-response
- name: Collector
  property_count: 63
  slug: logicmonitor-collector
- name: CollectorVersionPaginationResponse
  property_count: 3
  slug: logicmonitor-collector-version-pagination-response
- name: CompanyMetricsSummary
  property_count: 43
  slug: logicmonitor-company-metrics-summary
- name: ConfigSource
  property_count: 27
  slug: logicmonitor-config-source
- name: ConfigSourceUpdateReasonsPaginationResponse
  property_count: 3
  slug: logicmonitor-config-source-update-reasons-pagination-response
- name: ConfigsourcePaginationResponse
  property_count: 3
  slug: logicmonitor-configsource-pagination-response
- name: DashboardGroup_2
  property_count: 12
  slug: logicmonitor-dashboard-group-2
- name: DashboardGroupPaginationResponse
  property_count: 3
  slug: logicmonitor-dashboard-group-pagination-response
- name: DashboardGroup
  property_count: 12
  slug: logicmonitor-dashboard-group
- name: DashboardPaginationResponse
  property_count: 3
  slug: logicmonitor-dashboard-pagination-response
- name: Dashboard
  property_count: 13
  slug: logicmonitor-dashboard
- name: DataSource_2
  property_count: 30
  slug: logicmonitor-data-source-2
- name: DataSourceOverviewGraph
  property_count: 16
  slug: logicmonitor-data-source-overview-graph
- name: DataSource
  property_count: 20
  slug: logicmonitor-data-source
- name: DataSourceUpdateReasonsPaginationResponse
  property_count: 3
  slug: logicmonitor-data-source-update-reasons-pagination-response
- name: DatasourceOverviewGraphPaginationResponse
  property_count: 3
  slug: logicmonitor-datasource-overview-graph-pagination-response
- name: Debug
  property_count: 4
  slug: logicmonitor-debug
- name: DeviceClusterAlertConfigPaginationResponse
  property_count: 3
  slug: logicmonitor-device-cluster-alert-config-pagination-response
- name: DeviceClusterAlertConfig
  property_count: 12
  slug: logicmonitor-device-cluster-alert-config
- name: DeviceDataSourceAssociatedPaginationResponse
  property_count: 3
  slug: logicmonitor-device-data-source-associated-pagination-response
- name: DeviceDataSourceData
  property_count: 4
  slug: logicmonitor-device-data-source-data
- name: DeviceDataSourceInstanceAlertSettingPaginationResponse
  property_count: 1
  slug: logicmonitor-device-data-source-instance-alert-setting-pagination-response
- name: DeviceDataSourceInstanceAlertSetting
  property_count: 17
  slug: logicmonitor-device-data-source-instance-alert-setting
- name: DeviceDataSourceInstanceConfig_2
  property_count: 18
  slug: logicmonitor-device-data-source-instance-config-2
- name: DeviceDataSourceInstanceConfig
  property_count: 16
  slug: logicmonitor-device-data-source-instance-config
- name: DeviceDataSourceInstanceData
  property_count: 4
  slug: logicmonitor-device-data-source-instance-data
- name: DeviceDataSourceInstanceGroup
  property_count: 7
  slug: logicmonitor-device-data-source-instance-group
- name: DeviceDataSourceInstance
  property_count: 20
  slug: logicmonitor-device-data-source-instance
- name: DeviceDataSource
  property_count: 31
  slug: logicmonitor-device-data-source
- name: DeviceDatasourceInstancePaginationResponse
  property_count: 3
  slug: logicmonitor-device-datasource-instance-pagination-response
- name: DeviceDeltaPaginationResponse
  property_count: 4
  slug: logicmonitor-device-delta-pagination-response
- name: DeviceGroupDataSourceAlertConfig
  property_count: 2
  slug: logicmonitor-device-group-data-source-alert-config
- name: DeviceGroupDataSource
  property_count: 8
  slug: logicmonitor-device-group-data-source
- name: DeviceGroup
  property_count: 34
  slug: logicmonitor-device-group
- name: DeviceInstanceDataPaginationResponse
  property_count: 3
  slug: logicmonitor-device-instance-data-pagination-response
- name: DeviceInstances
  property_count: 1
  slug: logicmonitor-device-instances
- name: Device
  property_count: 39
  slug: logicmonitor-device
- name: DiagnosticRemediationAssignedSource
  property_count: 6
  slug: logicmonitor-diagnostic-remediation-assigned-source
- name: DiagnosticsSourceExecution
  property_count: 9
  slug: logicmonitor-diagnostics-source-execution
- name: DiagnosticsSource
  property_count: 19
  slug: logicmonitor-diagnostics-source
- name: DiagnosticsourcePaginationResponse
  property_count: 1
  slug: logicmonitor-diagnosticsource-pagination-response
- name: DisableProcessorPayload
  property_count: 1
  slug: logicmonitor-disable-processor-payload
- name: EntityProperty
  property_count: 4
  slug: logicmonitor-entity-property
- name: EscalatingChain
  property_count: 9
  slug: logicmonitor-escalating-chain
- name: EscalationChainPaginationResponse
  property_count: 3
  slug: logicmonitor-escalation-chain-pagination-response
- name: EventSource_2
  property_count: 26
  slug: logicmonitor-event-source-2
- name: EventSourcePaginationResponse
  property_count: 3
  slug: logicmonitor-event-source-pagination-response
- name: GenerateReportRequest
  property_count: 3
  slug: logicmonitor-generate-report-request
- name: GenerateReportResult
  property_count: 3
  slug: logicmonitor-generate-report-result
- name: GraphPlot
  property_count: 29
  slug: logicmonitor-graph-plot
- name: IntegrationAuditLogPaginationResponse
  property_count: 1
  slug: logicmonitor-integration-audit-log-pagination-response
- name: LogPartition
  property_count: 14
  slug: logicmonitor-log-partition
- name: LogQueryGroupPaginationResponse
  property_count: 3
  slug: logicmonitor-log-query-group-pagination-response
- name: LogQueryGroup
  property_count: 8
  slug: logicmonitor-log-query-group
- name: LogSourcePaginationResponse
  property_count: 3
  slug: logicmonitor-log-source-pagination-response
- name: LogSource
  property_count: 22
  slug: logicmonitor-log-source
- name: NetscanPaginationResponse
  property_count: 3
  slug: logicmonitor-netscan-pagination-response
- name: Netscan
  property_count: 17
  slug: logicmonitor-netscan
- name: OidSourcePaginationResponse
  property_count: 3
  slug: logicmonitor-oid-source-pagination-response
- name: OpsNotePaginationResponse
  property_count: 3
  slug: logicmonitor-ops-note-pagination-response
- name: OpsNote
  property_count: 6
  slug: logicmonitor-ops-note
- name: Pagination
  property_count: 4
  slug: logicmonitor-pagination
- name: PipelinePaginationResponse
  property_count: 3
  slug: logicmonitor-pipeline-pagination-response
- name: PipelineProcessorPaginationResponse
  property_count: 3
  slug: logicmonitor-pipeline-processor-pagination-response
- name: PropertyPaginationResponse
  property_count: 3
  slug: logicmonitor-property-pagination-response
- name: PropertyRulePaginationResponse
  property_count: 3
  slug: logicmonitor-property-rule-pagination-response
- name: PropertyRule
  property_count: 26
  slug: logicmonitor-property-rule
- name: RecipientGroupPaginationResponse
  property_count: 3
  slug: logicmonitor-recipient-group-pagination-response
- name: RecipientGroup
  property_count: 4
  slug: logicmonitor-recipient-group
- name: RemediationSourceExecution
  property_count: 9
  slug: logicmonitor-remediation-source-execution
- name: RemediationSourcePaginationResponse
  property_count: 1
  slug: logicmonitor-remediation-source-pagination-response
- name: RemediationSource
  property_count: 19
  slug: logicmonitor-remediation-source
- name: ReportBase
  property_count: 21
  slug: logicmonitor-report-base
- name: ReportGroupPaginationResponse
  property_count: 3
  slug: logicmonitor-report-group-pagination-response
- name: ReportGroup
  property_count: 6
  slug: logicmonitor-report-group
- name: ReportPaginationResponse
  property_count: 3
  slug: logicmonitor-report-pagination-response
- name: Response
  property_count: 4
  slug: logicmonitor-response
- name: RestAppliesToFunctionPaginationResponse
  property_count: 3
  slug: logicmonitor-rest-applies-to-function-pagination-response
- name: RestCloudRecommendationCategoryV3
  property_count: 2
  slug: logicmonitor-rest-cloud-recommendation-category-v3
- name: RestCloudRecommendationV3
  property_count: 16
  slug: logicmonitor-rest-cloud-recommendation-v3
- name: RestCollectorEventV3
  property_count: 9
  slug: logicmonitor-rest-collector-event-v3
- name: RestCollectorLogFileV3
  property_count: 5
  slug: logicmonitor-rest-collector-log-file-v3
- name: RestCollectorSizingRequestV3
  property_count: 5
  slug: logicmonitor-rest-collector-sizing-request-v3
- name: RestCollectorSizingResponseV3
  property_count: 4
  slug: logicmonitor-rest-collector-sizing-response-v3
- name: RestCollectorStatusV3
  property_count: 8
  slug: logicmonitor-rest-collector-status-v3
- name: RestContractInfoBaseV3
  property_count: 11
  slug: logicmonitor-rest-contract-info-base-v3
- name: RestDashboardGroupAsyncCloneResponse
  property_count: 1
  slug: logicmonitor-rest-dashboard-group-async-clone-response
- name: RestDeviceInstanceGroupAlertConfigV3
  property_count: 14
  slug: logicmonitor-rest-device-instance-group-alert-config-v3
- name: RestDiagnosticSourceV4
  property_count: 54
  slug: logicmonitor-rest-diagnostic-source-v4
- name: RestDNSMappingV3
  property_count: 6
  slug: logicmonitor-rest-dnsmapping-v3
- name: RestLogPipelineProcessorV3
  property_count: 13
  slug: logicmonitor-rest-log-pipeline-processor-v3
- name: RestLogPipelineV3
  property_count: 5
  slug: logicmonitor-rest-log-pipeline-v3
- name: RestLogQueryGroupImportResult
  property_count: 5
  slug: logicmonitor-rest-log-query-group-import-result
- name: RestLogQueryGroupValidationRequestItemV4
  property_count: 3
  slug: logicmonitor-rest-log-query-group-validation-request-item-v4
- name: RestMapModuleV3
  property_count: 3
  slug: logicmonitor-rest-map-module-v3
- name: RestOidV3
  property_count: 10
  slug: logicmonitor-rest-oid-v3
- name: RestResponse
  property_count: 9
  slug: logicmonitor-rest-response
- name: RestUserCustomizedDataV3
  property_count: 2
  slug: logicmonitor-rest-user-customized-data-v3
- name: RolePaginationResponse
  property_count: 3
  slug: logicmonitor-role-pagination-response
- name: Role
  property_count: 11
  slug: logicmonitor-role
- name: SDT
  property_count: 19
  slug: logicmonitor-sdt
- name: SDTPaginationResponse
  property_count: 3
  slug: logicmonitor-sdtpagination-response
- name: SiteMonitorCheckPointPaginationResponse
  property_count: 3
  slug: logicmonitor-site-monitor-check-point-pagination-response
- name: TopologySourcePaginationResponse
  property_count: 3
  slug: logicmonitor-topology-source-pagination-response
- name: TopologySource
  property_count: 19
  slug: logicmonitor-topology-source
- name: TrackQueryGroupPaginationResponse
  property_count: 3
  slug: logicmonitor-track-query-group-pagination-response
- name: TrackedQueryGroup
  property_count: 6
  slug: logicmonitor-tracked-query-group
- name: Usage
  property_count: 18
  slug: logicmonitor-usage
- name: WebsiteCheckpointRawData
  property_count: 3
  slug: logicmonitor-website-checkpoint-raw-data
- name: WebsiteGroupPaginationResponse
  property_count: 3
  slug: logicmonitor-website-group-pagination-response
- name: WebsiteGroup
  property_count: 14
  slug: logicmonitor-website-group
- name: WebsiteGroupSDTHistoryPaginationResponse
  property_count: 3
  slug: logicmonitor-website-group-sdthistory-pagination-response
- name: WebsitePaginationResponse
  property_count: 3
  slug: logicmonitor-website-pagination-response
- name: Website
  property_count: 27
  slug: logicmonitor-website
- name: WebsiteSDTHistoryPaginationResponse
  property_count: 3
  slug: logicmonitor-website-sdthistory-pagination-response
- name: WidgetPaginationResponse
  property_count: 3
  slug: logicmonitor-widget-pagination-response
- name: Widget
  property_count: 11
  slug: logicmonitor-widget
jsonld:
- class_count: 120
  name: Logicmonitor Context
  property_count: 509
  slug: logicmonitor-context
layout: provider
mcp_servers:
- description: 'An MCP server over the LogicMonitor REST API v3, published to npm as logicmonitor-api-mcp and hosted in the logicmonitor GitHub organization. It is NOT a vendor-hosted remote endpoint: there is no URL'
  name: LogicMonitor MCP Server
  slug: logicmonitor-mcp-server
modified: '2026-08-29'
name: LogicMonitor
nav: Providers
network: true
overview: 'LogicMonitor publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including Access Group API, Action Chains API, Action Rules API, and 56 more. Tagged areas include AIOps, Monitoring, Observability, Infrastructure, and Log Management.


  The LogicMonitor catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LogicMonitor''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 46 more developer resources.'
plans:
- name: LogicMonitor Plans Pricing
  plan_count: 3
  slug: logicmonitor-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 20
  name: LogicMonitor Rate Limits
  slug: logicmonitor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: LogicMonitor API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: logicmonitor-rules
score:
  band: exemplar
  composite: 79.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 76.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.31
  coverage:
    artifact_dirs: 46
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 35.6
    contract_quality: 75.0
    developer_ergonomics: 73.8
    discoverability: 66.7
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 58
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/logicmonitor/logicmonitor-2026-06-20T184653.png
security:
- kind: authentication
  name: LogicMonitor Authentication
  slug: logicmonitor-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LogicMonitor Domain Security
  slug: logicmonitor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LogicMonitor Trust Center
  slug: logicmonitor-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
skill_count: 4
skills:
- name: logicmonitor-onboard-a-device
  slug: logicmonitor-onboard-a-device
  url: https://artifacts.apis.io/logicmonitor/skills/logicmonitor-onboard-a-device.md
- name: logicmonitor-pull-performance-data
  slug: logicmonitor-pull-performance-data
  url: https://artifacts.apis.io/logicmonitor/skills/logicmonitor-pull-performance-data.md
- name: logicmonitor-schedule-maintenance
  slug: logicmonitor-schedule-maintenance
  url: https://artifacts.apis.io/logicmonitor/skills/logicmonitor-schedule-maintenance.md
- name: logicmonitor-triage-alerts
  slug: logicmonitor-triage-alerts
  url: https://artifacts.apis.io/logicmonitor/skills/logicmonitor-triage-alerts.md
slug: logicmonitor
tags:
- AIOps
- Monitoring
- Observability
- Infrastructure
- Log Management
- Network Monitoring
- Cloud Monitoring
- Alerting
- Synthetic Monitoring
- OpenTelemetry
- ITOps
website: https://www.logicmonitor.com
---
