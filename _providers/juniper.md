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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 581
  human_in_the_loop: 16
  name: Juniper Networks Agentic Access
  operation_count: 1200
  slug: juniper-agentic-access
  summary_line: 1200 operations · 581 acting · 16 human-in-the-loop
api_count: 6
apis:
- description: Python library for automating Junos devices using NETCONF.
  name: Junos PyEZ (Python API)
  slug: junos-pyez-python-api
- description: Python-based snapshot and test framework for Junos devices.
  name: JSNAPy API
  slug: jsnapy-api
- baseURL: https://{atp_server}/api/v1
  baseurl_source: declared
  description: Allowlist and blocklist management
  name: Juniper Networks Allowlists and Blocklists API
  phrasing_intents:
  - id: getAllowlist
    intent: List allowlist entries
    question: Which IP addresses are on my allowlist?
  - id: addToAllowlist
    intent: Add an entry to the allowlist
    question: How do I allowlist an IP so it never gets blocked?
  - id: getBlocklist
    intent: List blocklist entries
    question: Which IPs are on my blocklist?
  - id: addToBlocklist
    intent: Add an entry to the blocklist
    question: How do I block an IP address from my network?
  phrasing_ops: 4
  slug: juniper-allowlists-and-blocklists-api
- baseURL: https://{contrail_controller}:8082
  baseurl_source: declared
  description: Analytics and operational data
  name: Juniper Networks Analytics API
  phrasing_intents:
  - id: listVirtualNetworkAnalytics
    intent: List virtual network analytics
    question: What analytics are available for each virtual network?
  - id: getVirtualNetworkAnalytics
    intent: Get analytics for one virtual network
    question: How do I see analytics for a single virtual network?
  - id: listVrouterAnalytics
    intent: List vRouter analytics
    question: Which vRouters are reporting analytics?
  phrasing_ops: 3
  slug: juniper-analytics-api
- baseURL: https://{space_server}/api/space
  baseurl_source: declared
  description: Audit trail and logging
  name: Juniper Networks Audit Logs API
  phrasing_intents:
  - id: listAuditEvents
    intent: List audit log events
    question: Who changed settings in Junos Space recently?
  phrasing_ops: 1
  slug: juniper-audit-logs-api
- baseURL: https://{apstra_server}/api
  baseurl_source: declared
  description: Login and token management
  name: Juniper Networks Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to the AAA server and get a token
    question: How do I log in to the AAA server and get an authentication token?
  - id: postAuthLogin
    intent: Log in to the API and get a session token
    question: How do I authenticate to the API and get a session token?
  phrasing_ops: 2
  slug: juniper-authentication-api
- baseURL: https://{contrail_controller}:8082
  baseurl_source: declared
  description: BGP router management
  name: Juniper Networks BGP Routers API
  phrasing_intents:
  - id: listBgpRouters
    intent: List BGP routers
    question: Which BGP routers are configured in Contrail?
  phrasing_ops: 1
  slug: juniper-bgp-routers-api
- baseURL: https://{apstra_server}/api
  baseurl_source: declared
  description: Data center blueprint management
  name: Juniper Networks Blueprints API
  phrasing_intents:
  - id: listBlueprints
    intent: List data center blueprints
    question: Which data center blueprints exist in my Apstra environment?
  - id: createBlueprint
    intent: Create a data center blueprint
    question: How do I create a new data center blueprint from a template?
  - id: getBlueprint
    intent: Get a blueprint's details
    question: What is the status of a specific blueprint?
  - id: updateBlueprint
    intent: Rename or update a blueprint
    question: Can I rename an existing blueprint?
  - id: deleteBlueprint
    intent: Delete a blueprint
    question: How do I delete a data center blueprint?
  - id: deployBlueprint
    intent: Deploy a blueprint to devices
    question: How do I push a blueprint's configuration to the managed devices?
  - id: listBlueprintNodes
    intent: List nodes in a blueprint
    question: Which systems, interfaces and logical elements make up my blueprint?
  phrasing_ops: 7
  slug: juniper-blueprints-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Client session and statistics tracking
  name: Juniper Networks Clients API
  phrasing_intents:
  - id: listSiteClientStats
    intent: Get wireless client statistics for a site
    question: How many wireless clients are connected at my site?
  phrasing_ops: 1
  slug: juniper-clients-api
- baseURL: https://{apstra_server}/api
  baseurl_source: declared
  description: Configuration template management
  name: Juniper Networks Configlets API
  phrasing_intents:
  - id: listBlueprintConfiglets
    intent: List configlets applied to a blueprint
    question: Which configlets are applied to a blueprint?
  - id: listDesignConfiglets
    intent: List all configlet templates
    question: What configlet templates are available to design?
  - id: createDesignConfiglet
    intent: Create a configlet template
    question: How do I create a new configlet template?
  phrasing_ops: 3
  slug: juniper-configlets-api
- baseURL: https://{device_ip}:3443
  baseurl_source: declared
  description: Device configuration operations
  name: Juniper Networks Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Get the device configuration
    question: How do I pull the full configuration from a Juniper device?
  - id: editConfiguration
    intent: Edit the candidate configuration
    question: How do I make changes to a device's configuration before committing them?
  - id: commitConfiguration
    intent: Commit the candidate configuration
    question: How do I make my candidate changes live on the device?
  - id: rollbackConfiguration
    intent: Roll back the configuration
    question: How do I undo the last configuration commit?
  - id: getDeviceConfiguration
    intent: Get a managed device's running config
    question: What is the current running configuration of a managed device?
  - id: listConfigFiles
    intent: List stored configuration file versions
    question: Which configuration file versions are stored for my devices?
  - id: applyConfiglet
    intent: Apply a configlet to devices
    question: How do I push a configlet to a group of devices?
  phrasing_ops: 7
  slug: juniper-configuration-api
- baseURL: https://{apstra_server}/api
  baseurl_source: declared
  description: Connectivity template management
  name: Juniper Networks Connectivity Templates API
  phrasing_intents:
  - id: listConnectivityTemplates
    intent: List a blueprint's connectivity templates
    question: What connectivity templates are defined in my blueprint?
  phrasing_ops: 1
  slug: juniper-connectivity-templates-api
- baseURL: https://{apstra_server}/api
  baseurl_source: declared
  description: Design elements including rack types, templates, and logical devices
  name: Juniper Networks Design API
  phrasing_intents:
  - id: listRackTypes
    intent: List rack types
    question: What rack types are available for my data center designs?
  - id: createRackType
    intent: Create a rack type
    question: How do I define a new rack type with leaf and access switches?
  - id: listDesignTemplates
    intent: List data center design templates
    question: Which data center design templates exist?
  - id: createDesignTemplate
    intent: Create a data center design template
    question: How do I create a spine-leaf fabric template?
  - id: listLogicalDevices
    intent: List logical device definitions
    question: What logical device definitions are configured?
  - id: listInterfaceMaps
    intent: List interface maps
    question: Which interface maps exist for port mapping?
  phrasing_ops: 6
  slug: juniper-design-api
- baseURL: https://{space_server}/api/space
  baseurl_source: declared
  description: Device discovery and management
  name: Juniper Networks Devices API
  phrasing_intents:
  - id: listDevices
    intent: List all managed devices
    question: Which devices are managed by Junos Space?
  - id: discoverDevice
    intent: Discover and add a new device
    question: How do I add a new device to Junos Space management?
  - id: getDevice
    intent: Get details of a managed device
    question: What model and IP does a managed device have?
  - id: deleteDevice
    intent: Remove a managed device
    question: How do I remove a device from Junos Space management?
  - id: listSiteDevices
    intent: List devices at a site
    question: Which devices are assigned to a given site?
  - id: getSiteDevice
    intent: Get a device at a site
    question: What are the details of one device at a site?
  - id: updateSiteDevice
    intent: Update a device at a site
    question: How do I change the IP address of a device at a site?
  - id: deleteSiteDevice
    intent: Remove a device from a site
    question: How do I remove a device from a site?
  phrasing_ops: 9
  slug: juniper-devices-api
- baseURL: https://{atp_server}/api/v1
  baseurl_source: declared
  description: Enrolled SRX device management
  name: Juniper Networks Enrolled Devices API
  phrasing_intents:
  - id: listEnrolledDevices
    intent: List devices enrolled with ATP Cloud
    question: Which SRX devices are enrolled with ATP Cloud?
  - id: getEnrolledDevice
    intent: Get details of an enrolled device
    question: What details are stored for one enrolled device?
  phrasing_ops: 2
  slug: juniper-enrolled-devices-api
- baseURL: https://{atp_server}/api/v1
  baseurl_source: declared
  description: Malware analysis and file submission
  name: Juniper Networks File Analysis API
  phrasing_intents:
  - id: submitFile
    intent: Submit a file for malware analysis
    question: How do I submit a suspicious file for sandbox analysis?
  - id: getSubmissionStatus
    intent: Get a file analysis submission's verdict
    question: Has my submitted file been analyzed yet?
  - id: listSubmissions
    intent: List file analysis submissions
    question: Which files have I submitted for analysis?
  phrasing_ops: 3
  slug: juniper-file-analysis-api
- baseURL: https://{contrail_controller}:8082
  baseurl_source: declared
  description: Floating IP management
  name: Juniper Networks Floating IPs API
  phrasing_intents:
  - id: listFloatingIpPools
    intent: List floating IP pools
    question: Which floating IP pools are available for allocating addresses?
  - id: listFloatingIps
    intent: List floating IPs
    question: What floating IPs are currently allocated in my network?
  phrasing_ops: 2
  slug: juniper-floating-ips-api
- baseURL: https://{atp_server}/api/v1
  baseurl_source: declared
  description: IoC management and lookup
  name: Juniper Networks Indicators of Compromise API
  phrasing_intents:
  - id: listIndicators
    intent: List indicators of compromise
    question: What malware signatures and indicators has ATP found?
  phrasing_ops: 1
  slug: juniper-indicators-of-compromise-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: AI-driven analytics and insights
  name: Juniper Networks Insights API
  phrasing_intents:
  - id: getSiteInsights
    intent: Get AI insights for a site
    question: What anomalies and SLE recommendations does Mist have for my site?
  phrasing_ops: 1
  slug: juniper-insights-api
- baseURL: https://{apstra_server}/api
  baseurl_source: declared
  description: Intent-based analytics and anomaly detection
  name: Juniper Networks Intent Checks API
  phrasing_intents:
  - id: listBlueprintAnomalies
    intent: List anomalies in a blueprint
    question: What anomalies does Intent-Based Analytics detect in my blueprint?
  - id: listIbaDashboards
    intent: List Intent-Based Analytics dashboards
    question: Which IBA dashboards are available for a blueprint?
  phrasing_ops: 2
  slug: juniper-intent-checks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Device inventory management
  name: Juniper Networks Inventory API
  phrasing_intents:
  - id: getOrgInventory
    intent: List devices in an organization
    question: What devices are in my Mist organization?
  - id: addDevicesToInventory
    intent: Add devices to an organization's inventory
    question: How do I add a device to my organization by serial number?
  phrasing_ops: 2
  slug: juniper-inventory-api
- baseURL: https://{space_server}/api/space
  baseurl_source: declared
  description: Asynchronous job management
  name: Juniper Networks Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List asynchronous jobs
    question: Which background jobs are still running on Junos Space?
  - id: getJob
    intent: Get an asynchronous job
    question: What is the status of a specific background job?
  phrasing_ops: 2
  slug: juniper-jobs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Floorplan and map management
  name: Juniper Networks Maps API
  phrasing_intents:
  - id: listSiteMaps
    intent: List a site's floorplans
    question: Which floorplans are configured for my site?
  - id: createSiteMap
    intent: Create a site floorplan
    question: How do I upload a new floorplan for a site?
  phrasing_ops: 2
  slug: juniper-maps-api
- baseURL: https://{contrail_controller}:8082
  baseurl_source: declared
  description: IP Address Management
  name: Juniper Networks Network IPAM API
  phrasing_intents:
  - id: listNetworkIpams
    intent: List IP address management configurations
    question: What IP address management configurations exist in my network?
  - id: createNetworkIpam
    intent: Create an IP address management configuration
    question: How do I add a new IP address management configuration?
  phrasing_ops: 2
  slug: juniper-network-ipam-api
- baseURL: https://{contrail_controller}:8082
  baseurl_source: declared
  description: Network policy management
  name: Juniper Networks Network Policies API
  phrasing_intents:
  - id: listNetworkPolicies
    intent: List network policies
    question: Which network policies exist to control traffic between virtual networks?
  - id: createNetworkPolicy
    intent: Create a network policy
    question: How do I create a network policy to control traffic between virtual networks?
  phrasing_ops: 2
  slug: juniper-network-policies-api
- baseURL: https://{device_ip}:3443
  baseurl_source: declared
  description: Operational data retrieval
  name: Juniper Networks Operational API
  phrasing_intents:
  - id: getSoftwareInformation
    intent: Get the Junos software version
    question: Which Junos version is my device running?
  - id: getInterfaceInformation
    intent: Get interface status and statistics
    question: Is a particular interface up and what are its counters?
  - id: getRouteInformation
    intent: Show routing table entries
    question: What route is a given prefix using in the routing table?
  - id: getBgpNeighborInformation
    intent: Show BGP neighbor status
    question: Is my BGP session up with a neighbor?
  - id: getChassisInventory
    intent: Show the chassis hardware inventory
    question: What hardware components are installed in my chassis?
  - id: getAlarmInformation
    intent: Show current system alarms
    question: Are there any current system or chassis alarms?
  - id: getSystemUptimeInformation
    intent: Show system uptime and boot time
    question: How long has the system been up?
  - id: getLldpNeighborsInformation
    intent: Get LLDP neighbors of a Junos device
    question: Who is my Junos device talking to over LLDP?
  phrasing_ops: 8
  slug: juniper-operational-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Organization-level management
  name: Juniper Networks Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I can access
    question: Which Mist organizations does my API key have access to?
  - id: getOrganization
    intent: Get an organization's details
    question: What are the details of a specific organization?
  - id: updateOrganization
    intent: Update an organization
    question: How do I rename an organization or change its settings?
  - id: getOrgStats
    intent: Get device and client counts for an organization
    question: How many devices and clients does an organization have?
  phrasing_ops: 4
  slug: juniper-organizations-api
- baseURL: https://{contrail_controller}:8082
  baseurl_source: declared
  description: Project (tenant) management
  name: Juniper Networks Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects (tenants)
    question: Which projects exist in the Contrail system?
  - id: createProject
    intent: Create a project
    question: How do I create a new project to isolate a tenant's resources?
  - id: getProject
    intent: Get a project's details
    question: What are the details of a specific project?
  - id: updateProject
    intent: Update a project
    question: How do I rename or edit an existing project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project and its resources?
  phrasing_ops: 5
  slug: juniper-projects-api
- baseURL: https://{atp_server}/api/v1
  baseurl_source: declared
  description: Threat and activity reports
  name: Juniper Networks Reports API
  phrasing_intents:
  - id: getThreatReport
    intent: Get a threat summary report
    question: What threats were detected between two dates?
  phrasing_ops: 1
  slug: juniper-reports-api
- baseURL: https://{apstra_server}/api
  baseurl_source: declared
  description: Resource pool management (ASN, IP, VNI pools)
  name: Juniper Networks Resources API
  phrasing_intents:
  - id: listAsnPools
    intent: List ASN pools
    question: What autonomous system number pools are defined in Apstra?
  - id: createAsnPool
    intent: Create an ASN pool
    question: How do I define a new pool of autonomous system numbers?
  - id: listIpPools
    intent: List IP address pools
    question: Which IP address pools exist for allocating addresses?
  - id: createIpPool
    intent: Create an IP address pool
    question: How do I create a new pool of IP addresses?
  - id: listVniPools
    intent: List VNI pools
    question: What VXLAN Network Identifier pools are available?
  - id: createVniPool
    intent: Create a VNI pool
    question: How do I create a pool of VXLAN Network Identifiers?
  phrasing_ops: 6
  slug: juniper-resources-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Radio frequency templates
  name: Juniper Networks RF Templates API
  phrasing_intents:
  - id: listSiteRfTemplates
    intent: List radio frequency templates at a site
    question: Which radio frequency templates are available at my site?
  phrasing_ops: 1
  slug: juniper-rf-templates-api
- baseURL: https://{contrail_controller}:8082
  baseurl_source: declared
  description: Routing instance management
  name: Juniper Networks Routing Instances API
  phrasing_intents:
  - id: listRoutingInstances
    intent: List routing instances
    question: Which routing instances exist in my Contrail setup?
  phrasing_ops: 1
  slug: juniper-routing-instances-api
- baseURL: https://{device_ip}:3443
  baseurl_source: declared
  description: Execute Junos RPC commands
  name: Juniper Networks RPC API
  phrasing_intents:
  - id: executeRpc
    intent: Run any Junos RPC command
    question: How do I run a Junos RPC command like get-interface-information?
  phrasing_ops: 1
  slug: juniper-rpc-api
- baseURL: https://{space_server}/api/space
  baseurl_source: declared
  description: Script bundle management and execution
  name: Juniper Networks Scripts API
  phrasing_intents:
  - id: listScripts
    intent: List script bundles in Junos Space
    question: Which script bundles are available to run on my devices?
  - id: executeScript
    intent: Run a script on managed devices
    question: How do I run a script bundle on my managed devices?
  phrasing_ops: 2
  slug: juniper-scripts-api
- baseURL: https://{contrail_controller}:8082
  baseurl_source: declared
  description: Security group and firewall rule management
  name: Juniper Networks Security Groups API
  phrasing_intents:
  - id: listSecurityGroups
    intent: List security groups
    question: What security groups exist in my Contrail project?
  - id: createSecurityGroup
    intent: Create a security group
    question: How do I create a security group with access control rules?
  phrasing_ops: 2
  slug: juniper-security-groups-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Operations for the authenticated user account
  name: Juniper Networks Self API
  phrasing_intents:
  - id: getSelf
    intent: Get the current user
    question: Which user am I authenticated as?
  - id: listApiTokens
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: createApiToken
    intent: Create an API token
    question: How do I generate a new API token?
  phrasing_ops: 3
  slug: juniper-self-api
- baseURL: https://{contrail_controller}:8082
  baseurl_source: declared
  description: Service chaining and service instances
  name: Juniper Networks Service Instances API
  phrasing_intents:
  - id: listServiceInstances
    intent: List service instances for service chaining
    question: Which service instances exist for service chaining?
  - id: createServiceInstance
    intent: Create a service instance for service chaining
    question: How do I create a service instance for service chaining in Contrail?
  phrasing_ops: 2
  slug: juniper-service-instances-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Logical grouping of sites
  name: Juniper Networks Site Groups API
  phrasing_intents:
  - id: listSiteGroups
    intent: List site groups in an organization
    question: Which site groups exist in my Mist organization?
  - id: createSiteGroup
    intent: Create a site group
    question: How do I group several sites together?
  phrasing_ops: 2
  slug: juniper-site-groups-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site-level management
  name: Juniper Networks Sites API
  phrasing_intents:
  - id: listOrgSites
    intent: List sites in an organization
    question: Which sites belong to my organization?
  - id: createSite
    intent: Create a site
    question: How do I add a new site to my organization?
  - id: getSite
    intent: Get a site's details
    question: What are the details of a specific site?
  - id: updateSite
    intent: Update a site's details
    question: How do I change the address or timezone of an existing site?
  - id: deleteSite
    intent: Delete a site
    question: How do I remove a site from my organization?
  - id: getSiteStats
    intent: Get statistics for a site
    question: How many devices and users are at a site?
  - id: deleteApiV1SitesBySiteId
    intent: Delete a site via the v1 endpoint
    question: Is there a v1 endpoint for deleting a site?
  - id: getSiteInfo
    intent: Get a site's configuration and templates
    question: Which alarm, network and RF templates are applied to a site?
  phrasing_ops: 9
  slug: juniper-sites-api
- baseURL: https://{space_server}/api/space
  baseurl_source: declared
  description: Software image management and deployment
  name: Juniper Networks Software Management API
  phrasing_intents:
  - id: listSoftwarePackages
    intent: List software packages available for deployment
    question: Which Junos images are available in Junos Space for upgrading devices?
  - id: deploySoftware
    intent: Deploy a software package to devices
    question: How do I push a Junos image to a group of managed devices?
  phrasing_ops: 2
  slug: juniper-software-management-api
- baseURL: https://{apstra_server}/api
  baseurl_source: declared
  description: Managed system agents and device management
  name: Juniper Networks Systems API
  phrasing_intents:
  - id: listSystemAgents
    intent: List managed device agents
    question: Which managed device agents are registered in Apstra?
  - id: createSystemAgent
    intent: Register a managed device agent
    question: How do I register a new device agent for a managed device?
  - id: listSystems
    intent: List managed systems
    question: Which devices are known to Apstra as managed systems?
  phrasing_ops: 3
  slug: juniper-systems-api
- baseURL: https://{space_server}/api/space
  baseurl_source: declared
  description: The Tag Management API from Juniper Networks — 1 operation(s) for tag management.
  name: Juniper Networks Tag Management API
  phrasing_intents:
  - id: listTags
    intent: List device grouping tags
    question: What tags are used to group my network devices?
  - id: createTag
    intent: Create a device grouping tag
    question: How do I create a new tag for grouping devices?
  phrasing_ops: 2
  slug: juniper-tag-management-api
- baseURL: https://{atp_server}/api/v1
  baseurl_source: declared
  description: Threat feed and intelligence data
  name: Juniper Networks Threat Intelligence API
  phrasing_intents:
  - id: listThreatFeeds
    intent: List threat intelligence feeds
    question: Which threat intelligence feeds are available and what is their status?
  - id: lookupIpReputation
    intent: Look up an IP address reputation
    question: Is this IP address known to be malicious?
  - id: lookupUrlReputation
    intent: Look up a URL reputation
    question: Is this URL flagged as malicious?
  - id: lookupDomainReputation
    intent: Look up a domain's threat reputation
    question: Is this domain on a malware or phishing threat feed?
  - id: lookupFileHash
    intent: Look up a file hash verdict
    question: Has this file hash been analyzed for malware?
  phrasing_ops: 5
  slug: juniper-threat-intelligence-api
- baseURL: https://{space_server}/api/space
  baseurl_source: declared
  description: User and role management
  name: Juniper Networks Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in Junos Space
    question: Which users are configured in Junos Space?
  - id: listRoles
    intent: List roles in Junos Space
    question: What roles are available in Junos Space?
  phrasing_ops: 2
  slug: juniper-users-api
- baseURL: https://{apstra_server}/api
  baseurl_source: declared
  description: Virtual network and routing zone management
  name: Juniper Networks Virtual Networks API
  phrasing_intents:
  - id: listSecurityZones
    intent: List security zones (VRFs) in a blueprint
    question: What routing zones (VRFs) are configured in my blueprint?
  - id: createSecurityZone
    intent: Create a security zone (VRF)
    question: How do I create a new routing zone in a blueprint?
  - id: listVirtualNetworks
    intent: List virtual networks in a blueprint
    question: Which virtual networks are configured in my blueprint?
  - id: createVirtualNetwork
    intent: Create a virtual network in a blueprint
    question: How do I add a new virtual network to an Apstra blueprint?
  - id: getVirtualNetworks
    intent: List all virtual networks
    question: What virtual networks exist across all blueprints?
  - id: postVirtualNetworks
    intent: Create a virtual network globally
    question: How do I create a virtual network without a blueprint?
  - id: getVirtualNetwork
    intent: Get a virtual network
    question: What subnet and gateway does a specific virtual network have?
  - id: updateVirtualNetwork
    intent: Update a virtual network
    question: How do I change the subnet or gateway of an existing virtual network?
  phrasing_ops: 9
  slug: juniper-virtual-networks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SD-WAN edge device management
  name: Juniper Networks WAN Edges API
  phrasing_intents:
  - id: listOrgWanEdges
    intent: List SD-WAN edge devices
    question: Which SD-WAN edge devices are registered in my organization?
  phrasing_ops: 1
  slug: juniper-wan-edges-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Webhook configuration for event notifications
  name: Juniper Networks Webhooks API
  phrasing_intents:
  - id: listOrgWebhooks
    intent: List an organization's webhooks
    question: Which webhooks are configured at my organization level?
  - id: createOrgWebhook
    intent: Create an organization webhook
    question: How do I get Mist to send events to my own URL?
  phrasing_ops: 2
  slug: juniper-webhooks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wireless LAN configuration
  name: Juniper Networks WLANs API
  phrasing_intents:
  - id: listSiteWlans
    intent: List WLANs at a site
    question: Which WLANs are configured at one of my sites?
  - id: createSiteWlan
    intent: Create a WLAN at a site
    question: How do I add a new SSID to a site?
  - id: getSiteWlan
    intent: Get a WLAN's details
    question: What are the settings of one WLAN at a site?
  - id: updateSiteWlan
    intent: Update a WLAN at a site
    question: How do I change the authentication on an existing WLAN?
  - id: deleteSiteWlan
    intent: Delete a WLAN from a site
    question: How do I remove a WLAN from a site?
  phrasing_ops: 5
  slug: juniper-wlans-api
- description: Python library for automating Junos devices using NETCONF.
  name: Junos PyEZ
  slug: junos-pyez
- description: NETCONF-based XML API for programmatic access to Junos devices.
  name: Junos XML API
  slug: junos-xml-api
- description: Python-based tool for snapshot and verification of network device configurations.
  name: Juniper JSNAPy
  slug: juniper-jsnapy
- description: 'Streaming telemetry from Junos and Junos EVO devices to a collector over gRPC (gNMI and native sensors) or UDP. The contract is a per-release set of Protocol Buffer definitions that Juniper publishes '
  name: Junos Telemetry Interface (JTI)
  slug: juniper-junos-telemetry-interface
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  conformant_ops: 1
  description: 'Admin API calls can be used to create, manage or authenticate Mist administrators. To register administrators into an existing MSP account or Organization, please check: * [Invite Msp Admin]($e/MSPs%2'
  name: Juniper Networks Admins API
  phrasing_intents:
  - id: verifyAdminInvite
    intent: Accept an admin invite
    question: How do I accept an administrator invite I was emailed?
  - id: registerNewAdmin
    intent: Register a new admin and organization
    question: How do I create an administrator account and organization together?
  - id: getAdminRegistrationInfo
    intent: Get CAPTCHA settings for admin registration
    question: Which CAPTCHA provider is required to register a new admin?
  - id: verifyRegistration
    intent: Verify a new admin registration
    question: How do I finish registering a new administrator account?
  phrasing_ops: 4
  slug: juniper-admins-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'Login Endpoints when using Login/Password authentication, with or without 2FA. If the Login/Password authentication is successful, Mist will add a `csrftoken` cookie that must be added into the later '
  name: Juniper Networks Admins Login API
  phrasing_intents:
  - id: login
    intent: Log in as an administrator
    question: How do I log in to the Mist admin UI with my email and password?
  - id: twoFactor
    intent: Complete a two-factor admin login
    question: How do I finish the admin login after entering my email and password?
  phrasing_ops: 2
  slug: juniper-admins-login-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'A Mist account can be linked to OAuth2 providers: 1. First, login with your Mist account 2. Obtain the Authorization URL for Linking with [Get Oauth 2 Authorization Url for Login]($e/Admins%20Login%20'
  name: Juniper Networks Admins Login - OAuth2 API
  phrasing_intents:
  - id: unlinkOauth2Provider
    intent: Unlink an OAuth2 provider from an admin account
    question: How do I stop an admin from logging in with a linked provider?
  - id: getOauth2AuthorizationUrlForLogin
    intent: Start an OAuth2 login or account link
    question: How do I get the OAuth2 authorization URL for an admin login?
  - id: loginOauth2
    intent: Complete an OAuth2 login with an authorization code
    question: How do I exchange an authorization code for an admin session?
  phrasing_ops: 3
  slug: juniper-admins-login-oauth2-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Logout Endpoints when using Login/Password authentication, with or without 2FA.
  name: Juniper Networks Admins Logout API
  phrasing_intents:
  - id: logout
    intent: Log out the current admin session
    question: How do I end my administrator session and clear the login cookies?
  phrasing_ops: 1
  slug: juniper-admins-logout-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Admin Lookup API Call is mainly used by Web UIs to know if a user must be redirected to an SSO URL for login.
  name: Juniper Networks Admins Lookup API
  phrasing_intents:
  - id: lookup
    intent: Check an admin's login method
    question: Does this administrator need SSO or a local login?
  phrasing_ops: 1
  slug: juniper-admins-lookup-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Endpoints used to trigger a password recovery and validate the token sent by email.
  name: Juniper Networks Admins Recover Password API
  phrasing_intents:
  - id: recoverPassword
    intent: Start admin password recovery
    question: How do I reset an admin's password when they've forgotten it?
  - id: verifyRecoverPassword
    intent: Verify a password recovery token
    question: How do I confirm a password recovery link from the email?
  phrasing_ops: 2
  slug: juniper-admins-recover-password-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  conformant_ops: 13
  description: API Calls to retrieve constant values that can be used in different parts of the configuration
  name: Juniper Networks Constants Definitions API
  phrasing_intents:
  - id: listApChannels
    intent: List AP radio channels for a country
    question: Which 2.4 and 5 GHz radio channels are allowed for APs in a given country?
  - id: listApLEslVersions
    intent: List ESL firmware versions per AP model
    question: Which Electronic Shelf Label firmware versions are available for my AP models?
  - id: listApLedDefinition
    intent: List AP LED status definitions
    question: What do the different AP LED colors and patterns mean?
  - id: listAppCategoryDefinitions
    intent: List application categories for traffic classification
    question: What application categories does Mist use for traffic classification?
  - id: listAppSubCategoryDefinitions
    intent: List application subcategories for traffic classification
    question: What subcategories exist under each application category?
  - id: listApplications
    intent: List applications Mist recognizes for traffic classification
    question: Which applications does Mist classify for traffic analytics?
  - id: listCountryCodes
    intent: List supported country codes
    question: Which country codes can I use for Mist configuration?
  - id: listFingerprintTypes
    intent: List client fingerprint attribute values
    question: What client fingerprint attributes can I use in NAC matching conditions?
  phrasing_ops: 17
  slug: juniper-constants-definitions-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  conformant_ops: 7
  description: API Calls to retrieve the definitions of the Mist events. These definitions are providing example of the Webhook payloads
  name: Juniper Networks Constants Events API
  phrasing_intents:
  - id: listAlarmDefinitions
    intent: List alarm type definitions
    question: What alarm types does Mist use in alarm search and templates?
  - id: listClientEventsDefinitions
    intent: List client event definitions
    question: Which client events can I search and count?
  - id: listDeviceEventsDefinitions
    intent: List device event definitions
    question: What device events can I search and count?
  - id: listMxEdgeEventsDefinitions
    intent: List Mist Edge event definitions
    question: Which Mist Edge events can I search and count?
  - id: listNacEventsDefinitions
    intent: List NAC client event definitions
    question: Which event types can I search or count for NAC clients?
  - id: listOtherDeviceEventsDefinitions
    intent: List events for third-party devices
    question: What events are defined for third-party devices Mist monitors?
  - id: listSystemEventsDefinitions
    intent: List system event definitions
    question: Which system events can I search?
  phrasing_ops: 7
  slug: juniper-constants-events-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  conformant_ops: 2
  description: API Calls to retrieve the list of Hardware Models and their features
  name: Juniper Networks Constants Models API
  phrasing_intents:
  - id: getGatewayDefaultConfig
    intent: Generate a default gateway config
    question: What default gateway configuration does Mist use for a given model?
  - id: listDeviceModels
    intent: List Mist-supported device models
    question: Which access points, switches and gateways does Mist support?
  - id: listMxEdgeModels
    intent: List Mist Edge models
    question: Which Mist Edge models are supported?
  - id: listSupportedOtherDeviceModels
    intent: List third-party device models Mist supports
    question: Which third-party devices can Mist manage?
  phrasing_ops: 4
  slug: juniper-constants-models-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: In a typical enterprise, a separate group of people, Installers, are responsible for install new devices. May it be a new installation (e.g. new stores), a replacement installation (e.g. replacing Cis
  name: Juniper Networks Installer API
  phrasing_intents:
  - id: listInstallerAlarmTemplates
    intent: List installer alarm templates
    question: What alarm templates are available to installer workflows in my organization?
  - id: listInstallerDeviceProfiles
    intent: List installer device profiles
    question: Which device profiles can installers use when provisioning recently claimed devices?
  - id: listInstallerListOfRecentlyClaimedDevices
    intent: List recently claimed devices
    question: Which devices have been recently claimed by installers in my organization?
  - id: claimInstallerDevices
    intent: Claim devices by activation code
    question: How do installers claim devices into the organization inventory using activation codes?
  - id: unassignInstallerRecentlyClaimedDevice
    intent: Unassign a claimed device
    question: How do I unassign a recently claimed device so it can be provisioned again?
  - id: provisionInstallerDevices
    intent: Provision or replace an installer-managed device
    question: How do I provision a recently claimed device into a site with a device profile?
  - id: startInstallerLocateDevice
    intent: Locate a device by blinking its LED
    question: How do I make a device blink its LED so I can find it?
  - id: stopInstallerLocateDevice
    intent: Stop a device's locate LED
    question: How do I stop a device from blinking its LED?
  phrasing_ops: 23
  slug: juniper-installer-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An MSP Admin refers to a user who has access to the Juniper Mist managed service provider (MSP) portal and is responsible for managing and administering the network operations of multiple customer org
  name: Juniper Networks MSPs Admins API
  phrasing_intents:
  - id: listMspAdmins
    intent: List administrators in an MSP hierarchy
    question: Which MSP administrators have privileges across organizations and sites?
  - id: revokeMspAdmin
    intent: Remove an admin's privileges in an MSP
    question: How do I revoke an MSP administrator's access without deleting their account?
  - id: getMspAdmin
    intent: Get one MSP administrator's privileges
    question: What privileges does a specific MSP administrator hold?
  - id: updateMspAdmin
    intent: Update an existing MSP administrator
    question: How do I change an existing MSP administrator's email or privileges?
  - id: inviteMspAdmin
    intent: Invite an administrator to an MSP
    question: How do I invite a new administrator to an MSP hierarchy?
  - id: uninviteMspAdmin
    intent: Cancel a pending admin invitation
    question: How do I cancel an admin invitation before the invitee accepts it?
  - id: updateMspAdminInvite
    intent: Change a pending admin invitation
    question: Can I change the privileges on an admin invite that hasn't been accepted yet?
  phrasing_ops: 7
  slug: juniper-msps-admins-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: MSP (Managed Service Provider) contains multiple Organizations.
  name: Juniper Networks MSPs API
  phrasing_intents:
  - id: createMsp
    intent: Create an MSP account
    question: How do I set up a managed service provider account?
  - id: deleteMsp
    intent: Delete an MSP account
    question: How do I delete an MSP account and its organization groups?
  - id: getMspDetails
    intent: Get an MSP account's details
    question: What tier and support access setting does an MSP account have?
  - id: updateMsp
    intent: Update an MSP account
    question: How do I rename an MSP account or change its logo URL?
  - id: searchMspOrgGroup
    intent: Search an MSP's organizations
    question: Which organizations belong to an MSP account?
  phrasing_ops: 5
  slug: juniper-msps-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to locate a device across all the Organizations attached to the MSP account.
  name: Juniper Networks MSPs Inventory API
  phrasing_intents:
  - id: getMspInventoryByMac
    intent: Look up an MSP-owned device by MAC
    question: Which organization and site owns a device with a given MAC address?
  phrasing_ops: 1
  slug: juniper-msps-inventory-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Licenses are a type of service or access that customers can purchase for various features or services offered by a company. Subscriptions can have different statuses, such as active, expired, exceeded
  name: Juniper Networks MSPs Licenses API
  phrasing_intents:
  - id: claimMspLicense
    intent: Claim an MSP license with an activation code
    question: How do I activate the license order I received for my MSP?
  - id: listMspLicenses
    intent: Get an MSP's license summary
    question: What license entitlement and usage does my MSP have?
  - id: moveOrDeleteMspLicenseToAnotherOrg
    intent: Move or amend an MSP license
    question: How do I move an MSP license to another organization?
  - id: listMspOrgLicenses
    intent: Get license usage stats per organization
    question: How many licenses are each organization managed by my MSP using?
  phrasing_ops: 4
  slug: juniper-msps-licenses-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Manage the Mist portal logo at the MSP level. This logo will be displayed instead of the Juniper Mist Logo for all the Organizations attached to this MSP account.
  name: Juniper Networks MSPs Logo API
  phrasing_intents:
  - id: deleteMspLogo
    intent: Remove an MSP's public logo
    question: How do I clear the logo from an advanced-tier MSP account?
  - id: postMspLogo
    intent: Upload or update an MSP's public logo
    question: How do I set the public logo for an advanced-tier MSP account?
  phrasing_ops: 2
  slug: juniper-msps-logo-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Audit Logs are records of activities initiated by users, providing a history of actions such as accessing, creating, updating, or deleting resources or components at the MSP level. These logs allow su
  name: Juniper Networks MSPs Logs API
  phrasing_intents:
  - id: listMspAuditLogs
    intent: List an MSP's audit log entries
    question: Who changed configuration settings in my MSP?
  - id: countMspAuditLogs
    intent: Count an MSP's audit log entries by field
    question: How many audit log entries did each admin create in my MSP?
  phrasing_ops: 2
  slug: juniper-msps-logs-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Marvis is an AI-driven, interactive virtual network assistant that streamlines network operations, simplifies troubleshooting, and provides an enhanced user experience. It offers real-time network vis
  name: Juniper Networks MSPs Marvis API
  phrasing_intents:
  - id: countMspsMarvisActions
    intent: Count Marvis actions for an MSP
    question: How many Marvis actions has my MSP generated?
  phrasing_ops: 1
  slug: juniper-msps-marvis-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Org Groups a way to group Organizations together based on certain criteria. They can be used for easier management and organization of multiple organizations within the MSP portal.
  name: Juniper Networks MSPs Org Groups API
  phrasing_intents:
  - id: listMspOrgGroups
    intent: List an MSP's organization groups
    question: Which organization groups exist under my MSP account?
  - id: createMspOrgGroup
    intent: Create an MSP organization group
    question: How do I group several organizations under my MSP?
  - id: deleteMspOrgGroup
    intent: Delete an MSP organization group
    question: How do I remove an organization group without deleting its member organizations?
  - id: getMspOrgGroup
    intent: Get an MSP organization group
    question: What organizations are in a particular group?
  - id: updateMspOrgGroup
    intent: Update an MSP organization group
    question: How do I rename an existing organization group?
  phrasing_ops: 5
  slug: juniper-msps-org-groups-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An organization usually represents a customer - which has inventories, licenses. An Organization can contain multiple sites. A site usually represents a deployment at the same location (a campus, an o
  name: Juniper Networks MSPs Orgs API
  phrasing_intents:
  - id: listMspOrgs
    intent: List organizations managed by an MSP
    question: Which organizations does this MSP account manage?
  - id: createMspOrg
    intent: Create an organization under an MSP
    question: How do I create a new organization under my MSP account?
  - id: manageMspOrgs
    intent: Assign or unassign organizations to an MSP
    question: How do I assign existing organizations to my MSP account?
  - id: searchMspOrgs
    intent: Search organizations under an MSP
    question: Which organizations under my MSP are on trial?
  - id: deleteMspOrg
    intent: Delete an organization managed by an MSP
    question: How do I delete an organization from my MSP account?
  - id: getMspOrg
    intent: Get one organization managed by an MSP
    question: What are the support access and session settings of a specific organization?
  - id: updateMspOrg
    intent: Update an organization managed by an MSP
    question: How do I change the session expiry of an organization I manage?
  - id: listMspOrgStats
    intent: Get organization statistics for an MSP
    question: How many devices and sites does each organization managed by my MSP have?
  phrasing_ops: 8
  slug: juniper-msps-orgs-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: SLEs, or Service-Level Expectations, are metrics used to monitor and report on the user experience of a Wireless, Wired or Wan network. They are generated through data science and machine learning alg
  name: Juniper Networks MSPs SLEs API
  phrasing_intents:
  - id: getMspSle
    intent: Get MSP-level SLE insight metrics
    question: What is the average SLE for an MSP over the last week?
  phrasing_ops: 1
  slug: juniper-msps-sles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: MSP SSO, or Single Sign-On, is a method of authentication that allows users to securely log in to multiple applications and websites with a single set of login credentials. It involves integrating the
  name: Juniper Networks MSPs SSO API
  phrasing_intents:
  - id: listMspSsos
    intent: List an MSP's SSO identity provider configs
    question: Which SSO identity providers are configured for my MSP?
  - id: createMspSso
    intent: Create an MSP SSO identity provider config
    question: How do I add a new SSO identity provider for my MSP admins?
  - id: deleteMspSso
    intent: Delete an MSP SSO identity provider config
    question: How do I stop an identity provider from being used for admin login?
  - id: getMspSso
    intent: Get an MSP SSO identity provider config
    question: What are the IdP URLs and certificates of one of my SSO configs?
  - id: updateMspSso
    intent: Update an MSP SSO identity provider config
    question: How do I change the IdP single sign-on URL on an existing SSO config?
  - id: deleteMspSsoAdmins
    intent: Remove SSO-linked admin accounts by email
    question: How do I unlink specific admin accounts from an SSO config?
  - id: listMspSsoLatestFailures
    intent: List recent SSO login failures
    question: Why are some admins failing to log in through SSO?
  - id: getMspSamlMetadata
    intent: Get SSO SAML service provider metadata as JSON
    question: Where do I get the SAML service provider metadata for an SSO config as JSON?
  phrasing_ops: 9
  slug: juniper-msps-sso-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: MSP SSO roles refer to the different functions assigned to users within a Single Sign-On (SSO) system. These roles determine the tasks and actions that users can perform within the SSO system. There a
  name: Juniper Networks MSPs SSO Roles API
  phrasing_intents:
  - id: listMspSsoRoles
    intent: List an MSP's SSO role mappings
    question: Which SSO role definitions map identity-provider roles to MSP privileges for my MSP?
  - id: createMspSsoRole
    intent: Create an MSP SSO role
    question: How do I map an identity provider role to MSP privileges for my managed service provider?
  - id: deleteMspSsoRole
    intent: Delete an MSP SSO role
    question: How do I stop an SSO role from granting MSP privileges?
  - id: updateMspSsoRole
    intent: Update an MSP SSO role
    question: Can I change the privileges granted by an existing SSO role?
  phrasing_ops: 4
  slug: juniper-msps-sso-roles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Support tickets are a means for users to seek assistance and resolve issues they encounter with a product or service. They allow users to communicate their problems or questions to the Juniper Mist su
  name: Juniper Networks MSPs Tickets API
  phrasing_intents:
  - id: listMspTickets
    intent: List an MSP's support tickets
    question: How do I see all support tickets for an MSP?
  - id: countMspTickets
    intent: Count an MSP's support tickets
    question: How many support tickets does an MSP have?
  phrasing_ops: 2
  slug: juniper-msps-tickets-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'An org admin, or organization administrator, is a user with administrative privileges within a specific organization. They have the authority to manage and oversee the operations and settings of that '
  name: Juniper Networks Orgs Admins API
  phrasing_intents:
  - id: listOrgAdmins
    intent: List admins with privileges in an organization
    question: Which users have admin privileges across my organization, sites and site groups?
  - id: revokeOrgAdmin
    intent: Remove an admin's privileges without deleting their account
    question: How do I take away an administrator's privileges but keep their account?
  - id: updateOrgAdmin
    intent: Update an existing admin's privileges or identity
    question: How do I change the privileges assigned to an admin I already added?
  - id: inviteOrgAdmin
    intent: Invite a new administrator to an organization
    question: How do I invite a new administrator to my organization?
  - id: uninviteOrgAdmin
    intent: Cancel a pending admin invite
    question: How do I cancel an admin invite that hasn't been accepted?
  - id: updateOrgAdminInvite
    intent: Update a pending admin invite
    question: Can I change the email or privileges on an admin invite that hasn't been accepted yet?
  phrasing_ops: 6
  slug: juniper-orgs-admins-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The "Advanced Anti-Malware" feature in Sky ATP is a comprehensive security solution that leverages multiple techniques to detect and prevent malware attacks. Here are the key components of this featur
  name: Juniper Networks Orgs Advanced Anti Malware Profiles API
  phrasing_intents:
  - id: listOrgAAMWProfiles
    intent: List organization anti-malware profiles
    question: Which organization-level Advanced Anti Malware profiles exist for my Mist organization?
  - id: createOrgAAMWProfile
    intent: Create an organization anti-malware profile
    question: How do I create an organization-level Advanced Anti Malware profile with a verdict threshold?
  - id: deleteOrgAAMWProfile
    intent: Delete an organization anti-malware profile
    question: How do I delete an Advanced Anti Malware profile from my organization?
  - id: getOrgAAMWProfile
    intent: Get an organization anti-malware profile
    question: What verdict threshold and actions does a specific organization Sky ATP profile use?
  - id: updateOrgAAMWProfile
    intent: Update an organization anti-malware profile
    question: How do I raise the verdict threshold on an existing organization Sky ATP profile?
  phrasing_ops: 5
  slug: juniper-orgs-advanced-anti-malware-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An Alarm Template is a set of Alarm Rules that could be applied to one or more sites (while each site can only pick one Alarm Template), or to the whole org. Once created, the Alarm template must be a
  name: Juniper Networks Orgs Alarm Templates API
  phrasing_intents:
  - id: listOrgAlarmTemplates
    intent: List an organization's alarm templates
    question: Which alarm templates are defined for my organization?
  - id: createOrgAlarmTemplate
    intent: Create an organization alarm template
    question: How do I define default delivery settings and per-alarm rules for my organization?
  - id: unsuppressOrgSuppressedAlarms
    intent: Remove alarm suppression entries
    question: How do I lift alarm suppression across the organization?
  - id: listOrgSuppressedAlarms
    intent: List alarm suppression entries
    question: Which alarms are currently suppressed across my organization?
  - id: suppressOrgAlarm
    intent: Suppress alarms for the organization
    question: How do I silence alarms during planned maintenance?
  - id: deleteOrgAlarmTemplate
    intent: Delete an organization alarm template
    question: How do I delete an alarm template I no longer use?
  - id: getOrgAlarmTemplate
    intent: Get one organization alarm template
    question: What delivery settings and per-alarm rules does a specific template have?
  - id: updateOrgAlarmTemplate
    intent: Update an organization alarm template
    question: How do I change the default delivery settings of an existing alarm template?
  phrasing_ops: 8
  slug: juniper-orgs-alarm-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Alarms are triggered based on certain events. Alarms could be configured using an Alarm Template.
  name: Juniper Networks Orgs Alarms API
  phrasing_intents:
  - id: ackOrgMultipleAlarms
    intent: Acknowledge several alarms in an org
    question: How do I acknowledge a batch of alarms in my Mist organization?
  - id: ackOrgAllAlarms
    intent: Acknowledge every alarm in an org
    question: How do I acknowledge all alarms across my organization at once?
  - id: countOrgAlarms
    intent: Count alarms in an org
    question: How many alarms does my organization have?
  - id: searchOrgAlarms
    intent: Search alarms across an org
    question: How do I find all critical alarms in one site?
  - id: unackOrgMultipleAlarms
    intent: Unacknowledge several alarms in an org
    question: How do I clear the acknowledgement on a batch of alarms?
  - id: unackOrgAllAlarms
    intent: Unacknowledge every alarm in an org
    question: How do I clear the acknowledgement on all alarms in my organization?
  - id: ackOrgAlarm
    intent: Acknowledge an organization alarm
    question: How do I acknowledge an alarm in my Mist organization?
  - id: unsubscribeOrgAlarmsReports
    intent: Unsubscribe from org alarm reports
    question: How do I stop receiving organization alarm reports?
  phrasing_ops: 9
  slug: juniper-orgs-alarms-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'Antivirus profiles are used to define the content to scan for any malware and the action to be taken when malware is detected. These profiles can be assigned to Content Security policies to scan Web, '
  name: Juniper Networks Orgs Antivirus Profiles API
  phrasing_intents:
  - id: listOrgAntivirusProfiles
    intent: List antivirus scanning profiles for an org
    question: Which antivirus profiles are configured for my organization?
  - id: createOrgAntivirusProfile
    intent: Create an antivirus scanning profile for an org
    question: How do I set up antivirus scanning for my organization?
  - id: deleteOrgAntivirusProfile
    intent: Delete an antivirus profile for an org
    question: How do I remove an antivirus profile from my organization?
  - id: getOrgAntivirusProfile
    intent: Get one antivirus profile for an org
    question: What protocols and file size limits does a specific org antivirus profile use?
  - id: updateOrgAntivirusProfile
    intent: Update an antivirus profile for an org
    question: Can I change the fallback action on an existing org antivirus profile?
  phrasing_ops: 5
  slug: juniper-orgs-antivirus-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: AP Templates are defining Wi-Fi and AP settings that can be assigned to Access Points based on different types of rules. AP Templates must be assigned to one or multiple sites to be used.
  name: Juniper Networks Orgs AP Templates API
  phrasing_intents:
  - id: listOrgAptemplates
    intent: List organization AP templates
    question: Which AP templates define Wi-Fi and mesh settings for my organization's sites?
  - id: createOrgAptemplate
    intent: Create an organization AP template
    question: How do I create an organization-wide template that sets Wi-Fi and mesh settings for all sites?
  - id: deleteOrgAptemplate
    intent: Delete an organization AP template
    question: How do I delete an organization AP template I no longer assign to sites?
  - id: getOrgAptemplate
    intent: Get an organization AP template
    question: What Wi-Fi and mesh settings does a specific organization AP template use?
  - id: updateOrgAptemplate
    intent: Update an organization AP template
    question: How do I change the Wi-Fi settings on an organization AP template?
  phrasing_ops: 5
  slug: juniper-orgs-ap-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An organization usually represents a customer - which has inventories, licenses. An Organization can contain multiple sites. A site usually represents a deployment at the same location (a campus, an o
  name: Juniper Networks Orgs API
  phrasing_intents:
  - id: createOrg
    intent: Create a Mist organization
    question: How do I create a new Mist organization with a default alarm template?
  - id: deleteOrg
    intent: Delete an organization
    question: How do I delete an organization and its organization-level resources?
  - id: getOrg
    intent: Get an organization's details
    question: What MSP owns a given organization?
  - id: updateOrg
    intent: Update an organization's settings
    question: How do I change the default alarm template for an organization?
  - id: cloneOrg
    intent: Clone an organization
    question: How do I copy an organization's settings and templates?
  phrasing_ops: 5
  slug: juniper-orgs-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Org API token is a unique identifier used by an application to authenticate and access a service's API. These tokens are used to authenticate requests made to the API server and ensure secure access t
  name: Juniper Networks Orgs API Tokens API
  phrasing_intents:
  - id: listOrgApiTokens
    intent: List an organization's API tokens
    question: Which API tokens exist in my organization?
  - id: createOrgApiToken
    intent: Create an organization API token
    question: How do I create an API token for my organization with scoped privileges?
  - id: deleteOrgApiToken
    intent: Delete an organization API token
    question: How do I revoke an organization API token?
  - id: getOrgApiToken
    intent: Get an organization API token
    question: Can I look up one org API token by its ID?
  - id: updateOrgApiToken
    intent: Update an organization API token
    question: Can I rename an existing organization API token?
  phrasing_ops: 5
  slug: juniper-orgs-api-tokens-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An Asset Filter is a feature that allows users to define specific criteria or conditions to filter and display only certain assets based on their attributes or properties. This requires the Asset Visi
  name: Juniper Networks Orgs Asset Filters API
  phrasing_intents:
  - id: listOrgAssetFilters
    intent: List BLE asset filters for an org
    question: Which BLE asset filters are configured for my organization?
  - id: createOrgAssetFilter
    intent: Create an org-level BLE asset filter
    question: How do I filter BLE assets by iBeacon UUID for my whole organization?
  - id: deleteOrgAssetFilter
    intent: Delete an org-level BLE asset filter
    question: How do I remove an org-level BLE asset filter?
  - id: getOrgAssetFilter
    intent: Get one org-level BLE asset filter
    question: What matching criteria does a specific org-level BLE asset filter use?
  - id: updateOrgAssetFilter
    intent: Update an org-level BLE asset filter
    question: Can I change the RSSI threshold on an existing org-level BLE asset filter?
  phrasing_ops: 5
  slug: juniper-orgs-asset-filters-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An Asset refers to any equipment or item that is being tracked and monitored using Bluetooth Low Energy (BLE) beacon tags. This requires the Asset Visibility subscription.
  name: Juniper Networks Orgs Assets API
  phrasing_intents:
  - id: listOrgAssets
    intent: List BLE assets in an organization
    question: Which BLE assets are registered in my organization?
  - id: createOrgAsset
    intent: Create a BLE asset record
    question: How do I register a new BLE asset with a MAC address?
  - id: importOrgAssets
    intent: Import BLE assets from a file
    question: Can I bulk import BLE assets from a CSV file?
  - id: deleteOrgAsset
    intent: Delete a BLE asset
    question: How do I remove a BLE asset from my organization?
  - id: getOrgAsset
    intent: Get a BLE asset record
    question: What MAC address and metadata does a specific BLE asset have?
  - id: updateOrgAsset
    intent: Update a BLE asset record
    question: How do I change the MAC address of an existing BLE asset?
  phrasing_ops: 6
  slug: juniper-orgs-assets-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to manage Organization Certificates. The certificates can be used bu Access Assurance, during the SSO/SAML Authentication, ...
  name: Juniper Networks Orgs Cert API
  phrasing_intents:
  - id: listOrgCertificates
    intent: List an organization's CA certificates
    question: What is my organization's current CA certificate?
  - id: rotateOrgCertificate
    intent: Replace the CA certificate with the pending one
    question: How do I activate the pending auto-renewed certificate?
  - id: clearOrgCertificates
    intent: Clear and regenerate an organization's certificates
    question: Can I clear all existing organization certificates and regenerate them?
  - id: truncateOrgCrlFile
    intent: Truncate an organization's CRL
    question: How do I shrink a growing CRL?
  - id: getOrgSslProxyCert
    intent: Get an organization's SSL proxy certificate
    question: Where do I get the SSL proxy certificate for SSL inspection?
  phrasing_ops: 5
  slug: juniper-orgs-cert-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Marvis Invites can be generated for (and belongs to) an Org. They can be generated by an Admin of an Org and can be revoked at anytime. Marvis Clients are devices that have the Marvis Android Client i
  name: Juniper Networks Orgs Clients - Marvis API
  phrasing_intents:
  - id: getOrgMarvisClientInsights
    intent: Get Marvis Client time-series metrics
    question: How has a Marvis Client performed over a time range?
  - id: countOrgMarvisClientEvents
    intent: Count Marvis client events by field
    question: How many Marvis client roam events happened on a given channel?
  - id: searchOrgMarvisClientEvents
    intent: Search Marvis Client events
    question: Which Marvis Client roamed from one BSSID to another?
  - id: deleteOrgMarvisClient
    intent: Delete Marvis Client
    question: Can I remove a Marvis Client from my organization?
  phrasing_ops: 4
  slug: juniper-orgs-clients-marvis-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: NAC Clients are devices connected to the network and authenticated by Juniper Mist Access Assurance.
  name: Juniper Networks Orgs Clients - NAC API
  phrasing_intents:
  - id: countOrgNacClients
    intent: Count NAC clients in an organization
    question: How many NAC clients are connected to my Mist network?
  - id: countOrgNacClientEvents
    intent: Count NAC client events in an organization
    question: How many NAC authentication events happened in my organization?
  - id: searchOrgNacClientEvents
    intent: Search NAC client authentication events
    question: Which NAC clients failed authentication recently?
  - id: searchOrgNacClients
    intent: Search NAC clients in an organization
    question: Which NAC clients are connected to a particular access point?
  - id: sendOrgNacClientCoA
    intent: Send a change-of-authorization to a NAC client
    question: How do I kick a NAC client off the network?
  phrasing_ops: 5
  slug: juniper-orgs-clients-nac-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: SDK Clients are devices that have installed an application using the Mist Software Development Kit (SDK). These clients can provide specific data and information that is not available without the inst
  name: Juniper Networks Orgs Clients - SDK API
  phrasing_intents:
  - id: updateSdkClient
    intent: Rename an SDK client
    question: Can I change the display name of an SDK client?
  phrasing_ops: 1
  slug: juniper-orgs-clients-sdk-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: WAN Clients are devices connected to a Juniper SRX or SSX gateway monitor or managed by Mist
  name: Juniper Networks Orgs Clients - Wan API
  phrasing_intents:
  - id: countOrgWanClientEvents
    intent: Count WAN client events by attribute
    question: How many WAN client events happened in my organization over a time range?
  - id: countOrgWanClients
    intent: Count WAN clients by attribute
    question: How many WAN clients does my organization have?
  - id: searchOrgWanClientEvents
    intent: Search WAN client events
    question: Which WAN client events happened on a particular device?
  - id: searchOrgWanClients
    intent: Search WAN clients
    question: Which WAN clients are connected to my organization's network?
  phrasing_ops: 4
  slug: juniper-orgs-clients-wan-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Wired Clients are Wired devices connected to a Juniper switch monitored or managed by Mist.
  name: Juniper Networks Orgs Clients - Wired API
  phrasing_intents:
  - id: countOrgWiredClients
    intent: Count wired clients by attribute
    question: How many wired clients are connected to my switches right now?
  - id: searchOrgWiredClients
    intent: Search wired clients
    question: Which wired clients are connected to my switches?
  phrasing_ops: 2
  slug: juniper-orgs-clients-wired-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Wireless Clients are Wi-Fi devices connected to a Juniper Mist Access Point.
  name: Juniper Networks Orgs Clients - Wireless API
  phrasing_intents:
  - id: countOrgWirelessClients
    intent: Count wireless clients in an organization
    question: How many wireless clients are connected across my organization?
  - id: countOrgWirelessClientEvents
    intent: Count wireless client events
    question: How many wireless client association or disassociation events happened?
  - id: searchOrgWirelessClientEvents
    intent: Search wireless client events
    question: Which client association events happened on a specific AP?
  - id: searchOrgWirelessClients
    intent: Search wireless clients
    question: Which wireless clients are connected to a particular AP?
  - id: countOrgWirelessClientsSessions
    intent: Count wireless client sessions
    question: How many wireless client sessions were recorded in my organization?
  - id: searchOrgWirelessClientSessions
    intent: Search wireless client sessions
    question: Which client sessions used a particular PSK?
  phrasing_ops: 6
  slug: juniper-orgs-clients-wireless-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: CRLs, or Certificate Revocation Lists, are time-stamped lists that identify digital certificates that have been invalidated before their expiration date. They include information about the reasons for
  name: Juniper Networks Orgs CRL API
  phrasing_intents:
  - id: getOrgCrlFile
    intent: Download an organization's CRL file
    question: How do I download the certificate revocation list for my Mist organization?
  phrasing_ops: 1
  slug: juniper-orgs-crl-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'While Templates / RF Templates / Network Templates / Gateway Templates provides powerful ways to control how a Device\''s configuration is derived for a Site. There are cases where you\''d like another '
  name: Juniper Networks Orgs Device Profiles API
  phrasing_intents:
  - id: listOrgDeviceProfiles
    intent: List org-level device profiles
    question: Which reusable AP, switch or gateway profiles exist in my organization?
  - id: createOrgDeviceProfile
    intent: Create an org-level device profile
    question: How do I create a reusable profile for my access points?
  - id: deleteOrgDeviceProfile
    intent: Delete an org-level device profile
    question: How do I remove a reusable device profile from my organization?
  - id: getOrgDeviceProfile
    intent: Get an org-level device profile
    question: What configuration is stored in a specific device profile?
  - id: updateOrgDeviceProfile
    intent: Update an org-level device profile
    question: How do I change the configuration in an existing device profile?
  - id: assignOrgDeviceProfile
    intent: Assign a device profile to devices
    question: How do I push a device profile to a set of access points by MAC address?
  - id: unassignOrgDeviceProfile
    intent: Unassign a device profile from devices
    question: How do I stop a device profile from being pushed to certain access points?
  phrasing_ops: 7
  slug: juniper-orgs-device-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls specific to AOS-CX (Aruba Operating System - CX) devices
  name: Juniper Networks Orgs Devices - AOSCX API
  phrasing_intents:
  - id: getOrgAoscxRegisterCmd
    intent: Generate a TPM registration challenge for AOSCX devices
    question: How do I register an existing AOSCX device with TPM-based brownfield registration?
  phrasing_ops: 1
  slug: juniper-orgs-devices-aoscx-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Devices are any Network device managed or monitored by Juniper Mist. It can be * Wireless Access Points * Juniper Switch (EX, QFX) * Juniper WAN Gateway (SRX, SSR) * Mist Edges * Other or 3rd party de
  name: Juniper Networks Orgs Devices API
  phrasing_intents:
  - id: listOrgDevices
    intent: List devices in an organization
    question: Which APs, switches and gateways does Mist manage in my organization?
  - id: countOrgDevices
    intent: Count devices in an organization
    question: How many devices does Mist manage in my organization?
  - id: countOrgDeviceEvents
    intent: Count device events across an organization
    question: How many device events happened across my organization in a time range?
  - id: searchOrgDeviceEvents
    intent: Search device events across the org
    question: How do I find all device events for a given MAC address in the whole organization?
  - id: countOrgDeviceLastConfigs
    intent: Count device config history records in an org
    question: How many device config history records exist in my organization?
  - id: searchOrgDeviceLastConfigs
    intent: Search device config history records in an org
    question: Which devices last had a configuration change in my organization?
  - id: listOrgApsMacs
    intent: List BSSID radio MACs for APs
    question: Which BSSID radio MACs can I use to locate clients on my APs?
  - id: searchOrgDevices
    intent: Search organization devices
    question: Which APs are running on a specific channel or power level in my organization?
  phrasing_ops: 10
  slug: juniper-orgs-devices-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls specific to EdgeConnect devices
  name: Juniper Networks Orgs Devices - EdgeConnect API
  phrasing_intents:
  - id: getOrgEdgeconnectRegisterCmd
    intent: Get an EdgeConnect adoption code
    question: How do I get a registration code to adopt an EdgeConnect device?
  phrasing_ops: 1
  slug: juniper-orgs-devices-edgeconnect-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Call for 3rd party devices
  name: Juniper Networks Orgs Devices - Others API
  phrasing_intents:
  - id: listOrgOtherDevices
    intent: List third-party devices tracked outside the inventory
    question: Which third-party devices has Mist discovered across my organization?
  - id: updateOrgOtherDevices
    intent: Assign or unassign other devices to a site
    question: How do I assign third-party devices to a site by MAC address?
  - id: countOrgOtherDeviceEvents
    intent: Count third-party device events
    question: How many third-party device events happened in my organization last week?
  - id: searchOrgOtherDeviceEvents
    intent: Search third-party device events
    question: Which third-party devices were seen on a particular site?
  - id: deleteOrgOtherDevice
    intent: Delete a third-party device record
    question: How do I remove a third-party device record from the organization?
  - id: getOrgOtherDevice
    intent: Get a third-party device record
    question: What vendor, model and site is a third-party device assigned to?
  - id: updateOrgOtherDevice
    intent: Manually set a third-party device's site
    question: How do I manually assign an other device to a site when automatic detection fails?
  - id: rebootOrgOtherDevice
    intent: Reboot a third-party device
    question: How do I reboot a third-party device that Mist discovered?
  phrasing_ops: 8
  slug: juniper-orgs-devices-others-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls specific to SSR devices
  name: Juniper Networks Orgs Devices - SSR API
  phrasing_intents:
  - id: getOrg128TRegistrationCommands
    intent: Get registration commands for 128T routers
    question: How do I register 128T routers into Mist?
  - id: exportOrgSsrIdTokens
    intent: Export SSR ID tokens for MAC addresses
    question: How do I get SSR ID tokens for routers to import into Conductor?
  - id: getOrgSsrRegistrationCommands
    intent: Get SSR registration commands for routers
    question: What registration token and Conductor commands do SSR routers need?
  phrasing_ops: 3
  slug: juniper-orgs-devices-ssr-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Orgs Events are all the system level changes at the org level
  name: Juniper Networks Orgs Events API
  phrasing_intents:
  - id: searchOrgEvents
    intent: Search an organization's events
    question: What failed when Mist tried to sync with CradlePoint?
  - id: countOrgSystemEvents
    intent: Count an organization's system events
    question: How many system events has my organization had?
  - id: searchOrgSystemEvents
    intent: Search an organization's system events
    question: What system events happened in my organization?
  phrasing_ops: 3
  slug: juniper-orgs-events-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: EVPN allows an alternative but more efficient LAN architecture utilizing VxLAN / MP-BGP - separating control plane (MAC / IP Learning) from forwarding plane. In our implementation, following the steps
  name: Juniper Networks Orgs EVPN Topologies API
  phrasing_intents:
  - id: listOrgEvpnTopologies
    intent: List EVPN topologies in an organization
    question: Which EVPN topologies exist in my organization?
  - id: createOrgEvpnTopology
    intent: Create an EVPN topology
    question: How do I build a CLOS or collapsed-core EVPN topology?
  - id: deleteOrgEvpnTopology
    intent: Delete an EVPN topology
    question: How do I remove an EVPN topology from my organization?
  - id: getOrgEvpnTopology
    intent: Get an EVPN topology's switches and links
    question: What switch roles and links make up a given EVPN topology?
  - id: updateOrgEvpnTopology
    intent: Update an EVPN topology
    question: How do I change the switches or links in an existing EVPN topology?
  phrasing_ops: 5
  slug: juniper-orgs-evpn-topologies-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Gateway Template is applied to a site for gateway(s) in a site. When Templates are not used, Site Setting holds settings for multiple device types and they can differ to set device_type specific confi
  name: Juniper Networks Orgs Gateway Templates API
  phrasing_intents:
  - id: listOrgGatewayTemplates
    intent: List gateway templates for an organization
    question: Which WAN gateway templates are available for my organization?
  - id: createOrgGatewayTemplate
    intent: Create a reusable gateway template
    question: How do I create a template of WAN gateway networks, ports and routing for my sites?
  - id: deleteOrgGatewayTemplate
    intent: Delete a gateway template
    question: How do I remove a reusable gateway template from my organization?
  - id: getOrgGatewayTemplate
    intent: Get a gateway template's configuration
    question: What networks, ports and routing does a specific gateway template contain?
  - id: updateOrgGatewayTemplate
    intent: Update a gateway template's configuration
    question: How do I change the BGP or routing policies in an existing gateway template?
  phrasing_ops: 5
  slug: juniper-orgs-gateway-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Guests are users who are accessing the wi-fi network as a temporary or non-permanent visitor.
  name: Juniper Networks Orgs Guests API
  phrasing_intents:
  - id: listOrgGuestAuthorizations
    intent: List guest authorizations in an organization
    question: Which guests have been authorized on my organization's WLANs?
  - id: countOrgGuestAuthorizations
    intent: Count guest authorizations in an organization
    question: How many guest authorizations exist in my organization?
  - id: searchOrgGuestAuthorization
    intent: Search guest authorizations
    question: Which guests were authorized on a particular WLAN within a time range?
  - id: deleteOrgGuestAuthorization
    intent: Delete a guest authorization
    question: How do I revoke a guest's WLAN authorization by MAC address?
  - id: getOrgGuestAuthorization
    intent: Get one guest authorization
    question: What are the details of a single guest authorization by MAC address?
  - id: updateOrgGuestAuthorization
    intent: Update a guest authorization
    question: How do I extend a guest's WLAN authorization for more minutes?
  phrasing_ops: 6
  slug: juniper-orgs-guests-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An IDP profile is a set of predefined rules and actions that determine how the Intrusion Detection and Prevention (IDP) system handles network traffic. It allows you to selectively enforce attack dete
  name: Juniper Networks Orgs IDP Profiles API
  phrasing_intents:
  - id: listOrgIdpProfiles
    intent: List an organization's IDP profiles
    question: Which Intrusion Detection and Prevention profiles exist for my organization?
  - id: createOrgIdpProfile
    intent: Create an organization IDP profile
    question: How do I create a new Intrusion Detection and Prevention profile for my organization?
  - id: deleteOrgIdpProfile
    intent: Delete an organization IDP profile
    question: How do I delete an Intrusion Detection and Prevention profile from my organization?
  - id: getOrgIdpProfile
    intent: Get an organization IDP profile
    question: What base profile and signature overwrites does a specific IDP profile have?
  - id: updateOrgIdpProfile
    intent: Update an organization IDP profile
    question: Can I change the base profile or signature overwrites of an existing IDP profile?
  phrasing_ops: 5
  slug: juniper-orgs-idp-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The integration between Mist and Cradlepoint allows users to utilize Cradlepoint 5G cellular adapters with Juniper's wired, wireless, and SD-WAN solutions driven by Mist AI. With this integration, use
  name: Juniper Networks Orgs Integration Cradlepoint API
  phrasing_intents:
  - id: deleteOrgCradlepointConnection
    intent: Remove the Cradlepoint integration
    question: How do I disconnect Mist from Cradlepoint?
  - id: testOrgCradlepointConnection
    intent: Test the Cradlepoint integration
    question: Is my Cradlepoint integration active or inactive?
  - id: setupOrgCradlepointConnectionToMist
    intent: Set up the Cradlepoint integration
    question: How do I connect Mist to Cradlepoint for the first time?
  - id: updateOrgCradlepointConnectionToMist
    intent: Update Cradlepoint credentials and settings
    question: How do I rotate the Cradlepoint API key Mist uses?
  - id: syncOrgCradlepointRouters
    intent: Sync Cradlepoint routers with Mist
    question: How do I force Mist to sync its routers with Cradlepoint?
  phrasing_ops: 5
  slug: juniper-orgs-integration-cradlepoint-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'JSE stands for Juniper Secure Edge and it is a feature within the Mist UI that allows customers to configure Secure Cloud Connectors. With JSE, users can establish a tunnel via IPSec protocol and use '
  name: Juniper Networks Orgs Integration JSE API
  phrasing_intents:
  - id: getOrgJseInfo
    intent: List JSE organizations for the account
    question: Which JSE organizations are configured on my account?
  - id: deleteOrgJseIntegration
    intent: Remove the JSE integration
    question: Can I disconnect the JSE integration from my account?
  - id: getOrgJseIntegration
    intent: Get the JSE integration setup
    question: What cloud hostname and JSE organization names does the JSE integration use?
  - id: setupOrgJseIntegration
    intent: Configure the JSE integration
    question: How do I connect my account to JSE?
  phrasing_ops: 4
  slug: juniper-orgs-integration-jse-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Juniper Integration can be used to synchronize Juniper Support Insights (JSI) information.
  name: Juniper Networks Orgs Integration Juniper API
  phrasing_intents:
  - id: linkOrgToJuniperJuniperAccount
    intent: Link a Juniper account to an org
    question: How do I connect a Juniper customer account to my organization?
  - id: unlinkOrgFromJuniperCustomerId
    intent: Unlink a Juniper account from an org
    question: How do I disconnect a Juniper customer account from my organization?
  phrasing_ops: 2
  slug: juniper-orgs-integration-juniper-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Sky Advanced Threat Prevention (Sky ATP) is a cloud-based security designed to detect and mitigate advanced threats in real-time, ensuring the security and integrity of your network. The integration o
  name: Juniper Networks Orgs Integration SkyATP API
  phrasing_intents:
  - id: udpateOrgAtpAllowedList
    intent: Update the Sky ATP allowlist
    question: How do I add domains and IPs to my organization's Sky ATP allowlist?
  - id: udpateOrgAtpBlockedList
    intent: Update the Sky ATP blocklist
    question: How do I block domains and IPs from my organization's Sky ATP feed?
  - id: deleteOrgSkyAtpIntegration
    intent: Remove the Sky ATP integration
    question: How do I unlink Sky ATP from my organization?
  - id: getOrgSkyAtpIntegration
    intent: Get the Sky ATP integration setup
    question: What realm is my organization linked to for Sky ATP?
  - id: setupOrgAtpIntegration
    intent: Link or create a Sky ATP realm
    question: How do I link my Mist organization to a Sky ATP realm?
  - id: udpateOrgAtpIntegration
    intent: Update the Sky ATP SecIntel feed
    question: How do I change which threat feeds are enabled for Sky ATP SecIntel?
  phrasing_ops: 6
  slug: juniper-orgs-integration-skyatp-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'In Zscaler UI: 1. add Partner Integration at https://admin.zscalerbeta.net/#administration/partner-integration 2. Add Partner Administrator Role at https://admin.zscalerbeta.net/#administration/role-m'
  name: Juniper Networks Orgs Integration Zscaler API
  phrasing_intents:
  - id: deleteOrgZscalerIntegration
    intent: Remove the Zscaler integration
    question: How do I disconnect Zscaler from my organization?
  - id: getOrgZscalerIntegration
    intent: Get the Zscaler integration setup
    question: What Zscaler cloud name and partner key are configured for my organization?
  - id: setupOrgZscalerIntegration
    intent: Set up the Zscaler integration
    question: How do I connect Zscaler Internet Access to my Mist organization?
  phrasing_ops: 3
  slug: juniper-orgs-integration-zscaler-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Org Inventory allows administrators to view and manage all devices registered (claimed) to the Organization.
  name: Juniper Networks Orgs Inventory API
  phrasing_intents:
  - id: getOrgInventory
    intent: List devices in an organization's inventory
    question: Which devices are in my organization's inventory?
  - id: addOrgInventory
    intent: Claim devices into the organization inventory
    question: How do I claim devices into my organization using order activation codes?
  - id: updateOrgInventoryAssignment
    intent: Assign, unassign or delete devices from inventory
    question: How do I assign several MAC addresses to a site in one call?
  - id: countOrgInventory
    intent: Count inventory devices by type, site or status
    question: How many devices are in my organization's inventory?
  - id: createOrgGatewayHaCluster
    intent: Create a gateway high availability cluster
    question: How do I turn two unassigned gateways into a high availability cluster?
  - id: deleteOrgGatewayHaCluster
    intent: Delete a gateway high availability cluster
    question: What happens to the gateways in an HA cluster when I delete it?
  - id: reevaluateOrgAutoAssignment
    intent: Re-run auto-assignment rules for devices
    question: How do I force the auto-assignment rules to re-run on devices eligible for automatic site assignment?
  - id: replaceOrgDevices
    intent: Replace a device in inventory with a new one
    question: How do I replace a failed access point with a new one and copy its configuration?
  phrasing_ops: 9
  slug: juniper-orgs-inventory-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Juniper Support Insight is a free service provided to all Mist customers. You can adopt your devices via a few lines CLI commands. Allowing you to * get some basic information about the adopted device
  name: Juniper Networks Orgs JSI API
  phrasing_intents:
  - id: listOrgJsiDevices
    intent: List devices connected to JSI
    question: Which devices in my organization are connected to Juniper Support Insights?
  - id: adoptOrgJsiDevice
    intent: Get the JSI onboarding SSH command
    question: How do I onboard Junos devices to Juniper Support Insights?
  - id: createOrgJsiDeviceShellSession
    intent: Open a shell session on a JSI device
    question: Can I open a shell session on a device already connected to JSI?
  - id: listOrgJsiPastPurchases
    intent: List devices bought under the org
    question: What devices has my organization purchased, according to JSI?
  - id: countOrgJsiAssetsAndContracts
    intent: Count JSI-purchased devices
    question: How many devices has my organization purchased, grouped by account?
  - id: searchOrgJsiAssetsAndContracts
    intent: Search JSI-purchased devices
    question: Which devices in my org have a contract ending before a certain date?
  - id: countOrgJsiPbn
    intent: Count PBN advisories for JSI devices
    question: How many Problem Bug Notification advisories affect my onboarded devices?
  - id: searchOrgJsiPbn
    intent: Search PBN advisories
    question: Which PBN advisories affect a particular software version?
  phrasing_ops: 10
  slug: juniper-orgs-jsi-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Licenses are a type of service or access that customers can purchase for various features or services offered by a company. Subscriptions can have different statuses, such as active, expired, exceeded
  name: Juniper Networks Orgs Licenses API
  phrasing_intents:
  - id: claimOrgLicense
    intent: Claim licenses or devices from an activation code
    question: How do I redeem an activation code to claim licenses for my organization?
  - id: GetOrgLicenseAsyncClaimStatus
    intent: Check an org's async license claim status
    question: Has my organization's asynchronous license claim finished processing?
  - id: listOrgAsyncClaims
    intent: List an org's async inventory claim jobs
    question: Which inventory devices has my organization claimed asynchronously?
  - id: createOrgAsyncClaim
    intent: Schedule an async claim of inventory devices
    question: How do I queue a background claim of inventory devices?
  - id: getOrgAsyncClaimStatus
    intent: Check one async inventory claim job
    question: Has a specific async inventory claim job finished?
  - id: getOrgLicensesSummary
    intent: Get an org's license summary
    question: How many licenses does my organization have, and how many are used?
  - id: moveOrDeleteOrgLicenseToAnotherOrg
    intent: Move or delete licenses between organizations
    question: How do I move licenses from one organization to another?
  - id: getOrgLicensesBySite
    intent: Show license usage per site
    question: How many licenses does each site in my organization need?
  phrasing_ops: 8
  slug: juniper-orgs-licenses-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Linked Application are Third party applications linked to the Mist Organization. This is usually using OAuth2.0 or API integrations for a Cloud-to-Cloud Communication.
  name: Juniper Networks Orgs Linked Applications API
  phrasing_intents:
  - id: getOrgOauthAppLinkedStatus
    intent: Get the link status of an OAuth app
    question: Is my organization's Zoom or Teams app already linked?
  - id: addOrgOauthAppAccounts
    intent: Link an OAuth app account
    question: How do I link a Zoom or Teams account to my organization?
  - id: deleteOrgOauthAppAuthorization
    intent: Unlink an OAuth app account
    question: How do I unlink a Zoom or Teams account from my organization?
  - id: updateOrgOauthAppAccount
    intent: Update settings for a linked OAuth account
    question: Can I change the daily API request limit for a linked Zoom account?
  phrasing_ops: 4
  slug: juniper-orgs-linked-applications-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Audit Logs are records of activities initiated by users, providing a history of actions such as accessing, creating, updating, or deleting resources or components at the Org level. These logs allow su
  name: Juniper Networks Orgs Logs API
  phrasing_intents:
  - id: listOrgAuditLogsLegacy
    intent: List audit logs for an organization (legacy)
    question: How do I see who changed what in my Mist organization?
  - id: countOrgAuditLogs
    intent: Count audit log records for an organization
    question: How many audit log entries exist for my organization?
  - id: listOrgAuditLogs
    intent: Search an organization's audit logs
    question: How do I search my organization's audit log for a keyword?
  phrasing_ops: 3
  slug: juniper-orgs-logs-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: These API Calls to import Site Maps at the Org level
  name: Juniper Networks Orgs Maps API
  phrasing_intents:
  - id: importOrgMaps
    intent: Import a floorplan and AP mapping into an org
    question: How do I import an Ekahau or iBwave floorplan into an organization?
  - id: importOrgMapToSite
    intent: Import a floorplan into a specific site
    question: How do I import a floorplan into one site of an organization?
  phrasing_ops: 2
  slug: juniper-orgs-maps-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Marvis is an AI-driven, interactive virtual network assistant that streamlines network operations, simplifies troubleshooting, and provides an enhanced user experience. It offers real-time network vis
  name: Juniper Networks Orgs Marvis API
  phrasing_intents:
  - id: troubleshootOrg
    intent: Troubleshoot sites, devices and clients
    question: How do I troubleshoot a device that's having issues in my Mist organization?
  phrasing_ops: 1
  slug: juniper-orgs-marvis-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Marvis Clients are devices that have the Marvis Android Client installed on them and are connected to a Juniper Mist AP. They provide detailed data and telemetry about the client's wireless connection
  name: Juniper Networks Orgs Marvis Invites API
  phrasing_intents:
  - id: listOrgMarvisClientInvites
    intent: List Marvis Client onboarding profiles
    question: Which Marvis Client profiles exist for my organization?
  - id: createOrgMarvisClientInvite
    intent: Create a Marvis Client onboarding profile
    question: How do I create a Marvis Client profile for my organization?
  - id: deleteOrgMarvisClientInvite
    intent: Delete a Marvis Client onboarding profile
    question: How do I delete a Marvis Client profile?
  - id: getOrgMarvisClientInvite
    intent: Get a Marvis Client onboarding profile
    question: What telemetry and synthetic testing does a specific Marvis profile enable?
  - id: updateOrgMarvisClientInvite
    intent: Update a Marvis Client onboarding profile
    question: How do I change the telemetry settings on an existing Marvis profile?
  phrasing_ops: 5
  slug: juniper-orgs-marvis-invites-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'A Mist Edge Cluster (MxCluster) is a group of Juniper Mist Edge devices that are configured to work together in order to provide high availability and load balancing for the tunneling of traffic from '
  name: Juniper Networks Orgs MxClusters API
  phrasing_intents:
  - id: listOrgMxEdgeClusters
    intent: List Mist Edge clusters
    question: Which Mist Edge clusters exist in my organization?
  - id: createOrgMxEdgeCluster
    intent: Create a Mist Edge cluster
    question: How do I create a Mist Edge cluster for tunnel termination and RadSec?
  - id: deleteOrgMxEdgeCluster
    intent: Delete a Mist Edge cluster
    question: How do I remove a Mist Edge cluster from my organization?
  - id: getOrgMxEdgeCluster
    intent: Get a Mist Edge cluster
    question: What tunneling and RadSec settings does a Mist Edge cluster have?
  - id: updateOrgMxEdgeCluster
    intent: Update a Mist Edge cluster
    question: How do I change the tunnel peers on an existing Mist Edge cluster?
  phrasing_ops: 5
  slug: juniper-orgs-mxclusters-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A Mist Edge (MxEdge) is a physical or virtual appliance that is deployed in a network to provide centralized data path for user traffic or as a RADIUS Proxy, which was traditionally performed by legac
  name: Juniper Networks Orgs MxEdges API
  phrasing_intents:
  - id: listOrgMxEdges
    intent: List Mist Edge appliances
    question: Which Mist Edge appliances are deployed in my organization?
  - id: createOrgMxEdge
    intent: Create a Mist Edge appliance configuration
    question: How do I add a new Mist Edge appliance to my organization?
  - id: assignOrgMxEdgeToSite
    intent: Assign Mist Edges to a site
    question: How do I move Mist Edge appliances into a site?
  - id: claimOrgMxEdge
    intent: Claim Mist Edge appliances by claim code
    question: How do I claim Mist Edge appliances into my organization using their claim codes?
  - id: countOrgMxEdges
    intent: Count Mist Edge appliances in an organization
    question: How many Mist Edge appliances does my organization have?
  - id: countOrgSiteMxEdgeEvents
    intent: Count Mist Edge events across an organization
    question: How many Mist Edge events have happened across my organization?
  - id: searchOrgMistEdgeEvents
    intent: Search Mist Edge events across an organization
    question: How do I find Mist Edge events across my organization?
  - id: searchOrgMxEdges
    intent: Search Mist Edge appliances in an organization
    question: How do I find a Mist Edge by hostname or model?
  phrasing_ops: 22
  slug: juniper-orgs-mxedges-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A Mist Tunnel (MxTunnel) is a configuration object that allows for the tunneling of user VLANs from the Access Points (APs) to a central point on the network. It specifies the VLAN IDs that need to be
  name: Juniper Networks Orgs MxTunnels API
  phrasing_intents:
  - id: listOrgMxTunnels
    intent: List organization Mist Tunnels
    question: Which Mist Tunnels carry VLANs to my organization's Mist Edge clusters?
  - id: createOrgMxTunnel
    intent: Create an organization Mist Tunnel
    question: How do I carry VLANs from my access points to Mist Edge clusters?
  - id: deleteOrgMxTunnel
    intent: Delete an organization Mist Tunnel
    question: How do I remove a Mist Tunnel from my organization?
  - id: getOrgMxTunnel
    intent: Get an organization Mist Tunnel
    question: What VLANs and clusters does a specific Mist Tunnel carry?
  - id: updateOrgMxTunnel
    intent: Update an organization Mist Tunnel
    question: Can I change the VLANs or clusters a Mist Tunnel carries?
  phrasing_ops: 5
  slug: juniper-orgs-mxtunnels-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: By default, Mist is automatically retrieving the PKI CRL by using the CRL Distribution Point provided by Certification Authority. In case this information is not provided, or the CRL is not publicly a
  name: Juniper Networks Orgs NAC CRL API
  phrasing_intents:
  - id: getOrgNacCrl
    intent: List uploaded NAC CRLs
    question: Which certificate revocation lists have I uploaded for NAC?
  - id: importOrgNacCrl
    intent: Upload a NAC certificate revocation list
    question: How do I upload a CRL so Mist NAC can check revoked certificates?
  - id: deleteOrgNacCrl
    intent: Delete an uploaded NAC CRL
    question: How do I remove a NAC CRL I uploaded by mistake?
  phrasing_ops: 3
  slug: juniper-orgs-nac-crl-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The NAC IDP allows users to integrate with various Identity Providers (IDPs) to enhance authentication and access control. Admins can configure identity providers such as microsoft EntraID, okta workf
  name: Juniper Networks Orgs NAC IDP API
  phrasing_intents:
  - id: validateOrgIdpCredential
    intent: Test a Mist NAC identity provider credential
    question: Can I test a Mist NAC identity provider credential before using it?
  phrasing_ops: 1
  slug: juniper-orgs-nac-idp-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: NAC Portals are for onboard Wireless and Wired client with 802.1X The NAC Portal is a web-based interface that allows users to authenticate and gain access to the network. It is typically used for gue
  name: Juniper Networks Orgs NAC Portals API
  phrasing_intents:
  - id: listOrgNacPortals
    intent: List NAC portals in an organization
    question: What NAC portals are configured for guest access, admin access or Marvis Client onboarding in my organization?
  - id: createOrgNacPortal
    intent: Create a NAC portal for guest or admin access
    question: How do I set up a guest portal that issues certificates with a specific validity period?
  - id: deleteOrgNacPortal
    intent: Delete a NAC portal
    question: How do I remove a NAC portal configuration I no longer need?
  - id: getOrgNacPortal
    intent: Get a NAC portal's configuration
    question: What SSID and SSO settings does a specific NAC portal use?
  - id: updateOrgNacPortal
    intent: Update a NAC portal's configuration
    question: How do I change the background image or terms of service on an existing NAC portal?
  - id: listOrgNacPortalSsoLatestFailures
    intent: List recent SSO failures for a NAC portal
    question: Why are users failing to sign in to my NAC portal with SSO?
  - id: deleteOrgNacPortalImage
    intent: Remove a NAC portal's custom background image
    question: How do I revert a NAC portal to its default background image?
  - id: uploadOrgNacPortalImage
    intent: Upload a custom background image for a NAC portal
    question: How do I upload a custom background image for my NAC portal?
  phrasing_ops: 11
  slug: juniper-orgs-nac-portals-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The NAC Rules (or Auth Policies) are a set of rules that devices and users must fulfill in order to gain access to the network and use network resources. Juniper Mist Access Assurance evaluates authen
  name: Juniper Networks Orgs NAC Rules API
  phrasing_intents:
  - id: listOrgNacRules
    intent: List NAC authentication policy rules
    question: Which NAC rules are in my organization's authentication policy and in what order are they evaluated?
  - id: createOrgNacRule
    intent: Create a NAC authentication policy rule
    question: How do I allow or block devices from my network based on their attributes?
  - id: deleteOrgNacRule
    intent: Delete a NAC rule
    question: How do I remove a NAC rule from my organization's policy?
  - id: getOrgNacRule
    intent: Get a NAC rule's configuration
    question: What action and priority does a specific NAC rule have?
  - id: updateOrgNacRule
    intent: Update a NAC rule
    question: How do I change the action or priority of an existing NAC rule?
  phrasing_ops: 5
  slug: juniper-orgs-nac-rules-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: NAC Tags are the building blocks to compose nacrules. They can either appear in the "matching" / "not_matching" sections of a nacrule, in which case they play the role of classifiers, or they could ap
  name: Juniper Networks Orgs NAC Tags API
  phrasing_intents:
  - id: listOrgNacTags
    intent: List NAC tags in an organization
    question: Which VLAN and RADIUS attributes are returned by my organization's NAC tags?
  - id: createOrgNacTag
    intent: Create a NAC tag
    question: How do I create a NAC tag that returns a VLAN or session timeout?
  - id: deleteOrgNacTag
    intent: Delete a NAC tag
    question: How do I remove a NAC tag so it can no longer be used by rules?
  - id: getOrgNacTag
    intent: Get a NAC tag
    question: What values and RADIUS attributes does a specific NAC tag return?
  - id: updateOrgNacTag
    intent: Update a NAC tag
    question: How do I change the VLAN returned by an existing NAC tag?
  phrasing_ops: 5
  slug: juniper-orgs-nac-tags-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A Network Template is a configuration template that allows for the consistent and standardized configuration of switches across an organization's network infrastructure. It includes settings such as R
  name: Juniper Networks Orgs Network Templates API
  phrasing_intents:
  - id: listOrgNetworkTemplates
    intent: List organization network templates
    question: Which switch network, port and routing templates exist at my organization level?
  - id: createOrgNetworkTemplate
    intent: Create an organization network template
    question: How do I create a network template that sets DNS servers and NTP servers for every site in my organization?
  - id: deleteOrgNetworkTemplate
    intent: Delete an organization network template
    question: How do I delete an organization network template so it can no longer be applied to sites?
  - id: getOrgNetworkTemplate
    intent: Get an organization network template
    question: What networks, ports and routing defaults does a specific organization network template contain?
  - id: updateOrgNetworkTemplate
    intent: Update an organization network template
    question: How do I change the DNS suffixes on an existing organization network template?
  phrasing_ops: 5
  slug: juniper-orgs-network-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A Network refers to a group or segment of users that are defined for use across the entire organization.
  name: Juniper Networks Orgs Networks API
  phrasing_intents:
  - id: listOrgNetworks
    intent: List an organization's Layer 3 networks
    question: Which Layer 3 networks are defined for my organization?
  - id: createOrgNetwork
    intent: Create an organization Layer 3 network
    question: How do I define a new Layer 3 network for my organization?
  - id: deleteOrgNetwork
    intent: Delete an organization network
    question: How do I remove an org network so it can't be used in a template?
  - id: getOrgNetwork
    intent: Get an organization network
    question: What subnet and gateway does a specific org network have?
  - id: updateOrgNetwork
    intent: Update an organization network
    question: How do I change the gateway or VLAN on an existing org network?
  phrasing_ops: 5
  slug: juniper-orgs-networks-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Premium Analytics is an advanced, cloud-based analytics service offered by Juniper Mist. It provides end-to-end network observability and allows users to gain unique insights into networking and locat
  name: Juniper Networks Orgs Premium Analytics API
  phrasing_intents:
  - id: listOrgPmaDashboards
    intent: List Premium Analytics dashboards
    question: Which Premium Analytics dashboards are available to my organization?
  phrasing_ops: 1
  slug: juniper-orgs-premium-analytics-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: PSK Self-Service Portals are for 1. **Wi-Fi users** who want to connect to a WLAN with personal PSK, they're told to connect to a URL where they can login (likely through company\u2019s SSO) and get t
  name: Juniper Networks Orgs Psk Portals API
  phrasing_intents:
  - id: listOrgPskPortals
    intent: List self-service PSK portals in an org
    question: Which self-service PSK portals exist for a Mist organization?
  - id: createOrgPskPortal
    intent: Create a self-service PSK portal
    question: How do I let employees generate their own Wi-Fi passwords for a guest SSID?
  - id: listOrgPskPortalLogs
    intent: List PSK portal log entries
    question: Who created or edited PSKs through my portals recently?
  - id: countOrgPskPortalLogs
    intent: Count PSK portal log entries
    question: How many PSKs were issued through my portals last month?
  - id: searchOrgPskPortalLogs
    intent: Search PSK portal logs
    question: Can I find the log entries for one specific PSK?
  - id: deleteOrgPskPortal
    intent: Delete a PSK portal
    question: How do I remove a self-service PSK portal?
  - id: getOrgPskPortal
    intent: Get a PSK portal's configuration
    question: What SSID and expiry does a specific PSK portal use?
  - id: updateOrgPskPortal
    intent: Update a PSK portal's settings
    question: How do I change the expiry time on an existing PSK portal?
  phrasing_ops: 11
  slug: juniper-orgs-psk-portals-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A multi PSK (Pre-Shared Key) is a feature that allows the use of multiple PSKs for securing network connections. It provides a simple and comprehensive way to onboard client devices without relying on
  name: Juniper Networks Orgs Psks API
  phrasing_intents:
  - id: listOrgPsks
    intent: List organization personal PSKs
    question: Which personal PSKs are set up for my organization's WLAN?
  - id: createOrgPsk
    intent: Create an organization personal PSK
    question: How do I create a personal PSK for a guest WLAN?
  - id: updateOrgMultiplePsks
    intent: Update many org PSKs at once
    question: Can I rotate passphrases on several organization PSKs in one request?
  - id: deleteOrgPskList
    intent: Delete several organization PSKs
    question: Can I remove a list of personal PSKs from my organization?
  - id: importOrgPsks
    intent: Import organization PSKs from a file
    question: Can I bulk import personal PSKs from a CSV or JSON file?
  - id: deleteOrgPsk
    intent: Delete an organization personal PSK
    question: How do I stop clients from using a personal PSK?
  - id: getOrgPsk
    intent: Get an organization personal PSK
    question: What SSID, VLAN and expiration does a personal PSK use?
  - id: updateOrgPsk
    intent: Update one organization personal PSK
    question: Can I change the passphrase of a single personal PSK?
  phrasing_ops: 9
  slug: juniper-orgs-psks-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to manage organization-level reports, such as E911 AP BSSID report exports.
  name: Juniper Networks Orgs Reports API
  phrasing_intents:
  - id: disableOrgE911Report
    intent: Disable automatic E911 BSSID reports
    question: Can I stop automatic E911 BSSID reports from being generated?
  - id: getOrgE911Report
    intent: Check the E911 BSSID report status
    question: Is the automatic E911 AP BSSID report ready to download?
  - id: enableOrgE911Report
    intent: Enable automatic E911 BSSID reports
    question: How do I turn on automatic E911 AP BSSID reports for my organization?
  phrasing_ops: 3
  slug: juniper-orgs-reports-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Rf Templates are a feature in Juniper Mist wireless assurance that allow for uniform radio configurations to be applied across all sites in an organization. These templates can be customized to includ
  name: Juniper Networks Orgs RF Templates API
  phrasing_intents:
  - id: listOrgRfTemplates
    intent: List RF templates for an organization
    question: Which RF templates are available for my organization's radio settings?
  - id: createOrgRfTemplate
    intent: Create an organization RF template
    question: How do I create a radio frequency template for my whole organization?
  - id: deleteOrgRfTemplate
    intent: Delete an organization RF template
    question: How do I remove an RF template so it can no longer be applied to sites?
  - id: getOrgRfTemplate
    intent: Get an organization RF template
    question: What radio settings does a specific org RF template use?
  - id: updateOrgRfTemplate
    intent: Update an organization RF template
    question: How do I change the 5 GHz settings on an org RF template?
  phrasing_ops: 5
  slug: juniper-orgs-rf-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Orgs SCEP API from Juniper Networks — 3 operation(s) for orgs scep.
  name: Juniper Networks Orgs SCEP API
  phrasing_intents:
  - id: disableOrgMistScep
    intent: Disable Mist SCEP for an organization
    question: How do I turn off Mist SCEP for my organization?
  - id: getOrgMistScep
    intent: Get an organization's Mist SCEP settings
    question: Is SCEP enabled and suspended for my organization?
  - id: updateOrgMistScep
    intent: Update an organization's Mist SCEP settings
    question: How do I turn on SCEP for my organization?
  - id: listOrgIssuedClientCertificates
    intent: List issued Mist SCEP client certificates
    question: Which client certificates has my organization issued?
  - id: revokeOrgIssuedClientCertificates
    intent: Revoke issued Mist SCEP client certificates
    question: How do I revoke a client certificate by serial number?
  phrasing_ops: 5
  slug: juniper-orgs-scep-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: SDK Invites can be generated for (and belongs to) an Org. They can be generated by an Admin of an Org and can be revoked at anytime.
  name: Juniper Networks Orgs SDK Invites API
  phrasing_intents:
  - id: activateSdkInvite
    intent: Verify and bind a mobile SDK invite
    question: How do I activate a mobile SDK invite with its secret and device ID?
  - id: listSdkInvites
    intent: List mobile SDK invites for an organization
    question: Which mobile SDK invites are configured for my organization?
  - id: createSdkInvite
    intent: Create a mobile SDK invite
    question: How do I create a mobile SDK invite for onboarding mobile SDK clients?
  - id: revokeSdkInvite
    intent: Revoke a mobile SDK invite
    question: How do I stop an SDK invite from being used for onboarding?
  - id: getSdkInvite
    intent: Get an SDK invite's configuration and status
    question: Is a particular SDK invite enabled, and when does it expire?
  - id: updateSdkInvite
    intent: Update an SDK invite's settings
    question: Can I change the display name or expiration time of an existing SDK invite?
  - id: sendSdkInviteEmail
    intent: Email an SDK invite to a recipient
    question: How do I send an SDK invite to someone by email?
  - id: getSdkInviteQrCode
    intent: Download a QR code for an SDK invite
    question: Can I download a QR code image for an SDK invite so it can be scanned?
  phrasing_ops: 9
  slug: juniper-orgs-sdk-invites-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Orgs SDK Templates API from Juniper Networks — 2 operation(s) for orgs sdk templates.
  name: Juniper Networks Orgs SDK Templates API
  phrasing_intents:
  - id: listSdkTemplates
    intent: List SDK templates for an organization
    question: Which branding templates are configured for my organization's mobile SDK?
  - id: createSdkTemplate
    intent: Create an SDK branding template
    question: How do I add a branded welcome message to the mobile SDK?
  - id: deleteSdkTemplate
    intent: Delete an SDK template
    question: How do I remove a branding template from my organization?
  - id: getSdkTemplate
    intent: Get an SDK template's settings
    question: What colors and header text does a particular SDK template use?
  - id: updateSdkTemplate
    intent: Update an SDK template's branding
    question: How do I change the welcome message on an existing SDK template?
  phrasing_ops: 5
  slug: juniper-orgs-sdk-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Sky ATP Secintel Profile
  name: Juniper Networks Orgs SecIntel Profiles API
  phrasing_intents:
  - id: listOrgSecIntelProfiles
    intent: List SecIntel profiles for an organization
    question: Which SecIntel profiles are available for my organization?
  - id: createOrgSecIntelProfile
    intent: Create a SecIntel profile for an organization
    question: How do I create a SecIntel profile that blocks command-and-control traffic?
  - id: deleteOrgSecIntelProfile
    intent: Delete a SecIntel profile
    question: How do I remove a SecIntel profile from my organization?
  - id: getOrgSecIntelProfile
    intent: Get one SecIntel profile
    question: What protection level does a specific SecIntel profile use?
  - id: updateOrgSecIntelProfile
    intent: Update a SecIntel profile
    question: Can I change the protection level of an existing SecIntel profile?
  phrasing_ops: 5
  slug: juniper-orgs-secintel-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'Security Policy is designed to audit / catch discrepancies between "what''s intended to be running" versus "what''s actually running" in a network. Many big organizations have separated Security and IT '
  name: Juniper Networks Orgs Security Policies API
  phrasing_intents:
  - id: listOrgSecPolicies
    intent: List an organization's WLAN security policies
    question: Which WLAN configuration baselines are set up for compliance auditing in my organization?
  - id: createOrgSecPolicy
    intent: Create an organization WLAN security policy
    question: How do I define a WLAN configuration baseline for an organization-wide audit?
  - id: deleteOrgSecPolicy
    intent: Delete an organization security policy
    question: How do I remove a WLAN security policy so it can no longer be assigned?
  - id: getOrgSecPolicy
    intent: Get an organization security policy
    question: What WLAN configurations does a particular security policy audit?
  - id: updateOrgSecPolicy
    intent: Update an organization security policy
    question: Can I rename an existing WLAN security policy?
  phrasing_ops: 5
  slug: juniper-orgs-security-policies-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Services Policies are a security policy that defines who can access applications, they are used to control access to applications and ensure proper traffic management within a network. It determines t
  name: Juniper Networks Orgs Service Policies API
  phrasing_intents:
  - id: listOrgServicePolicies
    intent: List organization service policies
    question: Which tenants are matched to which services in my organization's service policies?
  - id: createOrgServicePolicy
    intent: Create an organization service policy
    question: How do I block or allow tenants' access to specific application services?
  - id: deleteOrgServicePolicy
    intent: Delete an organization service policy
    question: How do I remove an organization service policy?
  - id: getOrgServicePolicy
    intent: Get an organization service policy
    question: What tenants and services does a particular org service policy match?
  - id: updateOrgServicePolicy
    intent: Update an organization service policy
    question: Can I change which tenants an org service policy applies to?
  phrasing_ops: 5
  slug: juniper-orgs-service-policies-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'A Service refers to the applications that network users will connect to. These applications represent traffic destinations and are essential for defining network policies and security configurations. '
  name: Juniper Networks Orgs Services API
  phrasing_intents:
  - id: listOrgServices
    intent: List organization services
    question: Which applications, URLs and hostnames are defined as organization services?
  - id: createOrgService
    intent: Create an organization service
    question: How do I define a custom service for gateway and SSR policies?
  - id: deleteOrgService
    intent: Delete an organization service
    question: How do I remove a service from the catalog?
  - id: getOrgService
    intent: Get an organization service
    question: What match criteria does a particular service use?
  - id: updateOrgService
    intent: Update an organization service
    question: How do I change the match criteria of an existing service?
  phrasing_ops: 5
  slug: juniper-orgs-services-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to manage the Mist Organization Settings
  name: Juniper Networks Orgs Setting API
  phrasing_intents:
  - id: getOrgSettings
    intent: Get an organization's settings
    question: What feature flags and security controls are set for my organization?
  - id: updateOrgSettings
    intent: Set organization-wide settings
    question: How do I change the device updown threshold for my whole organization?
  - id: deleteOrgWirelessClientsBlocklist
    intent: Clear the wireless client blocklist
    question: How do I unblock all wireless clients at once?
  - id: createOrgWirelessClientsBlocklist
    intent: Replace the wireless client blocklist
    question: How do I block specific wireless clients by MAC address?
  - id: setOrgCustomBucket
    intent: Start setting up a custom pcap bucket
    question: How do I point packet capture at my own cloud bucket?
  - id: verifyOrgCustomBucket
    intent: Verify ownership of a custom pcap bucket
    question: How do I prove I own the bucket Mist is writing pcap files to?
  phrasing_ops: 6
  slug: juniper-orgs-setting-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Site templates are pre-configured sets of attributes and settings that can be applied to one or more sites in a Mist Organization. These templates allow for quick and consistent configuration of sites
  name: Juniper Networks Orgs Site Templates API
  phrasing_intents:
  - id: listOrgSiteTemplates
    intent: List site templates in an organization
    question: Which site templates are configured in my Mist organization?
  - id: createOrgSiteTemplate
    intent: Create a site template
    question: How do I create a site template with automatic upgrades and WLAN variables?
  - id: deleteOrgSiteTemplate
    intent: Delete a site template
    question: How do I remove a site template from my organization?
  - id: getOrgSiteTemplate
    intent: Get a site template
    question: What automatic upgrade settings does a particular site template have?
  - id: updateOrgSiteTemplate
    intent: Update a site template
    question: Can I change the automatic upgrade settings of an existing site template?
  phrasing_ops: 5
  slug: juniper-orgs-site-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Site groups are a group of sites under the same Org. It's many-to-many mapping to sites
  name: Juniper Networks Orgs Sitegroups API
  phrasing_intents:
  - id: listOrgSiteGroups
    intent: List site groups in an organization
    question: Which site groups are configured in my organization?
  - id: createOrgSiteGroup
    intent: Create a site group
    question: How do I group several sites together under one name?
  - id: deleteOrgSiteGroup
    intent: Delete a site group
    question: How do I remove a site group I no longer need?
  - id: getOrgSiteGroup
    intent: Get a site group
    question: What sites are in a particular site group?
  - id: updateOrgSiteGroup
    intent: Rename a site group
    question: Can I change the display name of a site group?
  phrasing_ops: 5
  slug: juniper-orgs-sitegroups-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to Create or Get the Organization Sites. Use the [Site Settings](https://www.juniper.net/documentation/us/en/software/mist/api/http/api/sites/setting/overview) to configure or update the Sit
  name: Juniper Networks Orgs Sites API
  phrasing_intents:
  - id: listOrgSites
    intent: List sites in an organization
    question: Which sites exist in my Mist organization?
  - id: createOrgSite
    intent: Create a site in an organization
    question: How do I add a new site to my organization with its address and timezone?
  - id: countOrgSites
    intent: Count sites by a site attribute
    question: How many sites in my organization have advanced analytics enabled?
  - id: searchOrgSites
    intent: Search sites by feature flags or country
    question: Which sites in my organization have rogue detection enabled?
  phrasing_ops: 4
  slug: juniper-orgs-sites-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Org SLEs, or Service-Level Expectations, are metrics used to monitor and report on the user experience of a Wireless, Wired or Wan network. They are generated through data science and machine learning
  name: Juniper Networks Orgs SLEs API
  phrasing_intents:
  - id: getOrgSitesSle
    intent: Get per-site SLE scores
    question: How is Wi-Fi, wired and WAN service performing at each site?
  - id: getOrgSle
    intent: Get organization-level insight data
    question: What are the worst sites in my organization?
  phrasing_ops: 2
  slug: juniper-orgs-sles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Org SSO, or Single Sign-On, is a method of authentication that allows users to securely log in to multiple applications and websites with a single set of login credentials. It involves integrating the
  name: Juniper Networks Orgs SSO API
  phrasing_intents:
  - id: listOrgSsos
    intent: List SSO identity provider configurations
    question: Which SSO identity providers are configured for my organization?
  - id: createOrgSso
    intent: Create an organization SSO configuration
    question: How do I set up SSO for my organization's admins?
  - id: deleteOrgSso
    intent: Delete an organization SSO configuration
    question: How do I remove an SSO profile so admins can no longer log in through it?
  - id: getOrgSso
    intent: Get an organization SSO configuration
    question: What are the IdP URLs and certificates of one SSO profile?
  - id: updateOrgSso
    intent: Update an organization SSO configuration
    question: How do I rotate the SAML certificate on an existing SSO profile?
  - id: deleteOrgSsoAdmins
    intent: Remove SSO-linked admin accounts by email
    question: How do I revoke admin access for specific email addresses through SSO?
  - id: listOrgSsoLatestFailures
    intent: List recent SSO authentication failures
    question: Why are admins failing to log in through SSO recently?
  - id: getOrgSamlMetadata
    intent: Get SAML service provider metadata as JSON
    question: Where can I get the SAML service provider metadata for my SSO profile as JSON?
  phrasing_ops: 9
  slug: juniper-orgs-sso-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: SSO roles refer to the different functions assigned to users within a Single Sign-On (SSO) system. These roles determine the tasks and actions that users can perform within the SSO system. There are t
  name: Juniper Networks Orgs SSO Roles API
  phrasing_intents:
  - id: listOrgSsoRoles
    intent: List SSO roles that map identity roles to privileges
    question: Which SSO roles map identity-provider role assertions to site or site group privileges?
  - id: createOrgSsoRole
    intent: Create an SSO role that grants privileges during SSO
    question: How do I map an identity-provider role to site or site group privileges?
  - id: deleteOrgSsoRole
    intent: Delete an SSO role so it stops granting privileges
    question: How do I stop an SSO role from granting privileges during sign-in?
  - id: getOrgSsoRole
    intent: Get one SSO role definition
    question: What privileges does a specific SSO role grant?
  - id: updateOrgSsoRole
    intent: Update an SSO role's name or privileges
    question: Can I change the privileges granted by an existing SSO role?
  phrasing_ops: 5
  slug: juniper-orgs-sso-roles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Org and related items
  name: Juniper Networks Orgs Stats API
  phrasing_intents:
  - id: getOrgStats
    intent: Get an organization's device and site statistics
    question: How many devices and sites does my organization have?
  phrasing_ops: 1
  slug: juniper-orgs-stats-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Assets at the Org level
  name: Juniper Networks Orgs Stats - Assets API
  phrasing_intents:
  - id: listOrgAssetsStats
    intent: List BLE asset location and advertisement stats
    question: How far away are the BLE assets in my organization, and where are they located?
  - id: countOrgAssetsByDistanceField
    intent: Count BLE assets by a field
    question: How many BLE assets report from each site in my organization?
  - id: searchOrgAssets
    intent: Search BLE asset statistics
    question: Which BLE devices reported from a particular site or map?
  phrasing_ops: 3
  slug: juniper-orgs-stats-assets-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the BGP Peers (WAN Assurance)
  name: Juniper Networks Orgs Stats - BGP Peers API
  phrasing_intents:
  - id: countOrgBgpStats
    intent: Count BGP peers by attribute
    question: How many BGP peers does my organization have?
  - id: searchOrgBgpStats
    intent: Search BGP peer stats
    question: Which BGP peers have a neighbor MAC address I know?
  phrasing_ops: 2
  slug: juniper-orgs-stats-bgp-peers-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Managed and Monitored Devices at the Org level By default, the API call only returns a subset of the available fields. Additional fields can be requeste
  name: Juniper Networks Orgs Stats - Devices API
  phrasing_intents:
  - id: listOrgDevicesStats
    intent: Get device stats for an organization
    question: How many access points and switches are connected in my Mist organization?
  phrasing_ops: 1
  slug: juniper-orgs-stats-devices-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about Marvis Clients at the Org level
  name: Juniper Networks Orgs Stats - Marvis Clients API
  phrasing_intents:
  - id: countOrgMarvisClientsStats
    intent: Count Marvis Client stats by a field
    question: How many Marvis Clients in my organization have a given OS version?
  - id: searchOrgMarvisClientsStats
    intent: Search Marvis Client stats records
    question: Which devices in my organization have Marvis Client stats matching a hostname?
  phrasing_ops: 2
  slug: juniper-orgs-stats-marvis-clients-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Edges at the Org level
  name: Juniper Networks Orgs Stats - MxEdges API
  phrasing_intents:
  - id: listOrgMxEdgesStats
    intent: List MX Edge stats for an organization
    question: How many MX Edge devices does my organization have?
  - id: getOrgMxEdgeStats
    intent: Get stats for one MX Edge
    question: What are the stats for a specific MX Edge device?
  phrasing_ops: 2
  slug: juniper-orgs-stats-mxedges-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about OSPF peers at the Org level
  name: Juniper Networks Orgs Stats - Ospf API
  phrasing_intents:
  - id: countOrgOspfStats
    intent: Count OSPF peers by attribute
    question: How many OSPF neighbors are up in my Mist organization?
  - id: searchOrgOspfStats
    intent: Search OSPF neighbor statistics
    question: How do I see OSPF neighbors that went down at a site?
  phrasing_ops: 2
  slug: juniper-orgs-stats-ospf-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Other/3rd party devices at the Org level
  name: Juniper Networks Orgs Stats - Other Devices API
  phrasing_intents:
  - id: getOrgOtherDeviceStats
    intent: Get stats for an other device
    question: How do I see the stats for a non-Mist device connected to my network?
  phrasing_ops: 1
  slug: juniper-orgs-stats-other-devices-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Wired Ports at the Org level
  name: Juniper Networks Orgs Stats - Ports API
  phrasing_intents:
  - id: countOrgSwOrGwPorts
    intent: Count switch and gateway ports by attribute
    question: How many switch ports in my organization are up and running?
  - id: searchOrgSwOrGwPorts
    intent: List switch and gateway ports
    question: How do I see stats for switch and gateway ports in an org?
  phrasing_ops: 2
  slug: juniper-orgs-stats-ports-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Organization Sites
  name: Juniper Networks Orgs Stats - Sites API
  phrasing_intents:
  - id: listOrgSiteStats
    intent: List site statistics for an organization
    question: What are the site statistics across all sites in my organization?
  phrasing_ops: 1
  slug: juniper-orgs-stats-sites-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Tunnels at the Org level
  name: Juniper Networks Orgs Stats - Tunnels API
  phrasing_intents:
  - id: countOrgTunnelsStats
    intent: Count a site's tunnels by attribute
    question: How many tunnels are up in my Mist site?
  - id: searchOrgTunnelsStats
    intent: Search a site's tunnels
    question: Which of my site's tunnels are up right now?
  phrasing_ops: 2
  slug: juniper-orgs-stats-tunnels-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the VPN Peers (WAN Assurance)
  name: Juniper Networks Orgs Stats - VPN Peers API
  phrasing_intents:
  - id: countOrgPeerPathStats
    intent: Count VPN peer path stats
    question: How many VPN peers does my organization have?
  - id: searchOrgPeerPathStats
    intent: Search VPN peer path stats
    question: Which VPN peers are using a particular MAC address?
  phrasing_ops: 2
  slug: juniper-orgs-stats-vpn-peers-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Support tickets are a means for users to seek assistance and resolve issues they encounter with a product or service. They allow users to communicate their problems or questions to the Juniper Mist su
  name: Juniper Networks Orgs Tickets API
  phrasing_intents:
  - id: listOrgTickets
    intent: List an organization's support tickets
    question: What support tickets has my organization opened?
  - id: createOrgTicket
    intent: Open a support ticket
    question: How do I open a support ticket for my organization?
  - id: countOrgTickets
    intent: Count an organization's support tickets
    question: How many support tickets has my organization opened?
  - id: getOrgTicket
    intent: Get a support ticket
    question: What are the details of a specific support ticket?
  - id: updateOrgTicket
    intent: Update a support ticket
    question: How do I change the status or subject of an existing support ticket?
  - id: UploadOrgTicketAttachment
    intent: Upload an attachment to a support ticket
    question: How do I attach an Ekahau or ibwave file to a support ticket?
  - id: GetOrgTicketAttachment
    intent: Download a support ticket attachment
    question: How do I download an attachment from a support ticket?
  - id: addOrgTicketComment
    intent: Add a comment to a support ticket
    question: How do I comment on a support ticket?
  phrasing_ops: 8
  slug: juniper-orgs-tickets-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Org UI Settings are used to configure the MArvis dashboards
  name: Juniper Networks Orgs UI Settings API
  phrasing_intents:
  - id: listOrgUiSettings
    intent: List an organization's UI settings
    question: What UI settings are configured for my organization?
  - id: createOrgUiSettings
    intent: Create an organization UI settings databoard
    question: How do I create a custom databoard for an organization?
  - id: deleteOrgUiSetting
    intent: Delete an organization UI settings databoard
    question: How do I remove a custom UI settings databoard from an organization?
  - id: getOrgUiSetting
    intent: Get an organization UI settings databoard
    question: What tiles are on a specific org UI settings databoard?
  - id: updateOrgUiSetting
    intent: Update an organization UI settings databoard
    question: How do I change the tiles on an existing org UI settings object?
  phrasing_ops: 5
  slug: juniper-orgs-ui-settings-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: NAC User MACs (Endpoints) provide a database of endpoints identified by their MAC addresses. They can be used assign each endpoint with various attributes, such as name, VLAN, role and client label. O
  name: Juniper Networks Orgs User MACs API
  phrasing_intents:
  - id: createOrgUserMac
    intent: Add a single user MAC entry
    question: How do I add a user MAC entry for a laptop or printer?
  - id: updateOrgMultipleUserMacs
    intent: Update many user MACs at once
    question: How do I update several user MAC entries in one request?
  - id: countOrgUserMacs
    intent: Count an organization's user MAC addresses
    question: How many user MAC addresses has my organization seen?
  - id: deleteOrgMultipleUserMacs
    intent: Delete several user MACs at once
    question: How do I delete multiple user MAC entries in one request?
  - id: importOrgUserMacs
    intent: Import user MACs from a file
    question: How do I bulk import user MACs from a CSV file?
  - id: searchOrgUserMacs
    intent: Search user MACs
    question: Which user MACs have a given MAC prefix?
  - id: deleteOrgUserMac
    intent: Delete a user MAC entry
    question: How do I remove a single user MAC entry?
  - id: getOrgUserMac
    intent: Get a user MAC entry
    question: What VLAN and RADIUS group is set on a user MAC?
  phrasing_ops: 9
  slug: juniper-orgs-user-macs-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Vars endpoints are used to retrieve the list of Site Variables across all the Sites.
  name: Juniper Networks Orgs Vars API
  phrasing_intents:
  - id: searchOrgVars
    intent: Search an organization's variables
    question: How do I find the configuration variables set for my organization?
  phrasing_ops: 1
  slug: juniper-orgs-vars-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: VPNs endpoints are used to create the WAN Assurance Overlay configuration between a Hub and one or multiple WAN Edge Gateways. When configuring the Hub and Spokes from the Mist UI, the UI is automatic
  name: Juniper Networks Orgs VPNs API
  phrasing_intents:
  - id: listOrgVpns
    intent: List an organization's VPN configurations
    question: Which VPN configurations exist in my organization?
  - id: createOrgVpn
    intent: Create an organization VPN configuration
    question: How do I add a new VPN configuration to an organization?
  - id: deleteOrgVpn
    intent: Delete an organization's VPN
    question: How do I delete a VPN from my Mist organization?
  - id: getOrgVpn
    intent: Get an organization VPN configuration
    question: What paths and type does one of my org's VPN configurations have?
  - id: updateOrgVpn
    intent: Update an organization VPN configuration
    question: How do I change the paths on an existing org VPN?
  phrasing_ops: 5
  slug: juniper-orgs-vpns-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An Org Webhook is a configuration that allows real-time events and data from the Org to be pushed to a provided url. It enables the collection of information about various topics such as device events
  name: Juniper Networks Orgs Webhooks API
  phrasing_intents:
  - id: listOrgWebhooks
    intent: List an organization's webhooks
    question: Which webhooks are configured for my organization?
  - id: createOrgWebhook
    intent: Create an org-level webhook
    question: How do I get Mist cloud alarms and device events streamed to my own HTTP server?
  - id: deleteOrgWebhook
    intent: Delete an organization webhook
    question: How do I remove a webhook from my organization?
  - id: getOrgWebhook
    intent: Get an organization webhook
    question: What URL and topics does a specific org webhook deliver to?
  - id: updateOrgWebhook
    intent: Update an organization webhook
    question: How do I change the URL or topics of an existing org webhook?
  - id: countOrgWebhooksDeliveries
    intent: Count an org webhook's deliveries
    question: How many deliveries has an org webhook failed?
  - id: searchOrgWebhooksDeliveries
    intent: Search an org webhook's deliveries
    question: Can I search the delivery history of an org webhook for a time range?
  - id: pingOrgWebhook
    intent: Send a test ping to an org webhook
    question: How do I test that my org webhook URL is receiving events?
  phrasing_ops: 8
  slug: juniper-orgs-webhooks-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'A WLAN template is a collection of WLAN policies, Tunneling Policies, and WxLAN policies. It is used for creating and managing WLAN configurations at an organizational level. WLAN templates allow for '
  name: Juniper Networks Orgs WLAN Templates API
  phrasing_intents:
  - id: listOrgTemplates
    intent: List WLAN templates for an organization
    question: Which WLAN templates are configured for my organization?
  - id: createOrgTemplate
    intent: Create a WLAN template
    question: How do I create a new WLAN template for an organization?
  - id: deleteOrgTemplate
    intent: Delete a WLAN template
    question: How do I delete a WLAN template?
  - id: getOrgTemplate
    intent: Get a WLAN template
    question: What settings does a particular WLAN template have?
  - id: updateOrgTemplate
    intent: Update a WLAN template
    question: How do I rename an existing WLAN template?
  - id: cloneOrgTemplate
    intent: Clone a WLAN template
    question: How do I duplicate a WLAN template with a new name?
  phrasing_ops: 6
  slug: juniper-orgs-wlan-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An Org Wlan is a wireless local area network that is configured at the Org level and applied to a WLAN template. It allows for the creation and management of wireless network settings, such as SSIDs (
  name: Juniper Networks Orgs Wlans API
  phrasing_intents:
  - id: listOrgWlans
    intent: List an organization's WLANs
    question: Which wireless LANs exist in my organization?
  - id: createOrgWlan
    intent: Create a WLAN in an organization
    question: How do I create a new wireless LAN for my organization?
  - id: deleteOrgWlan
    intent: Delete a WLAN from an organization
    question: How do I remove a wireless LAN from my organization?
  - id: getOrgWLAN
    intent: Get a WLAN's details
    question: What are the settings of one WLAN in my organization?
  - id: updateOrgWlan
    intent: Update a WLAN's settings
    question: How do I change the SSID or VLAN of an existing WLAN?
  - id: deleteOrgWlanPortalImage
    intent: Remove a WLAN's portal image
    question: How do I clear the custom background image from a WLAN's portal?
  - id: uploadOrgWlanPortalImage
    intent: Upload a portal image for a WLAN
    question: How do I upload a custom background image for a WLAN's guest portal?
  - id: updateOrgWlanPortalTemplate
    intent: Update a WLAN's guest portal template
    question: How do I customize the text and layout of a WLAN's guest portal?
  phrasing_ops: 8
  slug: juniper-orgs-wlans-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: ORg WxRules are a set of rules, restrictions, and settings that can be applied to WLANs within a specific WLAN Template. These policies determine how the devices and traffic are treated by the network
  name: Juniper Networks Orgs WxRules API
  phrasing_intents:
  - id: listOrgWxRules
    intent: List an organization's WxLAN rules
    question: What WxLAN rules are configured for my organization?
  - id: createOrgWxRule
    intent: Create an organization WxLAN rule
    question: How do I block certain apps for devices tagged with specific source tags?
  - id: deleteOrgWxRule
    intent: Delete an organization WxLAN rule
    question: How do I remove a WxLAN rule from my organization?
  - id: getOrgWxRule
    intent: Get an organization WxLAN rule
    question: What action and priority does a specific WxLAN rule have?
  - id: updateOrgWxRule
    intent: Update an organization WxLAN rule
    question: How do I change the priority of an existing WxLAN rule?
  phrasing_ops: 5
  slug: juniper-orgs-wxrules-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Wxtags are tags or groups that can be created and used within the Org. They are used to classify users and resources and can be applied to Access Points, WLAN configurations or WxRules within that sit
  name: Juniper Networks Orgs WxTags API
  phrasing_intents:
  - id: listOrgWxTags
    intent: List WxLAN tags in an organization
    question: Which WxLAN tags are defined for my organization?
  - id: createOrgWxTag
    intent: Create a WxLAN tag
    question: How do I create a WxLAN tag that matches a subnet?
  - id: getOrgApplicationList
    intent: List WxLAN application tags
    question: What application tags are available for WxLAN filtering?
  - id: deleteOrgWxTag
    intent: Delete a WxLAN tag
    question: How do I remove a WxLAN tag I no longer use?
  - id: getOrgWxTag
    intent: Get a WxLAN tag
    question: What type and values does a specific WxLAN tag have?
  - id: updateOrgWxTag
    intent: Update a WxLAN tag
    question: How do I change the match values of an existing WxLAN tag?
  - id: getOrgCurrentMatchingClientsOfAWxTag
    intent: List devices matching a WxLAN tag
    question: Which devices currently match a WxLAN tag?
  phrasing_ops: 7
  slug: juniper-orgs-wxtags-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A WxLan Tunnel (WxTunnel) are used to create a secure connection between Juniper Mist Access Points and third-party VPN concentrators using protocols such as L2TPv3 or dmvpn. These tunnels allow for t
  name: Juniper Networks Orgs WxTunnels API
  phrasing_intents:
  - id: listOrgWxTunnels
    intent: List WxLAN tunnels
    question: Which WxLAN tunnels are configured in my organization?
  - id: createOrgWxTunnel
    intent: Create a WxLAN tunnel
    question: How do I create a WxLAN tunnel between two sites?
  - id: deleteOrgWxTunnel
    intent: Delete a WxLAN tunnel
    question: How do I remove a WxLAN tunnel?
  - id: getOrgWxTunnel
    intent: Get a WxLAN tunnel
    question: What are the settings of one WxLAN tunnel?
  - id: updateOrgWxTunnel
    intent: Update a WxLAN tunnel
    question: Can I change the peers or MTU of an existing WxLAN tunnel?
  phrasing_ops: 5
  slug: juniper-orgs-wxtunnels-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API calls related to the currently connected user account.
  name: Juniper Networks Self Account API
  phrasing_intents:
  - id: deleteSelf
    intent: Delete my own account and its data
    question: What happens to my organization and sites if I delete my account?
  - id: getSelf
    intent: See who I am and which sites I can access
    question: Which organization and sites does my admin account have access to?
  - id: updateSelf
    intent: Update my own account details
    question: How do I change my own email address?
  - id: getSelfLoginFailures
    intent: List my failed login attempts
    question: How many failed login attempts have I had?
  - id: updateSelfEmail
    intent: Change my email address
    question: How do I change the email on my admin account?
  - id: verifySelfEmail
    intent: Confirm a pending email change
    question: What do I do after I receive the email to change my address?
  - id: getSelfApiUsage
    intent: Check my API usage
    question: How much API usage have I consumed?
  phrasing_ops: 7
  slug: juniper-self-account-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API calls related to the alarm subscriptions for the currently connected user account.
  name: Juniper Networks Self Alarms API
  phrasing_intents:
  - id: listAlarmSubscriptions
    intent: List self alarm subscriptions
    question: Which self alarms am I subscribed to?
  phrasing_ops: 1
  slug: juniper-self-alarms-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Like many other API providers, it's also possible to generate API Tokens to be used (in HTTP Header) for authentication. An API token ties to a Admin with equal or less privileges. **Notes:** * an API
  name: Juniper Networks Self API Token API
  phrasing_intents:
  - id: listApiTokens
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: createApiToken
    intent: Create an API token
    question: How do I generate a new API key?
  - id: deleteApiToken
    intent: Delete an API token
    question: How do I revoke an API token I no longer use?
  - id: getApiToken
    intent: Get one API token
    question: What name and last used time does a specific API token have?
  - id: updateApiToken
    intent: Rename or relabel an API token
    question: Can I rename an API token I already created?
  phrasing_ops: 5
  slug: juniper-self-api-token-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API calls related to the audit logs subscriptions for the currently connected user account.
  name: Juniper Networks Self Audit Logs API
  phrasing_intents:
  - id: listSelfAuditLogs
    intent: List admin audit logs across all orgs
    question: What administrative actions has the current admin performed across all orgs?
  phrasing_ops: 1
  slug: juniper-self-audit-logs-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API calls related to Two Factor Authentication for the currently connected user account.
  name: Juniper Networks Self MFA API
  phrasing_intents:
  - id: generateSecretFor2faVerification
    intent: Generate a secret for self-service 2FA
    question: How do I generate a secret key for two-factor authentication through the self-service portal?
  - id: verifyTwoFactor
    intent: Verify a self-service 2FA code
    question: How do I verify a one-time code I generated in my authenticator app?
  phrasing_ops: 2
  slug: juniper-self-mfa-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'A Mist account can be linked to OAuth2 providers: 1. First, login with your Mist account 2. Obtain the Authorization URL for Linking 3. Obtain the authorization code by clicking / going through Author'
  name: Juniper Networks Self OAuth2 API
  phrasing_intents:
  - id: getOauth2UrlForLinking
    intent: Get an OAuth2 link URL for a provider
    question: How do I get the OAuth2 authorization URL to link my Mist account to a provider?
  - id: linkOauth2MistAccount
    intent: Link my Mist account to an OAuth2 provider
    question: How do I complete the OAuth2 linking of my Mist account to a provider?
  phrasing_ops: 2
  slug: juniper-self-oauth2-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the Advanced Anti Malware Profiles at the site level can be used to get the site derived profiles, meaning the org level configuration with the site variables resolved..
  name: Juniper Networks Sites Advanced Anti Malware Profiles API
  phrasing_intents:
  - id: listSiteAAMWProfilesDerived
    intent: List a site's derived anti-malware profiles
    question: Which derived Advanced Anti Malware Profiles are configured for a site?
  phrasing_ops: 1
  slug: juniper-sites-advanced-anti-malware-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Alarms are triggered based on certain events. Alarms could be configured using an [Orgs Alarm Template]($h/Orgs%20Alarm%20Templates/_overview).
  name: Juniper Networks Sites Alarms API
  phrasing_intents:
  - id: AckSiteMultipleAlarms
    intent: Acknowledge several site alarms at once
    question: How do I acknowledge a batch of alarms on a site?
  - id: ackSiteAllAlarms
    intent: Acknowledge all alarms on a site
    question: Can I acknowledge every alarm on a site in one call?
  - id: countSiteAlarms
    intent: Count alarms on a site
    question: How many alarms are on a site?
  - id: searchSiteAlarms
    intent: Search alarms on a site
    question: Which alarms are showing on a site?
  - id: unackSiteMultipleAlarms
    intent: Unacknowledge several site alarms at once
    question: How do I unacknowledge a batch of alarms on a site?
  - id: unackSiteAllAlarms
    intent: Clear all site alarms
    question: How do I unacknowledge every alarm at a site at once?
  - id: ackSiteAlarm
    intent: Acknowledge a site alarm
    question: Can I acknowledge a single alarm at a site?
  - id: unackSiteAlarm
    intent: Unacknowledge a site alarm
    question: Can I unacknowledge a single alarm at a site?
  phrasing_ops: 10
  slug: juniper-sites-alarms-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Sites Anomaly API from Juniper Networks — 3 operation(s) for sites anomaly.
  name: Juniper Networks Sites Anomaly API
  phrasing_intents:
  - id: getSiteAnomalyEventsForClient
    intent: Get a client's anomaly events for a metric
    question: How has a specific client performed on a given metric at a site?
  - id: getSiteAnomalyEventsForDevice
    intent: Get a device's anomaly events for a metric
    question: How has a specific device performed on a given metric at a site?
  - id: listSiteAnomalyEvents
    intent: List a site's anomaly events for a metric
    question: What anomalies has the site as a whole recorded for a metric?
  phrasing_ops: 3
  slug: juniper-sites-anomaly-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the Antivirus Profiles at the site level can be used to get the site derived profiles, meaning the org level configuration with the site variables resolved..
  name: Juniper Networks Sites Antivirus Profiles API
  phrasing_intents:
  - id: listSiteAntivirusProfilesDerived
    intent: List antivirus profiles derived for a site
    question: Which antivirus profiles are derived for my Mist site?
  phrasing_ops: 1
  slug: juniper-sites-antivirus-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: AP Templates are defining Wi-Fi and AP settings that can be assigned to Access Points based on different types of rules. Site AP Templates are created and managed at the site level and can only be ref
  name: Juniper Networks Sites AP Templates API
  phrasing_intents:
  - id: listSiteApTemplatesDerived
    intent: List derived access point templates for a site
    question: Which derived access point templates exist for my site?
  phrasing_ops: 1
  slug: juniper-sites-ap-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Applications contains a list of applications users are interested in monitoring / routing / policing
  name: Juniper Networks Sites Applications API
  phrasing_intents:
  - id: listSiteApps
    intent: List applications on a site
    question: Which applications are running on a Mist site?
  phrasing_ops: 1
  slug: juniper-sites-applications-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An Asset Filter is a feature that allows users to define specific criteria or conditions to filter and display only certain assets based on their attributes or properties. Site Asset Filters are creat
  name: Juniper Networks Sites Asset Filters API
  phrasing_intents:
  - id: listSiteAssetFilters
    intent: List BLE asset filters for a site
    question: Which BLE asset filters are set up on my Mist site?
  - id: createSiteAssetFilter
    intent: Create a BLE asset filter
    question: How do I filter BLE beacons seen by a site's access points?
  - id: deleteSiteAssetFilter
    intent: Delete a BLE asset filter
    question: How do I remove a beacon filter I no longer need?
  - id: getSiteAssetFilter
    intent: Get a BLE asset filter
    question: What RSSI and beacon settings does one asset filter use?
  - id: updateSiteAssetFilter
    intent: Update a BLE asset filter
    question: How do I change the RSSI threshold on an existing asset filter?
  phrasing_ops: 5
  slug: juniper-sites-asset-filters-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: An Asset refers to any equipment or item that is being tracked and monitored using Bluetooth Low Energy (BLE) beacon tags. This requires the Asset Visibility subscription.
  name: Juniper Networks Sites Assets API
  phrasing_intents:
  - id: listSiteAssets
    intent: List BLE assets at a site
    question: Which BLE beacons are deployed at a site?
  - id: createSiteAsset
    intent: Add a BLE asset to a site
    question: How do I add a BLE beacon to a site?
  - id: importSiteAssets
    intent: Import BLE assets into a site
    question: Can I bulk import BLE beacons into a site?
  - id: deleteSiteAsset
    intent: Delete a BLE asset from a site
    question: How do I remove a beacon from a site?
  - id: getSiteAsset
    intent: Get a BLE asset at a site
    question: What are the details of one beacon at a site?
  - id: updateSiteAsset
    intent: Update a BLE asset at a site
    question: How do I rename a beacon already at a site?
  - id: deleteSiteAssetImage
    intent: Remove an image from a site asset
    question: How do I remove the picture from a beacon at a site?
  - id: attachSiteAssetImage
    intent: Attach an image to a site asset
    question: Can I add a picture to a beacon at a site?
  phrasing_ops: 8
  slug: juniper-sites-assets-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Auto Map Assignment allows devices to be automatically assigned to maps based on their location data. These API calls can be used to manage, apply, and clear auto map assignments for devices at the si
  name: Juniper Networks Sites Auto Map Assignment API
  phrasing_intents:
  - id: applySiteAutoMapAssignment
    intent: Accept auto map assignments for a site
    question: How do I accept the automatically suggested maps for my site's access points?
  - id: cancelSiteAutoMapAssignment
    intent: Cancel an in-progress auto map assignment
    question: How do I stop auto map assignment that is still running?
  - id: getSiteAutoMapAssignmentStatus
    intent: Check a site's auto map assignment status
    question: What is the current status of auto map assignment for my site?
  - id: startSiteAutoMapAssignment
    intent: Start auto map assignment for a site
    question: How do I kick off automatic map assignment for my site?
  - id: clearSiteAutoMapAssignment
    intent: Reject auto map assignments for a site
    question: How do I reject the automatically suggested maps for my site?
  phrasing_ops: 5
  slug: juniper-sites-auto-map-assignment-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Sites Beacons API from Juniper Networks — 2 operation(s) for sites beacons.
  name: Juniper Networks Sites Beacons API
  phrasing_intents:
  - id: listSiteBeacons
    intent: List beacons in a site
    question: Which iBeacon and Eddystone beacons are deployed in my Mist site?
  - id: createSiteBeacon
    intent: Add a beacon to a site
    question: How do I add an iBeacon or Eddystone beacon to a site?
  - id: deleteSiteBeacon
    intent: Remove a beacon from a site
    question: How do I remove a beacon I no longer need from a site?
  - id: getSiteBeacon
    intent: Get a site beacon's details
    question: What UUID and power does a specific beacon in my site broadcast?
  - id: updateSiteBeacon
    intent: Update a beacon in a site
    question: Can I change an existing beacon's power or name?
  phrasing_ops: 5
  slug: juniper-sites-beacons-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: NAC Clients are devices connected to the network and authenticated by Juniper Mist Access Assurance.
  name: Juniper Networks Sites Clients - NAC API
  phrasing_intents:
  - id: countSiteNacClients
    intent: Count network access clients on a site
    question: How many devices are connected to a Mist site?
  - id: countSiteNacClientEvents
    intent: Count NAC client events at a site
    question: How many NAC client events happened at my site?
  - id: searchSiteNacClientEvents
    intent: Search NAC client events at a site
    question: What NAC client events happened at my site?
  - id: searchSiteNacClients
    intent: Search NAC clients at a site
    question: Which NAC clients are connected at my site?
  - id: sendSiteNacClientCoA
    intent: Send a change-of-authorization to a NAC client
    question: How do I kick a NAC client off the network?
  phrasing_ops: 5
  slug: juniper-sites-clients-nac-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: WAN Clients are devices connected to a Juniper SRX or SSX gateway monitor or managed by Mist
  name: Juniper Networks Sites Clients - Wan API
  phrasing_intents:
  - id: countSiteWanClientEvents
    intent: Count WAN client events at a site
    question: How many WAN client events happened at a site over a time range?
  - id: countSiteWanClients
    intent: Count WAN clients at a site
    question: How many WAN clients are connected at a site?
  - id: searchSiteWanClientEvents
    intent: Search WAN client events at a site
    question: Which WAN client events happened at a site for a given MAC address?
  - id: searchSiteWanClients
    intent: Search WAN clients at a site
    question: Which WAN clients are connected at a site, by IP or MAC?
  phrasing_ops: 4
  slug: juniper-sites-clients-wan-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Wired Clients are Wired devices connected to a Juniper switch monitored or managed by Mist.
  name: Juniper Networks Sites Clients - Wired API
  phrasing_intents:
  - id: countSiteWiredClients
    intent: Count wired clients on a site
    question: How many wired clients are connected to my Mist site?
  - id: searchSiteWiredClients
    intent: Search wired clients on a site
    question: Which wired clients are connected to my site right now?
  phrasing_ops: 2
  slug: juniper-sites-clients-wired-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Wireless Clients are Wi-Fi devices connected to a Juniper Mist Access Point.
  name: Juniper Networks Sites Clients - Wireless API
  phrasing_intents:
  - id: countSiteWirelessClients
    intent: Count wireless clients connected to a site
    question: How many wireless clients are connected to my site right now?
  - id: countSiteWirelessClientEvents
    intent: Count wireless client events for a site
    question: How many wireless client association or disassociation events happened at my site?
  - id: searchSiteWirelessClientEvents
    intent: Search wireless client events for a site
    question: Can I find every wireless client disassociation event at my site over the last day?
  - id: searchSiteWirelessClients
    intent: Search wireless clients connected to a site
    question: Which wireless clients are connected to my site right now?
  - id: countSiteWirelessClientSessions
    intent: Count wireless client sessions for a site
    question: How many wireless client sessions are active at my site?
  - id: searchSiteWirelessClientSessions
    intent: Search wireless client sessions for a site
    question: Can I see every wireless client session at my site?
  - id: getSiteEventsForClient
    intent: Get wireless client events for one device
    question: Can I see the wireless client events for a single device at my site?
  phrasing_ops: 7
  slug: juniper-sites-clients-wireless-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the Device Profiles at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved..
  name: Juniper Networks Sites Device Profiles API
  phrasing_intents:
  - id: listSiteDeviceProfilesDerived
    intent: List a site's derived device profiles
    question: Which device profiles are derived for a Mist site?
  phrasing_ops: 1
  slug: juniper-sites-device-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Mist provides many ways (device_type specific template, site template, device profile, per-device) to configure devices for different kind of scenarios. The precedence goes from most specific to least
  name: Juniper Networks Sites Devices API
  phrasing_intents:
  - id: listSiteDevices
    intent: List devices in a site
    question: What access points and gateways are in my Mist site?
  - id: countSiteDeviceConfigHistory
    intent: Count device config history entries
    question: How many times has a device's configuration changed in a time window?
  - id: searchSiteDeviceConfigHistory
    intent: Search device config history
    question: When did a device's configuration last change?
  - id: countSiteDevices
    intent: Count devices in a site
    question: How many devices does my site have?
  - id: countSiteDeviceEvents
    intent: Count device events in a site
    question: How many device events happened in my site last week?
  - id: searchSiteDeviceEvents
    intent: Search device events in a site
    question: What events happened on a specific device in my site?
  - id: exportSiteDevices
    intent: Export device inventory for a site
    question: Can I download the device inventory for a site as a file?
  - id: setSiteDevicesGbpTag
    intent: Set a GBP tag on multiple devices
    question: How do I tag several devices with the same Group-Based Policy tag?
  phrasing_ops: 16
  slug: juniper-sites-devices-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Call for 3rd party devices
  name: Juniper Networks Sites Devices - Others API
  phrasing_intents:
  - id: listSiteOtherDevices
    intent: List third-party devices discovered in a site
    question: Which third-party devices have been discovered in my site but aren't in the managed Mist inventory?
  - id: countSiteOtherDeviceEvents
    intent: Count third-party device events in a site
    question: How many third-party device events happened in my site last week?
  - id: searchSiteOtherDeviceEvents
    intent: Search third-party device events in a site
    question: What third-party device events happened on a specific MAC in my site?
  phrasing_ops: 3
  slug: juniper-sites-devices-others-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls specific to manage (form/delete) the SRX/SSR Clusters
  name: Juniper Networks Sites Devices - WAN Cluster API
  phrasing_intents:
  - id: deleteSiteDeviceHaCluster
    intent: Delete an HA cluster
    question: How do I remove the high availability cluster from a device?
  - id: GetSiteDeviceHaClusterNode
    intent: Get the HA cluster of a device
    question: Which nodes are in the high availability cluster of a gateway?
  - id: createSiteDeviceHaCluster
    intent: Create an HA cluster for a device
    question: How do I set up high availability between two gateways?
  phrasing_ops: 3
  slug: juniper-sites-devices-wan-cluster-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls specific to the Juniper Switches managed by Mist
  name: Juniper Networks Sites Devices - Wired API
  phrasing_intents:
  - id: deleteSiteLocalSwitchPortConfig
    intent: Remove switch port local overrides
    question: How do I clear local port overrides and fall back to the device's planned configuration?
  - id: updateSiteLocalSwitchPortConfig
    intent: Override switch port settings locally
    question: How do I change a switch port's configuration without touching the switch itself?
  phrasing_ops: 2
  slug: juniper-sites-devices-wired-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls specific to the Juniper Switches Virtual Chassis managed by Mist
  name: Juniper Networks Sites Devices - Wired - Virtual Chassis API
  phrasing_intents:
  - id: changeSiteSwitchVcPortMode
    intent: Change a switch's VCP port mode
    question: Can I change which ports on a switch act as VCP ports?
  - id: deleteSiteVirtualChassis
    intent: Convert a VC switch back to standalone
    question: What happens to a switch when its virtual chassis is removed?
  - id: getSiteDeviceVirtualChassis
    intent: Get a switch's virtual chassis status
    question: Is my switch part of a virtual chassis, and what does the topology look like?
  - id: createSiteVirtualChassis
    intent: Form a new virtual chassis
    question: How do I form a virtual chassis between two switches with dedicated VC ports?
  - id: updateSiteVirtualChassisMember
    intent: Add, remove or renumber virtual chassis members
    question: How do I add a member switch to an existing wired virtual chassis?
  - id: convertSiteVirtualChassisToVirtualMac
    intent: Convert an FPC0-based VC to a virtual MAC VC
    question: Can I convert an FPC0-based virtual chassis to a virtual MAC VC?
  - id: setSiteVcPort
    intent: Set VC ports on a switch
    question: How do I set which ports on a switch are used for the virtual chassis?
  phrasing_ops: 7
  slug: juniper-sites-devices-wired-virtual-chassis-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls specific to the Mist Access Points
  name: Juniper Networks Sites Devices - Wireless API
  phrasing_intents:
  - id: listSiteDeviceRadioChannels
    intent: List allowed Wi-Fi radio channels
    question: Which Wi-Fi channels are allowed on my access points?
  - id: getSiteDeviceIotPort
    intent: Read IoT pin states on an access point
    question: What is the current state of each IoT pin on my access point?
  - id: setSiteDeviceIotPort
    intent: Set IoT pin states on an access point
    question: Can I turn an IoT pin on or off from the API?
  - id: startSiteDeviceZigbeeEventTrail
    intent: Start a Zigbee event trail on an AP
    question: Can I stream Zigbee join events from an access point?
  - id: stopSiteDeviceZigbeeJoin
    intent: Block new Zigbee devices from joining
    question: How do I close the Zigbee network to new devices?
  - id: enableSiteDeviceZigbeeJoin
    intent: Allow Zigbee devices to join an AP
    question: How do I open the Zigbee network to new devices for a set time?
  - id: kickSiteDeviceZigbeeClients
    intent: Kick Zigbee devices from an AP
    question: Can I disconnect specific Zigbee devices from an access point?
  - id: startSiteDeviceZigbeePacketTrail
    intent: Start a Zigbee packet capture on an AP
    question: Can I capture Zigbee packets from an access point?
  phrasing_ops: 8
  slug: juniper-sites-devices-wireless-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'Site events are issues or incidents that affect site-assigned access points (aps) and radius, dhcp, and dns servers. They can be investigated and monitored using the insights dashboard in the juniper '
  name: Juniper Networks Sites Events API
  phrasing_intents:
  - id: listSiteRoamingEvents
    intent: List fast roaming events for a site
    question: Did any client fast roam on my site recently?
  - id: countSiteSystemEvents
    intent: Count a site's system events
    question: How many system events has my site generated?
  - id: searchSiteSystemEvents
    intent: Search a site's system events
    question: What system events happened on my site in a given time range?
  phrasing_ops: 3
  slug: juniper-sites-events-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: EVPN allows an alternative but more efficient LAN architecture utilizing VxLAN / MP-BGP - separating control plane (MAC / IP Learning) from forwarding plane. In our implementation, following the steps
  name: Juniper Networks Sites EVPN Topologies API
  phrasing_intents:
  - id: listSiteEvpnTopologies
    intent: List a site's EVPN topologies
    question: Which EVPN topologies exist for a site?
  - id: createSiteEvpnTopology
    intent: Build an EVPN topology for a site
    question: How do I build a CLOS or 2-tier EVPN topology for a site?
  - id: deleteSiteEvpnTopology
    intent: Delete an EVPN topology
    question: Can I remove an EVPN topology from a site?
  - id: getSiteEvpnTopology
    intent: Get one EVPN topology
    question: What switches and options are in a specific EVPN topology?
  - id: updateSiteEvpnTopology
    intent: Update an EVPN topology
    question: Can I change the switches in an existing EVPN topology?
  phrasing_ops: 5
  slug: juniper-sites-evpn-topologies-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the Gateway Templates at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved..
  name: Juniper Networks Sites Gateway Templates API
  phrasing_intents:
  - id: listSiteGatewayTemplatesDerived
    intent: List a site's derived gateway templates
    question: Which gateway templates are derived for a site?
  phrasing_ops: 1
  slug: juniper-sites-gateway-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Guests are users who are accessing the wi-fi network as a temporary or non-permanent visitor.
  name: Juniper Networks Sites Guests API
  phrasing_intents:
  - id: listSiteAllGuestAuthorizations
    intent: List guest authorizations on a site
    question: Who has been authorized to use guest Wi-Fi at my site?
  - id: countSiteGuestAuthorizations
    intent: Count guest authorizations at a site
    question: How many guests have been authorized at my site?
  - id: listSiteAllGuestAuthorizationsDerived
    intent: List derived guest authorizations
    question: What guest authorizations were derived from other sites?
  - id: searchSiteGuestAuthorization
    intent: Search guest authorizations at a site
    question: Which guests at my site used a particular authentication method?
  - id: deleteSiteGuestAuthorization
    intent: Delete a guest authorization
    question: How do I revoke a guest's Wi-Fi authorization?
  - id: getSiteGuestAuthorization
    intent: Get one guest authorization
    question: What are the details of a specific guest authorization?
  - id: updateSiteGuestAuthorization
    intent: Update a guest authorization
    question: How do I extend a guest's Wi-Fi authorization?
  phrasing_ops: 7
  slug: juniper-sites-guests-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the IDP Profiles at the site level can be used to get the site derived profiles, meaning the org level configuration with the site variables resolved..
  name: Juniper Networks Sites IDP Profiles API
  phrasing_intents:
  - id: listSiteIdpProfilesDerived
    intent: List derived IDP profiles for a site
    question: Which derived identity provider profiles exist for a site?
  phrasing_ops: 1
  slug: juniper-sites-idp-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Insights is a feature that provides an overview of network experience across the entire site, access points, or clients. It offers useful information about current conditions, such as telemetry data f
  name: Juniper Networks Sites Insights API
  phrasing_intents:
  - id: getSiteInsightMetrics
    intent: Get site-wide insight metrics
    question: How many clients and access points does my site have right now?
  - id: getSiteInsightMetricsForAP
    intent: Get insight metrics for an access point
    question: What are the client counts and stress levels of one access point?
  - id: getSiteInsightMetricsForClient
    intent: Get insight metrics for a client
    question: Which apps is a specific client using most?
  - id: getSiteInsightMetricsForDevice
    intent: Get insight metrics for a device port
    question: What are the RX and TX bytes on a switch port?
  - id: getSiteInsightMetricsForGateway
    intent: Get insight metrics for a gateway
    question: What are the inbound and outbound speeds of a gateway?
  - id: getSiteInsightMetricsForMxEdge
    intent: Get insight metrics for an MxEdge port
    question: What are the RX and TX bytes on an MxEdge port?
  - id: getSiteInsightMetricsForSwitch
    intent: Get a switch port metric
    question: How has a switch port's RX bytes trended over time?
  phrasing_ops: 7
  slug: juniper-sites-insights-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'JSE stands for Juniper Secure Edge and it is a feature within the Mist UI that allows customers to configure Secure Cloud Connectors. With JSE, users can establish a tunnel via IPSec protocol and use '
  name: Juniper Networks Sites JSE API
  phrasing_intents:
  - id: getSiteJseInfo
    intent: List JSE orgs for a site
    question: Which JSE orgs are configured for my Mist site?
  phrasing_ops: 1
  slug: juniper-sites-jse-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the Licenses at the site level can be used to get license usages for a specific site.
  name: Juniper Networks Sites Licenses API
  phrasing_intents:
  - id: getSiteLicenseUsage
    intent: See how many licenses a site needs
    question: How many licenses does a site need based on its features?
  phrasing_ops: 1
  slug: juniper-sites-licenses-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Location Diagnostics allows users to retrieve and analyze coverage and performance data for mist access points (aps) and devices.
  name: Juniper Networks Sites Location API
  phrasing_intents:
  - id: getSiteBeamCoverageOverview
    intent: Get beam coverage for a map
    question: How do I see where each access point beams on a map?
  - id: getSiteMachineLearningCurrentStat
    intent: Get current ML stats for APs
    question: What are the current machine learning model parameters for each access point?
  - id: getSiteDefaultPlfForModels
    intent: Get default path-loss models
    question: What default path-loss models does the location system use?
  - id: clearSiteMlOverwriteForDevice
    intent: Clear ML overwrite for an access point
    question: How do I remove the ML overwrite on a single access point?
  - id: overwriteSiteMlForDevice
    intent: Overwrite ML for an access point
    question: Can I force a specific ML model on one access point?
  - id: clearSiteMlOverwriteForMap
    intent: Clear ML overwrite for a map
    question: How do I remove the ML overwrite on a whole map?
  - id: overwriteSiteMlForMap
    intent: Overwrite ML for a map
    question: Can I overwrite the ML model for an entire map?
  - id: resetSiteMlStatsByMap
    intent: Reset ML stats for a map
    question: Can I reset the machine learning stats for a map?
  phrasing_ops: 8
  slug: juniper-sites-location-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Map Stacks are a way to group multiple maps together within a site, typically representing different floors or levels in a building. Map Stacks help organize and manage floorplans for multi-story buil
  name: Juniper Networks Sites Map Stacks API
  phrasing_intents:
  - id: listSiteMapStacks
    intent: List a site's map stacks
    question: Which map stacks exist on a Mist site?
  - id: createSiteMapStack
    intent: Create a site map stack
    question: How do I create a new map stack for a site?
  phrasing_ops: 2
  slug: juniper-sites-map-stacks-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A Site Map is a visual representation of the layout and structure of a location, such as a building or campus. It includes accurate information about the placement, positions, heights, and orientation
  name: Juniper Networks Sites Maps API
  phrasing_intents:
  - id: listSiteMaps
    intent: List a site's maps
    question: Which maps exist for a site?
  - id: createSiteMap
    intent: Create a site map
    question: How do I add a new map to a site?
  - id: startSiteMapsAutoGeofence
    intent: Auto-detect geofences for all site maps
    question: Can the system auto-detect building boundaries across every map at a site?
  - id: importSiteMaps
    intent: Import a floorplan file into a site
    question: How do I import an Ekahau or iBwave floorplan into a site?
  - id: deleteSiteMap
    intent: Delete a site map
    question: How do I remove a map from a Mist site?
  - id: getSiteMap
    intent: Get a site map's details
    question: What are the dimensions and orientation of a site map?
  - id: updateSiteMap
    intent: Update a site map
    question: How do I change the name or orientation of an existing site map?
  - id: startSiteMapAutoGeofence
    intent: Auto-detect geofences on one map
    question: Can the system detect the building boundary on a single map?
  phrasing_ops: 13
  slug: juniper-sites-maps-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: '### AP Auto-Placement AP Auto-Placement is a feature in Juniper Mist wireless assurance that automatically determines and sets the positions of Access Points (APs) on a floorplan. It saves time and si'
  name: Juniper Networks Sites Maps - Auto-placement API
  phrasing_intents:
  - id: acceptSiteApLocalizationData
    intent: Accept cached auto-placement values
    question: How do I commit the cached auto-placement and auto-orientation values for access points on a map?
  - id: deleteSiteApAutoOrientation
    intent: Stop auto-orientation on a map
    question: How do I stop auto-orientation on a map?
  - id: getSiteApAutoOrientation
    intent: Check the auto-orientation status of a map
    question: Is auto-orientation currently running on a map?
  - id: startSiteApAutoOrientation
    intent: Start auto-orientation on a map
    question: How do I trigger auto-orientation for a map?
  - id: deleteSiteApAutoplacement
    intent: Stop auto-placement on a map
    question: How do I stop auto-placement on a map?
  - id: getSiteApAutoPlacement
    intent: Check the auto-placement status of a map
    question: Has auto-placement finished on a map?
  - id: runSiteApAutoplacement
    intent: Start auto-placement on a map
    question: How do I trigger auto-placement for a map?
  - id: clearSiteApAutoOrient
    intent: Clear auto-orientation values for APs
    question: How do I destroy the auto-orientation values for specific access points?
  phrasing_ops: 10
  slug: juniper-sites-maps-auto-placement-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The auto zones service is a map parsing service that uses map image data to suggest spaces to designate as location zones.
  name: Juniper Networks Sites Maps - Auto-Zone API
  phrasing_intents:
  - id: deleteSiteMapAutoZone
    intent: Stop auto zones on a map
    question: How do I cancel auto zones processing on a map?
  - id: getSiteMapAutoZoneStatus
    intent: Check the auto zones service status for a map
    question: Is the auto zones service running for my map?
  - id: startSiteMapAutoZone
    intent: Start auto zones on a map
    question: How do I kick off auto zones on a map that has an image?
  phrasing_ops: 3
  slug: juniper-sites-maps-auto-zone-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Marvis Config Actions are config changes injected by Marvis into network devices. These actions can be searched, counted, deleted, and given feedback.
  name: Juniper Networks Sites Marvis Configs API
  phrasing_intents:
  - id: countSiteMarvisConfigActions
    intent: Count Marvis config actions
    question: How many Marvis config actions were taken on a site?
  - id: searchSiteMarvisConfigActions
    intent: Search Marvis config actions
    question: Which Marvis config actions were taken on a site?
  - id: deleteSiteMarvisConfigAction
    intent: Delete a Marvis config action
    question: Can I undo a Marvis config action by deleting it?
  - id: submitSiteMarvisConfigFeedback
    intent: Mark a Marvis config action as invalid
    question: Can I tell Marvis that a config action was wrong?
  phrasing_ops: 4
  slug: juniper-sites-marvis-configs-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: MxEdges (Mist Edges) at the site level are deployed to tunnel traffic at each site due to network constraints or security concerns. They can be assigned to a specific site and configured to provide tu
  name: Juniper Networks Sites MxEdges API
  phrasing_intents:
  - id: listSiteMxEdges
    intent: List Mist Edges at a site
    question: Which Mist Edge appliances are deployed at my site?
  - id: countSiteMxEdgeEvents
    intent: Count Mist Edge events by attribute
    question: How many Mist Edge events happened in a time window?
  - id: searchSiteMistEdgeEvents
    intent: Search Mist Edge events
    question: What Mist Edge events happened on a specific appliance?
  - id: deleteSiteMxEdge
    intent: Delete a Mist Edge at a site
    question: How do I remove a Mist Edge from my site?
  - id: getSiteMxEdge
    intent: Get a Mist Edge at a site
    question: What settings does a Mist Edge at my site have?
  - id: updateSiteMxEdge
    intent: Update a Mist Edge at a site
    question: How do I rename a Mist Edge at my site?
  - id: uploadSiteMxEdgeSupportFiles
    intent: Upload support files for a Mist Edge
    question: How do I upload logs or support files for a Mist Edge?
  phrasing_ops: 7
  slug: juniper-sites-mxedges-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The NAC IDP allows users to integrate with various Identity Providers (IDPs) to enhance authentication and access control. Admins can configure identity providers such as microsoft EntraID, okta workf
  name: Juniper Networks Sites NAC Fingerprints API
  phrasing_intents:
  - id: countSiteClientFingerprints
    intent: Count client fingerprints seen on a site
    question: How many different device families have connected to my site recently?
  - id: searchSiteClientFingerprints
    intent: Search client fingerprints seen on a site
    question: Which devices have connected to my site, and what OS do they run?
  phrasing_ops: 2
  slug: juniper-sites-nac-fingerprints-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the Network Templates at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved.
  name: Juniper Networks Sites Network Templates API
  phrasing_intents:
  - id: listSiteNetworkTemplatesDerived
    intent: List a site's derived network templates
    question: Which network templates are derived for a site?
  phrasing_ops: 1
  slug: juniper-sites-network-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the Networks at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved.
  name: Juniper Networks Sites Networks API
  phrasing_intents:
  - id: listSiteNetworksDerived
    intent: List derived networks for a site
    question: Which derived networks exist for a Mist site?
  phrasing_ops: 1
  slug: juniper-sites-networks-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A multi PSK (Pre-Shared Key) is a feature that allows the use of multiple PSKs for securing network connections. It provides a simple and comprehensive way to onboard client devices without relying on
  name: Juniper Networks Sites Psks API
  phrasing_intents:
  - id: listSitePsks
    intent: List a site's PSKs
    question: What Wi-Fi passwords are set up on my site?
  - id: createSitePsk
    intent: Create a site Wi-Fi password
    question: How do I add a Wi-Fi password for a guest network?
  - id: updateSiteMultiplePsks
    intent: Update many site PSKs at once
    question: Can I rotate several site Wi-Fi passwords in one call?
  - id: importSitePsks
    intent: Import site PSKs from a file
    question: Can I bulk import Wi-Fi passwords from a CSV?
  - id: deleteSitePsk
    intent: Delete a site PSK
    question: Can I remove a Wi-Fi password from a site?
  - id: getSitePsk
    intent: Get a site PSK
    question: What passphrase and expiry does one site password have?
  - id: updateSitePsk
    intent: Update a site PSK
    question: Can I change the passphrase of one site Wi-Fi password?
  phrasing_ops: 7
  slug: juniper-sites-psks-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the RF Templates at the site level can be used to get the site derived configuration, meaning the org level configuration with the site variables resolved..
  name: Juniper Networks Sites RF Templates API
  phrasing_intents:
  - id: listSiteRfTemplatesDerived
    intent: List a site's derived RF templates
    question: Which derived RF templates does a Mist site have?
  phrasing_ops: 1
  slug: juniper-sites-rf-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Rf Diags is a feature in Juniper Mist location services that allows users to replay recorded sessions of the RF (radio frequency) environment. It enables users to gain an understanding of current issu
  name: Juniper Networks Sites Rfdiags API
  phrasing_intents:
  - id: getSiteSiteRfdiagRecording
    intent: List RF Glass recordings on a site
    question: Which RF Glass recordings have been captured at a site?
  - id: startSiteRecording
    intent: Start an RF Glass recording
    question: How do I start an RF Glass recording on a site?
  - id: deleteSiteRfdiagRecording
    intent: Delete an RF Glass recording
    question: How do I delete an RF Glass recording?
  - id: getSiteRfdiagRecording
    intent: Get an RF Glass recording
    question: What are the details of one RF Glass recording?
  - id: updateSiteRfdiagRecording
    intent: Rename or extend an RF Glass recording
    question: Can I rename an RF Glass recording that is already in progress?
  - id: downloadSiteRfdiagRecording
    intent: Download an RF Glass recording
    question: Can I download the raw RF Glass recording events?
  - id: stopSiteRfdiagRecording
    intent: Stop an active RF Glass recording
    question: How do I stop an RF Glass recording that is still running?
  phrasing_ops: 7
  slug: juniper-sites-rfdiags-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'Rogues are unauthorized wireless access points that are installed on a network without authorization. They can be connected to the LAN via an ethernet cable, similar to a pc, and are typically set up '
  name: Juniper Networks Sites Rogues API
  phrasing_intents:
  - id: listSiteRogueAPs
    intent: List rogue and neighbor access points
    question: Which rogue access points are showing up on my site?
  - id: listSiteRogueClients
    intent: List rogue clients seen on the site
    question: Which rogue clients have connected to my site's network?
  - id: countSiteRogueEvents
    intent: Count rogue events by attribute
    question: How many rogue events happened on my site, grouped by SSID?
  - id: searchSiteRogueEvents
    intent: Search rogue events
    question: Can I search rogue events by SSID or BSSID?
  - id: getSiteRogueAP
    intent: Get details of one rogue access point
    question: What details are known about a specific rogue access point?
  phrasing_ops: 5
  slug: juniper-sites-rogues-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: RRM, or Radio Resource Management, is a tool used by large multi-site organizations to efficiently manage their RF spectrum. It involves making decisions on channel and power settings for access point
  name: Juniper Networks Sites RRM API
  phrasing_intents:
  - id: getSiteChannelScores
    intent: Get 802.11 channel scores for a site
    question: What channel scores did my site's radios report over a time range?
  - id: getSiteCurrentChannelPlanning
    intent: Get a site's current channel planning
    question: What channel planning is a site currently using?
  - id: getSiteCurrentRrmConsiderations
    intent: Get RRM considerations for an AP on a band
    question: What RRM considerations are an access point's radios using on a given band?
  - id: listSiteRrmEvents
    intent: List RRM events for a site
    question: What RRM events happened at a site recently?
  - id: listSiteCurrentRrmNeighbors
    intent: List current RRM observed neighbors
    question: Which neighboring radios are currently seen on a site's band?
  phrasing_ops: 5
  slug: juniper-sites-rrm-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: RSSI Zones are zones based on the RSSI (Received Signal Strength Indicator, i.e. the power of the signal received by the Access Points from the Wireless Clients).
  name: Juniper Networks Sites RSSI Zones API
  phrasing_intents:
  - id: listSiteRssiZones
    intent: List RSSI zones at a site
    question: Which RSSI zones are defined for my site?
  - id: createSiteRssiZone
    intent: Create an RSSI zone
    question: How do I define a new RSSI zone for my site?
  - id: deleteSiteRssiZone
    intent: Delete an RSSI zone
    question: How do I remove an RSSI zone I no longer need?
  - id: getSiteRssiZone
    intent: Get an RSSI zone
    question: What devices and thresholds make up a specific RSSI zone?
  - id: updateSiteRssiZone
    intent: Update an RSSI zone
    question: Can I change the devices or thresholds in an existing RSSI zone?
  phrasing_ops: 5
  slug: juniper-sites-rssi-zones-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Sky ATP Secintel Profile
  name: Juniper Networks Sites SecIntel Profiles API
  phrasing_intents:
  - id: listSiteSecIntelProfilesDerived
    intent: List derived Sky-ATP security profiles for a site
    question: Which derived Sky-ATP security profiles are configured on a Mist site?
  phrasing_ops: 1
  slug: juniper-sites-secintel-profiles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the Service Policies at the site level can be used to get the site derived configuration, meaning the merge between the site level configuration and the org level configuration.
  name: Juniper Networks Sites Service Policies API
  phrasing_intents:
  - id: listSiteServicePoliciesDerived
    intent: List a site's derived service policies
    question: What service policies are in effect for a site, resolved?
  phrasing_ops: 1
  slug: juniper-sites-service-policies-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A Service represents an a traffic destination or an application that network users connect to. They are associated with users and networks and are used in application policies to permit or deny access
  name: Juniper Networks Sites Services API
  phrasing_intents:
  - id: listSiteServicesDerived
    intent: List derived services for a site
    question: Which derived services are configured on my Mist site?
  - id: countSiteServicePathEvents
    intent: Count service path events
    question: How many service path events happened on a site?
  - id: searchSiteServicePathEvents
    intent: Search service path events
    question: What caused a service path to go down on my site?
  phrasing_ops: 3
  slug: juniper-sites-services-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Site settings refer to the configuration and management of of site within a Mist Organization. These settings include access point settings, firmware upgrade schedules, and various features such as lo
  name: Juniper Networks Sites Setting API
  phrasing_intents:
  - id: getSiteSetting
    intent: Get a site's configuration settings
    question: What access control policies and DNS servers are configured for my site?
  - id: updateSiteSettings
    intent: Update a site's configuration settings
    question: How do I change the site's DNS servers or NTP servers?
  - id: deleteSiteWirelessClientsBlocklist
    intent: Clear the wireless client blacklist
    question: How do I clear all blocked wireless clients from a site?
  - id: createSiteWirelessClientsBlocklist
    intent: Block wireless clients by MAC address
    question: How do I block a list of rogue wireless clients by MAC address?
  - id: getSiteSettingDerived
    intent: Get a site's merged derived settings
    question: What would a site's settings look like after merging its settings with its org templates?
  - id: deleteSiteWatchedStations
    intent: Clear the wireless client watched list
    question: How do I stop watching all wireless clients on a site?
  - id: createSiteWatchedStations
    intent: Mark wireless clients as watched
    question: How do I mark certain wireless clients as watched stations?
  - id: deleteSiteWirelessClientsAllowlist
    intent: Clear the wireless client whitelist
    question: How do I clear all allowed wireless clients from a site?
  phrasing_ops: 9
  slug: juniper-sites-setting-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The API Endpoints for the Site Templates at the site level can be used to get the site derived configuration, meaning the org level configuration with the site variables resolved..
  name: Juniper Networks Sites Site Templates API
  phrasing_intents:
  - id: listSiteSiteTemplatesDerived
    intent: List derived site templates for a site
    question: Which site templates were derived from a site's configuration?
  phrasing_ops: 1
  slug: juniper-sites-site-templates-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: SkyATP is a cloud-based solution that provides advanced threat protection for network security. It allows security analysts to update their defense against new attack techniques in real-time and distr
  name: Juniper Networks Sites Skyatp API
  phrasing_intents:
  - id: countSiteSkyatpEvents
    intent: Count SkyATP events by attribute
    question: How many SkyATP events happened at my site in a given time range?
  - id: searchSiteSkyatpEvents
    intent: Search SkyATP events at a site
    question: Which SkyATP events were detected at my site?
  phrasing_ops: 2
  slug: juniper-sites-skyatp-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Site SLEs, or Service-Level Expectations, are metrics used to monitor and report on the user experience of a Wireless, Wired or Wan network. They are generated through data science and machine learnin
  name: Juniper Networks Sites SLEs API
  phrasing_intents:
  - id: getSiteSleClassifierDetails
    intent: Get SLE classifier details (deprecated)
    question: Is there an older endpoint that returns details for one SLE classifier?
  - id: getSiteSleClassifierSummaryTrend
    intent: Get an SLE classifier summary trend
    question: How has a SLE classifier's summary changed over time?
  - id: listSiteSleMetricClassifiers
    intent: List SLE classifiers for a metric
    question: Which classifiers exist for a given SLE metric?
  - id: getSiteSleHistogram
    intent: Get an SLE metric histogram
    question: What does the distribution of an SLE metric look like over time?
  - id: getSiteSleImpactSummary
    intent: Get SLE impact counts by classifier
    question: Which devices or clients are most impacted by an SLE?
  - id: listSiteSleImpactedApplications
    intent: List impacted WAN applications
    question: Which WAN applications are affected by an SLE?
  - id: listSiteSleImpactedAps
    intent: List impacted wireless access points
    question: Which access points are affected by a wireless SLE?
  - id: listSiteSleImpactedChassis
    intent: List impacted switches or gateways
    question: Which switches or gateways are impacted by a wired or WAN SLE?
  phrasing_ops: 19
  slug: juniper-sites-sles-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Spectrum Analysis feature provides insights into the radio frequency environment, helping to identify interference and optimize wireless network performance. It allows users to monitor and analyze
  name: Juniper Networks Sites Spectrum Analysis API
  phrasing_intents:
  - id: getSiteRunningSpectrumAnalysis
    intent: Get the site's running spectrum analysis
    question: Is a spectrum analysis currently running on my site?
  - id: initiateSiteAnalyzeSpectrum
    intent: Start a spectrum analysis on a site
    question: How do I start a spectrum scan on a site?
  - id: listSiteSpectrumAnalysis
    intent: List past spectrum analyses for a site
    question: What spectrum analyses have been run on a site?
  phrasing_ops: 3
  slug: juniper-sites-spectrum-analysis-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The stats are providing access to raw data about a specific type of entities.
  name: Juniper Networks Sites Stats API
  phrasing_intents:
  - id: getSiteStats
    intent: Get a site's stats
    question: How do I get the stats for a Mist site?
  phrasing_ops: 1
  slug: juniper-sites-stats-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve the stats of the Applications used on side
  name: Juniper Networks Sites Stats - Apps API
  phrasing_intents:
  - id: countSiteApps
    intent: Count applications by attribute
    question: How many applications are running on a site?
  phrasing_ops: 1
  slug: juniper-sites-stats-apps-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Sites Stats - Assets API from Juniper Networks — 7 operation(s) for sites stats - assets.
  name: Juniper Networks Sites Stats - Assets API
  phrasing_intents:
  - id: listSiteAssetsStats
    intent: List BLE asset statistics for a site
    question: How many BLE devices were detected at my site over the last week?
  - id: countSiteAssets
    intent: Count assets by a field
    question: How many unique BLE devices does my site have?
  - id: searchSiteAssets
    intent: Search BLE asset statistics
    question: Which BLE beacons were detected by a specific AP or RSSI range?
  - id: getSiteAssetStats
    intent: Get statistics for one asset
    question: What statistics are available for a single BLE asset?
  - id: listSiteDiscoveredAssets
    intent: List BLE devices not matched to assets
    question: Which BLE devices were detected but not matched to any asset?
  - id: getSiteAssetsOfInterest
    intent: List assets matching filters
    question: Which BLE beacons match my asset or asset filter?
  - id: getSiteDiscoveredAssetByMap
    intent: List discovered devices on a map
    question: Which BLE devices were discovered on a specific map?
  phrasing_ops: 7
  slug: juniper-sites-stats-assets-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Sites Stats - Beacons API from Juniper Networks — 1 operation(s) for sites stats - beacons.
  name: Juniper Networks Sites Stats - Beacons API
  phrasing_intents:
  - id: listSiteBeaconsStats
    intent: Get beacon statistics for a site
    question: How many beacons are active at a site over a time range?
  phrasing_ops: 1
  slug: juniper-sites-stats-beacons-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve BGP Peers statistics of the Site Wen Edge Gateways at the Site level
  name: Juniper Networks Sites Stats - BGP Peers API
  phrasing_intents:
  - id: countSiteBgpStats
    intent: Count BGP peers at a site
    question: How many BGP peers are up at a site?
  - id: searchSiteBgpStats
    intent: Search BGP peer statistics at a site
    question: How do I see BGP peer statistics for a site over a time range?
  phrasing_ops: 2
  slug: juniper-sites-stats-bgp-peers-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve the stats of the calls (Zoom/Teams) detected by Mist
  name: Juniper Networks Sites Stats - Calls API
  phrasing_intents:
  - id: troubleshootSiteCall
    intent: Troubleshoot a single call
    question: How do I troubleshoot a specific client call in a meeting?
  - id: countSiteCalls
    intent: Count calls by attribute
    question: How many calls did each client make at my site?
  - id: searchSiteCalls
    intent: Search calls at a site
    question: Which calls happened at a site during a time range?
  - id: getSiteCallsSummary
    intent: Summarize calls at a site
    question: What are the overall call stats for a site?
  - id: listSiteTroubleshootCalls
    intent: List calls troubleshooted at a site
    question: Which calls were troubleshooted at a site?
  phrasing_ops: 5
  slug: juniper-sites-stats-calls-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: SDK Clients are devices that have installed an application using the Mist Software Development Kit (SDK). These clients can provide specific data and information that is not available without the inst
  name: Juniper Networks Sites Stats - Clients SDK API
  phrasing_intents:
  - id: getSiteSdkStatsByMap
    intent: List SDK client stats per map
    question: Which SDK clients are connected to each map in my site?
  - id: getSiteSdkStats
    intent: Get stats for one SDK client
    question: What are the stats for a specific SDK client?
  phrasing_ops: 2
  slug: juniper-sites-stats-clients-sdk-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve the stats of the wireless clients detected (connected or not connected) on this site.
  name: Juniper Networks Sites Stats - Clients Wireless API
  phrasing_intents:
  - id: listSiteWirelessClientsStats
    intent: List all wireless client stats for a site
    question: Which wireless clients are connected to my site right now?
  - id: getSiteWirelessClientStats
    intent: Get stats for one wireless client
    question: How much bandwidth is a specific wireless client using?
  - id: getSiteWirelessClientsStatsByMap
    intent: List wireless clients on a map
    question: Which wireless clients are on a particular map?
  - id: listSiteUnconnectedClientStats
    intent: List unconnected client locations on a map
    question: Where are the wireless clients that are not connected on a map?
  phrasing_ops: 4
  slug: juniper-sites-stats-clients-wireless-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Managed and Monitored Devices at the Site level
  name: Juniper Networks Sites Stats - Devices API
  phrasing_intents:
  - id: listSiteDevicesStats
    intent: List device stats for a site
    question: How many devices are connected versus disconnected at my site?
  - id: getSiteDeviceStats
    intent: Get stats for one device
    question: What are the performance stats for a single device at my site?
  - id: getSiteAllClientsStatsByDevice
    intent: List wireless clients per device
    question: Which wireless clients are connected to each access point at my site?
  - id: getSiteGatewayMetrics
    intent: Get site gateway metrics
    question: What metrics are available for my site's gateways?
  - id: getSiteSwitchesMetrics
    intent: Get switch version compliance metrics
    question: Which managed switches at my site are out of version compliance?
  phrasing_ops: 5
  slug: juniper-sites-stats-devices-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Discovered Switches at the Site level
  name: Juniper Networks Sites Stats - Discovered Switches API
  phrasing_intents:
  - id: searchSiteDiscoveredSwitchesMetrics
    intent: Search discovered switch metrics
    question: Which discovered switches have inactive wired VLANs?
  - id: countSiteDiscoveredSwitches
    intent: Count discovered switches
    question: How many discovered switches does a site have?
  - id: listSiteDiscoveredSwitchesMetrics
    intent: List discovered switch metrics for a site
    question: How many switches are discovered at my site?
  - id: searchSiteDiscoveredSwitches
    intent: Search discovered switches
    question: Which discovered switches are not adopted?
  phrasing_ops: 4
  slug: juniper-sites-stats-discovered-switches-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve IoT Endpoint statistics for the current Site
  name: Juniper Networks Sites Stats - IoT Endpoints API
  phrasing_intents:
  - id: countSiteIotEndpoints
    intent: Count IoT endpoints at a site
    question: How many Zigbee devices are connected at my site?
  - id: searchSiteIotEndpoints
    intent: Search IoT endpoints at a site
    question: Which Zigbee devices are connected to a specific access point?
  - id: rejoinSiteIotEndpointZigbee
    intent: Trigger a Zigbee device to rejoin
    question: How do I force a Zigbee device to reconnect to the network?
  phrasing_ops: 3
  slug: juniper-sites-stats-iot-endpoints-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Edges at the Site level
  name: Juniper Networks Sites Stats - MxEdges API
  phrasing_intents:
  - id: listSiteMxEdgesStats
    intent: List Mist Edge stats for a site
    question: How is each Mist Edge performing across a site?
  - id: getSiteMxEdgeStats
    intent: Get stats for one Mist Edge
    question: How is a single Mist Edge doing?
  phrasing_ops: 2
  slug: juniper-sites-stats-mxedges-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about OSPF peers at the Site level
  name: Juniper Networks Sites Stats - Ospf API
  phrasing_intents:
  - id: countSiteOspfStats
    intent: Count OSPF peers at a site
    question: How many OSPF peers does a site have?
  - id: searchSiteOspfStats
    intent: Search OSPF peer statistics at a site
    question: Which OSPF peers are up at a site?
  phrasing_ops: 2
  slug: juniper-sites-stats-ospf-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Wired Ports at the Site level
  name: Juniper Networks Sites Stats - Ports API
  phrasing_intents:
  - id: countSiteSwOrGwPorts
    intent: Count switch and gateway ports
    question: How many switch and gateway ports are up at a site?
  - id: searchSiteSwOrGwPorts
    intent: Search switch and gateway ports
    question: Which switch ports are up at a site?
  phrasing_ops: 2
  slug: juniper-sites-stats-ports-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve WxRules statistics for the current Site
  name: Juniper Networks Sites Stats - WxRules API
  phrasing_intents:
  - id: getSiteWxRulesUsage
    intent: Get Wi-Fi rule usage for a site
    question: How many Wi-Fi rules are in use across my Mist sites?
  phrasing_ops: 1
  slug: juniper-sites-stats-wxrules-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve Zones statistics for the current Site
  name: Juniper Networks Sites Stats - Zones API
  phrasing_intents:
  - id: listSiteRssiZonesStats
    intent: List RSSI zones for a site
    question: Which RSSI zones are active at my site?
  - id: getSiteRssiZoneStats
    intent: Get RSSI stats for one zone
    question: What is the RSSI performance of a single zone?
  - id: listSiteZonesStats
    intent: List zones for a site
    question: Which zones exist at my site?
  - id: getSiteZoneStats
    intent: Get detailed stats for a zone
    question: How do I get the detailed stats for a single zone at my site?
  phrasing_ops: 4
  slug: juniper-sites-stats-zones-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Synthetic Tests (Marvis Minis) are a feature of Juniper Networks' Mist platform, designed to proactively identify and resolve network issues before they impact users by simulating user connections and
  name: Juniper Networks Sites Synthetic Tests API
  phrasing_intents:
  - id: startSiteSwitchRadiusSyntheticTest
    intent: Ping a RADIUS server from an access point
    question: Can I check whether the RADIUS server an AP can reach is actually reachable?
  - id: getSiteDeviceSyntheticTest
    intent: Get a device's synthetic test results
    question: What did the last synthetic test on a device report?
  - id: triggerSiteDeviceSyntheticTest
    intent: Trigger a synthetic test on a device
    question: How do I run a synthetic test from an access point?
  - id: triggerSiteSyntheticTest
    intent: Trigger synthetic testing for a site
    question: How do I kick off synthetic testing for an entire site?
  - id: searchSiteSyntheticTest
    intent: Search a site's synthetic test results
    question: Which synthetic tests ran on a site's devices?
  phrasing_ops: 5
  slug: juniper-sites-synthetic-tests-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: The Site UI Settings are used to configure the site Network and Analytics reports
  name: Juniper Networks Sites UI Settings API
  phrasing_intents:
  - id: listSiteUiSettings
    intent: List a site's UI settings
    question: What UI settings are configured for a site?
  - id: createSiteUiSettings
    intent: Create a site UI settings object
    question: How do I create a new dashboard for a site?
  - id: listSiteUiSettingDerived
    intent: Get site and org UI settings
    question: What dashboard settings does a site inherit from its organization?
  - id: deleteSiteUiSetting
    intent: Delete a site UI settings object
    question: How do I remove a dashboard from a site?
  - id: getSiteUiSetting
    intent: Get a site UI settings object
    question: How do I read one site dashboard's settings?
  - id: updateSiteUiSetting
    intent: Update a site UI settings object
    question: Can I change the default time range on an existing site dashboard?
  phrasing_ops: 6
  slug: juniper-sites-ui-settings-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A vBeacon is a virtual beacon that is created and configured on a floorplan and are configured with a name and message It is a Mist patented technology that provides proximity-related notifications to
  name: Juniper Networks Sites vBeacons API
  phrasing_intents:
  - id: listSiteVBeacons
    intent: List a site's virtual beacons
    question: What virtual beacons are defined at my site?
  - id: createSiteVBeacon
    intent: Create a virtual beacon at a site
    question: How do I add a virtual beacon to a site?
  - id: deleteSiteVBeacon
    intent: Delete a site virtual beacon
    question: How do I remove a virtual beacon from a site?
  - id: getSiteVBeacon
    intent: Get a site virtual beacon
    question: What UUID, major and minor does a site virtual beacon have?
  - id: updateSiteVBeacon
    intent: Update a site virtual beacon
    question: Can I change the URL a site virtual beacon points to?
  phrasing_ops: 5
  slug: juniper-sites-vbeacons-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve the list of Org VPNs configuration available for the Site
  name: Juniper Networks Sites VPNs API
  phrasing_intents:
  - id: listSiteVpnsDerived
    intent: List derived VPNs for a site
    question: Which derived VPNs exist for a Mist site?
  phrasing_ops: 1
  slug: juniper-sites-vpns-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to retrieve WAN Assurance statistics about the WAN Usage
  name: Juniper Networks Sites WAN Usages API
  phrasing_intents:
  - id: countSiteWanUsage
    intent: Count WAN usage entries for a site
    question: How many WAN usage entries does a site have?
  - id: searchSiteWanUsage
    intent: Search WAN usage entries for a site
    question: Which WAN traffic entries exist between two MAC addresses at a site?
  phrasing_ops: 2
  slug: juniper-sites-wan-usages-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A Site Webhook is a configuration that allows real-time events and data from a specific site to be pushed to a provided url. It enables the collection of information about various topics such as devic
  name: Juniper Networks Sites Webhooks API
  phrasing_intents:
  - id: listSiteWebhooks
    intent: List a site's webhooks
    question: Which webhooks are configured for my Mist site?
  - id: createSiteWebhook
    intent: Create a site webhook
    question: How do I send site events to my own HTTP endpoint?
  - id: deleteSiteWebhook
    intent: Delete a site webhook
    question: How do I remove a webhook from my site?
  - id: getSiteWebhook
    intent: Get a site webhook's details
    question: What URL and topics does a specific site webhook deliver to?
  - id: updateSiteWebhook
    intent: Update a site webhook
    question: How do I change the URL a site webhook posts to?
  - id: countSiteWebhooksDeliveries
    intent: Count a site webhook's deliveries
    question: How many events has a site webhook delivered?
  - id: searchSiteWebhooksDeliveries
    intent: Search a site webhook's deliveries
    question: What did a site webhook deliver to my endpoint?
  - id: pingSiteWebhook
    intent: Ping a site webhook
    question: How do I test that my site webhook endpoint is receiving events?
  phrasing_ops: 8
  slug: juniper-sites-webhooks-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A Site Wlan is a wireless local area network that is configured and applied to a specific site within an organization. It allows for the creation and management of wireless network settings, such as S
  name: Juniper Networks Sites Wlans API
  phrasing_intents:
  - id: listSiteWlans
    intent: List a site's wireless LANs
    question: What wireless LANs are configured on a Mist site?
  - id: createSiteWlan
    intent: Create a wireless LAN on a site
    question: How do I add a new guest wireless LAN to a site?
  - id: listSiteWlansDerived
    intent: List derived wireless LANs for a site
    question: Which wireless LANs does a site derive from its templates?
  - id: deleteSiteWlan
    intent: Delete a wireless LAN from a site
    question: How do I remove a WLAN from a site?
  - id: getSiteWlan
    intent: Get a wireless LAN on a site
    question: What settings does a specific WLAN on a site have?
  - id: updateSiteWlan
    intent: Update a wireless LAN on a site
    question: How do I change the settings of an existing WLAN?
  - id: deleteSiteWlanPortalImage
    intent: Remove a WLAN's portal image
    question: How do I clear the background image from a guest portal?
  - id: uploadSiteWlanPortalImage
    intent: Upload a portal image for a WLAN
    question: How do I upload a custom background image for a guest portal?
  phrasing_ops: 9
  slug: juniper-sites-wlans-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: Site WxRules are a set of rules, restrictions, and settings that can be applied to WLANs within a specific site. These policies determine how the devices and traffic are treated by the network and can
  name: Juniper Networks Sites WxRules API
  phrasing_intents:
  - id: listSiteWxRules
    intent: List a site's WxLAN rules
    question: Which WxLAN rules apply to a site's wireless traffic?
  - id: createSiteWxRule
    intent: Create a site WxLAN rule
    question: How do I block certain apps for users on a site?
  - id: ListSiteWxRulesDerived
    intent: List a site's derived WxLAN rules
    question: What WxLAN rules does a site actually enforce after combining all rules?
  - id: deleteSiteWxRule
    intent: Delete a site WxLAN rule
    question: How do I remove a WxLAN rule from a site?
  - id: getSiteWxRule
    intent: Get a site WxLAN rule
    question: What action and order does a specific WxLAN rule have?
  - id: updateSiteWxRule
    intent: Update a site WxLAN rule
    question: How do I change the action of an existing WxLAN rule?
  phrasing_ops: 6
  slug: juniper-sites-wxrules-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: 'Wxtags are tags or groups that can be created and used within a specific site. They are used to classify users and resources and can be applied to Access Points, WLAN configurations or WxRules within '
  name: Juniper Networks Sites WxTags API
  phrasing_intents:
  - id: listSiteWxTags
    intent: List a site's WxLAN tags
    question: Which WxLAN tags are configured on my Mist site?
  - id: createSiteWxTag
    intent: Create a WxLAN tag on a site
    question: How do I create a WxLAN tag scoped to a single site?
  - id: getSiteApplicationList
    intent: List WxLAN apps on a site
    question: What WxLAN applications are available on my site?
  - id: deleteSiteWxTag
    intent: Delete a site WxLAN tag
    question: How do I remove a WxLAN tag from my site?
  - id: getSiteWxTag
    intent: Get a site WxLAN tag
    question: What are the settings of one WxLAN tag on my site?
  - id: updateSiteWxTag
    intent: Update a site WxLAN tag
    question: Can I rename a WxLAN tag on my site?
  phrasing_ops: 6
  slug: juniper-sites-wxtags-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A WxLan Tunnel (WxTunnel) are used to create a secure connection between Juniper Mist Access Points and third-party VPN concentrators using protocols such as L2TPv3 or dmvpn. These tunnels allow for t
  name: Juniper Networks Sites WxTunnels API
  phrasing_intents:
  - id: listSiteWxTunnels
    intent: List a site's WxLAN tunnels
    question: Which WxLAN tunnels are configured on a Mist site?
  - id: createSiteWxTunnel
    intent: Create a WxLAN tunnel on a site
    question: How do I create a wireless tunnel between two sites?
  - id: deleteSiteWxTunnel
    intent: Delete a site WxLAN tunnel
    question: How do I remove a WxLAN tunnel from a site?
  - id: getSiteWxTunnel
    intent: Get a site WxLAN tunnel
    question: What peers and MTU does a specific site tunnel use?
  - id: updateSiteWxTunnel
    intent: Update a site WxLAN tunnel
    question: Can I change the peers or MTU of an existing site tunnel?
  phrasing_ops: 5
  slug: juniper-sites-wxtunnels-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: A Zone is a custom area defined by a user on a floor plan. Zones can be used for capturing entry and exit events of clients, assets, and sdk clients, providing insights such as wait time and the numbe
  name: Juniper Networks Sites Zones API
  phrasing_intents:
  - id: listSiteZones
    intent: List a site's zones
    question: Which zones are defined on my site?
  - id: createSiteZone
    intent: Create a site zone
    question: How do I draw a zone on a site map?
  - id: deleteSiteZone
    intent: Delete a site zone
    question: How do I remove a zone from a site?
  - id: getSiteZone
    intent: Get a site zone
    question: What vertices define a particular zone?
  - id: updateSiteZone
    intent: Update a site zone
    question: Can I move the vertices of an existing zone?
  - id: countSiteZoneSessions
    intent: Count zone sessions by attribute
    question: How many sessions happened in a zone over a time range?
  - id: searchSiteZoneSessions
    intent: Search zone sessions
    question: Which users visited a zone during a time window?
  phrasing_ops: 7
  slug: juniper-sites-zones-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools. Some API Calls can be used with any type of devices (Access Points, Switches and Gateways), and some others may be limited to some types of devices (e.g
  name: Juniper Networks Utilities Common API
  phrasing_intents:
  - id: restartSiteMultipleDevices
    intent: Restart several devices at once
    question: How do I reboot a list of devices on a site at the same time?
  - id: arpFromDevice
    intent: Send an ARP request from a device
    question: How do I force a device to send an ARP request for a host?
  - id: bounceDevicePort
    intent: Bounce a switch or gateway port
    question: How do I clear a stuck port on a switch by bouncing it?
  - id: clearSiteDeviceMacTable
    intent: Clear a device's MAC table
    question: How do I clear the MAC table on a switch or access point?
  - id: clearSiteDevicePolicyHitCount
    intent: Reset application policy hit counts
    question: How do I reset the hit counters for an application policy on a device?
  - id: getSiteDeviceConfigCmd
    intent: Generate CLI commands for a brown-field switch
    question: What CLI commands would Mist generate for a switch I already own?
  - id: startSiteLocateDevice
    intent: Blink an access point's LED
    question: How do I make an access point blink its LED so I can find it?
  - id: monitorSiteDeviceTraffic
    intent: Monitor traffic on a switch or SRX
    question: How do I monitor traffic on a switch port in real time?
  phrasing_ops: 24
  slug: juniper-utilities-common-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Wired Assurance
  name: Juniper Networks Utilities LAN API
  phrasing_intents:
  - id: reauthOrgDot1xWiredClient
    intent: Trigger a change of authorization on a wired client (org)
    question: How do I force a wired client to re-authenticate in my organization?
  - id: clearSiteMultipleDevicePendingVersion
    intent: Clear pending firmware on several site devices
    question: How do I clear the pending firmware version on a whole site's switches?
  - id: restoreSiteMultipleDeviceBackupVersion
    intent: Restore the backup firmware on several site devices
    question: How do I roll back several site switches to their backup firmware?
  - id: upgradeSiteDevicesBios
    intent: Upgrade BIOS on several site devices
    question: How do I upgrade the BIOS on a whole site's switches?
  - id: upgradeSiteDevicesFpga
    intent: Upgrade FPGA on several site devices
    question: How do I upgrade the FPGA firmware on a whole site's switches?
  - id: cableTestFromSwitch
    intent: Run a cable test from a switch port
    question: How do I test a cable from a switch port?
  - id: clearBpduErrorsFromPortsOnSwitch
    intent: Clear BPDU errors on switch ports
    question: How do I clear the BPDU error condition on a switch port?
  - id: clearSiteDeviceDot1xSession
    intent: Clear 802.1X sessions on a switch port
    question: How do I clear the 802.1X session on a switch port?
  phrasing_ops: 19
  slug: juniper-utilities-lan-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Asset Tracking and User Management
  name: Juniper Networks Utilities Location API
  phrasing_intents:
  - id: sendSiteDevicesArbitraryBleBeacon
    intent: Send an arbitrary BLE beacon to devices
    question: How do I send a custom BLE beacon frame to specific devices?
  phrasing_ops: 1
  slug: juniper-utilities-location-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Mx Edges
  name: Juniper Networks Utilities MxEdge API
  phrasing_intents:
  - id: preemptSitesMxTunnel
    intent: Preempt MX tunnel APs to their preferred peer
    question: How do I force MX tunnel APs onto their preferred peer?
  phrasing_ops: 1
  slug: juniper-utilities-mxedge-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to start, stop or managed Packet Captures at the device level
  name: Juniper Networks Utilities PCAPs API
  phrasing_intents:
  - id: listOrgPacketCaptures
    intent: List organization packet captures
    question: Which packet capture sessions and files exist for my organization in a time range?
  - id: stopOrgPacketCapture
    intent: Stop org packet capture
    question: How do I stop a running organization packet capture?
  - id: getOrgCapturingStatus
    intent: Check org packet capture status
    question: Is a packet capture currently running for my organization?
  - id: startOrgPacketCapture
    intent: Start org packet capture
    question: How do I start capturing packets across all my organization's Mist Edges?
  - id: listSitePacketCaptures
    intent: List a site's packet captures
    question: Which packet captures exist for one site?
  - id: stopSitePacketCapture
    intent: Stop a site packet capture
    question: How do I stop a running capture at one site?
  - id: getSiteCapturingStatus
    intent: Check site packet capture status
    question: Is a packet capture currently running at my site?
  - id: startSitePacketCapture
    intent: Start a site packet capture
    question: How do I start capturing packets at a single site?
  phrasing_ops: 9
  slug: juniper-utilities-pcaps-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls used to manage device upgrades for a single device, at the site level or at the organization level.
  name: Juniper Networks Utilities Upgrade API
  phrasing_intents:
  - id: listOrgDeviceUpgrades
    intent: List organization device upgrade jobs
    question: Which firmware upgrades are running across my organization?
  - id: upgradeOrgDevices
    intent: Upgrade devices organization-wide
    question: How do I push a firmware upgrade to every site in my organization at once?
  - id: getOrgDeviceUpgrade
    intent: Get an organization device upgrade job
    question: What firmware version and status does an org-wide device upgrade have?
  - id: cancelOrgDeviceUpgrade
    intent: Cancel an organization device upgrade job
    question: How do I stop an org-wide device upgrade that is still in progress?
  - id: listOrgAvailableDeviceVersions
    intent: List firmware versions for org devices
    question: Which firmware versions can I upgrade my organization's access points to?
  - id: upgradeOrgJsiDevice
    intent: Upgrade a JSI-connected device
    question: How do I upgrade a single Mist Cloud JSI device by MAC address?
  - id: listOrgMxEdgeUpgrades
    intent: List Mist Edge upgrade requests
    question: Which Mist Edge devices in my organization are scheduled for an upgrade?
  - id: upgradeOrgMxEdges
    intent: Upgrade Mist Edge devices
    question: How do I upgrade Mist Edge devices to a specific Linux distro version?
  phrasing_ops: 29
  slug: juniper-utilities-upgrade-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to WAN Assurance
  name: Juniper Networks Utilities WAN API
  phrasing_intents:
  - id: clearSiteSsrArpCache
    intent: Clear an SSR's ARP cache
    question: How do I clear the ARP table on an SRX or switch?
  - id: clearSiteSsrBgpRoutes
    intent: Clear BGP routes on an SSR
    question: How do I clear all BGP routes learned from a neighbor?
  - id: clearSiteDeviceSession
    intent: Clear active sessions on a device
    question: How do I drop a user's active sessions on an SSR?
  - id: releaseSiteSsrDhcpLease
    intent: Release an active DHCP lease
    question: How do I release a client's active DHCP lease from an SSR?
  - id: testSiteSsrDnsResolution
    intent: Run a DNS resolution test on an SSR device
    question: How do I test DNS resolution from a Session Smart Router at one of my sites?
  - id: runSiteSrxTopCommand
    intent: Run top on a switch or SRX
    question: How do I see CPU and memory usage on a switch or SRX?
  - id: servicePingFromSsr
    intent: Ping a host from an SSR service
    question: How do I ping a host through an SSR service?
  - id: showSiteGatewayOspfDatabase
    intent: Show the OSPF database
    question: How do I see the OSPF link-state database on a gateway?
  phrasing_ops: 14
  slug: juniper-utilities-wan-api
- baseURL: netconf://[device-ip]:830
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Wireless Assurance
  name: Juniper Networks Utilities Wi-Fi API
  phrasing_intents:
  - id: reauthOrgDot1xWirelessClient
    intent: Send a change-of-authorization to a client (org level)
    question: How do I force a client to re-authenticate at the organization level?
  - id: disconnectSiteMultipleClients
    intent: Disconnect several clients at a site
    question: How do I kick multiple clients off the site Wi-Fi at once?
  - id: unauthorizeSiteMultipleClients
    intent: Unauthorize and disconnect several guest clients
    question: How do I make several guests re-authenticate at a site?
  - id: reauthSiteDot1xWirelessClient
    intent: Send a change-of-authorization to a client (site level)
    question: How do I force a single client to re-authenticate on a site?
  - id: disconnectSiteWirelessClient
    intent: Disconnect a single client from a site
    question: How do I kick one client off the site Wi-Fi?
  - id: unauthorizeSiteWirelessClient
    intent: Kick a guest off Wi-Fi and make them re-authenticate
    question: How do I disconnect one guest so they have to accept the splash page again?
  - id: reprovisionSiteAllDevices
    intent: Force all devices at a site to reprovision
    question: How do I make every access point at a site reprovision itself?
  - id: resetSiteAllApsToUseRrm
    intent: Reset all APs to RRM radio management
    question: How do I make all access points at a site use RRM again?
  phrasing_ops: 14
  slug: juniper-utilities-wi-fi-api
artifact_total: 405
asyncapis:
- description: ''
  name: Juniper Mist Webhooks
  slug: juniper-mist-webhooks
collections:
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists API
  slug: open-juniper-allowlists-and-blocklists-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Analytics API
  slug: open-juniper-analytics-api
- collection_type: open
  name: Juniper Networks Juniper Apstra API
  slug: open-juniper-apstra
- collection_type: open
  name: Juniper Networks Juniper Advanced Threat Prevention (ATP) Cloud API
  slug: open-juniper-atp-cloud
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Audit Logs API
  slug: open-juniper-audit-logs-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Authentication API
  slug: open-juniper-authentication-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists BGP Routers API
  slug: open-juniper-bgp-routers-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Blueprints API
  slug: open-juniper-blueprints-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Clients API
  slug: open-juniper-clients-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Configlets API
  slug: open-juniper-configlets-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Configuration API
  slug: open-juniper-configuration-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Connectivity Templates API
  slug: open-juniper-connectivity-templates-api
- collection_type: open
  name: Juniper Networks Juniper Contrail Networking API
  slug: open-juniper-contrail
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Design API
  slug: open-juniper-design-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Devices API
  slug: open-juniper-devices-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Enrolled Devices API
  slug: open-juniper-enrolled-devices-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists File Analysis API
  slug: open-juniper-file-analysis-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Floating IPs API
  slug: open-juniper-floating-ips-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Indicators of Compromise API
  slug: open-juniper-indicators-of-compromise-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Insights API
  slug: open-juniper-insights-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Intent Checks API
  slug: open-juniper-intent-checks-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Inventory API
  slug: open-juniper-inventory-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Jobs API
  slug: open-juniper-jobs-api
- collection_type: open
  name: Juniper Networks Junos REST API
  slug: open-juniper-junos-rest-api
- collection_type: open
  name: Juniper Networks Junos Space Network Management Platform API
  slug: open-juniper-junos-space
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Maps API
  slug: open-juniper-maps-api
- collection_type: open
  name: Juniper Networks Juniper Mist API
  slug: open-juniper-mist
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Network IPAM API
  slug: open-juniper-network-ipam-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Network Policies API
  slug: open-juniper-network-policies-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Operational API
  slug: open-juniper-operational-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Organizations API
  slug: open-juniper-organizations-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Projects API
  slug: open-juniper-projects-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Reports API
  slug: open-juniper-reports-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Resources API
  slug: open-juniper-resources-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists RF Templates API
  slug: open-juniper-rf-templates-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Routing Instances API
  slug: open-juniper-routing-instances-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists RPC API
  slug: open-juniper-rpc-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Scripts API
  slug: open-juniper-scripts-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Security Groups API
  slug: open-juniper-security-groups-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Self API
  slug: open-juniper-self-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Service Instances API
  slug: open-juniper-service-instances-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Site Groups API
  slug: open-juniper-site-groups-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Sites API
  slug: open-juniper-sites-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Software Management API
  slug: open-juniper-software-management-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Systems API
  slug: open-juniper-systems-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Tag Management API
  slug: open-juniper-tag-management-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Threat Intelligence API
  slug: open-juniper-threat-intelligence-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Users API
  slug: open-juniper-users-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Virtual Networks API
  slug: open-juniper-virtual-networks-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists WAN Edges API
  slug: open-juniper-wan-edges-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists Webhooks API
  slug: open-juniper-webhooks-api
- collection_type: open
  name: Juniper Networks Juniper Apstra Allowlists and Blocklists WLANs API
  slug: open-juniper-wlans-api
common:
- group: commercial
  href: https://artifacts.apis.io/juniper/finops/juniper-finops.yml
  title: ''
  type: FinOps
  url: finops/juniper-finops.yml
- group: other
  href: https://artifacts.apis.io/juniper/capabilities/juniper-capability-edges.yml
  title: Juniper Networks Business Capability Map
  type: CapabilityMap
  url: capabilities/juniper-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/juniper/agentic-access/juniper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/juniper-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/juniper/security/juniper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juniper-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/juniper/authentication/juniper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juniper-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/juniper-networks
- group: company
  title: ''
  type: Website
  url: https://www.juniper.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.juniper.net/documentation/
- group: operate
  title: ''
  type: Support
  url: https://support.juniper.net/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Juniper
- group: operate
  title: ''
  type: Community
  url: https://community.juniper.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.juniper.net/us/en/legal-notices.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juniper.net/us/en/privacy-policy.html
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/JuniperNetworks
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/juniper
- group: design
  href: https://artifacts.apis.io/juniper/json-ld/juniper-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/juniper-context.jsonld
- group: docs
  href: https://artifacts.apis.io/juniper/json-schema/juniper-network-device.json
  title: ''
  type: JSONSchema
  url: json-schema/juniper-network-device.json
- group: docs
  href: https://artifacts.apis.io/juniper/json-schema/juniper-virtual-network.json
  title: ''
  type: JSONSchema
  url: json-schema/juniper-virtual-network.json
- group: docs
  href: https://artifacts.apis.io/juniper/json-schema/juniper-security-threat.json
  title: ''
  type: JSONSchema
  url: json-schema/juniper-security-threat.json
- group: docs
  href: https://artifacts.apis.io/juniper/json-schema/juniper-site.json
  title: ''
  type: JSONSchema
  url: json-schema/juniper-site.json
- group: docs
  href: https://artifacts.apis.io/juniper/json-schema/juniper-blueprint.json
  title: ''
  type: JSONSchema
  url: json-schema/juniper-blueprint.json
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/Juniper/junos-mcp-server
- group: start
  title: Mist API Reference (developer portal)
  type: DeveloperPortal
  url: https://www.juniper.net/documentation/us/en/software/mist/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.juniper.net/documentation/us/en/software/mist/api/http/guides/overview/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.juniper.net/documentation/us/en/software/mist/api/http/getting-started/how-to-get-started
- group: agent
  href: https://artifacts.apis.io/juniper/llms/juniper-llms.txt
  title: llms.txt (provider-published, verbatim)
  type: LLMsTxt
  url: llms/juniper-llms.txt
- group: build
  href: https://artifacts.apis.io/juniper/packages/juniper-packages.yml
  title: ''
  type: Packages
  url: packages/juniper-packages.yml
- group: build
  href: https://artifacts.apis.io/juniper/packages/juniper-packages.yml
  title: ''
  type: SDKs
  url: packages/juniper-packages.yml
- group: build
  href: https://artifacts.apis.io/juniper/cli/juniper-cli.yml
  title: ''
  type: CLI
  url: cli/juniper-cli.yml
- group: agent
  href: https://artifacts.apis.io/juniper/mcp/juniper-mcp.yml
  title: MCP server manifest (3 first-party servers, all local-stdio)
  type: MCPServer
  url: mcp/juniper-mcp.yml
- group: build
  href: https://artifacts.apis.io/juniper/mcp/juniper-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/juniper-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/juniper/asyncapi/juniper-mist-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/juniper-mist-webhooks.yml
- group: other
  href: https://artifacts.apis.io/juniper/grpc/_index.yml
  title: ''
  type: Protobuf
  url: grpc/_index.yml
- group: design
  href: https://artifacts.apis.io/juniper/conventions/juniper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/juniper-conventions.yml
- group: design
  href: https://artifacts.apis.io/juniper/errors/juniper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/juniper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/juniper/lifecycle/juniper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/juniper-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://mist.statuspage.io/
- group: operate
  href: https://artifacts.apis.io/juniper/changelog/juniper-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/juniper-changelog.yml
- group: design
  href: https://artifacts.apis.io/juniper/conformance/juniper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juniper-conformance.yml
- group: design
  href: https://artifacts.apis.io/juniper/data-model/juniper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/juniper-data-model.yml
- group: auth
  href: https://artifacts.apis.io/juniper/security/juniper-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/juniper-vulnerability-disclosure.yml
- group: auth
  title: Report a Security Vulnerability (Juniper SIRT)
  type: Security
  url: https://www.juniper.net/us/en/report-a-security-vulnerability.html
- group: agent
  href: https://artifacts.apis.io/juniper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/juniper/overlays/juniper-mist-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/juniper-mist-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/juniper/plans/juniper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/juniper-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/juniper/rate-limits/juniper-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/juniper-rate-limits.yml
- group: company
  title: Juniper Community blogs (blogs.juniper.net now redirects to community.hpe.com)
  type: Blog
  url: https://community.juniper.net/browse/blogs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juniper/copilot-demo
created: 2024-01-15 00:00:00+00:00
description: Juniper Networks (an HPE company since 2025) builds AI-native networking, routing, switching and security for service providers, enterprises and public-sector organizations. Its programmable surface spans the Mist cloud API (1,059 REST operations), Apstra data-center automation, Junos device automation over NETCONF/YANG, Junos Telemetry Interface gRPC streaming, and three first-party MCP servers.
finops:
- has_sources: true
  method: derived
  name: Juniper Networks Finops
  primary_unit: ''
  service_category: ''
  slug: juniper-finops
  template: true
image: https://www.juniper.net/content/dam/www/assets/images/juniper-networks-logo.png
json_schemas:
- name: Admin
  property_count: 10
  slug: juniper-admin
- name: Alarm
  property_count: 4
  slug: juniper-alarm
- name: AnalysisResult
  property_count: 12
  slug: juniper-analysisresult
- name: Anomaly
  property_count: 8
  slug: juniper-anomaly
- name: ApiToken
  property_count: 5
  slug: juniper-apitoken
- name: AsnPool
  property_count: 6
  slug: juniper-asnpool
- name: AuditEvent
  property_count: 6
  slug: juniper-auditevent
- name: BgpPeer
  property_count: 10
  slug: juniper-bgppeer
- name: Blueprint
  property_count: 10
  slug: juniper-blueprint
- name: Juniper Apstra Blueprint
  property_count: 16
  slug: juniper-blueprint
- name: BlueprintNode
  property_count: 7
  slug: juniper-blueprintnode
- name: ChassisModule
  property_count: 7
  slug: juniper-chassismodule
- name: ClientStats
  property_count: 16
  slug: juniper-clientstats
- name: ConfigFile
  property_count: 5
  slug: juniper-configfile
- name: Configlet
  property_count: 3
  slug: juniper-configlet
- name: ConnectivityTemplate
  property_count: 4
  slug: juniper-connectivitytemplate
- name: DesignTemplate
  property_count: 7
  slug: juniper-designtemplate
- name: Device
  property_count: 11
  slug: juniper-device
- name: DeviceStats
  property_count: 11
  slug: juniper-devicestats
- name: DomainReputation
  property_count: 6
  slug: juniper-domainreputation
- name: EnrolledDevice
  property_count: 9
  slug: juniper-enrolleddevice
- name: Error
  property_count: 1
  slug: juniper-error
- name: FileVerdict
  property_count: 8
  slug: juniper-fileverdict
- name: IbaDashboard
  property_count: 6
  slug: juniper-ibadashboard
- name: IdPerms
  property_count: 6
  slug: juniper-idperms
- name: Indicator
  property_count: 9
  slug: juniper-indicator
- name: InterfaceMap
  property_count: 5
  slug: juniper-interfacemap
- name: InventoryDevice
  property_count: 10
  slug: juniper-inventorydevice
- name: IpPool
  property_count: 6
  slug: juniper-ippool
- name: IpReputation
  property_count: 7
  slug: juniper-ipreputation
- name: Job
  property_count: 7
  slug: juniper-job
- name: ListEntry
  property_count: 6
  slug: juniper-listentry
- name: LldpNeighbor
  property_count: 5
  slug: juniper-lldpneighbor
- name: LogicalDevice
  property_count: 3
  slug: juniper-logicaldevice
- name: ManagedSystem
  property_count: 7
  slug: juniper-managedsystem
- name: Map
  property_count: 10
  slug: juniper-map
- name: Juniper Network Device
  property_count: 18
  slug: juniper-network-device
- name: NetworkIpam
  property_count: 5
  slug: juniper-networkipam
- name: NetworkPolicy
  property_count: 4
  slug: juniper-networkpolicy
- name: Organization
  property_count: 7
  slug: juniper-organization
- name: OrgStats
  property_count: 5
  slug: juniper-orgstats
- name: PhysicalInterface
  property_count: 10
  slug: juniper-physicalinterface
- name: Privilege
  property_count: 5
  slug: juniper-privilege
- name: Project
  property_count: 5
  slug: juniper-project
- name: RackType
  property_count: 6
  slug: juniper-racktype
- name: ResourceRef
  property_count: 3
  slug: juniper-resourceref
- name: RfTemplate
  property_count: 6
  slug: juniper-rftemplate
- name: Role
  property_count: 3
  slug: juniper-role
- name: RouteTable
  property_count: 5
  slug: juniper-routetable
- name: Script
  property_count: 5
  slug: juniper-script
- name: Juniper Security Threat
  property_count: 14
  slug: juniper-security-threat
- name: SecurityGroup
  property_count: 4
  slug: juniper-securitygroup
- name: SecurityZone
  property_count: 7
  slug: juniper-securityzone
- name: ServiceInstance
  property_count: 5
  slug: juniper-serviceinstance
- name: Site
  property_count: 11
  slug: juniper-site
- name: Juniper Site
  property_count: 17
  slug: juniper-site
- name: SiteGroup
  property_count: 6
  slug: juniper-sitegroup
- name: SiteInsights
  property_count: 2
  slug: juniper-siteinsights
- name: SiteStats
  property_count: 5
  slug: juniper-sitestats
- name: SoftwarePackage
  property_count: 6
  slug: juniper-softwarepackage
- name: SystemAgent
  property_count: 8
  slug: juniper-systemagent
- name: Tag
  property_count: 4
  slug: juniper-tag
- name: ThreatFeed
  property_count: 7
  slug: juniper-threatfeed
- name: ThreatReport
  property_count: 4
  slug: juniper-threatreport
- name: UrlReputation
  property_count: 5
  slug: juniper-urlreputation
- name: User
  property_count: 6
  slug: juniper-user
- name: Juniper Virtual Network
  property_count: 16
  slug: juniper-virtual-network
- name: VirtualNetwork
  property_count: 10
  slug: juniper-virtualnetwork
- name: VniPool
  property_count: 6
  slug: juniper-vnipool
- name: VnUve
  property_count: 1
  slug: juniper-vnuve
- name: WanEdge
  property_count: 8
  slug: juniper-wanedge
- name: Webhook
  property_count: 11
  slug: juniper-webhook
- name: Wlan
  property_count: 13
  slug: juniper-wlan
json_structures:
- name: Juniper Networks Structure
  property_count: 0
  slug: juniper-structure
jsonld:
- class_count: 0
  name: Juniper Context
  property_count: 8
  slug: juniper-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: 'Juniper ships THREE first-party MCP servers, and every one of them is software you run yourself. None is a hosted endpoint an agent can reach today: junos-mcp-server and yams are stdio/self-hosted-HTT'
  name: MCP server manifest (3 first-party servers, all local-stdio)
  slug: mcp-server-manifest-3-first-party-servers-all-local-stdio
modified: '2026-09-18'
name: Juniper Networks
nav: Providers
network: true
overview: 'Juniper Networks publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 263 APIs, including Allowlists and Blocklists API, Analytics API, Audit Logs API, and 260 more. Tagged areas include Artificial Intelligence, Automation, Cloud, Enterprise, and Networking.


  The Juniper Networks catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Juniper Networks'' developer surface includes authentication, documentation, support, YouTube channel, Stack Overflow tag, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: Juniper Networks Plans Pricing
  plan_count: 0
  slug: juniper-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Juniper Networks Rate Limits
  slug: juniper-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Juniper Networks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: juniper-jsonschema-spectral-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 50.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.58
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.3
    catalog_earned_first_party: 8.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 14.4
    contract_quality: 68.0
    developer_ergonomics: 59.9
    discoverability: 76.7
    operational_transparency: 69.0
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 257
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/juniper/juniper-2026-06-20T183833.png
security:
- kind: authentication
  name: Juniper Networks Authentication
  slug: juniper-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Juniper Networks Domain Security
  slug: juniper-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Juniper Networks Vulnerability Disclosure
  slug: juniper-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Juniper Networks Trust Center
  slug: juniper-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: juniper-mist-device-upgrade
  slug: juniper-mist-device-upgrade
  url: https://artifacts.apis.io/juniper/skills/juniper-mist-device-upgrade.md
- name: juniper-mist-site-onboard
  slug: juniper-mist-site-onboard
  url: https://artifacts.apis.io/juniper/skills/juniper-mist-site-onboard.md
- name: juniper-mist-webhook-subscribe
  slug: juniper-mist-webhook-subscribe
  url: https://artifacts.apis.io/juniper/skills/juniper-mist-webhook-subscribe.md
slug: juniper
tags:
- Artificial Intelligence
- Automation
- Cloud
- Enterprise
- Networking
- SDN
- Security
- Fortune 1000
website: https://www.juniper.net/
---
