---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    oss_license_coverage: most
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
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Cisco Catalyst Center Agentic Access
  operation_count: 185
  slug: cisco-catalyst-center-agentic-access
  summary_line: 185 operations · 40 acting
api_count: 27
apis:
- description: 'First-party open-source Model Context Protocol server for Catalyst Center, published by Cisco under Apache-2.0 at cisco-en-programmability/catc-mcp-oss. It is self-hosted: the operator builds the Dock'
  name: Cisco Catalyst Center MCP Server
  slug: cisco-catalyst-center-mcp-server
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Network Services
  name: Cisco Catalyst Center AAA Services API
  phrasing_intents:
  - id: readAAAServices
    intent: List AAA authentication service results
    question: How many EAP and MAB authentication attempts went through my AAA servers?
  - id: readAAAServicesCount
    intent: Count AAA service results
    question: How many AAA service records match a filter?
  - id: readAAAServiceById
    intent: Get one AAA service result
    question: What are the EAP and MAB transaction and latency numbers for one AAA service?
  - id: readAAAServicesWithFilters
    intent: Get AAA authentication service results
    question: How do I see EAP and MAB authentication service results for a time range?
  - id: readAAAServicesCountWithFilters
    intent: Count AAA service results with complex filters
    question: How many AAA service results match a complex filter?
  - id: queryAAAServicesSummaryAnalytics
    intent: Summarize AAA service results
    question: Can I get summary analytics for AAA service results grouped by a field?
  - id: queryAAAServicesTopNAnalytics
    intent: Rank top AAA service records
    question: What are the top N devices by AAA transaction failures?
  - id: queryAAAServicesTrendAnalytics
    intent: Get AAA service trends over time
    question: How do AAA service results trend over time?
  phrasing_ops: 9
  slug: cisco-catalyst-center-aaa-services-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to application health score definitions.
  name: Cisco Catalyst Center Application Health Score Definitions API
  phrasing_intents:
  - id: readApplicationHealthDefinitions
    intent: List application health score definitions
    question: Which KPIs have custom health score thresholds defined?
  - id: readApplicationHealthDefinitionById
    intent: Get one application health score definition
    question: What thresholds and weights does a specific application health score definition use?
  - id: updateApplicationHealthDefinitionById
    intent: Update an application health score definition
    question: Can I change the thresholds or weight of one application health score definition?
  - id: bulkUpdateApplicationHealthDefinitions
    intent: Update several application health score definitions at once
    question: Can I change health score thresholds for many KPIs in one request?
  - id: countApplicationHealthDefinitions
    intent: Count application health score definitions
    question: How many application health score definitions exist?
  phrasing_ops: 5
  slug: cisco-catalyst-center-applicationhealthscoredefinitions-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs related to assurance events
  name: Cisco Catalyst Center Assurance Events API
  phrasing_intents:
  - id: readEvents
    intent: List assurance events
    question: Which assurance events happened on a device family between two times?
  - id: countEvents
    intent: Count assurance events
    question: How many assurance events match a given filter?
  - id: readEventDetails
    intent: Get an assurance event
    question: What details are recorded for one assurance event?
  - id: readEventChildren
    intent: List child events of a wireless client event
    question: Does a wireless client event have child events?
  - id: queryEvents
    intent: Query assurance events with complex filters
    question: Can I run a complex filter on assurance events?
  - id: countQueryEvents
    intent: Count assurance events with complex filters
    question: How many events match a complex filter?
  phrasing_ops: 6
  slug: cisco-catalyst-center-assuranceevents-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to retrieving information regarding assurance tasks
  name: Cisco Catalyst Center Assurance Tasks API
  phrasing_intents:
  - id: readAssuranceTasks
    intent: List assurance tasks
    question: Which assurance tasks are still running on my Catalyst Center network?
  - id: readAssuranceTaskById
    intent: Get an assurance task
    question: What is the status of a specific assurance task?
  - id: readAssuranceTaskCount
    intent: Count assurance tasks
    question: How many assurance tasks are currently outstanding?
  phrasing_ops: 3
  slug: cisco-catalyst-center-assurancetasks-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Network Clients
  name: Cisco Catalyst Center Clients API
  phrasing_intents:
  - id: readClients
    intent: List network clients
    question: Which wired and wireless clients are connected to my network?
  - id: readClientById
    intent: Get a client's details
    question: How do I look up one client's details by MAC address?
  - id: readClientsCount
    intent: Count network clients
    question: How many clients are connected to my network?
  - id: queryClients
    intent: Query clients with complex filters
    question: Can I run a complex filter to find clients with a specific attribute?
  - id: queryClientsCount
    intent: Count clients matching filters
    question: How many clients match a complex filter?
  - id: clientTrendAnalyticsById
    intent: Get a client's trend analytics
    question: How has one client performed over time?
  - id: queryClientsSummaryAnalytics
    intent: Summarize client analytics
    question: Can I get a summary of client performance grouped by site or SSID?
  - id: queryClientsTopNAnalytics
    intent: Get the top N clients
    question: Which are the top clients by a given metric?
  phrasing_ops: 9
  slug: cisco-catalyst-center-clients-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Assurance Custom issue definition API documentation
  name: Cisco Catalyst Center Custom Issue Definitions API
  phrasing_intents:
  - id: readCustomIssueDefinitions
    intent: List custom syslog-based issue definitions
    question: Which syslog-based custom issue definitions are defined in my Catalyst Center assurance profile?
  - id: postCustomIssueDefinitions
    intent: Create a custom syslog-based issue definition
    question: How do I define a new syslog-based issue that triggers an alert?
  - id: readCusomIssueDefinitionsCount
    intent: Count custom issue definitions
    question: How many custom issue definitions exist in my profile?
  - id: readCustomIssueDefinitionById
    intent: Get a custom issue definition
    question: What rules and severity does a specific custom issue definition have?
  - id: putCustomIssueDefinitionById
    intent: Update a custom issue definition
    question: How do I change the rules of an existing custom issue definition?
  - id: deleteCustomIssueDefinitionById
    intent: Delete a custom issue definition
    question: How do I remove a custom issue definition I no longer need?
  phrasing_ops: 6
  slug: cisco-catalyst-center-customissuedefinitions-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Network Services
  name: Cisco Catalyst Center DHCP Services API
  phrasing_intents:
  - id: readDHCPServices
    intent: List DHCP services across devices
    question: Which DHCP servers are handing out addresses across my network?
  - id: readDHCPServicesCount
    intent: Count DHCP services across devices
    question: How many DHCP services exist across my network?
  - id: readDHCPServiceById
    intent: Get a DHCP service by its ID
    question: What are the details of one DHCP service?
  - id: readDHCPServicesWithFilters
    intent: List DHCP services with filters
    question: How do I list DHCP services that have failed over a time range?
  - id: readDHCPServicesCountWithFilters
    intent: Count DHCP services with filters
    question: How many DHCP services exist for a given set of filters?
  - id: queryDHCPServicesSummaryAnalytics
    intent: Summarize DHCP services by group
    question: Can I get summary statistics for DHCP services grouped by a field?
  - id: queryDHCPServicesTopNAnalytics
    intent: Get the top N DHCP services
    question: Which DHCP servers are handing out the most addresses?
  - id: queryDHCPServicesTrendAnalytics
    intent: Get DHCP service trends over time
    question: How has DHCP service activity trended over time?
  phrasing_ops: 9
  slug: cisco-catalyst-center-dhcp-services-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs to deploy ICAP configurations without previewing the intents.
  name: Cisco Catalyst Center Direct Deploy API
  phrasing_intents:
  - id: postIcapDeploy
    intent: Deploy an ICAP configuration without preview
    question: How do I deploy an ICAP intent straight to devices without a preview?
  - id: deleteIcapDeploy
    intent: Remove an ICAP configuration from devices
    question: How do I remove an ICAP configuration from devices without a preview?
  phrasing_ops: 2
  slug: cisco-catalyst-center-direct-deploy-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Network Services
  name: Cisco Catalyst Center DNS Services API
  phrasing_intents:
  - id: readDNSServices
    intent: List DNS services
    question: Which DNS servers are resolving queries across my network?
  - id: readDNSServicesCount
    intent: Count DNS services
    question: How many DNS services are there in total?
  - id: readDNSServiceById
    intent: Get a DNS service
    question: What are the details of one DNS service?
  - id: readDNSServicesWithFilters
    intent: List DNS services matching filters
    question: Which DNS services match my filters?
  - id: readDNSServicesCountWithFilters
    intent: Count DNS services matching filters
    question: How many DNS services match a filter set?
  - id: queryDNSServicesSummaryAnalytics
    intent: Get DNS summary analytics
    question: What are the summary statistics for DNS services?
  - id: queryDNSServicesTopNAnalytics
    intent: Get top N DNS services
    question: Which DNS servers handle the most queries?
  - id: queryDNSServicesTrendAnalytics
    intent: Get DNS trend analytics
    question: How has DNS query volume trended over time?
  phrasing_ops: 9
  slug: cisco-catalyst-center-dns-services-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to retrieving overall energy information for Catalyst Center Devices
  name: Cisco Catalyst Center Energy API
  phrasing_intents:
  - id: readNetworkDevicesEnergy
    intent: List network devices with energy data
    question: Which network devices are consuming the most energy right now?
  - id: readClientDevicesEnergy
    intent: List client devices with energy data
    question: Which client devices, like laptops, are drawing power on my network?
  - id: readNetworkDevicesEnergyById
    intent: Get energy for one network device
    question: How much energy is a specific network device consuming?
  - id: readClientDevicesEnergyById
    intent: Get energy for one client device
    question: How much energy is a particular laptop or phone drawing?
  - id: countNetworkDevicesEnergy
    intent: Count network devices with energy data
    question: How many network devices have energy data available?
  - id: countClientDevicesEnergy
    intent: Count client devices with energy data
    question: How many client devices have energy data?
  - id: queryNetworkDevicesEnergy
    intent: Query network devices by energy filters
    question: Can I query network devices by energy consumption filters?
  - id: queryClientDevicesEnergy
    intent: Query client devices by energy filters
    question: Can I query client devices by energy consumption filters?
  phrasing_ops: 19
  slug: cisco-catalyst-center-energy-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The fabricSiteHealthSummaries API from Cisco Catalyst Center — 4 operation(s) for fabricsitehealthsummaries.
  name: Cisco Catalyst Center Fabric Site Health Summaries API
  phrasing_intents:
  - id: readFabricSitesSummary
    intent: List fabric sites with health summary
    question: Which fabric sites are in my network and what is their health summary?
  - id: readFabricSitesSummaryById
    intent: Get one fabric site's health summary
    question: What is the health summary for a specific fabric site?
  - id: readFabricSitesTrendById
    intent: Get a fabric site's health trend over time
    question: How has one fabric site's health trended over the last 24 hours?
  - id: readFabricSiteCount
    intent: Count fabric sites
    question: How many fabric sites do I have?
  phrasing_ops: 4
  slug: cisco-catalyst-center-fabricsitehealthsummaries-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The fabricSummary API from Cisco Catalyst Center — 1 operation(s) for fabricsummary.
  name: Cisco Catalyst Center Fabric Summary API
  phrasing_intents:
  - id: readFabricSummary
    intent: Get an aggregated fabric entity summary
    question: What is the overall health of all fabric entities in my Catalyst Center deployment?
  phrasing_ops: 1
  slug: cisco-catalyst-center-fabricsummary-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The filterGroupAssociations API from Cisco Catalyst Center — 2 operation(s) for filtergroupassociations.
  name: Cisco Catalyst Center Filter Group Associations API
  phrasing_intents:
  - id: readFilterGroupAssociations
    intent: List filter group associations
    question: Which entities are associated with a given filter group?
  - id: createFilterGroupAssociation
    intent: Associate a filter group with an entity
    question: How do I attach a filter group to a device or issue?
  - id: deleteFilterGroupAssociation
    intent: Remove a filter group association
    question: Can I unlink a filter group from an entity?
  phrasing_ops: 3
  slug: cisco-catalyst-center-filtergroupassociations-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Filter Group is a collection of predefined filters. When this Filter Group is associated with an entity, those filters are applied on that entity.This APIs under `filterGroups` section are used to cre
  name: Cisco Catalyst Center Filter Groups API
  phrasing_intents:
  - id: readFilterGroups
    intent: List filter groups
    question: Which filter groups are defined for filtering devices?
  - id: createFilterGroup
    intent: Create a filter group
    question: How do I create a filter group to group devices by site?
  - id: readFilterGroupById
    intent: Get a filter group
    question: What filters does a particular filter group contain?
  - id: updateFilterGroupById
    intent: Update a filter group
    question: How do I change the filters in an existing filter group?
  - id: deleteFilterGroup
    intent: Delete a filter group
    question: How do I delete a filter group I no longer use?
  phrasing_ops: 5
  slug: cisco-catalyst-center-filtergroups-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Intelligent Capture
  name: Cisco Catalyst Center Icap API
  phrasing_intents:
  - id: readIcapCaptureFiles
    intent: List packet capture files
    question: Which packet capture files were recorded for a client?
  - id: readIcapCaptureFilesCount
    intent: Count packet capture files
    question: How many capture files match a given type?
  - id: readIcapCaptureFileDetailsById
    intent: Get a capture file's details
    question: What are the details of one capture file?
  - id: downloadIcapCaptureFileById
    intent: Download a capture file
    question: How do I download a packet capture file?
  - id: analyzeIcapFile
    intent: Analyze a capture file
    question: Can I get an analysis of an anomaly capture file?
  - id: readIcapSpectrumSensorReportsByApMac
    intent: Get spectrum sensor reports for an AP
    question: What spectrum sensor data did an access point send?
  - id: readIcapSpectrumInterferenceDevicesReportsByApMac
    intent: Get spectrum interference devices reports
    question: Which interference devices did an access point report?
  - id: readIcapSettings
    intent: Get ICAP packet capture settings
    question: What ICAP packet capture settings are configured?
  phrasing_ops: 11
  slug: cisco-catalyst-center-icap-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The interfaceList API from Cisco Catalyst Center — 6 operation(s) for interfacelist.
  name: Cisco Catalyst Center Interface List API
  phrasing_intents:
  - id: readInterfaces
    intent: List interfaces with statistics across devices
    question: How do I get interface statistics for every network device?
  - id: readInterfaceById
    intent: Get one interface's statistics
    question: How do I see the statistics for a single interface?
  - id: readInterfacesCount
    intent: Count interfaces across devices
    question: How many interfaces exist across all network devices?
  - id: queryInterfacesWithFilter
    intent: Filter interfaces with complex filters
    question: How do I filter interfaces by admin status or IP address?
  - id: queryInterfaceCountWithFilter
    intent: Count interfaces matching filters
    question: How many interfaces match a complex filter?
  - id: readInterfaceTrendAnalytics
    intent: Get interface trend analytics over time
    question: How do I see an interface's utilization trend over time?
  phrasing_ops: 6
  slug: cisco-catalyst-center-interfacelist-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Assurance Issues
  name: Cisco Catalyst Center Issues API
  phrasing_intents:
  - id: resolveIssues
    intent: Resolve a list of assurance issues
    question: How do I mark a batch of assurance issues as resolved?
  - id: ignoreIssues
    intent: Ignore a list of assurance issues
    question: Can I suppress a batch of assurance issues for a set number of hours?
  - id: updateIssue
    intent: Add notes to an assurance issue
    question: Can I add notes to an assurance issue?
  - id: readIssueById
    intent: Get an assurance issue's details
    question: What are the details and suggested actions for one assurance issue?
  - id: readIssues
    intent: List assurance issues
    question: Which assurance issues are active right now?
  - id: readIssuesCount
    intent: Count assurance issues
    question: How many assurance issues exist in total?
  - id: readIssuesWithFilters
    intent: Query assurance issues with filters in the body
    question: Can I query assurance issues using a filter object in the request body?
  - id: readIssuesCountWithFilters
    intent: Count issues matching filters
    question: How many assurance issues have been logged in a given time window?
  phrasing_ops: 11
  slug: cisco-catalyst-center-issues-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to Catalyst Center - Appx Network Applications
  name: Cisco Catalyst Center Network Applications API
  phrasing_intents:
  - id: readNetworkApplications
    intent: List network applications with experience and health
    question: Which applications are running on my network and how healthy are they?
  - id: readNetworkApplicationsCount
    intent: Count network applications
    question: How many network applications are there at a site?
  - id: queryNetworkApplicationsTrendAnalytics
    intent: Get network application trend analytics
    question: How has application performance trended over time at a site?
  - id: queryNetworkApplicationTrendAnalyticsById
    intent: Get trend analytics for one application
    question: How is a single application trending over time at a site?
  - id: queryNetworkApplicationsSummaryAnalytics
    intent: Summarize network application performance
    question: Can I get a summary of network application performance across sites?
  - id: readNetworkApplicationClientsById
    intent: List clients using an application
    question: Which clients are using a particular application?
  - id: countNetworkApplicationClientsById
    intent: Count clients using an application
    question: How many clients use a given application?
  phrasing_ops: 7
  slug: cisco-catalyst-center-networkapplications-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs to preview, approve, and cancel (discard) ICAP provisioning intents.
  name: Cisco Catalyst Center Preview Deploy API
  phrasing_intents:
  - id: postConfigurationModel
    intent: Create an ICAP intent for preview-approve
    question: How do I create an ICAP configuration intent for preview and approve?
  - id: deleteIcapConfigurationModel
    intent: Remove ICAP RFSTATS or anomaly settings
    question: How do I remove ICAP RFSTATS or anomaly settings from a device?
  - id: getConfigurationModelNetworkDeviceStatusDetails
    intent: Check ICAP status per device
    question: Which devices are still processing my ICAP intent?
  - id: getDeviceConfigurationModelNetworkDeviceConfig
    intent: Get a device's ICAP CLI preview
    question: What CLI commands would ICAP generate on a device?
  - id: postConfigurationModelNetworkDeviceConfig
    intent: Generate ICAP CLI preview for a device
    question: How do I generate the CLI commands ICAP would apply to a device?
  - id: deleteConfigurationModel
    intent: Discard an ICAP intent
    question: How do I discard an ICAP intent that hasn't been deployed yet?
  - id: postConfigurationModelDeploy
    intent: Deploy an ICAP intent
    question: How do I deploy an ICAP intent to the device?
  phrasing_ops: 7
  slug: cisco-catalyst-center-preview-deploy-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs to retrieve the resources that were previewed or deployed.
  name: Cisco Catalyst Center Resource API
  phrasing_intents:
  - id: getIcap
    intent: List deployed ICAP configurations
    question: Which wireless clients have ICAP capture configured?
  - id: getIcapCount
    intent: Count deployed ICAP configurations
    question: How many ICAP captures are deployed?
  phrasing_ops: 2
  slug: cisco-catalyst-center-resource-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The siteAnalytics API from Cisco Catalyst Center — 8 operation(s) for siteanalytics.
  name: Cisco Catalyst Center Site Analytics API
  phrasing_intents:
  - id: readSiteKpiSummaries
    intent: List site analytics for a time range
    question: What was the onboarding duration across all child sites of a parent site?
  - id: readSiteKpiSummariesCount
    intent: Count site analytics records
    question: How many site analytics records match a particular filter?
  - id: readSiteKpiSummariesWithFilters
    intent: List site analytics for a time range using a body filter
    question: Can I use a JSON body to filter site analytics by multiple attributes?
  - id: readSiteKpiSummariesCountWithFilters
    intent: Count site analytics records matching body filters
    question: How many site analytics records match the filters I sent in a request body?
  - id: readSiteKpiSummariesById
    intent: Get site analytics for one site by its ID
    question: Can I see onboarding duration for one SSID on a specific site?
  - id: querySiteKpiSummariesSummaryAnalyticsTask
    intent: Get site analytics summary data by task
    question: Where do I fetch the summary analytics data once the task is done?
  - id: querySiteKpiSummariesSummaryAnalytics
    intent: Request summary analytics for a site
    question: How do I get aggregated summary analytics for a site and all its child sites?
  - id: querySiteKpiSummariesTrendAnalyticsTask
    intent: Get site analytics trend data by task
    question: Where do I fetch the trend analytics data once the trend task is done?
  phrasing_ops: 11
  slug: cisco-catalyst-center-siteanalytics-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to retrieving overall health information for Catalyst Center Sites
  name: Cisco Catalyst Center Site Health Summaries API
  phrasing_intents:
  - id: readSiteHealthSummaries
    intent: List health summaries for sites
    question: How healthy are all my sites right now?
  - id: readSiteHealthSummaryById
    intent: Get a site's health summary
    question: What is the health score of one site?
  - id: readSiteHealthTrendById
    intent: Get a site's health trend over time
    question: How has one site's health changed over the last week?
  - id: readSiteCount
    intent: Count sites
    question: How many sites do I have?
  - id: readSiteHealthSummaryAnalytics
    intent: Get an aggregated site health summary
    question: What is the overall health of all my sites combined?
  - id: querySiteHealthSummaryAnalytics
    intent: Summarize health data for a site over a time range
    question: How healthy are my sites overall over a period?
  - id: readSiteHealthTrend
    intent: Get health trends for sites over time
    question: How has health across my sites trended over the last day?
  phrasing_ops: 7
  slug: cisco-catalyst-center-sitehealthsummaries-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: APIs to check the status of ICAP deployment operation.
  name: Cisco Catalyst Center Status API
  phrasing_intents:
  - id: getDeviceDeployments
    intent: Get ICAP configuration deployment status per device
    question: Has ICAP been deployed to a specific device?
  - id: getDeviceDeploymentsCount
    intent: Count ICAP deployment statuses
    question: How many devices have ICAP deployment status?
  phrasing_ops: 2
  slug: cisco-catalyst-center-status-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to system issue trigger definitions and health score definitions.
  name: Cisco Catalyst Center System Issue And Health Score Definitions API
  phrasing_intents:
  - id: readSystemsIssueDefinitions
    intent: List system issue definitions
    question: Which system issues are defined for a given device type?
  - id: readSystemIssueDefinitionById
    intent: Get one system issue definition
    question: What thresholds and priority does a specific system issue definition have?
  - id: putSystemIssueDefinitionById
    intent: Update a system issue definition
    question: How do I change the threshold or priority of an existing system issue?
  - id: readSystemIssueDefinitionsCount
    intent: Count system issue definitions
    question: How many system issue definitions exist for a device type?
  - id: readHealthDefinitions
    intent: List health score definitions
    question: Which issue triggers and thresholds are used in our overall health score?
  - id: readHealthDefinitionById
    intent: Get one health score definition
    question: What threshold and inclusion status does a health score definition have?
  - id: putHealthDefinitionById
    intent: Update a health score definition
    question: How do I change the threshold of a health score definition?
  - id: postHealthDefinitions
    intent: Bulk update health score definitions
    question: Can I update many health score definitions in one request?
  phrasing_ops: 9
  slug: cisco-catalyst-center-systemissueandhealthscoredefinitions-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to path traces for ThousandEyes test results
  name: Cisco Catalyst Center Thousand Eyes Path Trace API
  phrasing_intents:
  - id: readThousandEyesTestPathTraces
    intent: List path traces of a ThousandEyes test result
    question: Which hops did a ThousandEyes test result pass through?
  - id: countThousandEyesTestPathTraces
    intent: Count path traces of a ThousandEyes test result
    question: How many path traces exist for a ThousandEyes test result?
  phrasing_ops: 2
  slug: cisco-catalyst-center-thousandeyespathtrace-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: Operations related to ThousandEyes test results
  name: Cisco Catalyst Center Thousand Eyes Test Results API
  phrasing_intents:
  - id: readThousandEyesTestResults
    intent: List ThousandEyes test results
    question: How has a ThousandEyes test performed over the last 24 hours?
  - id: countThousandEyesTestResults
    intent: Count ThousandEyes test results
    question: How many ThousandEyes test results exist for a given time window?
  - id: readThousandEyesTestResultsTrend
    intent: Get trend analytics for ThousandEyes test results
    question: How has a ThousandEyes test trended over time?
  phrasing_ops: 3
  slug: cisco-catalyst-center-thousandeyestestresults-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The transitNetworkHealthSummaries API from Cisco Catalyst Center — 4 operation(s) for transitnetworkhealthsummaries.
  name: Cisco Catalyst Center Transit Network Health Summaries API
  phrasing_intents:
  - id: readTransitNetworksSummary
    intent: List transit networks with health summary
    question: Which transit networks are healthy across my fabric?
  - id: transitNetworkSummaryById
    intent: Get a transit network's health summary
    question: What is the health of one specific transit network?
  - id: readTransitNetworksCount
    intent: Count transit networks
    question: How many transit networks do I have?
  - id: readTransitNetworkTrendById
    intent: Get a transit network's health trend
    question: How has a transit network's health changed over time?
  phrasing_ops: 4
  slug: cisco-catalyst-center-transitnetworkhealthsummaries-api
- baseURL: https://{catalyst-center-host}/dna/intent/api/v1
  baseurl_source: declared
  description: The virtualNetworkHealthSummaries API from Cisco Catalyst Center — 4 operation(s) for virtualnetworkhealthsummaries.
  name: Cisco Catalyst Center Virtual Network Health Summaries API
  phrasing_intents:
  - id: readVirtualNetworksSummary
    intent: List virtual network health summaries
    question: Which Layer 2 virtual networks are reporting health in my fabric?
  - id: virtualNetworkSummaryById
    intent: Get a virtual network's health summary
    question: What is the health of one virtual network?
  - id: readVirtualNetworksCount
    intent: Count virtual networks
    question: How many virtual networks are in my fabric?
  - id: readvirtualNetworkTrendById
    intent: Get a virtual network's health trend
    question: How has one virtual network's health trended over time?
  phrasing_ops: 4
  slug: cisco-catalyst-center-virtualnetworkhealthsummaries-api
- baseURL: http://localhost:7001/v1/mcp
  baseurl_source: declared
  description: Operations related to Catalyst Center - Gets the Network Device details
  name: Cisco Catalyst Center Network Devices API
  phrasing_intents:
  - id: readNetworkDevices
    intent: List network devices
    question: Which switches and routers are in maintenance mode?
  - id: readNetworkDevicesCount
    intent: Count network devices
    question: How many network devices are in a given site?
  - id: readNetworkDeviceById
    intent: Get a network device's details
    question: What is the software version and health score of one switch?
  - id: readDeviceTrendAnalytics
    intent: Get a device's trend analytics
    question: How has a switch's CPU usage trended over the last day?
  - id: queryNetworkDevicesWithFilter
    intent: List network devices matching filters
    question: Which switches, routers and hubs are down or unreachable?
  - id: queryNetworkDevicesCountWithFilter
    intent: Count network devices matching filters
    question: How many devices return when I filter by a property?
  - id: queryNetworkDevicesSummaryAnalytics
    intent: Summarize network devices
    question: What is the average health score of network devices grouped by site?
  - id: queryNetworkDevicesTopNAnalytics
    intent: Get the top N network devices
    question: Which top 10 network devices have the lowest health scores?
  phrasing_ops: 9
  slug: cisco-catalyst-center-network-devices-api
artifact_total: 148
asyncapis:
- description: ''
  name: Cisco Catalyst Center Webhooks
  slug: cisco-catalyst-center-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/cisco-en-programmability/catc-mcp-oss/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/capabilities/cisco-catalyst-center-capability-edges.yml
  title: Cisco Catalyst Center Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-catalyst-center-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/security/cisco-catalyst-center-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-catalyst-center-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/security/cisco-catalyst-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-catalyst-center-domain-security.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/docs/catalyst-center/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/catalyst-center/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/catalyst-center/
- group: other
  title: ''
  type: Terraform
  url: https://github.com/CiscoDevNet/terraform-provider-catalystcenter
- group: start
  title: ''
  type: Sandbox
  url: https://developer.cisco.com/site/sandbox/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-center/packages/cisco-catalyst-center-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-catalyst-center-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-center/packages/cisco-catalyst-center-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-catalyst-center-packages.yml
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-center/well-known/cisco-catalyst-center-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-catalyst-center-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/well-known/cisco-catalyst-center-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-catalyst-center-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-center/mcp/cisco-catalyst-center-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-catalyst-center-mcp.yml
- group: build
  href: https://artifacts.apis.io/cisco-catalyst-center/mcp/cisco-catalyst-center-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-catalyst-center-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-center/llms/cisco-catalyst-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-catalyst-center-llms.txt
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/conformance/cisco-catalyst-center-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-catalyst-center-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustportal.cisco.com/c/r/ctp/trust-portal.html
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/security/cisco-catalyst-center-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-catalyst-center-trust-center.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/errors/cisco-catalyst-center-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-catalyst-center-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/lifecycle/cisco-catalyst-center-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-catalyst-center-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.cisco.com/docs/catalyst-center/versioning/
- group: operate
  href: https://artifacts.apis.io/cisco-catalyst-center/changelog/cisco-catalyst-center-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-catalyst-center-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.cisco.com/docs/catalyst-center/api-changelog/
- group: auth
  href: https://artifacts.apis.io/cisco-catalyst-center/authentication/cisco-catalyst-center-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-catalyst-center-authentication.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/conventions/cisco-catalyst-center-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-catalyst-center-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/asyncapi/cisco-catalyst-center-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-catalyst-center-webhooks.yml
- group: start
  href: https://artifacts.apis.io/cisco-catalyst-center/sandbox/cisco-catalyst-center-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-catalyst-center-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cisco-catalyst-center/data-model/cisco-catalyst-center-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-catalyst-center-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-catalyst-center/plans/cisco-catalyst-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-catalyst-center-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-catalyst-center/rate-limits/cisco-catalyst-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-catalyst-center-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/cisco-catalyst-center/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-aaaservices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-aaaservices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-application-health-score-definitions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-application-health-score-definitions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-assurance-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-assurance-events-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-assurance-network-devices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-assurance-network-devices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-assurance-tasks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-assurance-tasks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-assurance-user-defined-issue-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-assurance-user-defined-issue-apis-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-clients1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-clients1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-device-energy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-device-energy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-dhcpservices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-dhcpservices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-dnsservices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-dnsservices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-fabric-site-health-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-fabric-site-health-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-fabric-summary-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-fabric-summary-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-filter-groups-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-filter-groups-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-icap-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-icap-apis-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-icap-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-icap-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-interfaces-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-interfaces-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-issue-and-health-definitions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-issue-and-health-definitions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-issues-lifecycle-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-issues-lifecycle-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-issues-list-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-issues-list-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-network-applications-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-network-applications-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-site-health-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-site-health-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-site-kpi-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-site-kpi-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-sites-energy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-sites-energy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-thousand-eyes-path-viz-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-thousand-eyes-path-viz-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-thousand-eyes-test-results-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-thousand-eyes-test-results-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-transit-network-health-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-transit-network-health-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/overlays/cisco-catalyst-center-virtual-network-health-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-catalyst-center-virtual-network-health-summaries-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/catalyst-center/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://community.cisco.com/t5/cisco-catalyst-center/bd-p/discussions-dna-center
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/tag/catalyst-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cisco-en-programmability
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cisco.com/site/us/en/products/networking/catalyst-center/index.html
- group: start
  title: ''
  type: SignUp
  url: https://id.cisco.com/signin/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software/end_user_license_agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cisco-en-programmability/catalyst-center-api-specs
- group: other
  title: ''
  type: Ansible
  url: https://galaxy.ansible.com/ui/repo/published/cisco/catalystcenter/
- group: other
  href: https://artifacts.apis.io/cisco-catalyst-center/privacy/cisco-catalyst-center-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-catalyst-center-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/cisco-catalyst-center/deprecation/cisco-catalyst-center-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cisco-catalyst-center-deprecation-policy.yml
created: '2026-08-19'
description: Cisco Catalyst Center, formerly DNA Center, is Cisco's intent-based networking controller for enterprise campus, branch and wireless networks. It covers network design and hierarchy, device discovery and provisioning, software image management, SD-Access fabric, policy, telemetry and Assurance analytics. Catalyst Center exposes a northbound REST Intent API under /dna/intent/api/v1 plus an Assurance data API under /dna/data/api/v1, authenticated with an X-Auth-Token bearer token obtained from a Basic-auth token endpoint. Cisco publishes 27 OpenAPI 3.0 documents for the Assurance surface in the cisco-en-programmability GitHub organization, a first-party open-source MCP server bundling 516 generated Catalyst Center API tools, Python and Go SDKs, Ansible collections and a Terraform provider. The controller is customer-deployed, so the API base URL is the customer's own appliance host; Cisco runs always-on DevNet sandboxes for anonymous evaluation.
finops:
- has_sources: true
  method: derived
  name: Cisco Catalyst Center Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-catalyst-center-finops
  template: true
image: https://www.cisco.com/c/dam/assets/swa/img/anchor-info/cisco-logo-riq.png
json_schemas:
- name: AAAServiceListResponseModel
  property_count: 3
  slug: cisco-catalyst-center-aaaservice-list-response-model
- name: AAAServicesQueryRequest
  property_count: 4
  slug: cisco-catalyst-center-aaaservices-query-request
- name: AAAServicesSummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-aaaservices-summary-analytics-request
- name: AAAServicesTopNAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-aaaservices-top-nanalytics-request
- name: AAAServicesTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-aaaservices-trend-analytics-request
- name: AAAServicesTrendAnalyticsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-aaaservices-trend-analytics-response-model
- name: ApplicationHealthScoreDefinitionListResponse
  property_count: 3
  slug: cisco-catalyst-center-application-health-score-definition-list-response
- name: ApplicationHealthScoreDefinitionListWithoutPaginationResponse
  property_count: 2
  slug: cisco-catalyst-center-application-health-score-definition-list-without-pagination-response
- name: ApplicationHealthScoreDefinitionRequest
  property_count: 26
  slug: cisco-catalyst-center-application-health-score-definition-request
- name: ApplicationHealthScoreDefinitionResponse
  property_count: 2
  slug: cisco-catalyst-center-application-health-score-definition-response
- name: ApplicationHealthScoreDefinition
  property_count: 26
  slug: cisco-catalyst-center-application-health-score-definition
- name: AppxCountIntegerResponse
  property_count: 2
  slug: cisco-catalyst-center-appx-count-integer-response
- name: AssuranceTaskInfo
  property_count: 2
  slug: cisco-catalyst-center-assurance-task-info
- name: AssuranceTasks
  property_count: 3
  slug: cisco-catalyst-center-assurance-tasks
- name: asyncInfoContainer
  property_count: 2
  slug: cisco-catalyst-center-async-info-container
- name: ClientDeviceEnergyQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-client-device-energy-query-request
- name: Count Integer Response
  property_count: 2
  slug: cisco-catalyst-center-count-integer-response
- name: Count Response
  property_count: 2
  slug: cisco-catalyst-center-count-response
- name: CustomIssueDefinitionDetail
  property_count: 12
  slug: cisco-catalyst-center-custom-issue-definition-detail
- name: CustomIssueDefinitionResponse
  property_count: 1
  slug: cisco-catalyst-center-custom-issue-definition-response
- name: CustomIssueDefinitionsResponse
  property_count: 3
  slug: cisco-catalyst-center-custom-issue-definitions-response
- name: DeviceDeploymentStatusListResponse
  property_count: 2
  slug: cisco-catalyst-center-device-deployment-status-list-response
- name: DeviceEnergySummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-device-energy-summary-analytics-request
- name: DeviceEnergyTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-device-energy-trend-analytics-request
- name: DHCPServiceListResponseModel
  property_count: 3
  slug: cisco-catalyst-center-dhcpservice-list-response-model
- name: DHCPServicesQueryRequest
  property_count: 4
  slug: cisco-catalyst-center-dhcpservices-query-request
- name: DHCPServicesSummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-dhcpservices-summary-analytics-request
- name: DHCPServicesTopNAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-dhcpservices-top-nanalytics-request
- name: DHCPServicesTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-dhcpservices-trend-analytics-request
- name: DHCPServicesTrendAnalyticsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-dhcpservices-trend-analytics-response-model
- name: DNSServiceListResponseModel
  property_count: 3
  slug: cisco-catalyst-center-dnsservice-list-response-model
- name: DNSServicesQueryRequest
  property_count: 4
  slug: cisco-catalyst-center-dnsservices-query-request
- name: DNSServicesSummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-dnsservices-summary-analytics-request
- name: DNSServicesTopNAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-dnsservices-top-nanalytics-request
- name: DNSServicesTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-dnsservices-trend-analytics-request
- name: DNSServicesTrendAnalyticsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-dnsservices-trend-analytics-response-model
- name: EventChildEventsResponse
  property_count: 2
  slug: cisco-catalyst-center-event-child-events-response
- name: EventDetailResponse
  property_count: 2
  slug: cisco-catalyst-center-event-detail-response
- name: EventListResponse
  property_count: 3
  slug: cisco-catalyst-center-event-list-response
- name: EventsCountRequest
  property_count: 4
  slug: cisco-catalyst-center-events-count-request
- name: EventsRequest
  property_count: 7
  slug: cisco-catalyst-center-events-request
- name: FabricSummaryResponse
  property_count: 2
  slug: cisco-catalyst-center-fabric-summary-response
- name: FilterGroupAssociationCreateRequest
  property_count: 4
  slug: cisco-catalyst-center-filter-group-association-create-request
- name: FilterGroupAssociationCreateResponse
  property_count: 1
  slug: cisco-catalyst-center-filter-group-association-create-response
- name: FilterGroupAssociationsResponse
  property_count: 2
  slug: cisco-catalyst-center-filter-group-associations-response
- name: FilterGroupCreateRequest
  property_count: 3
  slug: cisco-catalyst-center-filter-group-create-request
- name: FilterGroupCreateResponse
  property_count: 1
  slug: cisco-catalyst-center-filter-group-create-response
- name: FilterGroupListResponse
  property_count: 3
  slug: cisco-catalyst-center-filter-group-list-response
- name: FilterGroupResponse
  property_count: 2
  slug: cisco-catalyst-center-filter-group-response
- name: HealthScoreDefinitionListResponse
  property_count: 3
  slug: cisco-catalyst-center-health-score-definition-list-response
- name: HealthScoreDefinitionResponse
  property_count: 2
  slug: cisco-catalyst-center-health-score-definition-response
- name: HealthScoreDefinition
  property_count: 10
  slug: cisco-catalyst-center-health-score-definition
- name: IgnoreIssuesRequest
  property_count: 2
  slug: cisco-catalyst-center-ignore-issues-request
- name: inline_response_202_1
  property_count: 2
  slug: cisco-catalyst-center-inline-response-202-1
- name: inline_response_202_2
  property_count: 2
  slug: cisco-catalyst-center-inline-response-202-2
- name: inline_response_202
  property_count: 2
  slug: cisco-catalyst-center-inline-response-202
- name: Integer Response
  property_count: 2
  slug: cisco-catalyst-center-integer-response
- name: InterfaceTrendRequest
  property_count: 7
  slug: cisco-catalyst-center-interface-trend-request
- name: InterfaceTrendResponseList
  property_count: 2
  slug: cisco-catalyst-center-interface-trend-response-list
- name: InterfacesQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-interfaces-query-request
- name: InterfacesQueryResponse
  property_count: 3
  slug: cisco-catalyst-center-interfaces-query-response
- name: InterfacesResponse
  property_count: 3
  slug: cisco-catalyst-center-interfaces-response
- name: IssueTriggerDefinitionListResponse
  property_count: 3
  slug: cisco-catalyst-center-issue-trigger-definition-list-response
- name: IssueTriggerDefinition
  property_count: 14
  slug: cisco-catalyst-center-issue-trigger-definition
- name: IssuesSummaryAnalyticsRequest
  property_count: 7
  slug: cisco-catalyst-center-issues-summary-analytics-request
- name: IssuesTopNAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-issues-top-nanalytics-request
- name: IssuesTrendAnalyticsRequest
  property_count: 8
  slug: cisco-catalyst-center-issues-trend-analytics-request
- name: NetworkApplicationClientsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-network-application-clients-response-model
- name: Count Integer Response
  property_count: 2
  slug: cisco-catalyst-center-network-application-count-integer-response
- name: NetworkApplicationSummaryResponse
  property_count: 3
  slug: cisco-catalyst-center-network-application-summary-response
- name: NetworkApplicationTrendResponse
  property_count: 3
  slug: cisco-catalyst-center-network-application-trend-response
- name: NetworkApplicationsResponseModel
  property_count: 3
  slug: cisco-catalyst-center-network-applications-response-model
- name: NetworkDeviceEnergyQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-network-device-energy-query-request
- name: NetworkDeviceTrendRequest
  property_count: 8
  slug: cisco-catalyst-center-network-device-trend-request
- name: NetworkDevicesEnergyQueryResponse
  property_count: 3
  slug: cisco-catalyst-center-network-devices-energy-query-response
- name: NetworkDevicesQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-network-devices-query-request
- name: NetworkDevicesSummaryRequest
  property_count: 7
  slug: cisco-catalyst-center-network-devices-summary-request
- name: NetworkDevicesTopNAnalyticsResponse
  property_count: 3
  slug: cisco-catalyst-center-network-devices-top-nanalytics-response
- name: NetworkDevicesTopNRequest
  property_count: 8
  slug: cisco-catalyst-center-network-devices-top-nrequest
- name: NetworkDevicesTrendRequest
  property_count: 8
  slug: cisco-catalyst-center-network-devices-trend-request
- name: PacketCaptureDeployInfoList
  property_count: 0
  slug: cisco-catalyst-center-packet-capture-deploy-info-list
- name: PacketCaptureDeployedInfoListResponse
  property_count: 2
  slug: cisco-catalyst-center-packet-capture-deployed-info-list-response
- name: PreviewDeviceStatusDetailsListResponse
  property_count: 2
  slug: cisco-catalyst-center-preview-device-status-details-list-response
- name: PreviewListResponse
  property_count: 2
  slug: cisco-catalyst-center-preview-list-response
- name: SiteAnalyticsListResponseModel
  property_count: 3
  slug: cisco-catalyst-center-site-analytics-list-response-model
- name: SiteAnalyticsQueryRequest
  property_count: 6
  slug: cisco-catalyst-center-site-analytics-query-request
- name: SiteAnalyticsSummaryRequest
  property_count: 4
  slug: cisco-catalyst-center-site-analytics-summary-request
- name: SiteAnalyticsTopNRequest
  property_count: 6
  slug: cisco-catalyst-center-site-analytics-top-nrequest
- name: SiteAnalyticsTrendRequest
  property_count: 6
  slug: cisco-catalyst-center-site-analytics-trend-request
- name: SiteAnalyticsTrendResponseModel
  property_count: 3
  slug: cisco-catalyst-center-site-analytics-trend-response-model
- name: siteHealthSummariesNoAggregatesWrapper
  property_count: 2
  slug: cisco-catalyst-center-site-health-summaries-no-aggregates-wrapper
- name: siteHealthSummaries
  property_count: 3
  slug: cisco-catalyst-center-site-health-summaries
- name: SiteHealthSummariesTrend
  property_count: 3
  slug: cisco-catalyst-center-site-health-summaries-trend
- name: SitesEnergyQueryRequest
  property_count: 7
  slug: cisco-catalyst-center-sites-energy-query-request
- name: SitesSummaryAnalyticsRequest
  property_count: 4
  slug: cisco-catalyst-center-sites-summary-analytics-request
- name: Task Response
  property_count: 2
  slug: cisco-catalyst-center-task-response
- name: ThousandEyesPathTracesResponse
  property_count: 3
  slug: cisco-catalyst-center-thousand-eyes-path-traces-response
- name: ThousandEyesTestResultsResponse
  property_count: 3
  slug: cisco-catalyst-center-thousand-eyes-test-results-response
- name: ThousandEyesTestResultsTrendResponse
  property_count: 3
  slug: cisco-catalyst-center-thousand-eyes-test-results-trend-response
- name: TransitNetworkSummary
  property_count: 39
  slug: cisco-catalyst-center-transit-network-summary
- name: transitNetworkSummaryTrend
  property_count: 3
  slug: cisco-catalyst-center-transit-network-summary-trend
- name: TransitNetworksSummaries
  property_count: 3
  slug: cisco-catalyst-center-transit-networks-summaries
jsonld:
- class_count: 120
  name: Cisco Catalyst Center Context
  property_count: 287
  slug: cisco-catalyst-center-context
layout: provider
mcp_servers:
- description: MCP server; 516 tools listed.
  name: Cisco Catalyst Center MCP Server
  slug: catalyst-center
modified: '2026-08-19'
name: Cisco Catalyst Center
nav: Providers
network: true
overview: 'Cisco Catalyst Center publishes 27 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including AAA Services API, Application Health Score Definitions API, Assurance Events API, and 27 more. Tagged areas include Network Automation, Intent-Based Networking, Networking, Assurance, and Enterprise.


  The Cisco Catalyst Center catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cisco Catalyst Center''s developer surface includes developer portal, documentation, API reference, sandbox, changelog, authentication, getting-started guide, and 70 more developer resources.'
plans:
- name: Cisco Catalyst Center Plans Pricing
  plan_count: 0
  slug: cisco-catalyst-center-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Cisco Catalyst Center Rate Limits
  slug: cisco-catalyst-center-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Cisco Catalyst Center API Rules
  rule_count: 64
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 18
  slug: cisco-catalyst-center-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.75
      facet: regulatory
      mean: 18.4
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.21
  coverage:
    artifact_dirs: 44
    catalog_earned: 58.5
    catalog_earned_first_party: 8.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 70.2
    developer_ergonomics: 71.5
    discoverability: 78.3
    operational_transparency: 66.7
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 89.7
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-catalyst-center/cisco-catalyst-center-2026-09-02T145042.png
security:
- kind: authentication
  name: Cisco Catalyst Center Authentication
  slug: cisco-catalyst-center-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Cisco Catalyst Center Domain Security
  slug: cisco-catalyst-center-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Catalyst Center Vulnerability Disclosure
  slug: cisco-catalyst-center-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cisco Catalyst Center Trust Center
  slug: cisco-catalyst-center-trust-center
  summary_line: FIPS 140-2
skill_count: 4
skills:
- name: Investigate wireless client experience
  slug: cisco-catalyst-center-client-experience-investigation
  url: https://artifacts.apis.io/cisco-catalyst-center/skills/cisco-catalyst-center-client-experience-investigation.md
- name: Triage unhealthy network devices at a site
  slug: cisco-catalyst-center-device-health-triage
  url: https://artifacts.apis.io/cisco-catalyst-center/skills/cisco-catalyst-center-device-health-triage.md
- name: Tune issue and health score definitions
  slug: cisco-catalyst-center-issue-definitions-tuning
  url: https://artifacts.apis.io/cisco-catalyst-center/skills/cisco-catalyst-center-issue-definitions-tuning.md
- name: Report site, fabric and energy health across a hierarchy
  slug: cisco-catalyst-center-site-health-reporting
  url: https://artifacts.apis.io/cisco-catalyst-center/skills/cisco-catalyst-center-site-health-reporting.md
slug: cisco-catalyst-center
tags:
- Network Automation
- Intent-Based Networking
- Networking
- Assurance
- Enterprise
- Campus
- Wireless
- SD-Access
- Network Management
- Observability
- Telemetry
- MCP
- Agent-Native
- Cisco
website: https://www.cisco.com/
---
