---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Dell Servers Agentic Access
  operation_count: 46
  slug: dell-servers-agentic-access
  summary_line: 46 operations · 6 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: RESTful API for managing Dell PowerEdge MX7000 modular chassis and its components including compute sleds, network devices, IOMs, and storage. OME-Modular shares a common codebase with OpenManage Ente
  name: Dell OpenManage Enterprise Modular API
  slug: dell-servers-openmanage-enterprise-modular
- description: RESTful API for monitoring and managing power consumption, thermal conditions, and energy costs across Dell PowerEdge server infrastructure. Power Manager is a plug-in to the OpenManage Enterprise con
  name: Dell OpenManage Enterprise Power Manager API
  slug: dell-servers-openmanage-enterprise-power-manager
- description: RESTful API for the OpenManage Enterprise SupportAssist plug-in that enables proactive and predictive monitoring of Dell PowerEdge servers. SupportAssist automates support case creation and parts disp
  name: Dell OpenManage Enterprise SupportAssist API
  slug: dell-servers-openmanage-enterprise-supportassist
- description: RESTful API for the OpenManage Integration for VMware vCenter (OMIVV), enabling automation of Dell PowerEdge server management within VMware environments. The API is compliant with OpenAPI Specificati
  name: Dell OpenManage Integration for VMware vCenter API
  slug: dell-servers-openmanage-integration-vmware-vcenter
- description: Server-Sent Events (SSE) streaming API for real-time telemetry data from Dell PowerEdge servers via iDRAC. Provides continuous metric reports including power statistics, CPU and memory metrics, therma
  name: Dell iDRAC Telemetry Streaming API
  slug: dell-servers-idrac-telemetry-streaming
- description: Standards-based interface for remote deployment, configuration, and updates of Dell PowerEdge servers. Lifecycle Controller Remote Services supports WSMAN and Redfish management interfaces for bare-me
  name: Dell Lifecycle Controller Remote Services API
  slug: dell-servers-lifecycle-controller-remote-services
- description: Command-line interface for Dell Remote Access Controller Administration. RACADM provides local and remote command-line access to iDRAC for scripting and automating server configuration, monitoring, an
  name: Dell RACADM CLI
  slug: dell-servers-racadm
- description: Web Services Management API for Dell server hardware management. WSMan provides a SOAP-based interface for managing server configuration, BIOS, RAID, NIC, and HBA settings on Dell PowerEdge servers th
  name: Dell WSMan API
  slug: dell-servers-wsman
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: User account management and role-based access control
  name: Dell Servers Accounts API
  phrasing_intents:
  - id: getAccountService
    intent: Get the iDRAC account service
    question: What password policies and lockout settings does the iDRAC account service enforce?
  - id: listAccounts
    intent: List iDRAC user accounts
    question: Which local users are configured on the iDRAC and what roles do they have?
  phrasing_ops: 2
  slug: dell-servers-accounts-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Alert monitoring, acknowledgment, and management
  name: Dell Servers Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List alerts from managed devices
    question: Which hardware faults and threshold violations have my managed servers generated?
  - id: getAlert
    intent: Get a specific alert
    question: What severity and recommended actions does a particular alert carry?
  phrasing_ops: 2
  slug: dell-servers-alerts-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Console configuration including network, time, and proxy settings
  name: Dell Servers Application Settings API
  phrasing_intents:
  - id: getNetworkConfiguration
    intent: Get the appliance network configuration
    question: What IP address, subnet mask and gateway is the OpenManage Enterprise appliance using?
  phrasing_ops: 1
  slug: dell-servers-application-settings-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Physical enclosure resources including power supplies, thermal sensors, and physical component inventory
  name: Dell Servers Chassis API
  phrasing_intents:
  - id: listChassis
    intent: List server chassis resources
    question: Which chassis resources exist on my PowerEdge servers?
  - id: getChassis
    intent: Get a chassis resource
    question: What model, serial and part number does a chassis have?
  - id: getChassisPower
    intent: Get chassis power information
    question: How much power is a chassis consuming right now?
  - id: getChassisThermal
    intent: Get chassis thermal information
    question: What are the inlet and exhaust temperatures of a chassis?
  phrasing_ops: 4
  slug: dell-servers-chassis-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Server configuration templates and compliance baselines
  name: Dell Servers Configuration API
  phrasing_intents:
  - id: listConfigurationTemplates
    intent: List server configuration templates
    question: Which BIOS, RAID and network templates are defined for my servers?
  phrasing_ops: 1
  slug: dell-servers-configuration-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Device inventory, status, and hardware details for managed servers
  name: Dell Servers Devices API
  phrasing_intents:
  - id: listDevices
    intent: List managed servers and devices
    question: Which servers, chassis and storage devices are managed by OpenManage Enterprise?
  - id: getDevice
    intent: Get a managed device's status and health
    question: Is a particular managed server currently connected and healthy?
  - id: getDeviceInventory
    intent: Get a device's hardware inventory
    question: What processors, memory and storage does a managed server have?
  phrasing_ops: 3
  slug: dell-servers-devices-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Network discovery configuration and job management
  name: Dell Servers Discovery API
  phrasing_intents:
  - id: listDiscoveryConfigs
    intent: List discovery configuration groups
    question: Which discovery configuration groups define my target ranges and credentials?
  - id: createDiscoveryConfig
    intent: Create a discovery configuration group
    question: How do I define a network range and credentials for discovering devices?
  - id: listDiscoveryJobs
    intent: List discovery job instances
    question: Which discovery jobs have been run and what are their statuses?
  phrasing_ops: 3
  slug: dell-servers-discovery-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Event subscriptions and server-sent events configuration
  name: Dell Servers Event Service API
  phrasing_intents:
  - id: getEventService
    intent: Get the iDRAC event service
    question: Where do I find the event service resource for iDRAC event subscriptions?
  - id: listEventSubscriptions
    intent: List iDRAC event subscriptions
    question: Which event subscriptions are configured on my iDRAC?
  - id: createEventSubscription
    intent: Subscribe iDRAC to push events to a URL
    question: How do I get iDRAC to push hardware alerts to my server?
  phrasing_ops: 3
  slug: dell-servers-event-service-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Firmware catalog management, compliance, and update operations
  name: Dell Servers Firmware API
  phrasing_intents:
  - id: listFirmwareCatalogs
    intent: List firmware catalogs
    question: Which firmware catalogs are registered in OpenManage Enterprise?
  - id: getFirmwareBaselines
    intent: Get firmware compliance baselines
    question: What firmware versions are defined as the baseline for my devices?
  phrasing_ops: 2
  slug: dell-servers-firmware-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Device group management for organizing servers and infrastructure
  name: Dell Servers Groups API
  phrasing_intents:
  - id: listGroups
    intent: List device groups
    question: Which device groups are configured in OpenManage Enterprise?
  - id: listGroupDevices
    intent: List devices in a group
    question: Which devices belong to a particular group?
  phrasing_ops: 2
  slug: dell-servers-groups-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Job creation, scheduling, and status tracking
  name: Dell Servers Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List jobs in OpenManage Enterprise
    question: Which discovery, firmware update and configuration jobs are running in OpenManage Enterprise?
  - id: createJob
    intent: Create a job for devices
    question: How do I schedule a firmware update job for several servers?
  - id: getJob
    intent: Get a job's status and progress
    question: Has my firmware update job finished, and did it succeed?
  phrasing_ops: 3
  slug: dell-servers-jobs-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Management controller resources for iDRAC configuration, networking, and remote services
  name: Dell Servers Managers API
  phrasing_intents:
  - id: listManagers
    intent: List iDRAC manager resources
    question: What firmware version and network settings does the iDRAC controller report?
  - id: getManager
    intent: Get an iDRAC manager resource
    question: What network interfaces and virtual media capabilities does the iDRAC controller have?
  - id: listLogServices
    intent: List iDRAC log services
    question: Where can I find the Lifecycle Controller log and System Event Log on the iDRAC?
  - id: listVirtualMedia
    intent: List virtual media devices
    question: Which virtual media devices can I use to mount an ISO for OS deployment?
  phrasing_ops: 4
  slug: dell-servers-managers-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Report definitions and execution
  name: Dell Servers Reports API
  phrasing_intents:
  - id: listReportDefinitions
    intent: List report definitions
    question: Which report definitions are available for generating reports on managed devices?
  phrasing_ops: 1
  slug: dell-servers-reports-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Redfish service root and metadata
  name: Dell Servers Service Root API
  phrasing_intents:
  - id: getServiceRoot
    intent: Get the Redfish service root
    question: What is the top-level resource of the Redfish service?
  phrasing_ops: 1
  slug: dell-servers-service-root-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Authentication session creation and management
  name: Dell Servers Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List active iDRAC sessions
    question: Which users are currently logged in to the iDRAC web interface?
  - id: createSession
    intent: Create a Redfish session with username and password
    question: How do I get a Redfish session token for the iDRAC?
  phrasing_ops: 2
  slug: dell-servers-sessions-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Computer system resources including hardware inventory, health status, power state, and BIOS configuration
  name: Dell Servers Systems API
  phrasing_intents:
  - id: listSystems
    intent: List the computer systems managed by iDRAC
    question: Which Dell PowerEdge servers does this iDRAC instance manage?
  - id: getSystem
    intent: Get a computer system's hardware and health
    question: What is the health status and boot configuration of a server?
  - id: resetSystem
    intent: Power on, off or reboot a server
    question: How do I power off a Dell server remotely?
  - id: getSystemBios
    intent: Get current BIOS attribute values
    question: What are the current BIOS settings on a server?
  - id: updateBiosSettings
    intent: Set pending BIOS settings for the next reboot
    question: How do I change the boot order on a server before it reboots?
  - id: listStorageControllers
    intent: List storage controllers on a server
    question: Which RAID and BOSS controllers are on a server?
  - id: listEthernetInterfaces
    intent: List Ethernet network interfaces
    question: What are the MAC addresses and IP settings of a server's network adapters?
  phrasing_ops: 7
  slug: dell-servers-systems-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Asynchronous task tracking and lifecycle job management
  name: Dell Servers Task Service API
  phrasing_intents:
  - id: listTasks
    intent: List asynchronous tasks
    question: What firmware updates or configuration changes are running on my server?
  phrasing_ops: 1
  slug: dell-servers-task-service-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Telemetry metric definitions and metric report management
  name: Dell Servers Telemetry Service API
  phrasing_intents:
  - id: getTelemetryService
    intent: Get the telemetry service resource
    question: What metric definitions and report definitions does the telemetry service offer?
  - id: listMetricReports
    intent: List telemetry metric reports
    question: Which metric reports can the telemetry service stream or poll?
  phrasing_ops: 2
  slug: dell-servers-telemetry-service-api
- baseURL: https://{idrac-ip}/redfish/v1
  baseurl_source: declared
  description: Firmware update operations and firmware inventory
  name: Dell Servers Update Service API
  phrasing_intents:
  - id: getUpdateService
    intent: Get the firmware update service
    question: Where do I get the firmware update service resource for my server?
  - id: listFirmwareInventory
    intent: List firmware inventory for all components
    question: What firmware versions are installed on my server's components?
  phrasing_ops: 2
  slug: dell-servers-update-service-api
arazzos:
- description: Assemble a chassis health report from chassis, power, and thermal reads.
  name: Dell Servers Chassis Health Report
  slug: dell-servers-chassis-health-report-workflow
- description: Read the update service, list firmware versions, and poll active tasks.
  name: Dell Servers Firmware Inventory and Task Audit
  slug: dell-servers-firmware-inventory-tasks-workflow
- description: Inspect the iDRAC manager, its virtual media, and its log services.
  name: Dell Servers iDRAC Manager Overview
  slug: dell-servers-manager-overview-workflow
- description: Find a critical alert, read its detail, then read the source device.
  name: Dell Servers OpenManage Alert Triage
  slug: dell-servers-ome-alert-triage-workflow
- description: Read a managed device and pull its detailed hardware inventory.
  name: Dell Servers OpenManage Device Inventory Deep Dive
  slug: dell-servers-ome-device-inventory-workflow
- description: Create a discovery configuration, watch its job, then list discovered devices.
  name: Dell Servers OpenManage Device Discovery
  slug: dell-servers-ome-discovery-workflow
- description: List firmware catalogs and read their compliance baselines.
  name: Dell Servers OpenManage Firmware Compliance Check
  slug: dell-servers-ome-firmware-compliance-workflow
- description: Check firmware baselines, run an update job, and poll it to completion.
  name: Dell Servers OpenManage Firmware Update Job
  slug: dell-servers-ome-firmware-update-job-workflow
- description: Find a device group, list its member devices, then read one device.
  name: Dell Servers OpenManage Group Device Expansion
  slug: dell-servers-ome-group-devices-workflow
- description: Authenticate to OpenManage Enterprise and list managed server devices.
  name: Dell Servers OpenManage Session and Device Listing
  slug: dell-servers-ome-session-list-devices-workflow
- description: Pick a configuration template, run a deploy job, and poll it to completion.
  name: Dell Servers OpenManage Template Deployment Job
  slug: dell-servers-ome-template-deploy-job-workflow
- description: Issue a power action on a system and poll until the power state settles.
  name: Dell Servers Power Action with State Polling
  slug: dell-servers-power-action-poll-workflow
- description: Open a Redfish session and list systems using the session token.
  name: Dell Servers Redfish Session Bootstrap
  slug: dell-servers-redfish-session-bootstrap-workflow
- description: Read a system, set a pending BIOS boot override, then power-cycle it.
  name: Dell Servers Set Boot Device and Reset
  slug: dell-servers-set-boot-and-reset-workflow
- description: Collect system, storage, network, and BIOS detail for one server.
  name: Dell Servers System Hardware Inventory
  slug: dell-servers-system-inventory-workflow
- description: Discover metric reports and subscribe to telemetry events.
  name: Dell Servers Telemetry Subscription Setup
  slug: dell-servers-telemetry-subscription-workflow
artifact_total: 102
collections:
- collection_type: postman
  name: Dell Servers Dell iDRAC Redfish REST API
  slug: postman-dell-servers-idrac-redfish
- collection_type: postman
  name: Dell Servers Dell OpenManage Enterprise API
  slug: postman-dell-servers-openmanage-enterprise
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts API
  slug: open-dell-servers-accounts-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Alerts API
  slug: open-dell-servers-alerts-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Application Settings API
  slug: open-dell-servers-application-settings-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Chassis API
  slug: open-dell-servers-chassis-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Configuration API
  slug: open-dell-servers-configuration-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Devices API
  slug: open-dell-servers-devices-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Discovery API
  slug: open-dell-servers-discovery-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Event Service API
  slug: open-dell-servers-event-service-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Firmware API
  slug: open-dell-servers-firmware-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Groups API
  slug: open-dell-servers-groups-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST API
  slug: open-dell-servers-idrac-redfish
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Jobs API
  slug: open-dell-servers-jobs-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Managers API
  slug: open-dell-servers-managers-api
- collection_type: open
  name: Dell Servers Dell OpenManage Enterprise API
  slug: open-dell-servers-openmanage-enterprise
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Reports API
  slug: open-dell-servers-reports-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Service Root API
  slug: open-dell-servers-service-root-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Sessions API
  slug: open-dell-servers-sessions-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Systems API
  slug: open-dell-servers-systems-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Task Service API
  slug: open-dell-servers-task-service-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Telemetry Service API
  slug: open-dell-servers-telemetry-service-api
- collection_type: open
  name: Dell Servers Dell iDRAC Redfish REST Accounts Update Service API
  slug: open-dell-servers-update-service-api
common:
- group: commercial
  href: https://artifacts.apis.io/dell-servers/plans/dell-servers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dell-servers-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dell-servers/rate-limits/dell-servers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dell-servers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dell-servers/finops/dell-servers-finops.yml
  title: ''
  type: FinOps
  url: finops/dell-servers-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.dell.com/en-us/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dell.com/en-us/blog/feed/
- group: other
  href: https://artifacts.apis.io/dell-servers/capabilities/dell-servers-capability-edges.yml
  title: Dell Servers Business Capability Map
  type: CapabilityMap
  url: capabilities/dell-servers-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dell/OpenManage-Enterprise/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/dell/OpenManage-Enterprise/blob/main/docs/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/dell/OpenManage-Enterprise/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/dell-servers/agentic-access/dell-servers-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dell-servers-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dell-servers/security/dell-servers-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dell-servers-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dell-servers/security/dell-servers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dell-servers-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dell-servers/authentication/dell-servers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dell-servers-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dell-servers/overview
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-chassis-health-report-workflow.yml
  title: Dell Servers Chassis Health Report
  type: Arazzo
  url: arazzo/dell-servers-chassis-health-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-firmware-inventory-tasks-workflow.yml
  title: Dell Servers Firmware Inventory and Task Audit
  type: Arazzo
  url: arazzo/dell-servers-firmware-inventory-tasks-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-manager-overview-workflow.yml
  title: Dell Servers iDRAC Manager Overview
  type: Arazzo
  url: arazzo/dell-servers-manager-overview-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-ome-alert-triage-workflow.yml
  title: Dell Servers OpenManage Alert Triage
  type: Arazzo
  url: arazzo/dell-servers-ome-alert-triage-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-ome-device-inventory-workflow.yml
  title: Dell Servers OpenManage Device Inventory Deep Dive
  type: Arazzo
  url: arazzo/dell-servers-ome-device-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-ome-discovery-workflow.yml
  title: Dell Servers OpenManage Device Discovery
  type: Arazzo
  url: arazzo/dell-servers-ome-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-ome-firmware-compliance-workflow.yml
  title: Dell Servers OpenManage Firmware Compliance Check
  type: Arazzo
  url: arazzo/dell-servers-ome-firmware-compliance-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-ome-firmware-update-job-workflow.yml
  title: Dell Servers OpenManage Firmware Update Job
  type: Arazzo
  url: arazzo/dell-servers-ome-firmware-update-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-ome-group-devices-workflow.yml
  title: Dell Servers OpenManage Group Device Expansion
  type: Arazzo
  url: arazzo/dell-servers-ome-group-devices-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-ome-session-list-devices-workflow.yml
  title: Dell Servers OpenManage Session and Device Listing
  type: Arazzo
  url: arazzo/dell-servers-ome-session-list-devices-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-ome-template-deploy-job-workflow.yml
  title: Dell Servers OpenManage Template Deployment Job
  type: Arazzo
  url: arazzo/dell-servers-ome-template-deploy-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-power-action-poll-workflow.yml
  title: Dell Servers Power Action with State Polling
  type: Arazzo
  url: arazzo/dell-servers-power-action-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-redfish-session-bootstrap-workflow.yml
  title: Dell Servers Redfish Session Bootstrap
  type: Arazzo
  url: arazzo/dell-servers-redfish-session-bootstrap-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-set-boot-and-reset-workflow.yml
  title: Dell Servers Set Boot Device and Reset
  type: Arazzo
  url: arazzo/dell-servers-set-boot-and-reset-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-system-inventory-workflow.yml
  title: Dell Servers System Hardware Inventory
  type: Arazzo
  url: arazzo/dell-servers-system-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/dell-servers/arazzo/dell-servers-telemetry-subscription-workflow.yml
  title: Dell Servers Telemetry Subscription Setup
  type: Arazzo
  url: arazzo/dell-servers-telemetry-subscription-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.dell.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dell.com/support/manuals/en-us/idrac9-lifecycle-controller-v6.x-series/smog_26.0/idrac-restful-apis-redfish-standards-based?guid=guid-476c6603-818e-4e2e-82f0-699bde0c3a3c&lang=en-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.dell.com/support/product-details/en-us/product/dell-openmanage-enterprise/resources/manuals
- group: operate
  title: ''
  type: Support
  url: https://www.dell.com/support
- group: operate
  title: ''
  type: Community
  url: https://www.dell.com/community/
- group: company
  title: ''
  type: Blog
  url: https://www.dell.com/community/en/topics/developer-blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://i.dell.com/sites/csdocuments/Legal_Docs/en/us/api-terms-of-use_en.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dell.com/en-us/lp/legal/policies-privacy
- group: company
  title: ''
  type: Website
  url: https://www.dell.com/en-us/lp/dt/open-manage
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dell
- group: build
  title: ''
  type: SDKs
  url: https://developer.dell.com/apis/
- group: start
  title: ''
  type: Signup
  url: https://developer.dell.com/
- group: start
  title: ''
  type: Login
  url: https://developer.dell.com/
- group: design
  href: https://artifacts.apis.io/dell-servers/json-ld/dell-servers-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dell-servers-context.jsonld
- group: design
  href: https://artifacts.apis.io/dell-servers/vocabulary/dell-servers-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dell-servers-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/dell-servers/terms/dell-servers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dell-servers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dell-servers/privacy/dell-servers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dell-servers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dell-servers/eligibility/dell-servers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dell-servers-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dell-servers/ai-preferences/dell-servers-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dell-servers-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dell-servers/data-license/dell-servers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dell-servers-data-license.yml
created: '2024-01-01'
description: APIs for managing and monitoring Dell PowerEdge servers and infrastructure, including the iDRAC Redfish out-of-band management interface, OpenManage Enterprise centralized console and its modular, power, support, and VMware integrations, telemetry streaming, the Lifecycle Controller, RACADM, and the legacy WSMan interface.
finops:
- has_sources: true
  method: generated
  name: Dell Servers Finops
  primary_unit: ''
  service_category: Hardware Infrastructure
  slug: dell-servers-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dell-servers.png
json_schemas:
- name: Alert
  property_count: 11
  slug: dell-servers-alert
- name: Bios
  property_count: 4
  slug: dell-servers-bios
- name: Chassis
  property_count: 13
  slug: dell-servers-chassis
- name: ComputerSystem
  property_count: 19
  slug: dell-servers-computersystem
- name: ComputerSystemCollection
  property_count: 5
  slug: dell-servers-computersystemcollection
- name: ConfigTemplate
  property_count: 9
  slug: dell-servers-configtemplate
- name: Device
  property_count: 15
  slug: dell-servers-device
- name: DiscoveryConfigGroup
  property_count: 4
  slug: dell-servers-discoveryconfiggroup
- name: EventSubscription
  property_count: 4
  slug: dell-servers-eventsubscription
- name: FirmwareBaseline
  property_count: 5
  slug: dell-servers-firmwarebaseline
- name: FirmwareCatalog
  property_count: 6
  slug: dell-servers-firmwarecatalog
- name: Group
  property_count: 9
  slug: dell-servers-group
- name: InventoryDetail
  property_count: 2
  slug: dell-servers-inventorydetail
- name: Job
  property_count: 9
  slug: dell-servers-job
- name: JobRequest
  property_count: 4
  slug: dell-servers-jobrequest
- name: Manager
  property_count: 7
  slug: dell-servers-manager
- name: Power
  property_count: 3
  slug: dell-servers-power
- name: ReportDefinition
  property_count: 5
  slug: dell-servers-reportdefinition
- name: ResetAction
  property_count: 1
  slug: dell-servers-resetaction
- name: ResourceCollection
  property_count: 5
  slug: dell-servers-resourcecollection
- name: ResourceLink
  property_count: 1
  slug: dell-servers-resourcelink
- name: ServiceRoot
  property_count: 14
  slug: dell-servers-serviceroot
- name: Status
  property_count: 3
  slug: dell-servers-status
- name: Thermal
  property_count: 3
  slug: dell-servers-thermal
json_structures:
- name: Dell Servers Structure
  property_count: 0
  slug: dell-servers-structure
jsonld:
- class_count: 10
  name: Dell Servers Context
  property_count: 12
  slug: dell-servers-context
layout: provider
modified: '2026-10-06'
name: Dell Servers
nav: Providers
network: true
overview: 'Dell Servers publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Accounts API, Alerts API, Application Settings API, and 24 more. Tagged areas include Hardware, Infrastructure, Management, Monitoring, and Servers.


  The Dell Servers catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Dell Servers'' developer surface includes engineering blog, authentication, developer portal, getting-started guide, documentation, support, GitHub presence, and 43 more developer resources.'
plans:
- name: Dell Servers Plans Pricing
  plan_count: 3
  slug: dell-servers-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Dell Servers Rate Limits
  slug: dell-servers-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Dell Servers — idrac redfish rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: dell-servers-idrac-redfish-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dell Servers — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: dell-servers-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Dell Servers — openmanage enterprise rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: dell-servers-openmanage-enterprise-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: base
      contribution: -2.02
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.63
  coverage:
    artifact_dirs: 30
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 27.3
    contract_quality: 66.0
    developer_ergonomics: 40.7
    discoverability: 64.3
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 25.0
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 19
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dell-servers/dell-servers-2026-06-20T175900.png
security:
- kind: authentication
  name: Dell Servers Authentication
  slug: dell-servers-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Dell Servers Domain Security
  slug: dell-servers-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dell Servers Vulnerability Disclosure
  slug: dell-servers-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: dell-servers
tags:
- Hardware
- Infrastructure
- Management
- Monitoring
- Servers
website: https://www.dell.com/en-us/lp/dt/open-manage
---
