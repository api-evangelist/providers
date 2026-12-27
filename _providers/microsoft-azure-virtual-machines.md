---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 145
  human_in_the_loop: 0
  name: Azure Virtual Machines Agentic Access
  operation_count: 249
  slug: microsoft-azure-virtual-machines-agentic-access
  summary_line: 249 operations · 145 acting
api_count: 6
apis:
- description: REST API for creating and managing Azure Virtual Machine Scale Sets (VMSS). Enables deployment and management of groups of identical, load-balanced VMs that can automatically scale in response to dema
  name: Azure Virtual Machine Scale Sets REST API
  slug: azure-virtual-machine-scale-sets-rest-api
- description: REST API for managing Virtual Machine Extensions, which provide post-deployment configuration and automation tasks on Azure VMs. Extensions can install software, run scripts, configure diagnostics, an
  name: Azure Virtual Machine Extensions REST API
  slug: azure-virtual-machine-extensions-rest-api
- description: REST API for listing and querying available virtual machine images in Azure, including platform images, marketplace images, and custom images. Provides operations for listing publishers, offers, SKUs,
  name: Azure Virtual Machine Images REST API
  slug: azure-virtual-machine-images-rest-api
- description: REST API for listing available virtual machine sizes in a given Azure region. Returns the complete catalog of VM sizes with their resource specifications including number of vCPUs, memory, and disk ca
  name: Azure Virtual Machine Sizes REST API
  slug: azure-virtual-machine-sizes-rest-api
- description: REST API for executing scripts and commands on Azure Virtual Machines without requiring direct network connectivity. Useful for troubleshooting, running diagnostics, and performing administrative task
  name: Azure Virtual Machine Run Commands REST API
  slug: azure-virtual-machine-run-commands-rest-api
- description: REST API for creating and managing Availability Sets, which are logical groupings of VMs that distribute them across fault domains and update domains to provide high availability and resilience during
  name: Azure Availability Sets REST API
  slug: azure-availability-sets-rest-api
- description: REST API for creating and managing Proximity Placement Groups, which co-locate Azure resources within the same datacenter to achieve low network latency between virtual machines, scale sets, and other
  name: Azure Proximity Placement Groups REST API
  slug: azure-proximity-placement-groups-rest-api
- description: REST API for creating and managing Azure Dedicated Hosts, which provide physical servers dedicated to a single Azure subscription. Dedicated hosts give visibility and control over server-level infrast
  name: Azure Dedicated Hosts REST API
  slug: azure-dedicated-hosts-rest-api
- description: REST API for creating and managing Capacity Reservations, which allow you to reserve compute capacity in an Azure region or availability zone. Ensures that allocated capacity is available when you nee
  name: Azure Capacity Reservations REST API
  slug: azure-capacity-reservations-rest-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AvailabilitySets API from Azure Virtual Machines — 8 operation(s) for availabilitysets.
  name: Azure Virtual Machines Availability Sets API
  phrasing_intents:
  - id: AvailabilitySets_ListBySubscription
    intent: List availability sets in a subscription
    question: Which availability sets exist across my whole subscription?
  - id: AvailabilitySets_List
    intent: List availability sets in a resource group
    question: What availability sets are in one resource group?
  - id: AvailabilitySets_Get
    intent: Get an availability set
    question: What is the configuration of one availability set?
  - id: AvailabilitySets_CreateOrUpdate
    intent: Create or update an availability set
    question: How do I create an availability set for my VMs?
  - id: AvailabilitySets_Update
    intent: Update an availability set's tags
    question: Can I change the tags on an availability set?
  - id: AvailabilitySets_Delete
    intent: Delete an availability set
    question: How do I delete an availability set?
  - id: AvailabilitySets_CancelMigrationToVirtualMachineScaleSet
    intent: Cancel migration of an availability set to a scale set
    question: How do I stop an availability set's migration to a scale set?
  - id: AvailabilitySets_ConvertToVirtualMachineScaleSet
    intent: Convert an availability set to a flexible scale set
    question: How do I turn an availability set into a flexible virtual machine scale set?
  phrasing_ops: 11
  slug: microsoft-azure-virtual-machines-availabilitysets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CapacityReservation API from Azure Virtual Machines — 1 operation(s) for capacityreservation.
  name: Azure Virtual Machines Capacity Reservation API
  phrasing_intents:
  - id: CapacityReservations_ListByCapacityReservationGroup
    intent: List capacity reservations in a group
    question: Which capacity reservations are in a capacity reservation group?
  phrasing_ops: 1
  slug: microsoft-azure-virtual-machines-capacityreservation-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CapacityReservationGroups API from Azure Virtual Machines — 3 operation(s) for capacityreservationgroups.
  name: Azure Virtual Machines Capacity Reservation Groups API
  phrasing_intents:
  - id: CapacityReservationGroups_ListBySubscription
    intent: List capacity reservation groups in a subscription
    question: Which capacity reservation groups exist across my whole subscription?
  - id: CapacityReservationGroups_ListByResourceGroup
    intent: List capacity reservation groups in a resource group
    question: What capacity reservation groups are in one resource group?
  - id: CapacityReservationGroups_Get
    intent: Get a capacity reservation group
    question: How do I view the details of one capacity reservation group?
  - id: CapacityReservationGroups_CreateOrUpdate
    intent: Create or update a capacity reservation group
    question: How do I create a capacity reservation group in a resource group?
  - id: CapacityReservationGroups_Update
    intent: Update a capacity reservation group
    question: How do I change the tags on a capacity reservation group in Azure?
  - id: CapacityReservationGroups_Delete
    intent: Delete a capacity reservation group
    question: How do I delete a capacity reservation group?
  phrasing_ops: 6
  slug: microsoft-azure-virtual-machines-capacityreservationgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CapacityReservations API from Azure Virtual Machines — 1 operation(s) for capacityreservations.
  name: Azure Virtual Machines Capacity Reservations API
  phrasing_intents:
  - id: CapacityReservations_Get
    intent: Get a capacity reservation
    question: What VM size and zones does a capacity reservation cover?
  - id: CapacityReservations_CreateOrUpdate
    intent: Create or update a capacity reservation
    question: How do I reserve a block of VMs for future use?
  - id: CapacityReservations_Update
    intent: Update a capacity reservation
    question: Can I change the tags on an existing capacity reservation?
  - id: CapacityReservations_Delete
    intent: Delete a capacity reservation
    question: Can I delete a capacity reservation that still has VMs attached?
  phrasing_ops: 4
  slug: microsoft-azure-virtual-machines-capacityreservations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CloudServiceOperatingSystems API from Azure Virtual Machines — 4 operation(s) for cloudserviceoperatingsystems.
  name: Azure Virtual Machines Cloud Service Operating Systems API
  phrasing_intents:
  - id: CloudServiceOperatingSystems_GetOSVersion
    intent: Get a cloud service OS version
    question: What guest OS versions can I pick for a cloud service in a region?
  - id: CloudServiceOperatingSystems_ListOSVersions
    intent: List cloud service OS versions
    question: Which guest OS versions are available for cloud services in a region?
  - id: CloudServiceOperatingSystems_GetOSFamily
    intent: Get a cloud service OS family
    question: What OS families can I choose for a cloud service in a region?
  - id: CloudServiceOperatingSystems_ListOSFamilies
    intent: List cloud service OS families
    question: Which guest OS families are available for cloud services in a region?
  phrasing_ops: 4
  slug: microsoft-azure-virtual-machines-cloudserviceoperatingsystems-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CloudServiceRoleInstances API from Azure Virtual Machines — 7 operation(s) for cloudserviceroleinstances.
  name: Azure Virtual Machines Cloud Service Role Instances API
  phrasing_intents:
  - id: CloudServiceRoleInstances_Delete
    intent: Delete a cloud service role instance
    question: How do I remove a role instance from a cloud service?
  - id: CloudServiceRoleInstances_Get
    intent: Get a cloud service role instance
    question: How do I look up one role instance in a cloud service?
  - id: CloudServiceRoleInstances_GetInstanceView
    intent: Get a cloud service role instance's run-time state
    question: What is the current state of a role instance in my cloud service?
  - id: CloudServiceRoleInstances_List
    intent: List role instances in a cloud service
    question: Which role instances are running in my cloud service?
  - id: CloudServiceRoleInstances_Restart
    intent: Reboot a cloud service role instance
    question: How do I reboot a single role instance in my cloud service?
  - id: CloudServiceRoleInstances_Reimage
    intent: Reinstall the OS on a cloud service instance
    question: How do I reinstall the operating system on a web or worker role instance?
  - id: CloudServiceRoleInstances_Rebuild
    intent: Rebuild a cloud service instance with storage
    question: How do I rebuild a role instance and reinitialize its storage?
  - id: CloudServiceRoleInstances_GetRemoteDesktopFile
    intent: Download a remote desktop file for a cloud service instance
    question: How do I download the RDP file for a role instance in my cloud service?
  phrasing_ops: 8
  slug: microsoft-azure-virtual-machines-cloudserviceroleinstances-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CloudServiceRoles API from Azure Virtual Machines — 2 operation(s) for cloudserviceroles.
  name: Azure Virtual Machines Cloud Service Roles API
  phrasing_intents:
  - id: CloudServiceRoles_Get
    intent: Get a role in a cloud service
    question: How do I see the details of one role in my cloud service?
  - id: CloudServiceRoles_List
    intent: List roles in a cloud service
    question: Which roles are defined in my cloud service?
  phrasing_ops: 2
  slug: microsoft-azure-virtual-machines-cloudserviceroles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CloudServices API from Azure Virtual Machines — 10 operation(s) for cloudservices.
  name: Azure Virtual Machines Cloud Services API
  phrasing_intents:
  - id: CloudServices_CreateOrUpdate
    intent: Create or update a cloud service
    question: How do I create a cloud service in a resource group?
  - id: CloudServices_Update
    intent: Update a cloud service's tags
    question: How do I change the tags on a cloud service?
  - id: CloudServices_Delete
    intent: Delete a cloud service
    question: How do I delete a cloud service?
  - id: CloudServices_Get
    intent: Get a cloud service
    question: What are the properties of a cloud service?
  - id: CloudServices_GetInstanceView
    intent: Get a cloud service's status
    question: What is the current status of my cloud service?
  - id: CloudServices_ListAll
    intent: List all cloud services in a subscription
    question: Which cloud services exist across my whole subscription?
  - id: CloudServices_List
    intent: List cloud services in a resource group
    question: What cloud services are in one resource group?
  - id: CloudServices_Start
    intent: Start a cloud service
    question: How do I start a stopped cloud service?
  phrasing_ops: 13
  slug: microsoft-azure-virtual-machines-cloudservices-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CloudServicesUpdateDomain API from Azure Virtual Machines — 2 operation(s) for cloudservicesupdatedomain.
  name: Azure Virtual Machines Cloud Services Update Domain API
  phrasing_intents:
  - id: CloudServicesUpdateDomain_WalkUpdateDomain
    intent: Roll a cloud service update domain
    question: How do I move role instances into the next update domain?
  - id: CloudServicesUpdateDomain_GetUpdateDomain
    intent: Get one update domain of a cloud service
    question: What is the status of a single update domain in my cloud service?
  - id: CloudServicesUpdateDomain_ListUpdateDomains
    intent: List all update domains of a cloud service
    question: Which update domains does my cloud service have?
  phrasing_ops: 3
  slug: microsoft-azure-virtual-machines-cloudservicesupdatedomain-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ComputeOperations API from Azure Virtual Machines — 1 operation(s) for computeoperations.
  name: Azure Virtual Machines Compute Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Compute provider operations
    question: Which operations does the Microsoft.Compute resource provider support?
  phrasing_ops: 1
  slug: microsoft-azure-virtual-machines-computeoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerService API from Azure Virtual Machines — 2 operation(s) for containerservice.
  name: Azure Virtual Machines Container Service API
  phrasing_intents:
  - id: ContainerServices_Get
    intent: Get a container service
    question: What orchestrator and number of masters and agents does my container service use?
  - id: ContainerServices_Delete
    intent: Delete a container service
    question: Does deleting a container service also remove the storage accounts and VMs it created?
  - id: ContainerServices_ListByResourceGroup
    intent: List container services in a resource group
    question: Which container services exist in my resource group?
  phrasing_ops: 3
  slug: microsoft-azure-virtual-machines-containerservice-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ContainerServices API from Azure Virtual Machines — 2 operation(s) for containerservices.
  name: Azure Virtual Machines Container Services API
  phrasing_intents:
  - id: ContainerServices_List
    intent: List container services in a subscription
    question: Which container services exist in my subscription?
  - id: ContainerServices_CreateOrUpdate
    intent: Create or update a container service
    question: How do I deploy a container service with a specific orchestrator and agent count?
  phrasing_ops: 2
  slug: microsoft-azure-virtual-machines-containerservices-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DedicatedHost API from Azure Virtual Machines — 4 operation(s) for dedicatedhost.
  name: Azure Virtual Machines Dedicated Host API
  phrasing_intents:
  - id: DedicatedHosts_ListByHostGroup
    intent: List dedicated hosts in a host group
    question: Which dedicated hosts are in my host group?
  - id: DedicatedHosts_ListAvailableSizes
    intent: List sizes a dedicated host can be resized to
    question: What sizes can I resize a dedicated host to?
  - id: DedicatedHosts_Redeploy
    intent: Redeploy a dedicated host
    question: How do I move a dedicated host to a new node?
  - id: DedicatedHosts_Restart
    intent: Restart a dedicated host
    question: How do I restart a dedicated host?
  phrasing_ops: 4
  slug: microsoft-azure-virtual-machines-dedicatedhost-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DedicatedHostGroups API from Azure Virtual Machines — 3 operation(s) for dedicatedhostgroups.
  name: Azure Virtual Machines Dedicated Host Groups API
  phrasing_intents:
  - id: DedicatedHostGroups_ListBySubscription
    intent: List dedicated host groups in a subscription
    question: Which dedicated host groups exist across my whole subscription?
  - id: DedicatedHostGroups_ListByResourceGroup
    intent: List dedicated host groups in a resource group
    question: What dedicated host groups are in one resource group?
  - id: DedicatedHostGroups_Get
    intent: Get a dedicated host group
    question: What are the details of one dedicated host group?
  - id: DedicatedHostGroups_CreateOrUpdate
    intent: Create or replace a dedicated host group
    question: How do I create a dedicated host group for my dedicated hosts?
  - id: DedicatedHostGroups_Update
    intent: Update a dedicated host group
    question: Can I change the tags on an existing host group?
  - id: DedicatedHostGroups_Delete
    intent: Delete a dedicated host group
    question: How do I delete a dedicated host group?
  phrasing_ops: 6
  slug: microsoft-azure-virtual-machines-dedicatedhostgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DedicatedHosts API from Azure Virtual Machines — 1 operation(s) for dedicatedhosts.
  name: Azure Virtual Machines Dedicated Hosts API
  phrasing_intents:
  - id: DedicatedHosts_Get
    intent: Get a dedicated host
    question: What is the current state of a dedicated host in my host group?
  - id: DedicatedHosts_CreateOrUpdate
    intent: Create or replace a dedicated host
    question: How do I create a dedicated host for my VMs?
  - id: DedicatedHosts_Update
    intent: Update a dedicated host
    question: Can I change the tags on an existing dedicated host?
  - id: DedicatedHosts_Delete
    intent: Delete a dedicated host
    question: How do I remove a dedicated host I no longer use?
  phrasing_ops: 4
  slug: microsoft-azure-virtual-machines-dedicatedhosts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Images API from Azure Virtual Machines — 3 operation(s) for images.
  name: Azure Virtual Machines Images API
  phrasing_intents:
  - id: Images_List
    intent: List images across the subscription
    question: Which custom images are available in my subscription?
  - id: Images_ListByResourceGroup
    intent: List images in a resource group
    question: What images live in one resource group?
  - id: Images_Get
    intent: Get a custom image
    question: How do I look up one custom image by name?
  - id: Images_CreateOrUpdate
    intent: Create or update a custom image
    question: How do I create a custom image from a VM?
  - id: Images_Update
    intent: Update a custom image
    question: Can I change the tags on an existing custom image?
  - id: Images_Delete
    intent: Delete a custom image
    question: How do I delete a custom image I no longer need?
  phrasing_ops: 6
  slug: microsoft-azure-virtual-machines-images-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The InterconnectBlocks API from Azure Virtual Machines — 3 operation(s) for interconnectblocks.
  name: Azure Virtual Machines Interconnect Blocks API
  phrasing_intents:
  - id: InterconnectBlocks_ListBySubscription
    intent: List interconnect blocks in a subscription
    question: Which interconnect blocks exist across my whole subscription?
  - id: InterconnectBlocks_ListByResourceGroup
    intent: List interconnect blocks in a resource group
    question: What interconnect blocks are in one resource group?
  - id: InterconnectBlocks_Get
    intent: Get an interconnect block
    question: What capacity and zones does a specific interconnect block have?
  - id: InterconnectBlocks_CreateOrUpdate
    intent: Create or update an interconnect block
    question: How do I create an interconnect block with a capacity and zones?
  - id: InterconnectBlocks_Update
    intent: Update an interconnect block's capacity
    question: Can I change an interconnect block's capacity?
  - id: InterconnectBlocks_Delete
    intent: Delete an interconnect block
    question: Can I delete an interconnect block that still has VMs on it?
  phrasing_ops: 6
  slug: microsoft-azure-virtual-machines-interconnectblocks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LogAnalytics API from Azure Virtual Machines — 2 operation(s) for loganalytics.
  name: Azure Virtual Machines Log Analytics API
  phrasing_intents:
  - id: LogAnalytics_ExportRequestRateByInterval
    intent: Export API request rate logs by interval
    question: How many Compute API requests did my subscription make in each interval of a time window?
  - id: LogAnalytics_ExportThrottledRequests
    intent: Export throttled API request logs
    question: Which Compute API requests were throttled for my subscription in a given time window?
  phrasing_ops: 2
  slug: microsoft-azure-virtual-machines-loganalytics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ProximityPlacementGroups API from Azure Virtual Machines — 3 operation(s) for proximityplacementgroups.
  name: Azure Virtual Machines Proximity Placement Groups API
  phrasing_intents:
  - id: ProximityPlacementGroups_ListBySubscription
    intent: List proximity placement groups in a subscription
    question: Which proximity placement groups exist across my whole subscription?
  - id: ProximityPlacementGroups_ListByResourceGroup
    intent: List proximity placement groups in a resource group
    question: What proximity placement groups are in one resource group?
  - id: ProximityPlacementGroups_Get
    intent: Get a proximity placement group
    question: How do I look up one proximity placement group by name?
  - id: ProximityPlacementGroups_CreateOrUpdate
    intent: Create or update a proximity placement group
    question: How do I create a proximity placement group in a region?
  - id: ProximityPlacementGroups_Update
    intent: Update a proximity placement group's tags
    question: Can I change the tags on an existing proximity placement group?
  - id: ProximityPlacementGroups_Delete
    intent: Delete a proximity placement group
    question: How do I delete a proximity placement group?
  phrasing_ops: 6
  slug: microsoft-azure-virtual-machines-proximityplacementgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RestorePointCollections API from Azure Virtual Machines — 3 operation(s) for restorepointcollections.
  name: Azure Virtual Machines Restore Point Collections API
  phrasing_intents:
  - id: RestorePointCollections_ListAll
    intent: List restore point collections
    question: Which restore point collections exist in my subscription?
  - id: RestorePointCollections_List
    intent: List restore point collections in a resource group
    question: What restore point collections live in one resource group?
  - id: RestorePointCollections_Get
    intent: Get a restore point collection
    question: What are the details of one restore point collection?
  - id: RestorePointCollections_CreateOrUpdate
    intent: Create or replace a restore point collection
    question: How do I create a restore point collection for my VMs?
  - id: RestorePointCollections_Update
    intent: Update a restore point collection's tags
    question: Can I change the tags on a restore point collection?
  - id: RestorePointCollections_Delete
    intent: Delete a restore point collection
    question: How do I delete a restore point collection and all its restore points?
  phrasing_ops: 6
  slug: microsoft-azure-virtual-machines-restorepointcollections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SpotPlacementScores API from Azure Virtual Machines — 2 operation(s) for spotplacementscores.
  name: Azure Virtual Machines Spot Placement Scores API
  phrasing_intents:
  - id: SpotPlacementScores_Get
    intent: Get Spot placement scores for a region
    question: What is the Spot placement score for a region?
  - id: SpotPlacementScores_Post
    intent: Generate Spot placement scores for VM sizes
    question: Can I generate Spot placement scores for specific VM sizes?
  phrasing_ops: 2
  slug: microsoft-azure-virtual-machines-spotplacementscores-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SshPublicKeys API from Azure Virtual Machines — 4 operation(s) for sshpublickeys.
  name: Azure Virtual Machines Ssh Public Keys API
  phrasing_intents:
  - id: SshPublicKeys_ListBySubscription
    intent: List SSH public keys in a subscription
    question: Which SSH public keys exist across my whole subscription?
  - id: SshPublicKeys_ListByResourceGroup
    intent: List SSH public keys in a resource group
    question: What SSH public keys are in one resource group?
  - id: SshPublicKeys_Get
    intent: Get an SSH public key
    question: What are the details of a specific SSH public key?
  - id: SshPublicKeys_Create
    intent: Create an SSH public key
    question: How do I upload a public key so I can SSH into VMs?
  - id: SshPublicKeys_Update
    intent: Update an SSH public key
    question: Can I change the tags on an existing SSH public key?
  - id: SshPublicKeys_Delete
    intent: Delete an SSH public key
    question: Can I remove a public key I no longer use?
  - id: SshPublicKeys_GenerateKeyPair
    intent: Generate a public/private key pair for a public key
    question: Can I generate a new SSH key pair and save the public key in one step?
  phrasing_ops: 7
  slug: microsoft-azure-virtual-machines-sshpublickeys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Virtual Machines — 7 operation(s) for subscriptions.
  name: Azure Virtual Machines Subscriptions API
  phrasing_intents:
  - id: VirtualMachineBulkOperations_BulkCancel
    intent: Cancel bulk VM operations
    question: How do I cancel several VM bulk operations at once?
  - id: VirtualMachineBulkOperations_BulkDeallocate
    intent: Deallocate VMs in bulk
    question: Can I deallocate many VMs at once instead of one by one?
  - id: VirtualMachineBulkOperations_BulkDelete
    intent: Delete VMs in bulk
    question: Is bulk VM deletion permanent or can it be undone?
  - id: VirtualMachineBulkOperations_BulkGetOperationsStatus
    intent: Check bulk VM operation status
    question: How do I check whether my bulk VM operations have finished?
  - id: VirtualMachineBulkOperations_BulkHibernate
    intent: Hibernate VMs in bulk
    question: Can I hibernate several VMs at once instead of one by one?
  - id: VirtualMachineBulkOperations_BulkStart
    intent: Start VMs in bulk
    question: Can I start many VMs at once instead of one by one?
  - id: RestorePoints_Get
    intent: Get a VM restore point
    question: How do I view a restore point for a VM disk?
  - id: RestorePoints_Create
    intent: Create a VM restore point
    question: How do I create a restore point for a VM disk?
  phrasing_ops: 9
  slug: microsoft-azure-virtual-machines-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Usage API from Azure Virtual Machines — 1 operation(s) for usage.
  name: Azure Virtual Machines Usage API
  phrasing_intents:
  - id: Usage_List
    intent: Get compute resource usage and limits
    question: How many virtual machines and cores am I using in a region?
  phrasing_ops: 1
  slug: microsoft-azure-virtual-machines-usage-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineDiagnosticRunCommands API from Azure Virtual Machines — 2 operation(s) for virtualmachinediagnosticruncommands.
  name: Azure Virtual Machines Virtual Machine Diagnostic Run Commands API
  phrasing_intents:
  - id: VirtualMachineDiagnosticRunCommands_DiagnosticListByVirtualMachine
    intent: List a VM's diagnostic run commands
    question: Which diagnostic run commands are configured on my virtual machine?
  - id: VirtualMachineDiagnosticRunCommands_GetByVirtualMachine
    intent: Get one VM diagnostic run command
    question: What does a specific diagnostic run command on my VM contain?
  - id: VirtualMachineDiagnosticRunCommands_CreateOrUpdate
    intent: Create or replace a VM diagnostic run command
    question: How do I create a diagnostic run command on a virtual machine?
  - id: VirtualMachineDiagnosticRunCommands_Update
    intent: Update a VM diagnostic run command
    question: Can I change the properties of an existing diagnostic run command on a VM?
  - id: VirtualMachineDiagnosticRunCommands_Delete
    intent: Delete a VM diagnostic run command
    question: How do I remove a diagnostic run command from a virtual machine?
  phrasing_ops: 5
  slug: microsoft-azure-virtual-machines-virtualmachinediagnosticruncommands-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineExtensionImages API from Azure Virtual Machines — 3 operation(s) for virtualmachineextensionimages.
  name: Azure Virtual Machines Virtual Machine Extension Images API
  phrasing_intents:
  - id: VirtualMachineExtensionImages_ListTypes
    intent: List VM extension image types
    question: Which types of virtual machine extensions can I install in a region?
  - id: VirtualMachineExtensionImages_ListVersions
    intent: List VM extension image versions
    question: What versions of a VM extension image are available?
  - id: VirtualMachineExtensionImages_Get
    intent: Get a VM extension image
    question: What does a specific VM extension image version contain?
  phrasing_ops: 3
  slug: microsoft-azure-virtual-machines-virtualmachineextensionimages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineExtensions API from Azure Virtual Machines — 2 operation(s) for virtualmachineextensions.
  name: Azure Virtual Machines Virtual Machine Extensions API
  phrasing_intents:
  - id: VirtualMachineExtensions_List
    intent: List extensions on a VM
    question: Which extensions are installed on my virtual machine?
  - id: VirtualMachineExtensions_Get
    intent: Get a VM extension
    question: How do I read the settings of one extension on a VM?
  - id: VirtualMachineExtensions_CreateOrUpdate
    intent: Install or replace a VM extension
    question: How do I install an extension on a virtual machine?
  - id: VirtualMachineExtensions_Update
    intent: Update a VM extension
    question: How do I change the settings of an existing VM extension?
  - id: VirtualMachineExtensions_Delete
    intent: Remove a VM extension
    question: How do I remove an extension from a virtual machine?
  phrasing_ops: 5
  slug: microsoft-azure-virtual-machines-virtualmachineextensions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineImages API from Azure Virtual Machines — 11 operation(s) for virtualmachineimages.
  name: Azure Virtual Machines Virtual Machine Images API
  phrasing_intents:
  - id: VirtualMachineImagesEdgeZone_ListPublishers
    intent: List VM image publishers in an edge zone
    question: Which VM image publishers are available in a specific edge zone?
  - id: VirtualMachineImagesEdgeZone_ListOffers
    intent: List VM image offers in an edge zone
    question: What VM image offers does a publisher provide in an edge zone?
  - id: VirtualMachineImagesEdgeZone_ListSkus
    intent: List VM image SKUs in an edge zone
    question: Which VM image SKUs are offered for an offer in an edge zone?
  - id: VirtualMachineImagesEdgeZone_List
    intent: List VM image versions in an edge zone
    question: What VM image versions are available for a publisher, offer, SKU and edge zone?
  - id: VirtualMachineImagesEdgeZone_Get
    intent: Get a VM image in an edge zone
    question: How do I look up one VM image version in an edge zone?
  - id: VirtualMachineImages_ListByEdgeZone
    intent: List all VM image versions in an edge zone
    question: Which VM image versions exist across every publisher and offer in an edge zone?
  - id: VirtualMachineImages_ListPublishers
    intent: List VM image publishers in a region
    question: Which VM image publishers are available in a region?
  - id: VirtualMachineImages_ListOffers
    intent: List VM image offers in a region
    question: What VM image offers does a publisher provide in a region?
  phrasing_ops: 11
  slug: microsoft-azure-virtual-machines-virtualmachineimages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineRunCommands API from Azure Virtual Machines — 4 operation(s) for virtualmachineruncommands.
  name: Azure Virtual Machines Virtual Machine Run Commands API
  phrasing_intents:
  - id: VirtualMachineRunCommands_List
    intent: List run commands available in a region
    question: Which run commands can I execute on virtual machines in a given Azure region?
  - id: VirtualMachineRunCommands_Get
    intent: Get a specific run command by ID
    question: How do I look up one run command by its command ID?
  - id: VirtualMachineRunCommands_ListByVirtualMachine
    intent: List run commands on a virtual machine
    question: Which run commands have been run on a specific virtual machine?
  - id: VirtualMachineRunCommands_GetByVirtualMachine
    intent: Get a run command on a virtual machine
    question: How do I fetch one run command that has been run on a VM?
  - id: VirtualMachineRunCommands_CreateOrUpdate
    intent: Create or replace a run command on a VM
    question: How do I create a custom run command on a virtual machine?
  - id: VirtualMachineRunCommands_Update
    intent: Update a run command on a VM
    question: How do I change the tags on a VM run command?
  - id: VirtualMachineRunCommands_Delete
    intent: Delete a run command from a VM
    question: How do I delete a run command I no longer need on a VM?
  phrasing_ops: 7
  slug: microsoft-azure-virtual-machines-virtualmachineruncommands-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineScaleSetExtensions API from Azure Virtual Machines — 2 operation(s) for virtualmachinescalesetextensions.
  name: Azure Virtual Machines Virtual Machine Scale Set Extensions API
  phrasing_intents:
  - id: VirtualMachineScaleSetExtensions_List
    intent: List extensions on a scale set
    question: Which extensions are installed on my virtual machine scale set?
  - id: VirtualMachineScaleSetExtensions_Get
    intent: Get one extension on a scale set
    question: How do I read the settings of a single extension on a scale set?
  - id: VirtualMachineScaleSetExtensions_CreateOrUpdate
    intent: Install or replace an extension on a scale set
    question: How do I install an extension onto a virtual machine scale set?
  - id: VirtualMachineScaleSetExtensions_Update
    intent: Update an extension on a scale set
    question: How do I change the settings of an extension already on a scale set?
  - id: VirtualMachineScaleSetExtensions_Delete
    intent: Remove an extension from a scale set
    question: How do I remove an extension from a virtual machine scale set?
  phrasing_ops: 5
  slug: microsoft-azure-virtual-machines-virtualmachinescalesetextensions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineScaleSetLifeCycleHookEvents API from Azure Virtual Machines — 2 operation(s) for virtualmachinescalesetlifecyclehookevents.
  name: Azure Virtual Machines Virtual Machine Scale Set Life Cycle Hook Events API
  phrasing_intents:
  - id: VirtualMachineScaleSetLifeCycleHookEvents_List
    intent: List lifecycle hook events on a scale set
    question: Which lifecycle hook events have been created for my virtual machine scale set?
  - id: VirtualMachineScaleSetLifeCycleHookEvents_Get
    intent: Get one lifecycle hook event
    question: What are the details of a specific lifecycle hook event on my scale set?
  - id: VirtualMachineScaleSetLifeCycleHookEvents_Update
    intent: Update a lifecycle hook event
    question: How do I change the settings of a lifecycle hook event?
  phrasing_ops: 3
  slug: microsoft-azure-virtual-machines-virtualmachinescalesetlifecyclehookevents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineScaleSetRollingUpgrades API from Azure Virtual Machines — 4 operation(s) for virtualmachinescalesetrollingupgrades.
  name: Azure Virtual Machines Virtual Machine Scale Set Rolling Upgrades API
  phrasing_intents:
  - id: VirtualMachineScaleSetRollingUpgrades_StartExtensionUpgrade
    intent: Start a rolling upgrade of VM scale set extensions
    question: How do I push the latest extension versions to every instance of a scale set?
  - id: VirtualMachineScaleSetRollingUpgrades_StartOSUpgrade
    intent: Start a rolling OS upgrade for a scale set
    question: How do I upgrade all instances of a scale set to the latest platform image OS version?
  - id: VirtualMachineScaleSetRollingUpgrades_Cancel
    intent: Cancel a running scale set rolling upgrade
    question: How do I stop a scale set rolling upgrade that is in progress?
  - id: VirtualMachineScaleSetRollingUpgrades_GetLatest
    intent: Check the latest scale set rolling upgrade status
    question: What is the status of the most recent scale set rolling upgrade?
  phrasing_ops: 4
  slug: microsoft-azure-virtual-machines-virtualmachinescalesetrollingupgrades-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineScaleSets API from Azure Virtual Machines — 24 operation(s) for virtualmachinescalesets.
  name: Azure Virtual Machines Virtual Machine Scale Sets API
  phrasing_intents:
  - id: VirtualMachineScaleSets_ListByLocation
    intent: List VM scale sets in a region
    question: Which virtual machine scale sets exist in a given Azure region?
  - id: VirtualMachineScaleSets_ListAll
    intent: List all VM scale sets in a subscription
    question: Can I get every virtual machine scale set across my whole subscription?
  - id: VirtualMachineScaleSets_List
    intent: List VM scale sets in a resource group
    question: What VM scale sets are in a particular resource group?
  - id: VirtualMachineScaleSets_Get
    intent: Get a VM scale set
    question: How do I view the configuration of one virtual machine scale set?
  - id: VirtualMachineScaleSets_CreateOrUpdate
    intent: Create or update a VM scale set
    question: How do I create a new virtual machine scale set?
  - id: VirtualMachineScaleSets_Update
    intent: Update a VM scale set
    question: Can I patch an existing VM scale set's tags or zones?
  - id: VirtualMachineScaleSets_Delete
    intent: Delete a VM scale set
    question: How do I delete a virtual machine scale set?
  - id: VirtualMachineScaleSets_ApproveRollingUpgrade
    intent: Approve a deferred OS rolling upgrade
    question: How do I approve a rolling upgrade that was deferred for OS disks?
  phrasing_ops: 27
  slug: microsoft-azure-virtual-machines-virtualmachinescalesets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineScaleSetVMDiagnosticRunCommands API from Azure Virtual Machines — 2 operation(s) for virtualmachinescalesetvmdiagnosticruncommands.
  name: Azure Virtual Machines Virtual Machine Scale Set VM Diagnostic Run Commands API
  phrasing_intents:
  - id: VirtualMachineScaleSetVMDiagnosticRunCommands_List
    intent: List diagnostic run commands on a scale set VM
    question: Which diagnostic run commands have been run on a VM in my scale set?
  - id: VirtualMachineScaleSetVMDiagnosticRunCommands_Get
    intent: Get a diagnostic run command on a scale set VM
    question: What did a specific diagnostic command on my scale set VM return?
  - id: VirtualMachineScaleSetVMDiagnosticRunCommands_CreateOrUpdate
    intent: Create or replace a diagnostic run command on a scale set VM
    question: How do I create a diagnostic command to run on a scale set VM?
  - id: VirtualMachineScaleSetVMDiagnosticRunCommands_Update
    intent: Update a diagnostic run command on a scale set VM
    question: Can I change the settings of a diagnostic command on a scale set VM?
  - id: VirtualMachineScaleSetVMDiagnosticRunCommands_Delete
    intent: Delete a diagnostic run command on a scale set VM
    question: Can I delete a diagnostic command from a scale set VM?
  phrasing_ops: 5
  slug: microsoft-azure-virtual-machines-virtualmachinescalesetvmdiagnosticruncommands-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineScaleSetVMExtensions API from Azure Virtual Machines — 2 operation(s) for virtualmachinescalesetvmextensions.
  name: Azure Virtual Machines Virtual Machine Scale Set VM Extensions API
  phrasing_intents:
  - id: VirtualMachineScaleSetVMExtensions_List
    intent: List extensions on a scale set VM instance
    question: Which extensions are installed on a specific instance of a virtual machine scale set?
  - id: VirtualMachineScaleSetVMExtensions_Get
    intent: Get a scale set VM instance extension
    question: How do I read the settings of one extension on a scale set VM instance?
  - id: VirtualMachineScaleSetVMExtensions_CreateOrUpdate
    intent: Install or replace a scale set VM instance extension
    question: How do I install an extension on a specific instance of a scale set?
  - id: VirtualMachineScaleSetVMExtensions_Update
    intent: Update a scale set VM instance extension
    question: Can I change the settings of an extension on a scale set VM instance?
  - id: VirtualMachineScaleSetVMExtensions_Delete
    intent: Remove a scale set VM instance extension
    question: How do I remove an extension from a scale set VM instance?
  phrasing_ops: 5
  slug: microsoft-azure-virtual-machines-virtualmachinescalesetvmextensions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineScaleSetVMRunCommands API from Azure Virtual Machines — 2 operation(s) for virtualmachinescalesetvmruncommands.
  name: Azure Virtual Machines Virtual Machine Scale Set VM Run Commands API
  phrasing_intents:
  - id: VirtualMachineScaleSetVMRunCommands_List
    intent: List run commands available on a scale set VM instance
    question: Which run commands can I execute on a virtual machine scale set instance?
  - id: VirtualMachineScaleSetVMRunCommands_Get
    intent: Get a run command on a scale set VM instance
    question: How do I read the definition of one run command on a VM scale set instance?
  - id: VirtualMachineScaleSetVMRunCommands_CreateOrUpdate
    intent: Create or replace a run command on a scale set VM instance
    question: How do I create a new run command on a VM scale set instance?
  - id: VirtualMachineScaleSetVMRunCommands_Update
    intent: Update a run command on a scale set VM instance
    question: How do I change the settings of an existing run command on a VM scale set instance?
  - id: VirtualMachineScaleSetVMRunCommands_Delete
    intent: Delete a run command on a scale set VM instance
    question: How do I delete a run command from a VM scale set instance?
  phrasing_ops: 5
  slug: microsoft-azure-virtual-machines-virtualmachinescalesetvmruncommands-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineScaleSetVMs API from Azure Virtual Machines — 16 operation(s) for virtualmachinescalesetvms.
  name: Azure Virtual Machines Virtual Machine Scale Set VMs API
  phrasing_intents:
  - id: VirtualMachineScaleSetVMs_List
    intent: List virtual machines in a scale set
    question: Which VM instances are running in my scale set?
  - id: VirtualMachineScaleSetVMs_Get
    intent: Get a scale set VM
    question: What is the current state of one VM in my scale set?
  - id: VirtualMachineScaleSetVMs_Update
    intent: Update a scale set VM
    question: Can I change the SKU of a VM in a scale set?
  - id: VirtualMachineScaleSetVMs_Delete
    intent: Delete a scale set VM
    question: Can I remove a VM from a scale set?
  - id: VirtualMachineScaleSetVMs_ApproveRollingUpgrade
    intent: Approve a deferred OS rolling upgrade
    question: How do I approve an OS rolling upgrade that was deferred on a scale set VM?
  - id: VirtualMachineScaleSetVMs_AttachDetachDataDisks
    intent: Attach or detach data disks on a scale set VM
    question: Can I attach new data disks to a VM in a scale set?
  - id: VirtualMachineScaleSetVMs_Deallocate
    intent: Deallocate a scale set VM
    question: How do I stop a scale set VM and release its compute resources?
  - id: VirtualMachineScaleSetVMs_GetInstanceView
    intent: Get a scale set VM's instance view
    question: What is the current power state and status of a scale set VM?
  phrasing_ops: 18
  slug: microsoft-azure-virtual-machines-virtualmachinescalesetvms-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualMachineSizes API from Azure Virtual Machines — 1 operation(s) for virtualmachinesizes.
  name: Azure Virtual Machines Virtual Machine Sizes API
  phrasing_intents:
  - id: VirtualMachineSizes_List
    intent: List VM sizes available in a region
    question: Which virtual machine sizes can I deploy in a given Azure region?
  phrasing_ops: 1
  slug: microsoft-azure-virtual-machines-virtualmachinesizes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Virtual Machines — 1 operation(s) for operations.
  name: Azure Virtual Machines Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Azure Compute provider operations
    question: Which operations does the Microsoft.Compute resource provider support?
  phrasing_ops: 1
  slug: microsoft-azure-virtual-machines-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Virtual Machines API from Azure Virtual Machines — 24 operation(s) for virtual machines.
  name: Azure Virtual Machines Virtual Machines API
  phrasing_intents:
  - id: VirtualMachines_ListByLocation
    intent: List VMs in a region
    question: Which VMs exist in a given Azure region?
  - id: VirtualMachines_ListAll
    intent: List all VMs in a subscription
    question: What VMs exist across my whole subscription?
  - id: VirtualMachines_List
    intent: List VMs in a resource group
    question: Which virtual machines are in one resource group?
  - id: VirtualMachines_Get
    intent: Get a virtual machine's model or instance view
    question: What state is a virtual machine in right now?
  - id: VirtualMachines_CreateOrUpdate
    intent: Create or replace a virtual machine
    question: How do I create a new virtual machine?
  - id: VirtualMachines_Update
    intent: Update a virtual machine
    question: Can I change an existing VM's tags or zones?
  - id: VirtualMachines_Delete
    intent: Delete a virtual machine
    question: How do I delete a virtual machine?
  - id: VirtualMachines_AssessPatches
    intent: Assess patches on a VM
    question: What patches are missing on a virtual machine?
  phrasing_ops: 27
  slug: microsoft-azure-virtual-machines-virtual-machines-api
artifact_total: 211
collections:
- collection_type: postman
  name: Azure REST Virtual Machines API
  slug: postman-microsoft-azure-virtual-machines-virtual-machines-api
- collection_type: open
  name: Azure Virtual Machines REST API
  slug: open-azure-virtual-machines
- collection_type: open
  name: Azure REST Virtual Machines API
  slug: open-microsoft-azure-virtual-machines-virtual-machines-api
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/well-known/microsoft-azure-virtual-machines-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-virtual-machines-well-known.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/rate-limits/microsoft-azure-virtual-machines-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-virtual-machines-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/rules/microsoft-azure-virtual-machines-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-virtual-machines-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/rules/microsoft-azure-virtual-machines-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-virtual-machines-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/json-ld/microsoft-azure-virtual-machines-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-virtual-machines-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/vocabulary/microsoft-azure-virtual-machines-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-virtual-machines-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/data-model/microsoft-azure-virtual-machines-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-virtual-machines-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/cli/microsoft-azure-virtual-machines-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-virtual-machines-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/conventions/microsoft-azure-virtual-machines-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-virtual-machines-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/retirement/retired-sizes-list
- group: design
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/lifecycle/microsoft-azure-virtual-machines-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-virtual-machines-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/errors/microsoft-azure-virtual-machines-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-virtual-machines-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/conformance/microsoft-azure-virtual-machines-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-virtual-machines-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/llms/microsoft-azure-virtual-machines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-virtual-machines-llms.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/mcp/microsoft-azure-virtual-machines-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-virtual-machines-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/well-known/microsoft-azure-virtual-machines-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-virtual-machines-www-security.txt
- group: other
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/hosts/microsoft-azure-virtual-machines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-virtual-machines-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/vendors/microsoft-azure-virtual-machines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-virtual-machines-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/packages/microsoft-azure-virtual-machines-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-virtual-machines-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/plans/microsoft-azure-virtual-machines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-virtual-machines-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/finops/microsoft-azure-virtual-machines-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-virtual-machines-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/capabilities/microsoft-azure-virtual-machines-capability-edges.yml
  title: Azure Virtual Machines Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-virtual-machines-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-virtual-machines/overview
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/agentic-access/microsoft-azure-virtual-machines-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-virtual-machines-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/security/microsoft-azure-virtual-machines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-virtual-machines-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/authentication/microsoft-azure-virtual-machines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-virtual-machines-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/scopes/microsoft-azure-virtual-machines-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-virtual-machines-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/active-directory/develop/authentication-scenarios
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/options/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Contact
  url: https://azure.microsoft.com/en-us/contact/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/virtual-machines/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/virtual-machines/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/virtual-machines/
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/virtual-machines
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com
- group: build
  title: ''
  type: SDKs
  url: https://azure.microsoft.com/en-us/downloads/
- group: build
  title: ''
  type: CLI Tools
  url: https://learn.microsoft.com/en-us/cli/azure/vm
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/azure/virtual-machines/quotas
- group: operate
  title: ''
  type: ChangeLog
  url: https://azure.microsoft.com/en-us/updates/?product=virtual-machines
- group: operate
  title: ''
  type: Community
  url: https://learn.microsoft.com/en-us/answers/tags/94/azure-virtual-machines
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azure-virtual-machines
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: build
  title: ''
  type: GitHub REST API Specs
  url: https://github.com/Azure/azure-rest-api-specs/tree/main/specification/compute/resource-manager
- group: learn
  title: ''
  type: Training
  url: https://learn.microsoft.com/en-us/training/modules/intro-to-azure-virtual-machines/
- group: operate
  title: ''
  type: FAQ
  url: https://learn.microsoft.com/en-us/azure/virtual-machines/faq-for-disks
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/MicrosoftAzure
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://azure.microsoft.com/en-us/support/legal/sla/virtual-machines/
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-virtual-machines/deprecation/microsoft-azure-virtual-machines-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-virtual-machines-deprecation-policy.yml
created: '2024-01-20'
description: Azure Virtual Machines (VMs) is one of several types of on-demand, scalable computing resources that Azure offers. VMs give you the flexibility of virtualization without having to buy and maintain physical hardware.
finops:
- has_sources: true
  method: derived
  name: Azure Virtual Machines Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-virtual-machines-finops
  template: true
image: https://azure.microsoft.com/svghandler/virtual-machines/
json_schemas:
- name: ApiError
  property_count: 5
  slug: microsoft-azure-virtual-machines-apierror
- name: ApiErrorBase
  property_count: 3
  slug: microsoft-azure-virtual-machines-apierrorbase
- name: AttachDetachDataDisksRequest
  property_count: 2
  slug: microsoft-azure-virtual-machines-attach-detach-data-disks-request
- name: AttachDetachDataDisksRequest
  property_count: 2
  slug: microsoft-azure-virtual-machines-attachdetachdatadisksrequest
- name: AvailabilitySetListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-availability-set-list-result
- name: AvailabilitySet
  property_count: 4
  slug: microsoft-azure-virtual-machines-availability-set
- name: AvailabilitySetUpdate
  property_count: 3
  slug: microsoft-azure-virtual-machines-availability-set-update
- name: CapacityReservationGroupListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-capacity-reservation-group-list-result
- name: CapacityReservationGroup
  property_count: 4
  slug: microsoft-azure-virtual-machines-capacity-reservation-group
- name: CapacityReservationGroupUpdate
  property_count: 2
  slug: microsoft-azure-virtual-machines-capacity-reservation-group-update
- name: CapacityReservationListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-capacity-reservation-list-result
- name: CapacityReservation
  property_count: 5
  slug: microsoft-azure-virtual-machines-capacity-reservation
- name: CapacityReservationUpdate
  property_count: 3
  slug: microsoft-azure-virtual-machines-capacity-reservation-update
- name: CloudServiceInstanceView
  property_count: 4
  slug: microsoft-azure-virtual-machines-cloud-service-instance-view
- name: CloudServiceListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-cloud-service-list-result
- name: CloudServiceRoleListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-cloud-service-role-list-result
- name: CloudServiceRole
  property_count: 6
  slug: microsoft-azure-virtual-machines-cloud-service-role
- name: CloudService
  property_count: 8
  slug: microsoft-azure-virtual-machines-cloud-service
- name: CloudServiceUpdate
  property_count: 1
  slug: microsoft-azure-virtual-machines-cloud-service-update
- name: CloudError
  property_count: 1
  slug: microsoft-azure-virtual-machines-clouderror
- name: ContainerServiceListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-container-service-list-result
- name: ContainerService
  property_count: 6
  slug: microsoft-azure-virtual-machines-container-service
- name: ConvertToVirtualMachineScaleSetInput
  property_count: 1
  slug: microsoft-azure-virtual-machines-convert-to-virtual-machine-scale-set-input
- name: DataDisk
  property_count: 7
  slug: microsoft-azure-virtual-machines-datadisk
- name: DeallocateResourceOperationResponse
  property_count: 4
  slug: microsoft-azure-virtual-machines-deallocate-resource-operation-response
- name: DedicatedHostGroupListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-dedicated-host-group-list-result
- name: DedicatedHostGroup
  property_count: 4
  slug: microsoft-azure-virtual-machines-dedicated-host-group
- name: DedicatedHostGroupUpdate
  property_count: 3
  slug: microsoft-azure-virtual-machines-dedicated-host-group-update
- name: DedicatedHostListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-dedicated-host-list-result
- name: DedicatedHost
  property_count: 4
  slug: microsoft-azure-virtual-machines-dedicated-host
- name: DedicatedHostSizeListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-dedicated-host-size-list-result
- name: DedicatedHostUpdate
  property_count: 3
  slug: microsoft-azure-virtual-machines-dedicated-host-update
- name: DeleteResourceOperationResponse
  property_count: 4
  slug: microsoft-azure-virtual-machines-delete-resource-operation-response
- name: DiagnosticsProfile
  property_count: 1
  slug: microsoft-azure-virtual-machines-diagnosticsprofile
- name: ExecuteDeallocateRequest
  property_count: 2
  slug: microsoft-azure-virtual-machines-execute-deallocate-request
- name: ExecuteDeleteRequest
  property_count: 3
  slug: microsoft-azure-virtual-machines-execute-delete-request
- name: HardwareProfile
  property_count: 1
  slug: microsoft-azure-virtual-machines-hardwareprofile
- name: HibernateResourceOperationResponse
  property_count: 4
  slug: microsoft-azure-virtual-machines-hibernate-resource-operation-response
- name: ImageListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-image-list-result
- name: Image
  property_count: 4
  slug: microsoft-azure-virtual-machines-image
- name: ImageUpdate
  property_count: 2
  slug: microsoft-azure-virtual-machines-image-update
- name: ImageReference
  property_count: 6
  slug: microsoft-azure-virtual-machines-imagereference
- name: InstanceViewStatus
  property_count: 5
  slug: microsoft-azure-virtual-machines-instanceviewstatus
- name: InterconnectBlockListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-interconnect-block-list-result
- name: InterconnectBlock
  property_count: 6
  slug: microsoft-azure-virtual-machines-interconnect-block
- name: InterconnectBlockUpdate
  property_count: 2
  slug: microsoft-azure-virtual-machines-interconnect-block-update
- name: LinuxConfiguration
  property_count: 4
  slug: microsoft-azure-virtual-machines-linuxconfiguration
- name: LinuxPatchSettings
  property_count: 2
  slug: microsoft-azure-virtual-machines-linuxpatchsettings
- name: ListUsagesResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-list-usages-result
- name: LogAnalyticsOperationResult
  property_count: 1
  slug: microsoft-azure-virtual-machines-log-analytics-operation-result
- name: ManagedDiskParameters
  property_count: 2
  slug: microsoft-azure-virtual-machines-manageddiskparameters
- name: MigrateToVirtualMachineScaleSetInput
  property_count: 1
  slug: microsoft-azure-virtual-machines-migrate-to-virtual-machine-scale-set-input
- name: MigrateVMAvailabilityZoneInput
  property_count: 2
  slug: microsoft-azure-virtual-machines-migrate-vmavailability-zone-input
- name: NetworkInterfaceReference
  property_count: 2
  slug: microsoft-azure-virtual-machines-networkinterfacereference
- name: NetworkProfile
  property_count: 1
  slug: microsoft-azure-virtual-machines-networkprofile
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-operation-list-result
- name: OSDisk
  property_count: 7
  slug: microsoft-azure-virtual-machines-osdisk
- name: OSFamilyListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-osfamily-list-result
- name: OSFamily
  property_count: 5
  slug: microsoft-azure-virtual-machines-osfamily
- name: OSProfile
  property_count: 5
  slug: microsoft-azure-virtual-machines-osprofile
- name: OSVersionListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-osversion-list-result
- name: OSVersion
  property_count: 5
  slug: microsoft-azure-virtual-machines-osversion
- name: Plan
  property_count: 4
  slug: microsoft-azure-virtual-machines-plan
- name: ProximityPlacementGroupListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-proximity-placement-group-list-result
- name: ProximityPlacementGroup
  property_count: 4
  slug: microsoft-azure-virtual-machines-proximity-placement-group
- name: ProximityPlacementGroupUpdate
  property_count: 1
  slug: microsoft-azure-virtual-machines-proximity-placement-group-update
- name: RequestRateByIntervalInput
  property_count: 9
  slug: microsoft-azure-virtual-machines-request-rate-by-interval-input
- name: RestorePointCollectionListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-restore-point-collection-list-result
- name: RestorePointCollection
  property_count: 3
  slug: microsoft-azure-virtual-machines-restore-point-collection
- name: RestorePointCollectionUpdate
  property_count: 2
  slug: microsoft-azure-virtual-machines-restore-point-collection-update
- name: RetrieveBootDiagnosticsDataResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-retrievebootdiagnosticsdataresult
- name: RoleInstanceInstanceView
  property_count: 4
  slug: microsoft-azure-virtual-machines-role-instance-instance-view
- name: RoleInstanceListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-role-instance-list-result
- name: RoleInstance
  property_count: 7
  slug: microsoft-azure-virtual-machines-role-instance
- name: RoleInstances
  property_count: 1
  slug: microsoft-azure-virtual-machines-role-instances
- name: RollingUpgradeStatusInfo
  property_count: 3
  slug: microsoft-azure-virtual-machines-rolling-upgrade-status-info
- name: RunCommandDocument
  property_count: 7
  slug: microsoft-azure-virtual-machines-run-command-document
- name: RunCommandInput
  property_count: 3
  slug: microsoft-azure-virtual-machines-run-command-input
- name: RunCommandListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-run-command-list-result
- name: RunCommandInput
  property_count: 3
  slug: microsoft-azure-virtual-machines-runcommandinput
- name: RunCommandResult
  property_count: 1
  slug: microsoft-azure-virtual-machines-runcommandresult
- name: SpotPlacementScoresBase
  property_count: 1
  slug: microsoft-azure-virtual-machines-spot-placement-scores-base
- name: SpotPlacementScoresInput
  property_count: 4
  slug: microsoft-azure-virtual-machines-spot-placement-scores-input
- name: SpotPlacementScoresResponse
  property_count: 5
  slug: microsoft-azure-virtual-machines-spot-placement-scores-response
- name: SshPublicKeyGenerateKeyPairResult
  property_count: 3
  slug: microsoft-azure-virtual-machines-ssh-public-key-generate-key-pair-result
- name: SshPublicKeyResource
  property_count: 3
  slug: microsoft-azure-virtual-machines-ssh-public-key-resource
- name: SshPublicKeyUpdateResource
  property_count: 2
  slug: microsoft-azure-virtual-machines-ssh-public-key-update-resource
- name: SshPublicKeysGroupListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-ssh-public-keys-group-list-result
- name: StartResourceOperationResponse
  property_count: 4
  slug: microsoft-azure-virtual-machines-start-resource-operation-response
- name: StorageProfile
  property_count: 6
  slug: microsoft-azure-virtual-machines-storage-profile
- name: StorageProfile
  property_count: 3
  slug: microsoft-azure-virtual-machines-storageprofile
- name: SubResource
  property_count: 1
  slug: microsoft-azure-virtual-machines-subresource
- name: ThrottledRequestsInput
  property_count: 8
  slug: microsoft-azure-virtual-machines-throttled-requests-input
- name: UpdateDomainListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-update-domain-list-result
- name: UpdateDomain
  property_count: 2
  slug: microsoft-azure-virtual-machines-update-domain
- name: VirtualMachineAssessPatchesResult
  property_count: 6
  slug: microsoft-azure-virtual-machines-virtual-machine-assess-patches-result
- name: VirtualMachineCaptureResult
  property_count: 5
  slug: microsoft-azure-virtual-machines-virtual-machine-capture-result
- name: VirtualMachineDiagnosticRunCommand
  property_count: 3
  slug: microsoft-azure-virtual-machines-virtual-machine-diagnostic-run-command
- name: VirtualMachineDiagnosticRunCommandsListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtual-machine-diagnostic-run-commands-list-result
- name: VirtualMachineExtensionImage
  property_count: 3
  slug: microsoft-azure-virtual-machines-virtual-machine-extension-image
- name: VirtualMachineExtension
  property_count: 3
  slug: microsoft-azure-virtual-machines-virtual-machine-extension
- name: VirtualMachineExtensionUpdate
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtual-machine-extension-update
- name: VirtualMachineExtensionsListResult
  property_count: 1
  slug: microsoft-azure-virtual-machines-virtual-machine-extensions-list-result
- name: VirtualMachineImageResource
  property_count: 5
  slug: microsoft-azure-virtual-machines-virtual-machine-image-resource
- name: VirtualMachineImage
  property_count: 6
  slug: microsoft-azure-virtual-machines-virtual-machine-image
- name: VirtualMachineInstallPatchesResult
  property_count: 8
  slug: microsoft-azure-virtual-machines-virtual-machine-install-patches-result
- name: VirtualMachineInstanceView
  property_count: 6
  slug: microsoft-azure-virtual-machines-virtual-machine-instance-view
- name: VirtualMachineRunCommand
  property_count: 3
  slug: microsoft-azure-virtual-machines-virtual-machine-run-command
- name: VirtualMachineRunCommandUpdate
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtual-machine-run-command-update
- name: VirtualMachineRunCommandsListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtual-machine-run-commands-list-result
- name: VirtualMachineScaleSetExtensionListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-extension-list-result
- name: VirtualMachineScaleSetExtension
  property_count: 4
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-extension
- name: VirtualMachineScaleSetExtensionUpdate
  property_count: 4
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-extension-update
- name: VirtualMachineScaleSetInstanceView
  property_count: 4
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-instance-view
- name: VirtualMachineScaleSetListOSUpgradeHistory
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-list-osupgrade-history
- name: VirtualMachineScaleSetListSkusResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-list-skus-result
- name: VirtualMachineScaleSet
  property_count: 10
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set
- name: VirtualMachineScaleSetUpdate
  property_count: 7
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-update
- name: VirtualMachineScaleSetVMExtension
  property_count: 5
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-vmextension
- name: VirtualMachineScaleSetVMExtensionUpdate
  property_count: 4
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-vmextension-update
- name: VirtualMachineScaleSetVMExtensionsListResult
  property_count: 1
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-vmextensions-list-result
- name: VirtualMachineScaleSetVMInstanceView
  property_count: 18
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-vminstance-view
- name: VirtualMachineScaleSetVMListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtual-machine-scale-set-vmlist-result
- name: VirtualMachine
  property_count: 9
  slug: microsoft-azure-virtual-machines-virtual-machine
- name: VirtualMachineSizeListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtual-machine-size-list-result
- name: VirtualMachineUpdate
  property_count: 5
  slug: microsoft-azure-virtual-machines-virtual-machine-update
- name: VirtualMachine
  property_count: 9
  slug: microsoft-azure-virtual-machines-virtualmachine
- name: VirtualMachineAssessPatchesResult
  property_count: 6
  slug: microsoft-azure-virtual-machines-virtualmachineassesspatchesresult
- name: VirtualMachineCaptureParameters
  property_count: 3
  slug: microsoft-azure-virtual-machines-virtualmachinecaptureparameters
- name: VirtualMachineCaptureResult
  property_count: 5
  slug: microsoft-azure-virtual-machines-virtualmachinecaptureresult
- name: VirtualMachineIdentity
  property_count: 3
  slug: microsoft-azure-virtual-machines-virtualmachineidentity
- name: VirtualMachineInstallPatchesParameters
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtualmachineinstallpatchesparameters
- name: VirtualMachineInstallPatchesResult
  property_count: 8
  slug: microsoft-azure-virtual-machines-virtualmachineinstallpatchesresult
- name: VirtualMachineInstanceView
  property_count: 6
  slug: microsoft-azure-virtual-machines-virtualmachineinstanceview
- name: VirtualMachineListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-virtualmachinelistresult
- name: VirtualMachineProperties
  property_count: 17
  slug: microsoft-azure-virtual-machines-virtualmachineproperties
- name: VirtualMachineSize
  property_count: 6
  slug: microsoft-azure-virtual-machines-virtualmachinesize
- name: VirtualMachineSizeListResult
  property_count: 1
  slug: microsoft-azure-virtual-machines-virtualmachinesizelistresult
- name: VirtualMachineUpdate
  property_count: 4
  slug: microsoft-azure-virtual-machines-virtualmachineupdate
- name: VmImagesInEdgeZoneListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-vm-images-in-edge-zone-list-result
- name: VMScaleSetLifecycleHookEventListResult
  property_count: 2
  slug: microsoft-azure-virtual-machines-vmscale-set-lifecycle-hook-event-list-result
- name: VMScaleSetLifecycleHookEvent
  property_count: 1
  slug: microsoft-azure-virtual-machines-vmscale-set-lifecycle-hook-event
- name: VMScaleSetLifecycleHookEventUpdate
  property_count: 1
  slug: microsoft-azure-virtual-machines-vmscale-set-lifecycle-hook-event-update
- name: WindowsConfiguration
  property_count: 4
  slug: microsoft-azure-virtual-machines-windowsconfiguration
- name: WindowsPatchSettings
  property_count: 3
  slug: microsoft-azure-virtual-machines-windowspatchsettings
json_structures:
- name: Azure Virtual Machines Structure
  property_count: 0
  slug: microsoft-azure-virtual-machines-structure
jsonld:
- class_count: 120
  name: Microsoft Azure Virtual Machines Context
  property_count: 150
  slug: microsoft-azure-virtual-machines-context
layout: provider
mcp_servers:
- description: Microsoft's first-party Azure MCP Server, configured in mcpServers with command npx and args -y @azure/mcp@latest server start. Its README lists "Azure Compute - Virtual Machine, Virtual Machine Scale
  name: Azure MCP Server
  slug: azure-mcp-server
modified: '2026-05-19'
name: Azure Virtual Machines
nav: Providers
network: true
overview: 'Azure Virtual Machines publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Availability Sets API, Capacity Reservation API, Capacity Reservation Groups API, and 46 more. Tagged areas include Cloud Computing, Compute, Infrastructure-as-a-Service, Infrastructure, and Virtual Machines.


  The Azure Virtual Machines catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Azure Virtual Machines'' developer surface includes CLI, authentication, developer portal, engineering blog, support, documentation, getting-started guide, and 49 more developer resources.'
plans:
- name: Azure Virtual Machines Plans Pricing
  plan_count: 0
  slug: microsoft-azure-virtual-machines-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Azure Virtual Machines Rate Limits
  slug: microsoft-azure-virtual-machines-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Azure Virtual Machines — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: microsoft-azure-virtual-machines-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Azure Virtual Machines API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 15
  slug: microsoft-azure-virtual-machines-rules
scopes:
- name: Azure Virtual Machines Scopes
  scope_count: 1
  slug: microsoft-azure-virtual-machines-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.26
  coverage:
    artifact_dirs: 41
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 84.3
    discoverability: 86.7
    operational_transparency: 73.8
  previous_composite: 66.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-virtual-machines/microsoft-azure-virtual-machines-2026-06-20T185443.png
security:
- kind: authentication
  name: Azure Virtual Machines Authentication
  slug: microsoft-azure-virtual-machines-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Virtual Machines Domain Security
  slug: microsoft-azure-virtual-machines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: power-manage-vm
  slug: microsoft-azure-virtual-machines-power-manage-vm
  url: https://artifacts.apis.io/microsoft-azure-virtual-machines/skills/microsoft-azure-virtual-machines-power-manage-vm.md
- name: provision-vm
  slug: microsoft-azure-virtual-machines-provision-vm
  url: https://artifacts.apis.io/microsoft-azure-virtual-machines/skills/microsoft-azure-virtual-machines-provision-vm.md
slug: microsoft-azure-virtual-machines
tags:
- Cloud Computing
- Compute
- Infrastructure-as-a-Service
- Infrastructure
- Virtual Machines
website: https://azure.microsoft.com/en-us/products/virtual-machines
---
