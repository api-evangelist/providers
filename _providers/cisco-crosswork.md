---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 201
  human_in_the_loop: 4
  name: Cisco Crosswork Agentic Access
  operation_count: 483
  slug: cisco-crosswork-agentic-access
  summary_line: 483 operations · 201 acting · 4 human-in-the-loop
api_count: 50
apis:
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Add Credentials API from Cisco Crosswork — 1 operation(s) for add credentials.
  name: Cisco Crosswork Add Credentials API
  phrasing_intents:
  - id: postV1Credentials
    intent: Add credential profiles in bulk
    question: How do I onboard many credential profiles at once?
  phrasing_ops: 1
  slug: cisco-crosswork-add-credentials-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Add Data Gateway Enrollments API from Cisco Crosswork — 1 operation(s) for add data gateway enrollments.
  name: Cisco Crosswork Add Data Gateway Enrollments API
  phrasing_intents:
  - id: SetDgEnrollments
    intent: Enroll data gateway enrollments
    question: How do I enroll a data gateway in CrossWork?
  phrasing_ops: 1
  slug: cisco-crosswork-add-data-gateway-enrollments-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Add Destinations API from Cisco Crosswork — 1 operation(s) for add destinations.
  name: Cisco Crosswork Add Destinations API
  phrasing_intents:
  - id: postV1Destinations
    intent: Add destinations to CrossWork
    question: How do I add destinations to CrossWork?
  phrasing_ops: 1
  slug: cisco-crosswork-add-destinations-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Add Nodes/Devices API from Cisco Crosswork — 1 operation(s) for add nodes/devices.
  name: Cisco Crosswork Add Nodes/Devices API
  phrasing_intents:
  - id: postV1Nodes
    intent: Add a node to CrossWork Inventory
    question: How do I add a new node to CrossWork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-add-nodes-devices-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Add Policies API from Cisco Crosswork — 1 operation(s) for add policies.
  name: Cisco Crosswork Add Policies API
  phrasing_intents:
  - id: postV1Policies
    intent: Add policy information to CrossWork
    question: How do I add policy information to CrossWork?
  phrasing_ops: 1
  slug: cisco-crosswork-add-policies-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Add Providers API from Cisco Crosswork — 1 operation(s) for add providers.
  name: Cisco Crosswork Add Providers API
  phrasing_intents:
  - id: postV1Providers
    intent: Add a device provider
    question: How do I add a new device provider to Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-add-providers-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Add Tags API from Cisco Crosswork — 1 operation(s) for add tags.
  name: Cisco Crosswork Add Tags API
  phrasing_intents:
  - id: postV1Tags
    intent: Create tags for nodes
    question: How do I create tags to group nodes in CrossWork?
  phrasing_ops: 1
  slug: cisco-crosswork-add-tags-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Add via CSV file API from Cisco Crosswork — 1 operation(s) for add via csv file.
  name: Cisco Crosswork Add via CSV file API
  phrasing_intents:
  - id: postV1Csvupload
    intent: Add inventory items from a CSV file
    question: How do I bulk add devices or credentials to Crosswork by uploading a CSV?
  phrasing_ops: 1
  slug: cisco-crosswork-add-via-csv-file-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: The Alarms API from Cisco Crosswork — 9 operation(s) for alarms.
  name: Cisco Crosswork Alarms API
  phrasing_intents:
  - id: AcknowledgeAlarms
    intent: Acknowledge alarms
    question: How do I acknowledge alarms in Crosswork?
  - id: ClearAlarms
    intent: Clear alarms
    question: How do I clear alarms that have been resolved?
  - id: RaiseEvent
    intent: Raise an event
    question: How do I raise a custom event for a device?
  - id: NoteAlarms
    intent: Add a note to alarms
    question: How do I annotate alarms with a note?
  - id: GetAlarms
    intent: List alarms
    question: Which alarms are currently open?
  - id: DelRestDestination
    intent: Remove a REST destination
    question: How do I stop sending alarms to a REST endpoint?
  - id: AddRestDestination
    intent: Add a REST destination
    question: How do I send alarms to a REST endpoint?
  - id: GetRestDestinations
    intent: List REST destinations
    question: Which REST endpoints receive alarms?
  phrasing_ops: 11
  slug: cisco-crosswork-alarms-api
- baseURL: https://{crosswork-host}:{port}/crosswork/platform
  baseurl_source: declared
  description: APIs to get the Alerts of Crosswork HTTPS Cert expiry and update
  name: Cisco Crosswork Alert API
  phrasing_intents:
  - id: GetAlerts
    intent: List alerts from the Crosswork Platform
    question: What alerts are currently raised in Crosswork?
  phrasing_ops: 1
  slug: cisco-crosswork-alert-api-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: API Controller
  name: Cisco Crosswork API Controller API
  phrasing_intents:
  - id: fullResyncUsingPOST
    intent: Resync all service types
    question: How do I force a full resync of every service type?
  - id: serviceResyncUsingPOST
    intent: Resync one service
    question: How do I resync a single service and its service plan?
  - id: serviceStatusUsingGET
    intent: Check the service status
    question: Which node is the active service leader right now?
  - id: typeResyncUsingPOST
    intent: Resync a service type
    question: How do I resync a service type and its resources?
  phrasing_ops: 4
  slug: cisco-crosswork-api-controller-api
- baseURL: https://{crosswork-host}:{port}/crosswork/authconfig
  baseurl_source: declared
  description: The authconfig API from Cisco Crosswork — 2 operation(s) for authconfig.
  name: Cisco Crosswork Authconfig API
  phrasing_intents:
  - id: GetAllTacacs
    intent: List configured TACACS servers
    question: Which TACACS servers are configured for remote authentication?
  - id: UpdateAllTacacs
    intent: Replace the TACACS server list
    question: How do I replace the whole list of TACACS servers?
  - id: LdapGetAll
    intent: List configured LDAP servers
    question: Which LDAP servers are configured for remote authentication?
  - id: LdapUpdate
    intent: Replace the LDAP server list
    question: How do I replace the whole list of LDAP servers?
  phrasing_ops: 4
  slug: cisco-crosswork-authconfig-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: The BackupServices API from Cisco Crosswork — 13 operation(s) for backupservices.
  name: Cisco Crosswork Backup Services API
  phrasing_intents:
  - id: RequestJobsBackupRestore
    intent: Start a backup restore job
    question: How do I kick off a restore of my backed-up jobs?
  - id: RequestTasksBackupRestore
    intent: Get tasks of a backup restore job
    question: What tasks make up a backup restore job?
  - id: RequestJobDetailsBackupRestore
    intent: Get details of a backup restore job
    question: Did my backup restore job succeed?
  - id: RequestVMBackup
    intent: Start a VM backup
    question: How do I back up a virtual machine?
  - id: GetVMBackupRemoteLocation
    intent: Get the remote backup location
    question: Where are my VM backups stored?
  - id: RequestVMBackupRemoteLocation
    intent: Set the remote backup location
    question: How do I store VM backups on a remote host?
  - id: RequestVMBackupRestoreJobNames
    intent: List VM backup restore jobs
    question: Which VM backup jobs can I restore?
  - id: RequestVMBackupVerify
    intent: Verify VM backups
    question: How do I check that my VM backups are valid?
  phrasing_ops: 14
  slug: cisco-crosswork-backupservices-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: The ClusterManager API from Cisco Crosswork — 26 operation(s) for clustermanager.
  name: Cisco Crosswork Cluster Manager API
  phrasing_intents:
  - id: ExecuteAction
    intent: Run an action on a micro service
    question: How do I trigger a micro service action on a cluster node?
  - id: GetAppDetails
    intent: Get details of a micro service
    question: What are the details of a particular micro service?
  - id: GetAppHealthSummaryList
    intent: List health summaries for all micro services
    question: Which micro services are healthy across the cluster?
  - id: GetAppHealthSummary
    intent: Get health summary for one micro service
    question: How do I get the health summary for a single service?
  - id: GetAppResource
    intent: Get resource health of a micro service
    question: What resource health does a micro service report?
  - id: GetPublishCollectJobs
    intent: List publish and collect jobs
    question: Which publish and collect jobs are running?
  - id: PublishCollectJobData
    intent: Publish collected troubleshooting data
    question: How do I send collected troubleshooting data to a remote location?
  - id: ChangeCollectConfig
    intent: Change the collection timeout
    question: How do I change how long collection waits before timing out?
  phrasing_ops: 26
  slug: cisco-crosswork-clustermanager-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: The CollectionService API from Cisco Crosswork — 9 operation(s) for collectionservice.
  name: Cisco Crosswork Collection Service API
  phrasing_intents:
  - id: DeleteCollectionJob
    intent: Delete a collection job
    question: How do I cancel a collection job I no longer need?
  - id: CreateCollectionJob
    intent: Create a collection job
    question: How do I schedule a new collection job for a device or device group?
  - id: GetCollectionJobConfig
    intent: Get a collection job's configuration
    question: What configuration is set on a collection job?
  - id: GetCollectionControlStatusPerDevice
    intent: Get collection control status per device
    question: What is the collection control status for each device in a job?
  - id: GetCollectionJobCount
    intent: Count collection jobs
    question: How many collection jobs are in the system?
  - id: GetCollectionDataMetricsPerDevice
    intent: Get collection data metrics per device
    question: What metrics are collected per device in a job?
  - id: GetCollectionDataStatusPerDevice
    intent: Get collection data status per device
    question: What is the data collection status for each device?
  - id: GetCollectionJobState
    intent: Get a collection job's overall state
    question: What is the overall state of a collection job?
  phrasing_ops: 10
  slug: cisco-crosswork-collectionservice-api
- baseURL: https://{crosswork-host}:{port}/crosswork/dg-manager
  baseurl_source: declared
  description: The Command API from Cisco Crosswork — 3 operation(s) for command.
  name: Cisco Crosswork Command API
  phrasing_intents:
  - id: SubmitShowtechCommand
    intent: Collect CDG showtech logs
    question: How do I collect showtech logs from a CDG?
  - id: SubmitRebootCommand
    intent: Reboot a CDG
    question: How do I reboot a CDG?
  - id: ShowtechStatusRequest
    intent: Check showtech log collection status
    question: Has the showtech log collection finished?
  phrasing_ops: 3
  slug: cisco-crosswork-command-api
- baseURL: https://{crosswork-host}:{port}/crosswork/platform
  baseurl_source: declared
  description: APIs to get the Health of Crosswork Applications and their dependent services
  name: Cisco Crosswork Health API
  phrasing_intents:
  - id: GetAppsSummary
    intent: Get the health summary of all platform apps
    question: Is every application on the Crosswork Platform running healthily?
  - id: GetAppServicesSummary
    intent: Get the health summary of one platform app
    question: Is a particular application on the platform healthy?
  - id: GetAppServiceDetail
    intent: Get the health summary of one service in an app
    question: Is a specific service within an application healthy?
  - id: GetSystemSummary
    intent: Get the health summary of the whole platform
    question: Is the entire Crosswork Platform healthy?
  phrasing_ops: 4
  slug: cisco-crosswork-crosswork-health-api-api
- baseURL: https://{crosswork-host}:{port}/crosswork/dg-manager
  baseurl_source: declared
  description: The Custom Files API from Cisco Crosswork — 4 operation(s) for custom files.
  name: Cisco Crosswork Custom Files API
  phrasing_intents:
  - id: PostCustomSoftwareFile
    intent: Upload a custom software file
    question: How do I upload a custom device package for SNMP collectors?
  - id: PutUploadMIBPackage
    intent: Replace the custom MIB package
    question: How do I replace the custom-mib-packages.tar.xz MIB package?
  - id: deleteCustomSoftwarePackage
    intent: Delete custom software packages
    question: How do I delete custom software packages I no longer need?
  - id: GetUploadedCustomSoftware
    intent: List uploaded custom software files
    question: Which custom software files have I uploaded?
  - id: DownloadCustom-mib-packages
    intent: Download the custom MIB package
    question: How do I download the custom-mib-packages.tar.xz file?
  phrasing_ops: 5
  slug: cisco-crosswork-custom-files-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: The CwVmMangager API from Cisco Crosswork — 19 operation(s) for cwvmmangager.
  name: Cisco Crosswork Cw Vm Mangager API
  phrasing_intents:
  - id: GetVMMActions
    intent: List Crosswork VMM actions
    question: What actions can I take on a Crosswork VM Manager node?
  - id: GetAll
    intent: Get all data centre, cluster and VM info
    question: Can I get every data centre, cluster and VM configured in Crosswork in one call?
  - id: GetClusters
    intent: List configured clusters
    question: Which clusters are configured in Crosswork?
  - id: GetCluster
    intent: Get a cluster by ID
    question: What is configured on the cluster with a given ID?
  - id: GetDCs
    intent: List configured data centres
    question: Which data centres are configured in Crosswork?
  - id: GetVCentre
    intent: Get a vCenter data centre by ID
    question: What vCenter data centre is configured with a given ID?
  - id: PatchVCentreDC
    intent: Update a vCenter data centre
    question: Can I change the vCenter user, password or address for a data centre?
  - id: ImportInventory
    intent: Import a base64-encoded inventory file
    question: Can I upload an inventory file to import VMs?
  phrasing_ops: 22
  slug: cisco-crosswork-cwvmmangager-api
- baseURL: https://{crosswork-host}:{port}/crosswork/ztp/
  baseurl_source: declared
  description: The cwztpdevice API from Cisco Crosswork — 8 operation(s) for cwztpdevice.
  name: Cisco Crosswork Cwztpdevice API
  phrasing_intents:
  - id: DeleteDevice
    intent: Delete ZTP devices in bulk
    question: Can I remove several ZTP devices from Crosswork at once?
  - id: SetDevices
    intent: Add ZTP devices in bulk
    question: Can I add many ZTP devices to Crosswork in one request?
  - id: UpdateDevice
    intent: Update a ZTP device's details
    question: Can I change the image or config a ZTP device is assigned to?
  - id: UpdateDeviceStatus
    intent: Update a ZTP device's status
    question: Can I change a ZTP device's status from in progress to unprovisioned?
  - id: ZtpsampleService
    intent: Get a CSV template for ZTP devices
    question: Can I download a CSV template with sample data for ZTP devices?
  - id: ExportDevice
    intent: Export ZTP devices as CSV
    question: Can I export my ZTP devices as a CSV file?
  - id: ImportDevices
    intent: Import ZTP devices from a CSV
    question: Can I import ZTP devices from a CSV file?
  - id: GetDevicesPolicies
    intent: List policies applied to ZTP devices
    question: Which policies apply to my ZTP devices?
  phrasing_ops: 11
  slug: cisco-crosswork-cwztpdevice-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: The cwztpdynamicconfigs API from Cisco Crosswork — 1 operation(s) for cwztpdynamicconfigs.
  name: Cisco Crosswork Cwztpdynamicconfigs API
  phrasing_intents:
  - id: GetDynamicConfigs
    intent: Get dynamic ZTP configuration attributes
    question: What dynamic configuration attributes are set for a ZTP profile?
  phrasing_ops: 1
  slug: cisco-crosswork-cwztpdynamicconfigs-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: The cwztpprofile API from Cisco Crosswork — 2 operation(s) for cwztpprofile.
  name: Cisco Crosswork Cwztpprofile API
  phrasing_intents:
  - id: DeleteProfile
    intent: Delete ZTP provisioning profiles
    question: How do I remove a ZTP profile?
  - id: SetProfiles
    intent: Bulk add ZTP provisioning profiles
    question: Can I add many ZTP profiles in one request?
  - id: UpdateProfile
    intent: Update a ZTP provisioning profile
    question: How do I change the image or config on a ZTP profile?
  - id: GetProfileList
    intent: List ZTP provisioning profiles
    question: Which ZTP profiles are configured?
  phrasing_ops: 4
  slug: cisco-crosswork-cwztpprofile-api
- baseURL: https://{crosswork-host}:{port}/crosswork/nbi/optima/v1/restconf
  baseurl_source: declared
  description: data resources
  name: Cisco Crosswork Data API
  slug: cisco-crosswork-data-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Delete Credentials API from Cisco Crosswork — 1 operation(s) for delete credentials.
  name: Cisco Crosswork Delete Credentials API
  phrasing_intents:
  - id: deleteV1Credentials
    intent: Delete credential profiles
    question: How do I remove credential profiles from Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-delete-credentials-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Delete Data Gateway Enrollments API from Cisco Crosswork — 1 operation(s) for delete data gateway enrollments.
  name: Cisco Crosswork Delete Data Gateway Enrollments API
  phrasing_intents:
  - id: DeleteDgEnrollments
    intent: Delete data gateway enrollments
    question: How do I remove all data gateway enrollments from Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-delete-data-gateway-enrollments-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Delete Destinations API from Cisco Crosswork — 1 operation(s) for delete destinations.
  name: Cisco Crosswork Delete Destinations API
  phrasing_intents:
  - id: deleteV1Destinations
    intent: Delete destinations
    question: How do I remove destinations from Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-delete-destinations-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Delete Nodes/Devices API from Cisco Crosswork — 1 operation(s) for delete nodes/devices.
  name: Cisco Crosswork Delete Nodes/Devices API
  phrasing_intents:
  - id: deleteV1Nodes
    intent: Delete nodes from CrossWork
    question: How do I remove a large number of nodes from CrossWork?
  phrasing_ops: 1
  slug: cisco-crosswork-delete-nodes-devices-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Delete Policies API from Cisco Crosswork — 1 operation(s) for delete policies.
  name: Cisco Crosswork Delete Policies API
  phrasing_intents:
  - id: deleteV1Policies
    intent: Delete policies
    question: How do I delete policies from Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-delete-policies-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Delete Providers API from Cisco Crosswork — 1 operation(s) for delete providers.
  name: Cisco Crosswork Delete Providers API
  phrasing_intents:
  - id: deleteV1Providers
    intent: Delete device providers
    question: How do I remove a device provider from Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-delete-providers-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Delete Tags API from Cisco Crosswork — 1 operation(s) for delete tags.
  name: Cisco Crosswork Delete Tags API
  phrasing_intents:
  - id: deleteV1Tags
    intent: Delete tags from CrossWork inventory
    question: How do I remove tags from CrossWork that are no longer used?
  phrasing_ops: 1
  slug: cisco-crosswork-delete-tags-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Delete via CSV file API from Cisco Crosswork — 1 operation(s) for delete via csv file.
  name: Cisco Crosswork Delete via CSV file API
  phrasing_intents:
  - id: deleteV1Csvupload
    intent: Delete inventory items by CSV upload
    question: How do I bulk delete devices or credentials from Crosswork using a CSV file?
  phrasing_ops: 1
  slug: cisco-crosswork-delete-via-csv-file-api
- baseURL: https://{crosswork-host}:{port}/crosswork/imagesvc/
  baseurl_source: declared
  description: File Controller
  name: Cisco Crosswork File Controller API
  phrasing_intents:
  - id: downloadImageFromDeviceByImageIdUsingGET
    intent: Download an image file from a device by ID
    question: How do I download an image file from a device using its ID?
  - id: downloadImageFromDeviceByRandomIdUsingGET
    intent: Download an image file from a device by token
    question: How do I download an image from a device using a random token?
  - id: downloadImageByImageIdUsingGET
    intent: Download an image file by ID
    question: How do I download an image file by its ID?
  phrasing_ops: 3
  slug: cisco-crosswork-file-controller-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The Flat L2VPN Provision API from Cisco Crosswork — 1 operation(s) for flat l2vpn provision.
  name: Cisco Crosswork Flat L2VPN Provision API
  phrasing_intents:
  - id: data_cisco_flat_L2vpn_fp_flat_L2vpn_flat_L2vpn_name_post
    intent: Create a new flat L2VPN service
    question: How do I set up a new flat L2VPN service between sites under a unique service name?
  - id: data_cisco_flat_L2vpn_fp_flat_L2vpn_flat_L2vpn_name_put
    intent: Create a flat L2VPN service
    question: How do I create a flat Layer 2 VPN service?
  - id: data_cisco_flat_L2vpn_fp_flat_L2vpn_flat_L2vpn_name_patch
    intent: Update a flat L2VPN service
    question: How do I change the configuration of an existing flat L2VPN service?
  - id: data_cisco_flat_L2vpn_fp_flat_L2vpn_flat_L2vpn_name_delete
    intent: Delete a flat L2VPN service
    question: How do I delete a flat Layer 2 VPN service?
  phrasing_ops: 4
  slug: cisco-crosswork-flat-l2vpn-provision-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The Flat L2VPN Retrieval API from Cisco Crosswork — 2 operation(s) for flat l2vpn retrieval.
  name: Cisco Crosswork Flat L2VPN Retrieval API
  phrasing_intents:
  - id: data_cisco_flat_L2vpn_fp_flat_L2vpn_flat_L2vpn_name_get
    intent: Get a flat L2VPN service
    question: What is configured on a flat L2VPN service?
  - id: data_cisco_flat_L2vpn_fp_flat_L2vpn_plan_flat_L2vpn_plan_name_get
    intent: Get a flat L2VPN plan
    question: What does a flat L2VPN service plan contain?
  phrasing_ops: 2
  slug: cisco-crosswork-flat-l2vpn-retrieval-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The Flat L3VPN Provision API from Cisco Crosswork — 1 operation(s) for flat l3vpn provision.
  name: Cisco Crosswork Flat L3VPN Provision API
  phrasing_intents:
  - id: data_cisco_flat_L3vpn_fp_flat_L3vpn_flat_L3vpn_name_post
    intent: Provision a flat L3VPN service
    question: What does provisioning a flat L3VPN service require?
  - id: data_cisco_flat_L3vpn_fp_flat_L3vpn_flat_L3vpn_name_put
    intent: Create a flat L3VPN service
    question: How do I provision a flat L3VPN service on Crosswork?
  - id: data_cisco_flat_L3vpn_fp_flat_L3vpn_flat_L3vpn_name_patch
    intent: Update a flat L3VPN service
    question: How do I change an existing flat L3VPN service?
  - id: data_cisco_flat_L3vpn_fp_flat_L3vpn_flat_L3vpn_name_delete
    intent: Delete a flat L3VPN service
    question: How do I remove a flat L3VPN service?
  phrasing_ops: 4
  slug: cisco-crosswork-flat-l3vpn-provision-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The Flat L3VPN Retrieval API from Cisco Crosswork — 2 operation(s) for flat l3vpn retrieval.
  name: Cisco Crosswork Flat L3VPN Retrieval API
  phrasing_intents:
  - id: data_cisco_flat_L3vpn_fp_flat_L3vpn_flat_L3vpn_name_get
    intent: Get a flat L3VPN service
    question: How do I see the configuration of one flat L3VPN service?
  - id: data_cisco_flat_L3vpn_fp_flat_L3vpn_plan_flat_L3vpn_plan_name_get
    intent: Get a flat L3VPN plan
    question: What does a flat L3VPN service plan contain?
  phrasing_ops: 2
  slug: cisco-crosswork-flat-l3vpn-retrieval-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Credentials API from Cisco Crosswork — 1 operation(s) for get credentials.
  name: Cisco Crosswork Get Credentials API
  phrasing_intents:
  - id: postV1CredentialsQuery
    intent: Search saved credentials
    question: Which credentials are stored in Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-get-credentials-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Data Gateway Enrollments API from Cisco Crosswork — 1 operation(s) for get data gateway enrollments.
  name: Cisco Crosswork Get Data Gateway Enrollments API
  phrasing_intents:
  - id: GetDgEnrollments
    intent: List data gateway enrollments
    question: Which data gateways have enrolled devices?
  phrasing_ops: 1
  slug: cisco-crosswork-get-data-gateway-enrollments-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Destinations API from Cisco Crosswork — 1 operation(s) for get destinations.
  name: Cisco Crosswork Get Destinations API
  phrasing_intents:
  - id: postV1DestinationsQuery
    intent: List destinations
    question: Which destinations are configured in Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-get-destinations-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Inventory Jobs API from Cisco Crosswork — 1 operation(s) for get inventory jobs.
  name: Cisco Crosswork Get Inventory Jobs API
  phrasing_intents:
  - id: postV1JobsQuery
    intent: List inventory jobs
    question: Which inventory jobs have run on my devices?
  phrasing_ops: 1
  slug: cisco-crosswork-get-inventory-jobs-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Nodes Count API from Cisco Crosswork — 1 operation(s) for get nodes count.
  name: Cisco Crosswork Get Nodes Count API
  phrasing_intents:
  - id: getV1NodesCount
    intent: Count all nodes in the database
    question: How many nodes are in my Crosswork inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-get-nodes-count-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Nodes/Devices API from Cisco Crosswork — 1 operation(s) for get nodes/devices.
  name: Cisco Crosswork Get Nodes/Devices API
  phrasing_intents:
  - id: postV1NodesQuery
    intent: List inventory nodes
    question: Which devices are in my Crosswork inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-get-nodes-devices-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Nodes Summary API from Cisco Crosswork — 1 operation(s) for get nodes summary.
  name: Cisco Crosswork Get Nodes Summary API
  phrasing_intents:
  - id: postV1NodesQuerybrief
    intent: List nodes with a brief summary
    question: Can I get a quick summary of all nodes in Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-get-nodes-summary-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Policies API from Cisco Crosswork — 1 operation(s) for get policies.
  name: Cisco Crosswork Get Policies API
  phrasing_intents:
  - id: postV1PoliciesQuery
    intent: List policies
    question: Which policies are configured in Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-get-policies-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Providers API from Cisco Crosswork — 1 operation(s) for get providers.
  name: Cisco Crosswork Get Providers API
  phrasing_intents:
  - id: postV1ProvidersQuery
    intent: List device management providers
    question: Which device management providers are configured in Crosswork?
  phrasing_ops: 1
  slug: cisco-crosswork-get-providers-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Get Tags API from Cisco Crosswork — 1 operation(s) for get tags.
  name: Cisco Crosswork Get Tags API
  phrasing_intents:
  - id: postV1TagsQuery
    intent: Query device tags
    question: How do I find device tags matching a filter?
  phrasing_ops: 1
  slug: cisco-crosswork-get-tags-api
- baseURL: https://{crosswork-host}:{port}/crosswork/imagesvc/
  baseurl_source: declared
  description: Health Controller
  name: Cisco Crosswork Health Controller API
  phrasing_intents:
  - id: healthcheckUsingGET
    intent: Check the health of the ZTP image service
    question: Is the Zero Touch Provisioning image service up?
  phrasing_ops: 1
  slug: cisco-crosswork-health-controller-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The IETF L2VPN NM Provision API from Cisco Crosswork — 1 operation(s) for ietf l2vpn nm provision.
  name: Cisco Crosswork IETF L2VPN NM Provision API
  phrasing_intents:
  - id: data_ietf_l2vpn_ntw_l2vpn_ntw_vpn_services_vpn_service_vpn_service_vpn_id_post
    intent: Create a new L2VPN service instance
    question: How do I add a brand-new L2NM VPN service under a given VPN ID in Crosswork?
  - id: data_ietf_l2vpn_ntw_l2vpn_ntw_vpn_services_vpn_service_vpn_service_vpn_id_put
    intent: Create an L2VPN service
    question: How do I create a Layer 2 VPN service for an L2NM?
  - id: data_ietf_l2vpn_ntw_l2vpn_ntw_vpn_services_vpn_service_vpn_service_vpn_id_patch
    intent: Update an L2VPN service
    question: How do I change the port configurations of an L2VPN service?
  - id: data_ietf_l2vpn_ntw_l2vpn_ntw_vpn_services_vpn_service_vpn_service_vpn_id_delete
    intent: Delete an L2VPN service
    question: How do I delete a Layer 2 VPN service?
  phrasing_ops: 4
  slug: cisco-crosswork-ietf-l2vpn-nm-provision-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The IETF L2VPN NM Retrieval API from Cisco Crosswork — 2 operation(s) for ietf l2vpn nm retrieval.
  name: Cisco Crosswork IETF L2VPN NM Retrieval API
  phrasing_intents:
  - id: data_ietf_l2vpn_ntw_l2vpn_ntw_vpn_services_vpn_service_vpn_service_vpn_id_get
    intent: Get an L2VPN service
    question: How do I see the port configurations of an L2VPN service?
  - id: data_ietf_l2vpn_ntw_l2vpn_ntw_vpn_services_vpn_service_plan_vpn_service_plan_vpn_id_get
    intent: Get an L2VPN service plan
    question: What does a service plan look like for an L2VPN service?
  phrasing_ops: 2
  slug: cisco-crosswork-ietf-l2vpn-nm-retrieval-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The IETF-TE Provision API from Cisco Crosswork — 1 operation(s) for ietf-te provision.
  name: Cisco Crosswork IETF-TE Provision API
  phrasing_intents:
  - id: data_ietf_te_te_tunnels_tunnel_tunnel_name_patch
    intent: Update a P2P TE tunnel
    question: Can I change just the destination of an existing TE tunnel?
  - id: data_ietf_te_te_tunnels_tunnel_tunnel_name_put
    intent: Create or replace a P2P TE tunnel
    question: How do I create a point-to-point traffic engineering tunnel?
  - id: patchProxyNsoRestconfDataIetfTe:teTunnelsTunnel={tunnelName}
    intent: Patch a P2P TE tunnel
    question: Can I change a TE tunnel's attributes with a partial update?
  - id: data_ietf_te_te_tunnels_tunnel_tunnel_name_delete
    intent: Delete a P2P TE tunnel
    question: How do I tear down a point-to-point traffic engineering tunnel?
  phrasing_ops: 4
  slug: cisco-crosswork-ietf-te-provision-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The IETF-TE Retrieval API from Cisco Crosswork — 2 operation(s) for ietf-te retrieval.
  name: Cisco Crosswork IETF-TE Retrieval API
  phrasing_intents:
  - id: data_ietf_te_te_tunnels_tunnel_tunnel_name_get
    intent: Get a P2P TE tunnel
    question: How do I look up a point-to-point TE tunnel by name?
  - id: data_ietf_te_te_tunnels_tunnel_plan_tunnel_plan_name_get
    intent: Get a TE tunnel plan
    question: How do I read a TE tunnel plan by name?
  phrasing_ops: 2
  slug: cisco-crosswork-ietf-te-retrieval-api
- baseURL: https://{crosswork-host}:{port}/crosswork/imagesvc/
  baseurl_source: declared
  description: Image Controller
  name: Cisco Crosswork Image Controller API
  phrasing_intents:
  - id: getAllImagesUsingGET
    intent: List software images for ZTP
    question: Which software images are available for zero-touch provisioning?
  - id: deleteImagesByIdListUsingDELETE
    intent: Bulk delete software images
    question: Can I remove several software images in one request?
  - id: getImageCountUsingGET
    intent: Count software images
    question: How many software images are stored for ZTP?
  - id: getImageByIdUsingGET
    intent: Get a software image
    question: What are the details of one software image?
  - id: updateImageInfoUsingPUT
    intent: Update a software image's metadata
    question: Can I change the download URL or title of a ZTP image?
  - id: deleteImageByIdUsingDELETE
    intent: Delete a software image
    question: How do I remove a single software image?
  phrasing_ops: 6
  slug: cisco-crosswork-image-controller-api
- baseURL: https://{crosswork-host}:{port}/crosswork/imagesvc/
  baseurl_source: declared
  description: Image Platform Controller
  name: Cisco Crosswork Image Platform Controller API
  phrasing_intents:
  - id: getPlatformsUsingGET
    intent: List supported platforms
    question: Which device platforms does the image service support?
  - id: getFamiliesByPlatformUsingGET
    intent: List supported families for a platform
    question: What device families are supported on a given platform?
  - id: getVersionsByPlatformUsingGET
    intent: List supported versions for a platform
    question: Which software versions are supported on a platform?
  phrasing_ops: 3
  slug: cisco-crosswork-image-platform-controller-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The L2VPN Route Policy Provision API from Cisco Crosswork — 1 operation(s) for l2vpn route policy provision.
  name: Cisco Crosswork L2VPN Route Policy Provision API
  phrasing_intents:
  - id: data_cisco_flat_L2vpn_fp_l2vpn_route_policy_l2vpn_route_policy_name_post
    intent: Create an L2VPN route policy
    question: How do I create a new flat L2VPN route policy?
  - id: data_cisco_flat_L2vpn_fp_l2vpn_route_policy_l2vpn_route_policy_name_put
    intent: Replace an L2VPN route policy
    question: How do I overwrite an existing flat L2VPN route policy definition?
  - id: data_cisco_flat_L2vpn_fp_l2vpn_route_policy_l2vpn_route_policy_name_patch
    intent: Update an L2VPN route policy
    question: How do I change part of an existing flat L2VPN route policy?
  - id: data_cisco_flat_L2vpn_fp_l2vpn_route_policy_l2vpn_route_policy_name_delete
    intent: Delete an L2VPN route policy
    question: How do I remove a flat L2VPN route policy?
  phrasing_ops: 4
  slug: cisco-crosswork-l2vpn-route-policy-provision-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The L2VPN Route Policy Retrieval API from Cisco Crosswork — 1 operation(s) for l2vpn route policy retrieval.
  name: Cisco Crosswork L2VPN Route Policy Retrieval API
  phrasing_intents:
  - id: data_cisco_flat_L2vpn_fp_l2vpn_route_policy_l2vpn_route_policy_name_get
    intent: Get an L2VPN route policy
    question: What route policy is applied to my flat L2VPN service?
  phrasing_ops: 1
  slug: cisco-crosswork-l2vpn-route-policy-retrieval-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The L3VPN Route Policy Provision API from Cisco Crosswork — 1 operation(s) for l3vpn route policy provision.
  name: Cisco Crosswork L3VPN Route Policy Provision API
  phrasing_intents:
  - id: data_cisco_flat_L3vpn_fp_l3vpn_route_policy_l3vpn_route_policy_name_post
    intent: Create an L3VPN route policy
    question: How do I create a route policy for an L3VPN service?
  - id: data_cisco_flat_L3vpn_fp_l3vpn_route_policy_l3vpn_route_policy_name_put
    intent: Replace an L3VPN route policy
    question: How do I overwrite an existing L3VPN route policy definition?
  - id: data_cisco_flat_L3vpn_fp_l3vpn_route_policy_l3vpn_route_policy_name_patch
    intent: Update an L3VPN route policy
    question: How do I change an existing L3VPN route policy?
  - id: data_cisco_flat_L3vpn_fp_l3vpn_route_policy_l3vpn_route_policy_name_delete
    intent: Delete an L3VPN route policy
    question: How do I remove a route policy from an L3VPN?
  phrasing_ops: 4
  slug: cisco-crosswork-l3vpn-route-policy-provision-api
- baseURL: https://{crosswork-host}:{port}/crosswork
  baseurl_source: declared
  description: The L3VPN Route Policy Retrieval API from Cisco Crosswork — 1 operation(s) for l3vpn route policy retrieval.
  name: Cisco Crosswork L3VPN Route Policy Retrieval API
  phrasing_intents:
  - id: data_cisco_flat_L3vpn_fp_l3vpn_route_policy_l3vpn_route_policy_name_get
    intent: Get an L3VPN route policy
    question: How do I read the route policy used by an L3VPN?
  phrasing_ops: 1
  slug: cisco-crosswork-l3vpn-route-policy-retrieval-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: Log Controller
  name: Cisco Crosswork Log Controller API
  phrasing_intents:
  - id: changeLogLevelUsingGET
    intent: Change the log level
    question: How do I turn up the log level for troubleshooting?
  phrasing_ops: 1
  slug: cisco-crosswork-log-controller-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Map or Unmap Devices to a Data Gateway API from Cisco Crosswork — 1 operation(s) for map or unmap devices to a data gateway.
  name: Cisco Crosswork Map or Unmap Devices to a Data Gateway API
  phrasing_intents:
  - id: UpdateDGDeviceMapping
    intent: Map or unmap a data gateway to devices
    question: How do I attach a data gateway to a device?
  phrasing_ops: 1
  slug: cisco-crosswork-map-or-unmap-devices-to-a-data-gateway-api
- baseURL: https://{crosswork-host}:{port}/crosswork/password
  baseurl_source: declared
  description: The password API from Cisco Crosswork — 1 operation(s) for password.
  name: Cisco Crosswork Password API
  phrasing_intents:
  - id: ChangePassword
    intent: Change a local user password
    question: How do I change the password for a user account on the local authentication store?
  phrasing_ops: 1
  slug: cisco-crosswork-password-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Put/Replace destinations API from Cisco Crosswork — 1 operation(s) for put/replace destinations.
  name: Cisco Crosswork Put/Replace destinations API
  phrasing_intents:
  - id: putV1Destinations
    intent: Replace destinations information
    question: How do I replace the destinations information for my inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-put-replace-destinations-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Put/Replace Providers API from Cisco Crosswork — 1 operation(s) for put/replace providers.
  name: Cisco Crosswork Put/Replace Providers API
  phrasing_intents:
  - id: putV1Providers
    intent: Replace the device providers list
    question: How do I replace the list of device providers in Crosswork Inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-put-replace-providers-api
- baseURL: https://{crosswork-host}:{port}/crosswork/aaa
  baseurl_source: declared
  description: The rbac API from Cisco Crosswork — 6 operation(s) for rbac.
  name: Cisco Crosswork Rbac API
  phrasing_intents:
  - id: GetAuthorizedAPIs
    intent: List secured APIs
    question: Which secured APIs can my user account access?
  - id: GetAuthorizedAPIsByFeature
    intent: List secured APIs grouped by feature
    question: Which secured APIs belong to each feature?
  - id: GetRoles
    intent: List roles
    question: What roles exist in the local authentication store?
  - id: CreateRole
    intent: Create a role
    question: How do I create a new role for users?
  - id: UpdateRole
    intent: Update a role
    question: How do I change the access rights of an existing role?
  - id: DeleteRole
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: GetUsers
    intent: List users
    question: Who are the users in the local authentication store?
  - id: CreateUser
    intent: Create a user
    question: How do I add a user to the local authentication store?
  phrasing_ops: 10
  slug: cisco-crosswork-rbac-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Remove Tags from Nodes/Devices API from Cisco Crosswork — 1 operation(s) for remove tags from nodes/devices.
  name: Cisco Crosswork Remove Tags from Nodes/Devices API
  phrasing_intents:
  - id: putV1NodesUnassigntag
    intent: Remove tags from nodes
    question: How do I remove a tag from several nodes at once?
  phrasing_ops: 1
  slug: cisco-crosswork-remove-tags-from-nodes-devices-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Replaces Credentials API from Cisco Crosswork — 1 operation(s) for replaces credentials.
  name: Cisco Crosswork Replaces Credentials API
  phrasing_intents:
  - id: putV1Credentials
    intent: Replace credential profiles
    question: How do I bulk replace the credential profiles used to access devices?
  phrasing_ops: 1
  slug: cisco-crosswork-replaces-credentials-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Replaces Nodes/Devices API from Cisco Crosswork — 1 operation(s) for replaces nodes/devices.
  name: Cisco Crosswork Replaces Nodes/Devices API
  phrasing_intents:
  - id: putV1Nodes
    intent: Replace the bulk of nodes
    question: How do I replace many nodes in CrossWork at once?
  phrasing_ops: 1
  slug: cisco-crosswork-replaces-nodes-devices-api
- baseURL: https://{crosswork-host}:{port}/crosswork/nbi/optima/v1/restconf
  baseurl_source: declared
  description: root resources
  name: Cisco Crosswork Root API
  phrasing_intents:
  - id: root_get
    intent: Read the network state root
    question: What does the network state root contain?
  phrasing_ops: 1
  slug: cisco-crosswork-root-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: The TLSManager API from Cisco Crosswork — 11 operation(s) for tlsmanager.
  name: Cisco Crosswork TLS Manager API
  phrasing_intents:
  - id: GetAssocDetails
    intent: Get certificate association details
    question: Which certificate roles are associated with a given certificate?
  - id: GetCertDetailList
    intent: List detailed certificate information
    question: What are the full details of every certificate in the store?
  - id: ExportAllCerts
    intent: Export trust and intermediate stores
    question: How do I export both the trust store and intermediate key store of a certificate?
  - id: ExportIntermediateKeyStore
    intent: Export the intermediate key store
    question: Can I export just the intermediate key store of a certificate?
  - id: ExportTrustStore
    intent: Export the trust store
    question: How do I export the trust store of a certificate?
  - id: GetCertStoreLabels
    intent: Get trust and key store labels
    question: What labels are used for the trust and key stores of a certificate?
  - id: GetCertRoleNames
    intent: List certificate role names
    question: Which certificate roles are available in the store?
  - id: GetCertSummaryList
    intent: List certificate summaries
    question: What certificates are in the store, with just their summaries?
  phrasing_ops: 11
  slug: cisco-crosswork-tlsmanager-api
- baseURL: https://{crosswork-host}:{port}/crosswork/platform
  baseurl_source: declared
  description: Collect Logs, metrics and other details for the Tech-support to debug the Crosswork issues
  name: Cisco Crosswork Troubleshooting API
  phrasing_intents:
  - id: GetPublishCollectJobs
    intent: Check the status of data collection publish jobs
    question: Has my data collection publish job finished?
  - id: PublishCollectJobData
    intent: Publish collected troubleshooting data
    question: How do I send collected troubleshooting data to a remote location?
  - id: GetCollectJobsInfo
    intent: List data collection jobs
    question: Which data collection jobs are running?
  - id: RequestCollectJobs
    intent: Start data collection for troubleshooting
    question: How do I collect data for troubleshooting Crosswork Platform apps?
  - id: ChangeLogLevel
    intent: Change the logging level for a service
    question: How do I turn up the log level for a Crosswork service?
  phrasing_ops: 5
  slug: cisco-crosswork-troubleshooting-api-api
- baseURL: https://{crosswork-host}:{port}
  baseurl_source: declared
  description: Two Phase Commit Runner
  name: Cisco Crosswork Two Phase Commit Runner API
  phrasing_intents:
  - id: deployUsingPOST
    intent: Deploy a function pack with two-phase commit
    question: How do I deploy a function pack using the two-phase commit runner?
  - id: getConsumersUsingGET
    intent: List active consumers and nodes of a function pack
    question: Which consumers and nodes are currently active for a function pack?
  - id: getDeploymentInfoUsingGET
    intent: Get function pack deployment info
    question: What is the current deployment info for a function pack?
  - id: getPackagesUsingGET
    intent: List function pack packages
    question: Which function pack packages are available?
  - id: switchToFlatModelsUsingPOST
    intent: Switch to flat model format for function packs
    question: Can I switch a function pack to flat model format?
  - id: switchToNMModelsUsingPOST
    intent: Switch to network model format for function packs
    question: Can I switch a function pack to network model format?
  - id: undeployPackagesUsingDELETE
    intent: Undeploy function pack packages
    question: How do I undeploy function pack packages?
  - id: uploadPackagesUsingPATCH
    intent: Upload function pack packages
    question: How do I upload function pack packages?
  phrasing_ops: 8
  slug: cisco-crosswork-two-phase-commit-runner-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Update Credentials API from Cisco Crosswork — 1 operation(s) for update credentials.
  name: Cisco Crosswork Update Credentials API
  phrasing_intents:
  - id: patchV1Credentials
    intent: Update or overwrite credential profiles
    question: How do I replace several credential profiles at once?
  phrasing_ops: 1
  slug: cisco-crosswork-update-credentials-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Update Data Gateway Enrollments API from Cisco Crosswork — 1 operation(s) for update data gateway enrollments.
  name: Cisco Crosswork Update Data Gateway Enrollments API
  phrasing_intents:
  - id: UpdateDgEnrollments
    intent: Update device group enrollment information
    question: How do I update the enrollment details of device groups?
  phrasing_ops: 1
  slug: cisco-crosswork-update-data-gateway-enrollments-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Update destinations API from Cisco Crosswork — 1 operation(s) for update destinations.
  name: Cisco Crosswork Update destinations API
  phrasing_intents:
  - id: patchV1Destinations
    intent: Update destinations information
    question: How do I change the destinations used for inventory updates?
  phrasing_ops: 1
  slug: cisco-crosswork-update-destinations-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Update Nodes/Devices API from Cisco Crosswork — 1 operation(s) for update nodes/devices.
  name: Cisco Crosswork Update Nodes/Devices API
  phrasing_intents:
  - id: patchV1Nodes
    intent: Update many nodes in bulk
    question: How do I overwrite a large set of nodes in CrossWork at once?
  phrasing_ops: 1
  slug: cisco-crosswork-update-nodes-devices-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Update Policies API from Cisco Crosswork — 1 operation(s) for update policies.
  name: Cisco Crosswork Update Policies API
  phrasing_intents:
  - id: patchV1Policies
    intent: Update policy information
    question: How do I change the policy settings for my inventory?
  phrasing_ops: 1
  slug: cisco-crosswork-update-policies-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Update Providers API from Cisco Crosswork — 1 operation(s) for update providers.
  name: Cisco Crosswork Update Providers API
  phrasing_intents:
  - id: patchV1Providers
    intent: Update provider information
    question: How do I update the details of a device provider?
  phrasing_ops: 1
  slug: cisco-crosswork-update-providers-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Update via CSV file API from Cisco Crosswork — 1 operation(s) for update via csv file.
  name: Cisco Crosswork Update via CSV file API
  phrasing_intents:
  - id: putV1Csvupload
    intent: Update inventory via CSV upload
    question: How do I bulk update devices, credentials or tags with a CSV file?
  phrasing_ops: 1
  slug: cisco-crosswork-update-via-csv-file-api
- baseURL: https://{crosswork-host}:{port}/crosswork/platform
  baseurl_source: declared
  description: API to retrieve Crosswork version
  name: Cisco Crosswork Version API
  phrasing_intents:
  - id: GetVersion
    intent: Get the Crosswork Platform version
    question: Which version of the Crosswork Platform software is running?
  phrasing_ops: 1
  slug: cisco-crosswork-version-api-api
- baseURL: https://{crosswork-host}:{port}/crosswork/nbi/optima/v1/restconf
  baseurl_source: declared
  description: The yang-library-version API from Cisco Crosswork — 1 operation(s) for yang-library-version.
  name: Cisco Crosswork Yang Library Version API
  phrasing_intents:
  - id: yang_library_version_get
    intent: Get the YANG library version
    question: Which YANG library version is my network device running?
  phrasing_ops: 1
  slug: cisco-crosswork-yang-library-version-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The adapters API from Cisco Crosswork — 3 operation(s) for adapters.
  name: Cisco Crosswork Adapters API
  phrasing_intents:
  - id: list_adapters
    intent: List uploaded adapters
    question: Which adapters have I uploaded to Crosswork for workflows?
  - id: file_upload
    intent: Upload an adapter file
    question: How do I upload a new adapter file for my workflows?
  - id: delete_adapter
    intent: Delete an adapter
    question: How do I remove an adapter from Crosswork?
  - id: get_adapter
    intent: Get an adapter's details
    question: What are the details of a specific adapter I uploaded?
  - id: patch_adapter
    intent: Partially update an adapter
    question: Can I change just the default status of an adapter without replacing it?
  - id: update_adapter
    intent: Replace an adapter file
    question: How do I replace an existing adapter file with a new version?
  - id: deploy_adapter
    intent: Create a plugin from an adapter
    question: How do I turn an uploaded adapter into a plugin?
  phrasing_ops: 7
  slug: cisco-crosswork-adapters-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The defaults API from Cisco Crosswork — 2 operation(s) for defaults.
  name: Cisco Crosswork Defaults API
  phrasing_intents:
  - id: list_system_defaults
    intent: List system default configurations
    question: What system defaults are currently set in Crosswork Workflow Manager?
  - id: update_system_defaults
    intent: Update several system defaults at once
    question: How do I change the default workflow timeout and job retention period together?
  - id: get_system_default
    intent: Get one system default
    question: What is the current value of a single system default?
  - id: update_system_default
    intent: Update a system configuration default
    question: How do I change a system default value like discovery retry count?
  phrasing_ops: 4
  slug: cisco-crosswork-defaults-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The event API from Cisco Crosswork — 1 operation(s) for event.
  name: Cisco Crosswork Event API
  phrasing_intents:
  - id: http_event_listener
    intent: Receive HTTP event notifications
    question: How do I receive external HTTP event notifications in Crosswork Workflow Manager?
  phrasing_ops: 1
  slug: cisco-crosswork-event-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The forms API from Cisco Crosswork — 4 operation(s) for forms.
  name: Cisco Crosswork Forms API
  phrasing_intents:
  - id: list_forms
    intent: List available forms
    question: Which forms are available to fill in?
  - id: create_form
    intent: Create a form
    question: How do I create a new form with a schema?
  - id: delete_form
    intent: Delete a form
    question: How do I delete a form?
  - id: get_form
    intent: Get a form
    question: How do I retrieve one form by its ID?
  - id: update_form
    intent: Update a form
    question: How do I change an existing form's schema?
  - id: export_forms
    intent: Export forms
    question: How do I export forms to a file?
  - id: import_forms
    intent: Import forms
    question: How do I import forms into the system?
  phrasing_ops: 7
  slug: cisco-crosswork-forms-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The jobs API from Cisco Crosswork — 7 operation(s) for jobs.
  name: Cisco Crosswork Jobs API
  phrasing_intents:
  - id: list_jobs
    intent: List jobs
    question: Which jobs have been run in Crosswork Workflow Manager?
  - id: execute_job
    intent: Run a workflow job
    question: How do I kick off a workflow job by name?
  - id: job_count
    intent: Count jobs
    question: How many jobs are in Workflow Manager?
  - id: list_job_tags
    intent: List job tags
    question: What tags are used on jobs?
  - id: describe_job
    intent: Describe a job run
    question: What happened in a specific job run?
  - id: cancel_job
    intent: Cancel a running job run
    question: How do I stop a job that is still running?
  - id: get_job_history
    intent: Get a job run's execution history
    question: What events happened during a job run?
  - id: terminate_job
    intent: Force-terminate a running job run
    question: How do I forcefully end a job that won't stop?
  phrasing_ops: 8
  slug: cisco-crosswork-jobs-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The mcp API from Cisco Crosswork — 1 operation(s) for mcp.
  name: Cisco Crosswork MCP API
  phrasing_intents:
  - id: getMcp
    intent: Handle Model Context Protocol requests
    question: How do I ping the Model Context Protocol server?
  - id: postMcp
    intent: Send Model Context Protocol requests
    question: Can I call an MCP tool through a POST request?
  phrasing_ops: 2
  slug: cisco-crosswork-mcp-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The payload API from Cisco Crosswork — 1 operation(s) for payload.
  name: Cisco Crosswork Payload API
  phrasing_intents:
  - id: getPayloadByKey
    intent: Retrieve and decode a stored payload
    question: How do I fetch a stored payload by its key and decode it automatically?
  phrasing_ops: 1
  slug: cisco-crosswork-payload-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The resources API from Cisco Crosswork — 6 operation(s) for resources.
  name: Cisco Crosswork Resources API
  phrasing_intents:
  - id: list_resources
    intent: List all resources
    question: Which resources are available to create workflows with?
  - id: create_resource
    intent: Create a resource
    question: How do I add a new resource to the system?
  - id: delete_resource
    intent: Delete a resource by ID
    question: How do I remove a resource I no longer need?
  - id: get_resource
    intent: Get a resource by ID
    question: What type and secret does a given resource use?
  - id: update_resource
    intent: Update a resource by ID
    question: Can I change the type or secret of an existing resource?
  - id: export_resources
    intent: Export all resources
    question: How do I export every resource in the system?
  - id: import_resources
    intent: Import resources into the system
    question: How do I load resources into the system from a file?
  - id: list_resource_types
    intent: List resource types
    question: What resource types can I create resources of?
  phrasing_ops: 9
  slug: cisco-crosswork-resources-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The scheduler API from Cisco Crosswork — 2 operation(s) for scheduler.
  name: Cisco Crosswork Scheduler API
  phrasing_intents:
  - id: list_schedule
    intent: List all schedules
    question: Which schedules are defined in my workflow scheduler?
  - id: create_schedule
    intent: Create a schedule
    question: How do I schedule a workflow to run on a recurring schedule?
  - id: delete_schedule
    intent: Delete a schedule
    question: How do I remove a schedule I no longer need?
  - id: Describe_schedule
    intent: Get a schedule
    question: What are the details of a particular schedule?
  - id: Update_schedule
    intent: Update a schedule
    question: How do I change the schedule of an existing workflow schedule?
  phrasing_ops: 5
  slug: cisco-crosswork-scheduler-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The secrets API from Cisco Crosswork — 4 operation(s) for secrets.
  name: Cisco Crosswork Secrets API
  phrasing_intents:
  - id: list_secrets
    intent: List all secrets
    question: Which secrets are stored in the secret store?
  - id: create_secret
    intent: Add a secret to the store
    question: How do I store a new password or API key?
  - id: delete_secret
    intent: Delete a secret by ID
    question: How do I remove a secret from the store?
  - id: get_secret
    intent: Get a secret by ID
    question: What is the value of a specific stored secret?
  - id: update_secret
    intent: Update a secret's payload
    question: How do I rotate a stored secret's value?
  - id: list_secret_types
    intent: List secret types
    question: What secret types are available for secrets?
  - id: get_secret_type
    intent: List secrets of one type
    question: Which secrets are of a given type?
  phrasing_ops: 7
  slug: cisco-crosswork-secrets-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The tasks API from Cisco Crosswork — 2 operation(s) for tasks.
  name: Cisco Crosswork Tasks API
  phrasing_intents:
  - id: list_tasks
    intent: List available tasks
    question: Which tasks can I run in Crosswork Workflow Manager?
  - id: delete_task
    intent: Delete a task by ID
    question: How do I remove a task I no longer need?
  - id: get_task
    intent: Get a task by ID
    question: How do I see the details of one task?
  phrasing_ops: 3
  slug: cisco-crosswork-tasks-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The workerProfiles API from Cisco Crosswork — 2 operation(s) for workerprofiles.
  name: Cisco Crosswork Worker Profiles API
  phrasing_intents:
  - id: list_worker_profiles
    intent: List worker profiles
    question: Which CPU and memory profiles are defined for my workers?
  - id: create_worker_profile
    intent: Create a worker profile
    question: How do I define a CPU and memory profile for my workers?
  - id: delete_worker_profile
    intent: Delete a worker profile
    question: How do I remove a worker profile I no longer use?
  - id: get_worker_profile
    intent: Get a worker profile
    question: What CPU and memory limits does a given worker profile have?
  - id: update_worker_profile
    intent: Update a worker profile
    question: Can I change the CPU and memory limits of an existing worker profile?
  phrasing_ops: 5
  slug: cisco-crosswork-workerprofiles-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The workers API from Cisco Crosswork — 4 operation(s) for workers.
  name: Cisco Crosswork Workers API
  phrasing_intents:
  - id: list_workers
    intent: List all workers
    question: Which workers are managed by the worker manager?
  - id: create_worker
    intent: Create a worker
    question: How do I add a new worker to the worker manager?
  - id: delete_worker
    intent: Delete a worker
    question: How do I remove a worker from the worker manager?
  - id: get_worker
    intent: Get a worker
    question: What configuration does a specific worker have?
  - id: update_worker
    intent: Update a worker
    question: How do I change an existing worker's configuration?
  - id: start_worker
    intent: Start a worker
    question: How do I start a worker that is not running?
  - id: stop_worker
    intent: Stop a worker
    question: How do I stop a running worker?
  phrasing_ops: 7
  slug: cisco-crosswork-workers-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The workflow API from Cisco Crosswork — 8 operation(s) for workflow.
  name: Cisco Crosswork Workflow API
  phrasing_intents:
  - id: list_workflows
    intent: List workflows
    question: Which workflows are defined in Crosswork Workflow Manager?
  - id: create_workflow
    intent: Create a workflow
    question: How do I add a new workflow to Workflow Manager?
  - id: delete_workflow_by_name_version
    intent: Delete a workflow by name and version
    question: How do I remove an old version of a workflow?
  - id: get_workflow_by_name_version
    intent: Get a workflow by name and version
    question: What does a specific version of a named workflow contain?
  - id: update_workflow_by_name_version
    intent: Update a workflow by name and version
    question: How do I change the definition of an existing workflow version?
  - id: validate_workflow_input
    intent: Validate input data for a workflow
    question: Is the data I'm passing valid for a given workflow?
  - id: list_workflow_tags
    intent: List workflow tags
    question: What tags are used on workflows?
  - id: validate_workflow
    intent: Validate a workflow definition
    question: Is a workflow definition I wrote valid?
  phrasing_ops: 13
  slug: cisco-crosswork-workflow-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Event Type API from Cisco Crosswork — 2 operation(s) for event type.
  name: Cisco Crosswork Event Type API
  phrasing_intents:
  - id: list_event
    intent: List all event types
    question: Which event types are registered in Workflow Manager?
  - id: create_event_type
    intent: Create an event type
    question: How do I register a new event type that workflows can consume?
  - id: delete_event_type
    intent: Delete an event type
    question: How do I remove an event type I no longer need?
  - id: describe_event
    intent: Get an event type's details
    question: What configuration does a specific event type have?
  - id: manage_event_listener
    intent: Start or stop an event listener
    question: How do I start listening for a particular event type?
  - id: update_event_type
    intent: Update an event type
    question: How do I change the attributes of an existing event type?
  phrasing_ops: 6
  slug: cisco-crosswork-event-type-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Misc API from Cisco Crosswork — 2 operation(s) for misc.
  name: Cisco Crosswork Misc API
  phrasing_intents:
  - id: GetHealthOfDG
    intent: Get vitals for a data gateway
    question: How do I get the vitals info for a data gateway?
  - id: QueryOutageHistory
    intent: Query outage history for a data gateway
    question: How do I see outage history for a virtual or physical data gateway?
  phrasing_ops: 2
  slug: cisco-crosswork-misc-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: operations resources
  name: Cisco Crosswork Operations API
  phrasing_intents:
  - id: operations_get
    intent: List network nodes and SR policies
    question: Which SR policies are configured on my network nodes?
  - id: operations_cisco_crosswork_optimization_engine_operations_sr_policies_on_interface_post
    intent: Find SR policies on an interface
    question: Which SR policies start from or go through a particular interface?
  - id: operations_cisco_crosswork_optimization_engine_operations_sr_policies_on_node_post
    intent: Find SR policies on a node
    question: Which SR policies use a given node as source, destination or hop?
  - id: operations_cisco_crosswork_optimization_engine_operations_sr_policy_routes_post
    intent: Find SR policy routes
    question: Which SR policy routes go from a headend to an endpoint with a given color?
  - id: operations_cisco_crosswork_optimization_engine_sr_policy_operations_sr_policy_create_post
    intent: Create an SR policy
    question: How do I create a new Segment Routing policy?
  - id: operations_cisco_crosswork_optimization_engine_sr_policy_operations_sr_policy_modify_post
    intent: Update an SR policy
    question: Can I change an existing SR policy?
  - id: operations_cisco_crosswork_optimization_engine_sr_policy_operations_sr_policy_delete_post
    intent: Delete an SR policy
    question: How do I remove an SR policy?
  - id: operations_cisco_crosswork_optimization_engine_sr_policy_operations_sr_policy_dryrun_post
    intent: Preview an SR policy change
    question: Can I preview an SR policy change before applying it?
  phrasing_ops: 8
  slug: cisco-crosswork-operations-api
- baseURL: https://{crosswork-host}:{port}/crosswork/inventory/
  baseurl_source: declared
  description: The Public Key API from Cisco Crosswork — 2 operation(s) for public key.
  name: Cisco Crosswork Public Key API
  phrasing_intents:
  - id: getPublicKey
    intent: List registered public keys
    question: Which public keys are registered on the platform?
  - id: postPublicKey
    intent: Register an RSA public key
    question: How do I register a public key for encryption and signature verification?
  - id: deletePublicKeyByPublicKeyName
    intent: Delete a public key
    question: How do I permanently remove a public key from the system?
  - id: getPublicKeyByPublicKeyName
    intent: Get a public key by name
    question: What PEM format and key type does a registered public key have?
  - id: patchPublicKeyByPublicKeyName
    intent: Update a public key
    question: Can I rotate the PEM key on an existing public key?
  phrasing_ops: 5
  slug: cisco-crosswork-public-key-api
artifact_total: 284
asyncapis:
- description: ''
  name: Cisco Crosswork Events
  slug: cisco-crosswork-events
common:
- group: agent
  href: https://artifacts.apis.io/cisco-crosswork/agentic-access/cisco-crosswork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-crosswork-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-crosswork/finops/cisco-crosswork-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-crosswork-finops.yml
- group: design
  href: https://artifacts.apis.io/cisco-crosswork/rules/cisco-crosswork-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-crosswork-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-crosswork/json-ld/cisco-crosswork-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-crosswork-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-crosswork/vocabulary/cisco-crosswork-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-crosswork-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/cisco-crosswork/lifecycle/cisco-crosswork-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cisco-crosswork-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-srv6locator.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-srv6locator.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-srpolicy.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-srpolicy.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-otucontrollersinfo.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-otucontrollersinfo.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-opticslane.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-opticslane.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-opticalsfp.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-opticalsfp.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-memory.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-memory.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-envtemp.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-envtemp.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-dvavailability.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-dvavailability.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-custom.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-custom.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-cpu.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-cpu.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-cepmsynce.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-cepmsynce.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-cepmqos.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-cepmqos.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-cepmptp.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-cepmptp.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-cepmpower.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-cepmpower.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-cepminterface.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-cepminterface.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-cepmgnss.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-cepmgnss.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-cepmcrc.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-cepmcrc.proto
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/hosts/cisco-crosswork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-crosswork-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/vendors/cisco-crosswork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-crosswork-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/capabilities/cisco-crosswork-capability-edges.yml
  title: Cisco Crosswork Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-crosswork-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cisco-crosswork/security/cisco-crosswork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-crosswork-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-crosswork/authentication/cisco-crosswork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-crosswork-authentication.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/docs/crosswork/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/crosswork/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/crosswork/
- group: docs
  title: ''
  type: OpenAPI Source
  url: https://github.com/CiscoDevNet/crosswork-openapi-spec
- group: build
  title: ''
  type: SDKs
  url: https://github.com/CiscoDevNet/Crosswork-SDK
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: build
  href: https://artifacts.apis.io/cisco-crosswork/packages/cisco-crosswork-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-crosswork-packages.yml
- group: agent
  href: https://artifacts.apis.io/cisco-crosswork/well-known/cisco-crosswork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-crosswork-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-crosswork/well-known/cisco-crosswork-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-crosswork-security.txt
- group: auth
  href: https://artifacts.apis.io/cisco-crosswork/security/cisco-crosswork-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-crosswork-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-crosswork/security/cisco-crosswork-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cisco-crosswork-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-crosswork/security/cisco-crosswork-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-crosswork-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cisco-crosswork/security/cisco-crosswork-trust-center.yml
  title: ''
  type: Compliance
  url: security/cisco-crosswork-trust-center.yml
- group: design
  href: https://artifacts.apis.io/cisco-crosswork/conformance/cisco-crosswork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-crosswork-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco-crosswork/errors/cisco-crosswork-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-crosswork-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-crosswork/lifecycle/cisco-crosswork-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-crosswork-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cisco-crosswork/changelog/cisco-crosswork-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-crosswork-changelog.yml
- group: design
  href: https://artifacts.apis.io/cisco-crosswork/conventions/cisco-crosswork-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-crosswork-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco-crosswork/data-model/cisco-crosswork-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-crosswork-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-crosswork/asyncapi/cisco-crosswork-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-crosswork-events.yml
- group: start
  href: https://artifacts.apis.io/cisco-crosswork/sandbox/cisco-crosswork-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-crosswork-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-crosswork/plans/cisco-crosswork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-crosswork-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-crosswork/rate-limits/cisco-crosswork-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-crosswork-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/cisco-crosswork/llms/cisco-crosswork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-crosswork-llms.txt
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/overlays/cisco-crosswork-cwm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-crosswork-cwm-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/grpc/cisco-crosswork-dpm-genericrecord.proto
  title: ''
  type: Protobuf
  url: grpc/cisco-crosswork-dpm-genericrecord.proto
- group: agent
  href: https://artifacts.apis.io/cisco-crosswork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cisco-crosswork/mcp/cisco-crosswork-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-crosswork-mcp.yml
- group: build
  href: https://artifacts.apis.io/cisco-crosswork/mcp/cisco-crosswork-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-crosswork-tool-crosswalk.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/docs/crosswork/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/crosswork/network-controller/intent-based-service-provisioning-getting-started/
- group: operate
  title: ''
  type: Support
  url: https://www.cisco.com/support
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/developer
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: build
  title: ''
  type: Postman
  url: https://github.com/CiscoDevNet/postman-for-Cisco-Crosswork
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/terms-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: docs
  title: Crosswork Workflow Manager 2.1 API reference (Swagger 2.0, served as per-operation fragments)
  type: OpenAPI Source
  url: https://developer.cisco.com/docs/crosswork/workflow-manager/
- group: commercial
  href: https://artifacts.apis.io/cisco-crosswork/terms/cisco-crosswork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cisco-crosswork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/compliance/cisco-crosswork-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cisco-crosswork-compliance.yml
- group: other
  href: https://artifacts.apis.io/cisco-crosswork/eligibility/cisco-crosswork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cisco-crosswork-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cisco-crosswork/ai-preferences/cisco-crosswork-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cisco-crosswork-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-crosswork/data-license/cisco-crosswork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cisco-crosswork-data-license.yml
created: '2026-08-19'
description: 'Cisco Crosswork is Cisco''s service-provider network automation portfolio — Crosswork Network Controller, Data Gateway, Zero Touch Provisioning, Optimization Engine, Network Change Automation and Crosswork Workflow Manager. Unusually for Cisco, the specifications are published openly: the CiscoDevNet/crosswork-openapi-spec repository carries more than a hundred Swagger documents across the CNC, CDG, ZTP, COE and NCAHI components and multiple product versions, including IETF L2VPN/L3VPN and traffic-engineering service models, and Cisco publishes a further 90-operation Swagger contract for Crosswork Workflow Manager 2.1 behind its DevNet reference renderer. That CWM contract includes a first-party Model Context Protocol endpoint. Crosswork is customer-deployed software: every base URL is a path on a host the operator installs, and there is no Cisco-hosted endpoint, no published price and no rate limit.'
finops:
- has_sources: true
  method: derived
  name: Cisco Crosswork Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-crosswork-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco.png
json_schemas:
- name: Acknowledge/UnAcknowledge Alarm Request
  property_count: 4
  slug: cisco-crosswork-alarms-acknowledge-alarm-req
- name: Response object for any Alarm Center API
  property_count: 7
  slug: cisco-crosswork-alarms-alarm-response
- name: 'An Event structure, an application/service will post this proto as an input

    for the Alarm Center to create Events and Alarms'
  property_count: 13
  slug: cisco-crosswork-alarms-event
- name: Request Alarms proto, criteria is a criteria for alarms
  property_count: 2
  slug: cisco-crosswork-alarms-get-alarms-req
- name: Rest Destination
  property_count: 5
  slug: cisco-crosswork-alarms-rest-destination
- name: Syslog Destination
  property_count: 6
  slug: cisco-crosswork-alarms-syslog-destination
- name: authconfigEmpty
  property_count: 0
  slug: cisco-crosswork-authconfig-empty
- name: authconfigLdapServers
  property_count: 1
  slug: cisco-crosswork-authconfig-ldap-servers
- name: authconfigTacacsServers
  property_count: 1
  slug: cisco-crosswork-authconfig-tacacs-servers
- name: backupBackUpOpReq
  property_count: 3
  slug: cisco-crosswork-backup-back-up-op-req
- name: backupGetJobResult
  property_count: 11
  slug: cisco-crosswork-backup-get-job-result
- name: backupGetJobsReq
  property_count: 2
  slug: cisco-crosswork-backup-get-jobs-req
- name: backupRequestVMBackupRemoteLocationOp
  property_count: 5
  slug: cisco-crosswork-backup-request-vmbackup-remote-location-op
- name: backupRequestVMBackupRestoreJobNamesOp
  property_count: 1
  slug: cisco-crosswork-backup-request-vmbackup-restore-job-names-op
- name: backupRestoreOpReq
  property_count: 3
  slug: cisco-crosswork-backup-restore-op-req
- name: clusterCollectInfoReq
  property_count: 3
  slug: cisco-crosswork-cluster-collect-info-req
- name: clusterCollectPubPostReq
  property_count: 3
  slug: cisco-crosswork-cluster-collect-pub-post-req
- name: clusterCollectReq
  property_count: 2
  slug: cisco-crosswork-cluster-collect-req
- name: Node Details
  property_count: 9
  slug: cisco-crosswork-cluster-node-details
- name: Summary of Crosswork Node
  property_count: 10
  slug: cisco-crosswork-cluster-node-summary
- name: clusterOpResult
  property_count: 5
  slug: cisco-crosswork-cluster-op-result
- name: collection_serviceGetCollectionControlStatusResponse
  property_count: 3
  slug: cisco-crosswork-collection-service-get-collection-control-status-response
- name: GetCollectionDataMetricsResponse
  property_count: 3
  slug: cisco-crosswork-collection-service-get-collection-data-metrics-response
- name: Will return all collection job configuration (sensor config and device set) for given application context
  property_count: 3
  slug: cisco-crosswork-collection-service-get-collection-job-config-request
- name: Returns a list of Collection Job Config
  property_count: 3
  slug: cisco-crosswork-collection-service-get-collection-job-config-response
- name: 'Return a total count of collect jobs and total collection endpoints and errors in the system if no application context

    is provided.  If application context is provided counts are for that collection job'
  property_count: 7
  slug: cisco-crosswork-collection-service-get-collection-job-count-response
- name: collection_serviceGetCollectionJobLifeCycleStateResponse
  property_count: 3
  slug: cisco-crosswork-collection-service-get-collection-job-life-cycle-state-response
- name: ZTP response for Device and Profile count
  property_count: 6
  slug: cisco-crosswork-cwztpsvc-ztp-count-response
- name: cwztpsvcZtpDevicePolicyRequest
  property_count: 5
  slug: cisco-crosswork-cwztpsvc-ztp-device-policy-request
- name: cwztpsvcZtpDeviceRequest
  property_count: 5
  slug: cisco-crosswork-cwztpsvc-ztp-device-request
- name: cwztpsvcZtpDeviceResponse
  property_count: 4
  slug: cisco-crosswork-cwztpsvc-ztp-device-response
- name: cwztpsvcZtpDevice
  property_count: 29
  slug: cisco-crosswork-cwztpsvc-ztp-device
- name: cwztpsvcZtpImport
  property_count: 2
  slug: cisco-crosswork-cwztpsvc-ztp-import
- name: cwztpsvcZtpProfile
  property_count: 13
  slug: cisco-crosswork-cwztpsvc-ztp-profile
- name: cwztpsvcdynamicConfigRequest
  property_count: 2
  slug: cisco-crosswork-cwztpsvcdynamic-config-request
- name: cwztpsvcdynamicConfigResponse
  property_count: 5
  slug: cisco-crosswork-cwztpsvcdynamic-config-response
- name: data_cisco-flat-L2vpn-fp_flat-L2vpn_flat-L2vpn-name
  property_count: 1
  slug: cisco-crosswork-data-cisco-flat-l2vpn-fp-flat-l2vpn-flat-l2vpn-name
- name: data_cisco-flat-L2vpn-fp_flat-L2vpn-plan
  property_count: 1
  slug: cisco-crosswork-data-cisco-flat-l2vpn-fp-flat-l2vpn-plan
- name: data_cisco-flat-L2vpn-fp_l2vpn-route-policy_l2vpn-route-policy-name
  property_count: 1
  slug: cisco-crosswork-data-cisco-flat-l2vpn-fp-l2vpn-route-policy-l2vpn-route-policy-name
- name: data_ietf-l2vpn-ntw_l2vpn-ntw_vpn-services_vpn-service-plan_vpn-service-plan-vpn-id
  property_count: 1
  slug: cisco-crosswork-data-ietf-l2vpn-ntw-l2vpn-ntw-vpn-services-vpn-service-plan-vpn-service-plan-vpn-id
- name: data_ietf-l2vpn-ntw_l2vpn-ntw_vpn-services_vpn-service_vpn-service-vpn-id
  property_count: 1
  slug: cisco-crosswork-data-ietf-l2vpn-ntw-l2vpn-ntw-vpn-services-vpn-service-vpn-service-vpn-id
- name: data_ietf-network-state_networks_network_network-network-id_ietf-network-topology-state_link
  property_count: 1
  slug: cisco-crosswork-data-ietf-network-state-networks-network-network-network-id-ietf-network-topology-state-link
- name: data_ietf-network-state_networks_network_network-network-id_node_node-node-id
  property_count: 1
  slug: cisco-crosswork-data-ietf-network-state-networks-network-network-network-id-node-node-node-id
- name: data_ietf-network-state_networks_network_network-network-id_node
  property_count: 1
  slug: cisco-crosswork-data-ietf-network-state-networks-network-network-network-id-node
- name: data_ietf-network-state_networks_network_network-network-id
  property_count: 1
  slug: cisco-crosswork-data-ietf-network-state-networks-network-network-network-id
- name: data_ietf-network-state_networks_network
  property_count: 1
  slug: cisco-crosswork-data-ietf-network-state-networks-network
- name: data_ietf-network-state_networks
  property_count: 1
  slug: cisco-crosswork-data-ietf-network-state-networks
- name: data_ietf-te_te_tunnels_tunnel-plan_tunnel-plan-name
  property_count: 1
  slug: cisco-crosswork-data-ietf-te-te-tunnels-tunnel-plan-tunnel-plan-name
- name: data_ietf-te_te_tunnels_tunnel_tunnel-name
  property_count: 1
  slug: cisco-crosswork-data-ietf-te-te-tunnels-tunnel-tunnel-name
- name: deleteFileContent
  property_count: 1
  slug: cisco-crosswork-delete-file-content
- name: flat-L3vpn-plan
  property_count: 3
  slug: cisco-crosswork-flat-l3vpn-plan
- name: flat-L3vpn
  property_count: 12
  slug: cisco-crosswork-flat-l3vpn
- name: GetHealthOfDG
  property_count: 1
  slug: cisco-crosswork-get-health-of-dg
- name: GetOutageHistoryForVDGRequest
  property_count: 1
  slug: cisco-crosswork-get-outage-history-for-vdgrequest
- name: GETFilesRequest
  property_count: 2
  slug: cisco-crosswork-getfiles-request
- name: gin.H
  property_count: 0
  slug: cisco-crosswork-gin-h
- name: history.HistoryEvent
  property_count: 9
  slug: cisco-crosswork-history-history-event
- name: ImageDto
  property_count: 11
  slug: cisco-crosswork-image-dto
- name: install_apiCwVM
  property_count: 9
  slug: cisco-crosswork-install-api-cw-vm
- name: install_apiOpResult
  property_count: 5
  slug: cisco-crosswork-install-api-op-result
- name: install_apiVCentreDC
  property_count: 8
  slug: cisco-crosswork-install-api-vcentre-dc
- name: install_apiVCentreReq
  property_count: 5
  slug: cisco-crosswork-install-api-vcentre-req
- name: install_apiVMMDump
  property_count: 3
  slug: cisco-crosswork-install-api-vmmdump
- name: install_apiVMMTask
  property_count: 14
  slug: cisco-crosswork-install-api-vmmtask
- name: JsonNode
  property_count: 0
  slug: cisco-crosswork-json-node
- name: l3vpn-route-policy
  property_count: 2
  slug: cisco-crosswork-l3vpn-route-policy
- name: mcp.MCPRequest
  property_count: 4
  slug: cisco-crosswork-mcp-mcprequest
- name: mcp.MCPResponse
  property_count: 4
  slug: cisco-crosswork-mcp-mcpresponse
- name: models.CallbackForm
  property_count: 7
  slug: cisco-crosswork-models-callback-form
- name: models.CallbackTask
  property_count: 11
  slug: cisco-crosswork-models-callback-task
- name: models.Resource
  property_count: 4
  slug: cisco-crosswork-models-resource
- name: models.ResourceType
  property_count: 3
  slug: cisco-crosswork-models-resource-type
- name: models.Worker
  property_count: 11
  slug: cisco-crosswork-models-worker
- name: models.Workflow
  property_count: 11
  slug: cisco-crosswork-models-workflow
- name: operations_cisco-crosswork-optimization-engine-operations_sr-policies-on-interface-post-output
  property_count: 1
  slug: cisco-crosswork-operations-cisco-crosswork-optimization-engine-operations-sr-policies-on-interface-post-output
- name: operations_cisco-crosswork-optimization-engine-operations_sr-policies-on-node-post-output
  property_count: 1
  slug: cisco-crosswork-operations-cisco-crosswork-optimization-engine-operations-sr-policies-on-node-post-output
- name: operations_cisco-crosswork-optimization-engine-operations_sr-policy-routes-post-output
  property_count: 1
  slug: cisco-crosswork-operations-cisco-crosswork-optimization-engine-operations-sr-policy-routes-post-output
- name: operations_cisco-crosswork-optimization-engine-sr-policy-operations_sr-policy-create-post-input
  property_count: 1
  slug: cisco-crosswork-operations-cisco-crosswork-optimization-engine-sr-policy-operations-sr-policy-create-post-input
- name: operations_cisco-crosswork-optimization-engine-sr-policy-operations_sr-policy-dryrun-post-output
  property_count: 1
  slug: cisco-crosswork-operations-cisco-crosswork-optimization-engine-sr-policy-operations-sr-policy-dryrun-post-output
- name: operations_cisco-crosswork-optimization-engine-sr-policy-operations_sr-policy-modify-post-input
  property_count: 1
  slug: cisco-crosswork-operations-cisco-crosswork-optimization-engine-sr-policy-operations-sr-policy-modify-post-input
- name: passwordEmpty
  property_count: 0
  slug: cisco-crosswork-password-empty
- name: Change password request
  property_count: 2
  slug: cisco-crosswork-password-password-change-req
- name: Role represents a collection of security options, such as access rights to APIs, which are deployed on the system.
  property_count: 14
  slug: cisco-crosswork-rbac-role
- name: rbacRoles
  property_count: 0
  slug: cisco-crosswork-rbac-roles
- name: rbacSecuredAPIsByFeature
  property_count: 0
  slug: cisco-crosswork-rbac-secured-apis-by-feature
- name: rbacSecuredAPIs
  property_count: 0
  slug: cisco-crosswork-rbac-secured-apis
- name: Update user request
  property_count: 3
  slug: cisco-crosswork-rbac-update-user-req
- name: rbacUsers
  property_count: 0
  slug: cisco-crosswork-rbac-users
- name: repository.NameVersion
  property_count: 2
  slug: cisco-crosswork-repository-name-version
- name: ResponseDtoOfImageDto
  property_count: 3
  slug: cisco-crosswork-response-dto-of-image-dto
- name: ResponseDto
  property_count: 3
  slug: cisco-crosswork-response-dto
- name: robotapiRobotCsvUploadReq
  property_count: 3
  slug: cisco-crosswork-robotapi-robot-csv-upload-req
- name: robotapiRobotDataGatewayGetReq
  property_count: 5
  slug: cisco-crosswork-robotapi-robot-data-gateway-get-req
- name: robotapiRobotDataGatewayGetResp
  property_count: 3
  slug: cisco-crosswork-robotapi-robot-data-gateway-get-resp
- name: List of dataGateway enrollments, used in the api request/response
  property_count: 2
  slug: cisco-crosswork-robotapi-robot-data-gateway-list
- name: robotapiRobotNodeCredGetResp
  property_count: 2
  slug: cisco-crosswork-robotapi-robot-node-cred-get-resp
- name: robotapiRobotNodeCredentialsList
  property_count: 2
  slug: cisco-crosswork-robotapi-robot-node-credentials-list
- name: robotapiRobotNodeDataCount
  property_count: 1
  slug: cisco-crosswork-robotapi-robot-node-data-count
- name: robotapiRobotNodeDataGetResp
  property_count: 2
  slug: cisco-crosswork-robotapi-robot-node-data-get-resp
- name: robotapiRobotNodeDataList
  property_count: 2
  slug: cisco-crosswork-robotapi-robot-node-data-list
- name: robotapiRobotNodeGetReq
  property_count: 5
  slug: cisco-crosswork-robotapi-robot-node-get-req
- name: robotapiRobotNodeJobGetReq
  property_count: 6
  slug: cisco-crosswork-robotapi-robot-node-job-get-req
- name: robotapiRobotNodeJobList
  property_count: 2
  slug: cisco-crosswork-robotapi-robot-node-job-list
- name: robotapiRobotNodeJob
  property_count: 9
  slug: cisco-crosswork-robotapi-robot-node-job
- name: robotapiRobotNodeTagGetReq
  property_count: 4
  slug: cisco-crosswork-robotapi-robot-node-tag-get-req
- name: robotapiRobotNodeTagList
  property_count: 3
  slug: cisco-crosswork-robotapi-robot-node-tag-list
- name: robotapiRobotProviderDataGetResp
  property_count: 3
  slug: cisco-crosswork-robotapi-robot-provider-data-get-resp
- name: robotapiRobotProviderDataList
  property_count: 2
  slug: cisco-crosswork-robotapi-robot-provider-data-list
- name: robotapiRobotProviderGetReq
  property_count: 5
  slug: cisco-crosswork-robotapi-robot-provider-get-req
- name: robotapiRobotUniquePolicyGetReq
  property_count: 5
  slug: cisco-crosswork-robotapi-robot-unique-policy-get-req
- name: robotapiRobotUniquePolicyGetResp
  property_count: 3
  slug: cisco-crosswork-robotapi-robot-unique-policy-get-resp
- name: List of policies used in the api request/response
  property_count: 2
  slug: cisco-crosswork-robotapi-robot-unique-policy-list
- name: robotctl_apiAlertResponse
  property_count: 2
  slug: cisco-crosswork-robotctl-api-alert-response
- name: robotctl_apiCollectInfoReq
  property_count: 3
  slug: cisco-crosswork-robotctl-api-collect-info-req
- name: robotctl_apiCollectOpResult
  property_count: 3
  slug: cisco-crosswork-robotctl-api-collect-op-result
- name: robotctl_apiCollectPubPostReq
  property_count: 3
  slug: cisco-crosswork-robotctl-api-collect-pub-post-req
- name: robotctl_apiCollectPubResult
  property_count: 3
  slug: cisco-crosswork-robotctl-api-collect-pub-result
- name: robotctl_apiCollectReq
  property_count: 2
  slug: cisco-crosswork-robotctl-api-collect-req
- name: Service detail per app
  property_count: 3
  slug: cisco-crosswork-robotctl-api-health-app-services
- name: robotctl_apiHealthAppSrvProcesses
  property_count: 3
  slug: cisco-crosswork-robotctl-api-health-app-srv-processes
- name: Application Summary
  property_count: 3
  slug: cisco-crosswork-robotctl-api-health-apps
- name: robotctl_apiHealthSystem
  property_count: 3
  slug: cisco-crosswork-robotctl-api-health-system
- name: robotctl_apiOpResult
  property_count: 4
  slug: cisco-crosswork-robotctl-api-op-result
- name: root
  property_count: 1
  slug: cisco-crosswork-root
- name: rpc.GenericResponse
  property_count: 2
  slug: cisco-crosswork-rpc-generic-response
- name: rpc.InitResponse
  property_count: 2
  slug: cisco-crosswork-rpc-init-response
- name: server.createPluginsRequest
  property_count: 2
  slug: cisco-crosswork-server-create-plugins-request
- name: server.createSchedule
  property_count: 16
  slug: cisco-crosswork-server-create-schedule
- name: server.DecodedPayloadResponse
  property_count: 5
  slug: cisco-crosswork-server-decoded-payload-response
- name: server.EventDefinition
  property_count: 10
  slug: cisco-crosswork-server-event-definition
- name: server.EventResponse
  property_count: 12
  slug: cisco-crosswork-server-event-response
- name: server.FormExport
  property_count: 1
  slug: cisco-crosswork-server-form-export
- name: server.formSchema
  property_count: 5
  slug: cisco-crosswork-server-form-schema
- name: server.getAdapterResponse
  property_count: 16
  slug: cisco-crosswork-server-get-adapter-response
- name: server.GetSystemDefaultResponse
  property_count: 2
  slug: cisco-crosswork-server-get-system-default-response
- name: server.HTTPError
  property_count: 2
  slug: cisco-crosswork-server-httperror
- name: server.InRequest
  property_count: 5
  slug: cisco-crosswork-server-in-request
- name: server.listAdaptersAdapterResponse
  property_count: 16
  slug: cisco-crosswork-server-list-adapters-adapter-response
- name: server.patchAdapterRequest
  property_count: 1
  slug: cisco-crosswork-server-patch-adapter-request
- name: server.PublicKeyCreateRequest
  property_count: 4
  slug: cisco-crosswork-server-public-key-create-request
- name: server.PublicKeyResponse
  property_count: 8
  slug: cisco-crosswork-server-public-key-response
- name: server.PublicKeyUpdateRequest
  property_count: 3
  slug: cisco-crosswork-server-public-key-update-request
- name: server.requestConfiguration
  property_count: 13
  slug: cisco-crosswork-server-request-configuration
- name: server.ResourceExport
  property_count: 3
  slug: cisco-crosswork-server-resource-export
- name: server.ResourceImportResponse
  property_count: 5
  slug: cisco-crosswork-server-resource-import-response
- name: server.responseConfigurations
  property_count: 13
  slug: cisco-crosswork-server-response-configurations
- name: server.SecretAddRequest
  property_count: 3
  slug: cisco-crosswork-server-secret-add-request
- name: server.SecretGetResponse
  property_count: 2
  slug: cisco-crosswork-server-secret-get-response
- name: server.SecretList
  property_count: 1
  slug: cisco-crosswork-server-secret-list
- name: server.SecretTypeListResponse
  property_count: 1
  slug: cisco-crosswork-server-secret-type-list-response
- name: server.SecretUpdateRequest
  property_count: 2
  slug: cisco-crosswork-server-secret-update-request
- name: server.TriggerData
  property_count: 5
  slug: cisco-crosswork-server-trigger-data
- name: server.updateRequest
  property_count: 4
  slug: cisco-crosswork-server-update-request
- name: server.updateSchedule
  property_count: 15
  slug: cisco-crosswork-server-update-schedule
- name: server.WorkerProfile
  property_count: 5
  slug: cisco-crosswork-server-worker-profile
- name: server.WorkerProfileUpdate
  property_count: 4
  slug: cisco-crosswork-server-worker-profile-update
- name: server.WorkerSimplified
  property_count: 8
  slug: cisco-crosswork-server-worker-simplified
- name: server.WorkflowAttributes
  property_count: 4
  slug: cisco-crosswork-server-workflow-attributes
- name: server.WorkflowDefinition
  property_count: 1
  slug: cisco-crosswork-server-workflow-definition
- name: server.WorkflowGetResponse
  property_count: 1
  slug: cisco-crosswork-server-workflow-get-response
- name: ShowtechStatusRequest
  property_count: 1
  slug: cisco-crosswork-showtech-status-request
- name: Status
  property_count: 2
  slug: cisco-crosswork-status
- name: RebootCommandPayload
  property_count: 3
  slug: cisco-crosswork-submit-reboot-command
- name: ShowtechCommandPayload
  property_count: 4
  slug: cisco-crosswork-submit-showtech-command
- name: tlsCertDetailList
  property_count: 4
  slug: cisco-crosswork-tls-cert-detail-list
- name: tlsCertUpdateReq
  property_count: 6
  slug: cisco-crosswork-tls-cert-update-req
- name: tlsWebRestartMsg
  property_count: 3
  slug: cisco-crosswork-tls-web-restart-msg
- name: validator.Resource
  property_count: 4
  slug: cisco-crosswork-validator-resource
- name: workflowservice.DescribeWorkflowExecutionResponse
  property_count: 8
  slug: cisco-crosswork-workflowservice-describe-workflow-execution-response
- name: workflowservice.ListWorkflowExecutionsResponse
  property_count: 2
  slug: cisco-crosswork-workflowservice-list-workflow-executions-response
- name: yang-library-version
  property_count: 1
  slug: cisco-crosswork-yang-library-version
jsonld:
- class_count: 120
  name: Cisco Crosswork Context
  property_count: 279
  slug: cisco-crosswork-context
layout: provider
mcp_servers:
- description: Crosswork Workflow Manager 2.1 ships a first-party MCP endpoint as part of its northbound REST API. Cisco documents it in the CWM API reference as POST /mcp on the CWM base path /crosswork/cwm/v2, han
  name: Cisco Crosswork Workflow Manager MCP endpoint
  slug: cisco-crosswork-workflow-manager-mcp-endpoint
modified: '2026-09-16'
name: Cisco Crosswork
nav: Providers
network: true
overview: 'Cisco Crosswork publishes 50 API contracts, indexed on the [APIs.io](https://apis.io/) network as 97 APIs, including Add Credentials API, Add Data Gateway Enrollments API, Add Destinations API, and 94 more. Tagged areas include Network Automation, Service Providers, Orchestration, Networking, and Assurance.


  The Cisco Crosswork catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cisco Crosswork''s developer surface includes authentication, developer portal, documentation, API reference, changelog, sandbox, getting-started guide, and 66 more developer resources.'
plans:
- name: Cisco Crosswork Plans Pricing
  plan_count: 2
  slug: cisco-crosswork-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Cisco Crosswork Rate Limits
  slug: cisco-crosswork-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Cisco Crosswork API Rules
  rule_count: 52
  severity_counts:
    error: 29
    hint: 0
    info: 7
    warn: 16
  slug: cisco-crosswork-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.47
  coverage:
    artifact_dirs: 46
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 76.2
    discoverability: 73.3
    operational_transparency: 42.9
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 97
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-crosswork/cisco-crosswork-2026-09-02T145045.png
security:
- kind: authentication
  name: Cisco Crosswork Authentication
  slug: cisco-crosswork-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Cisco Crosswork Domain Security
  slug: cisco-crosswork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Crosswork Vulnerability Disclosure
  slug: cisco-crosswork-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cisco Crosswork Trust Center
  slug: cisco-crosswork-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: cisco-crosswork-check-health-and-triage-alarms
  slug: cisco-crosswork-check-health-and-triage-alarms
  url: https://artifacts.apis.io/cisco-crosswork/skills/cisco-crosswork-check-health-and-triage-alarms.md
- name: cisco-crosswork-deploy-an-adapter
  slug: cisco-crosswork-deploy-an-adapter
  url: https://artifacts.apis.io/cisco-crosswork/skills/cisco-crosswork-deploy-an-adapter.md
- name: cisco-crosswork-run-a-workflow
  slug: cisco-crosswork-run-a-workflow
  url: https://artifacts.apis.io/cisco-crosswork/skills/cisco-crosswork-run-a-workflow.md
- name: cisco-crosswork-zero-touch-onboard-a-device
  slug: cisco-crosswork-zero-touch-onboard-a-device
  url: https://artifacts.apis.io/cisco-crosswork/skills/cisco-crosswork-zero-touch-onboard-a-device.md
slug: cisco-crosswork
tags:
- Network Automation
- Service Providers
- Orchestration
- Networking
- Assurance
- Telecommunications
- RESTCONF
- YANG
- Zero Touch Provisioning
- Workflow Automation
- Traffic Engineering
- MCP
- Telemetry
- On-Premises
website: https://www.cisco.com/
---
