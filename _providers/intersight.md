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
    auth_clarity: bound
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1557
  human_in_the_loop: 24
  name: Cisco Intersight Agentic Access
  operation_count: 3963
  slug: intersight-agentic-access
  summary_line: 3963 operations · 1557 acting · 24 human-in-the-loop
api_count: 11
apis:
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The access API from Cisco Intersight — 6 operation(s) for access.
  name: Cisco Intersight Access API
  phrasing_intents:
  - id: GetAccessIpAddressList
    intent: List IP address access policies
    question: Which IP address access policies are configured on my servers?
  - id: GetAccessIpAddressByMoid
    intent: Get one IP address access policy
    question: What IP address access policy is configured on a specific server?
  - id: GetAccessPolicyList
    intent: List access policies
    question: What access policies are defined for server IP access?
  - id: CreateAccessPolicy
    intent: Create an access policy
    question: How do I create an access policy that configures IP addresses on a server?
  - id: GetAccessPolicyByMoid
    intent: Get one access policy
    question: What does a particular access policy configure?
  - id: UpdateAccessPolicy
    intent: Replace an access policy
    question: How do I overwrite an existing access policy with a new definition?
  - id: PatchAccessPolicy
    intent: Update an access policy
    question: How do I change just the in-band VLAN on an access policy?
  - id: DeleteAccessPolicy
    intent: Delete an access policy
    question: How do I delete an access policy?
  phrasing_ops: 10
  slug: intersight-access-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The adapter API from Cisco Intersight — 14 operation(s) for adapter.
  name: Cisco Intersight Adapter API
  phrasing_intents:
  - id: GetAdapterConfigPolicyList
    intent: List Ethernet adapter config policies
    question: What Ethernet adapter configuration policies are defined for my servers?
  - id: CreateAdapterConfigPolicy
    intent: Create an Ethernet adapter config policy
    question: How do I create a new Ethernet adapter configuration policy?
  - id: GetAdapterConfigPolicyByMoid
    intent: Get an Ethernet adapter config policy
    question: What settings does a specific Ethernet adapter config policy have?
  - id: UpdateAdapterConfigPolicy
    intent: Replace an Ethernet adapter config policy
    question: How do I overwrite an existing Ethernet adapter config policy?
  - id: PatchAdapterConfigPolicy
    intent: Change settings on an Ethernet adapter config policy
    question: Can I change just the VLAN settings on an Ethernet adapter config policy?
  - id: DeleteAdapterConfigPolicy
    intent: Delete an Ethernet adapter config policy
    question: How do I delete an Ethernet adapter config policy?
  - id: GetAdapterExtEthInterfaceList
    intent: List external Ethernet interfaces
    question: Which external Ethernet interfaces are on my servers?
  - id: GetAdapterExtEthInterfaceByMoid
    intent: Get an external Ethernet interface
    question: What settings does a specific external Ethernet interface have?
  phrasing_ops: 22
  slug: intersight-adapter-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The apiproxy API from Cisco Intersight — 2 operation(s) for apiproxy.
  name: Cisco Intersight Apiproxy API
  phrasing_intents:
  - id: GetApiproxyAllowListList
    intent: List API proxy allow lists
    question: Which IP ranges are on my API proxy allow lists?
  - id: GetApiproxyAllowListByMoid
    intent: Get an API proxy allow list
    question: What IP ranges are in one API proxy allow list?
  phrasing_ops: 2
  slug: intersight-apiproxy-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The appliance API from Cisco Intersight — 104 operation(s) for appliance.
  name: Cisco Intersight Appliance API
  slug: intersight-appliance-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The auditd API from Cisco Intersight — 2 operation(s) for auditd.
  name: Cisco Intersight Auditd API
  phrasing_intents:
  - id: GetAuditdPolicyList
    intent: List auditd policies
    question: Which auditd policies are configured in Intersight?
  - id: CreateAuditdPolicy
    intent: Create an auditd policy
    question: How do I turn on auditd logging for my fabric switches?
  - id: GetAuditdPolicyByMoid
    intent: Get an auditd policy
    question: What log level and admin state does a specific auditd policy have?
  - id: UpdateAuditdPolicy
    intent: Replace an auditd policy
    question: How do I replace an auditd policy's log monitor entirely?
  - id: PatchAuditdPolicy
    intent: Patch an auditd policy
    question: Can I change just the admin state of an auditd policy?
  - id: DeleteAuditdPolicy
    intent: Delete an auditd policy
    question: How do I remove an auditd policy?
  phrasing_ops: 6
  slug: intersight-auditd-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The bios API from Cisco Intersight — 14 operation(s) for bios.
  name: Cisco Intersight Bios API
  phrasing_intents:
  - id: GetBiosBootDeviceList
    intent: List BIOS boot devices
    question: Which boot devices are configured on my servers?
  - id: GetBiosBootDeviceByMoid
    intent: Get a BIOS boot device
    question: What settings does one BIOS boot device have?
  - id: GetBiosBootModeList
    intent: List BIOS boot modes
    question: What BIOS boot modes are available?
  - id: GetBiosBootModeByMoid
    intent: Get a BIOS boot mode
    question: What boot mode is a server actually running?
  - id: UpdateBiosBootMode
    intent: Replace a BIOS boot mode
    question: How do I set the BIOS boot mode on a server?
  - id: PatchBiosBootMode
    intent: Change a BIOS boot mode
    question: Can I change just the BIOS boot mode without resending everything?
  - id: GetBiosPolicyList
    intent: List BIOS policies
    question: Which BIOS policies are configured?
  - id: CreateBiosPolicy
    intent: Create a BIOS policy
    question: How do I create a BIOS policy for a UCS server?
  phrasing_ops: 22
  slug: intersight-bios-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The boot API from Cisco Intersight — 28 operation(s) for boot.
  name: Cisco Intersight Boot API
  phrasing_intents:
  - id: GetBootCddDeviceList
    intent: List CD/DVD boot devices
    question: Which optical drives are set to boot on my servers?
  - id: GetBootCddDeviceByMoid
    intent: Get one CD/DVD boot device
    question: What is the boot order of a specific optical drive?
  - id: UpdateBootCddDevice
    intent: Replace a CD/DVD boot device record
    question: How do I overwrite a CD/DVD device record with a full payload?
  - id: PatchBootCddDevice
    intent: Patch a CD/DVD boot device
    question: Can I change just the boot order of an optical drive without resending the whole record?
  - id: GetBootDeviceBootModeList
    intent: List BIOS boot modes
    question: What BIOS boot modes are configured across my servers?
  - id: GetBootDeviceBootModeByMoid
    intent: Get one BIOS boot mode record
    question: What boot mode is set on a particular server?
  - id: UpdateBootDeviceBootMode
    intent: Replace a BIOS boot mode record
    question: How do I overwrite a boot mode record with a full payload?
  - id: PatchBootDeviceBootMode
    intent: Patch a BIOS boot mode record
    question: Can I change just the boot mode on a server without resending the whole record?
  phrasing_ops: 58
  slug: intersight-boot-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The bulk API from Cisco Intersight — 16 operation(s) for bulk.
  name: Cisco Intersight Bulk API
  phrasing_intents:
  - id: GetBulkExportList
    intent: List bulk export jobs
    question: Which bulk export jobs have I started?
  - id: CreateBulkExport
    intent: Start a bulk export
    question: How do I export a large set of objects in one request?
  - id: GetBulkExportByMoid
    intent: Get a bulk export job
    question: What is the status of one bulk export job?
  - id: UpdateBulkExport
    intent: Start or cancel a bulk export
    question: How do I start a bulk export that is already created?
  - id: PatchBulkExport
    intent: Patch a bulk export job
    question: Can I change a single property of a bulk export job?
  - id: DeleteBulkExport
    intent: Delete a bulk export job
    question: How do I remove a bulk export job I no longer need?
  - id: GetBulkExportedItemList
    intent: List objects exported in bulk
    question: Which objects were included in my bulk exports?
  - id: GetBulkExportedItemByMoid
    intent: Get one exported item
    question: What does a single exported item contain?
  phrasing_ops: 24
  slug: intersight-bulk-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The catalystsdwan API from Cisco Intersight — 16 operation(s) for catalystsdwan.
  name: Cisco Intersight Catalystsdwan API
  phrasing_intents:
  - id: GetCatalystsdwanConfigGroupList
    intent: List Catalyst SD-WAN config groups
    question: Which Catalyst SD-WAN config groups exist?
  - id: GetCatalystsdwanConfigGroupByMoid
    intent: Get a Catalyst SD-WAN config group
    question: What is configured in a specific Catalyst SD-WAN config group?
  - id: GetCatalystsdwanInterfaceList
    intent: List Catalyst SD-WAN interfaces
    question: Which interfaces are configured on Catalyst SD-WAN devices?
  - id: GetCatalystsdwanInterfaceByMoid
    intent: Get a Catalyst SD-WAN interface
    question: What is configured on a specific Catalyst SD-WAN interface?
  - id: GetCatalystsdwanPhysicalPortList
    intent: List Catalyst SD-WAN physical ports
    question: Which physical ports are configured on Catalyst SD-WAN devices?
  - id: GetCatalystsdwanPhysicalPortByMoid
    intent: Get a Catalyst SD-WAN physical port
    question: What is configured on a specific Catalyst SD-WAN physical port?
  - id: GetCatalystsdwanPolicyGroupList
    intent: List Catalyst SD-WAN policy groups
    question: Which policy groups are configured in Catalyst SD-WAN?
  - id: GetCatalystsdwanPolicyGroupByMoid
    intent: Get a Catalyst SD-WAN policy group
    question: What is configured in a specific Catalyst SD-WAN policy group?
  phrasing_ops: 16
  slug: intersight-catalystsdwan-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The chassis API from Cisco Intersight — 14 operation(s) for chassis.
  name: Cisco Intersight Chassis API
  phrasing_intents:
  - id: GetChassisConfigChangeDetailList
    intent: List chassis configuration change details
    question: What configuration changes have been made to my chassis?
  - id: GetChassisConfigChangeDetailByMoid
    intent: Get one chassis config change detail
    question: What changes were recorded for a specific chassis config change?
  - id: GetChassisConfigImportList
    intent: List chassis config import jobs
    question: Which chassis configuration import jobs have run?
  - id: CreateChassisConfigImport
    intent: Import a chassis configuration
    question: How do I import a chassis configuration from a file?
  - id: GetChassisConfigImportByMoid
    intent: Get one chassis config import job
    question: What is the status of a specific chassis config import job?
  - id: GetChassisConfigResultList
    intent: List chassis config result jobs
    question: Which chassis configuration result jobs have completed?
  - id: GetChassisConfigResultByMoid
    intent: Get one chassis config result job
    question: What was the outcome of a specific chassis config result job?
  - id: GetChassisConfigResultEntryList
    intent: List chassis config result entries
    question: What individual entries make up a chassis config result?
  phrasing_ops: 23
  slug: intersight-chassis-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The cli API from Cisco Intersight — 2 operation(s) for cli.
  name: Cisco Intersight Cli API
  phrasing_intents:
  - id: GetCliCliPolicyList
    intent: List CLI policies
    question: Which CLI policies are configured for my account?
  - id: CreateCliCliPolicy
    intent: Create a CLI policy
    question: How do I create a CLI policy to control access to my devices?
  - id: GetCliCliPolicyByMoid
    intent: Get a CLI policy
    question: What are the settings of one CLI policy?
  - id: UpdateCliCliPolicy
    intent: Replace a CLI policy
    question: How do I replace a CLI policy's definition entirely?
  - id: PatchCliCliPolicy
    intent: Patch a CLI policy
    question: Can I turn on FI and Unified Edge eCMC CLI launch in an existing policy?
  - id: DeleteCliCliPolicy
    intent: Delete a CLI policy
    question: How do I delete a CLI policy I no longer use?
  phrasing_ops: 6
  slug: intersight-cli-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The cloud API from Cisco Intersight — 7 operation(s) for cloud.
  name: Cisco Intersight Cloud API
  phrasing_intents:
  - id: CreateCloudCollectInventory
    intent: Collect inventory for a Terraform cloud target
    question: How do I collect inventory for a Terraform cloud target?
  - id: GetCloudTfcAgentpoolList
    intent: List Terraform cloud agent pools
    question: Which Terraform cloud agent pools exist?
  - id: GetCloudTfcAgentpoolByMoid
    intent: Get a Terraform cloud agent pool
    question: What is the configuration of one Terraform cloud agent pool?
  - id: GetCloudTfcOrganizationList
    intent: List Terraform cloud organizations
    question: Which Terraform cloud organizations are configured?
  - id: GetCloudTfcOrganizationByMoid
    intent: Get a Terraform cloud organization
    question: What is the configuration of one Terraform cloud organization?
  - id: GetCloudTfcWorkspaceList
    intent: List Terraform cloud workspaces
    question: Which Terraform cloud workspaces exist?
  - id: GetCloudTfcWorkspaceByMoid
    intent: Get a Terraform cloud workspace
    question: What is the configuration of one Terraform cloud workspace?
  phrasing_ops: 7
  slug: intersight-cloud-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The comm API from Cisco Intersight — 4 operation(s) for comm.
  name: Cisco Intersight Comm API
  phrasing_intents:
  - id: GetCommHttpProxyPolicyList
    intent: List HTTP proxy policies
    question: Which HTTP proxy policies are configured for HyperFlex clusters?
  - id: CreateCommHttpProxyPolicy
    intent: Create an HTTP proxy policy
    question: How do I set up a new HTTP proxy policy for my HyperFlex clusters?
  - id: GetCommHttpProxyPolicyByMoid
    intent: Get an HTTP proxy policy
    question: What settings does a specific proxy policy have?
  - id: UpdateCommHttpProxyPolicy
    intent: Replace an HTTP proxy policy
    question: Can I overwrite an HTTP proxy policy by submitting all its fields again?
  - id: PatchCommHttpProxyPolicy
    intent: Partially update an HTTP proxy policy
    question: Can I change just the cluster profiles on an HTTP proxy policy?
  - id: DeleteCommHttpProxyPolicy
    intent: Delete an HTTP proxy policy
    question: How do I remove a proxy policy?
  - id: CreateCommTagDefinition
    intent: Create a tag definition
    question: How do I create a tag that can be used to label HyperFlex clusters?
  - id: GetCommTagDefinitionList
    intent: List tag definitions
    question: What tag definitions exist for tagging resources?
  phrasing_ops: 12
  slug: intersight-comm-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The compute API from Cisco Intersight — 36 operation(s) for compute.
  name: Cisco Intersight Compute API
  phrasing_intents:
  - id: GetComputeBladeList
    intent: List blade servers
    question: Which blade servers are in my chassis?
  - id: GetComputeBladeByMoid
    intent: Get a blade server
    question: What slot and chassis is a particular blade in?
  - id: UpdateComputeBlade
    intent: Replace a blade server's configuration
    question: How do I fully replace a blade server's configuration with a POST?
  - id: PatchComputeBlade
    intent: Patch a blade server's configuration
    question: Can I change just a blade's slot number without a full replace?
  - id: GetComputeBladeIdentityList
    intent: List blade identities
    question: Which blade identities are recorded in Intersight?
  - id: GetComputeBladeIdentityByMoid
    intent: Get a blade server's chassis and slot location
    question: Which chassis and slot does a particular blade server occupy?
  - id: UpdateComputeBladeIdentity
    intent: Update a blade server's chassis and slot location
    question: Can I record a blade server's actual chassis and slot location?
  - id: PatchComputeBladeIdentity
    intent: Patch a blade server's chassis and slot location
    question: Can I patch a blade's chassis and slot location without replacing everything?
  phrasing_ops: 66
  slug: intersight-compute-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The cond API from Cisco Intersight — 25 operation(s) for cond.
  name: Cisco Intersight Cond API
  phrasing_intents:
  - id: GetCondAlarmList
    intent: List alarms across the environment
    question: Which alarms are raised across all managed systems right now?
  - id: GetCondAlarmByMoid
    intent: Get one alarm by its Moid
    question: What severity and description does a specific alarm have?
  - id: UpdateCondAlarm
    intent: Acknowledge or suppress an alarm
    question: How do I acknowledge an alarm so it stops showing?
  - id: PatchCondAlarm
    intent: Change an alarm's severity or description
    question: Can I change the severity of an existing alarm?
  - id: GetCondAlarmAggregationList
    intent: List alarm aggregations
    question: How many alarms are grouped together in each aggregation?
  - id: GetCondAlarmAggregationByMoid
    intent: Get one alarm aggregation by its Moid
    question: What alarms are included in a specific aggregation?
  - id: GetCondAlarmClassificationList
    intent: List alarm classifications
    question: What alarm classifications exist in the environment?
  - id: GetCondAlarmClassificationByMoid
    intent: Get one alarm classification by its Moid
    question: What does a specific alarm classification define?
  phrasing_ops: 45
  slug: intersight-cond-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The connectorpack API from Cisco Intersight — 4 operation(s) for connectorpack.
  name: Cisco Intersight Connectorpack API
  phrasing_intents:
  - id: GetConnectorpackConnectorPackUpgradeList
    intent: List connector pack upgrade jobs
    question: Which connector pack upgrade jobs have been run on UCS Director?
  - id: CreateConnectorpackConnectorPackUpgrade
    intent: Install or push connector packs to UCS Director
    question: How do I install a connector pack on UCS Director from Intersight?
  - id: GetConnectorpackConnectorPackUpgradeByMoid
    intent: Get a connector pack upgrade job
    question: What status is a specific connector pack upgrade job in?
  - id: DeleteConnectorpackConnectorPackUpgrade
    intent: Delete a connector pack upgrade job
    question: How do I remove a connector pack upgrade job I no longer need?
  - id: GetConnectorpackUpgradeImpactList
    intent: List upgrade impact assessments
    question: What impact would upgrading a connector pack have on my environment?
  - id: GetConnectorpackUpgradeImpactByMoid
    intent: Get an upgrade impact assessment
    question: What does a particular upgrade impact assessment say about my environment?
  phrasing_ops: 6
  slug: intersight-connectorpack-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The console API from Cisco Intersight — 2 operation(s) for console.
  name: Cisco Intersight Console API
  phrasing_intents:
  - id: GetConsoleConsoleConfigList
    intent: List console configurations
    question: What console configurations are available for my fabric?
  - id: GetConsoleConsoleConfigByMoid
    intent: Get a console configuration
    question: How do I read one console configuration by its Moid?
  phrasing_ops: 2
  slug: intersight-console-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The convergedinfra API from Cisco Intersight — 12 operation(s) for convergedinfra.
  name: Cisco Intersight Convergedinfra API
  phrasing_intents:
  - id: GetConvergedinfraAdapterComplianceDetailsList
    intent: List adapter compliance details
    question: Which converged infrastructure adapters are compliant with the latest policy?
  - id: GetConvergedinfraAdapterComplianceDetailsByMoid
    intent: Get an adapter compliance detail
    question: What is the compliance status of one converged infra adapter?
  - id: GetConvergedinfraPodList
    intent: List converged infra pods
    question: Which converged infra pods are deployed in my environment?
  - id: GetConvergedinfraPodByMoid
    intent: Get a converged infra pod
    question: What is the compliance status of one converged infra pod?
  - id: UpdateConvergedinfraPod
    intent: Replace a converged infra pod
    question: How do I replace a converged infra pod with a new deployment type?
  - id: PatchConvergedinfraPod
    intent: Patch a converged infra pod
    question: Can I change just the interoperability status of a converged infra pod?
  - id: GetConvergedinfraPodComplianceInfoList
    intent: List converged infra pod compliance info
    question: Which converged infra pods are compliant with the latest policy?
  - id: GetConvergedinfraPodComplianceInfoByMoid
    intent: Get converged pod compliance info
    question: Can I see the compliance result for one converged pod?
  phrasing_ops: 14
  slug: intersight-convergedinfra-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The coremanagement API from Cisco Intersight — 4 operation(s) for coremanagement.
  name: Cisco Intersight Coremanagement API
  phrasing_intents:
  - id: GetCoremanagementCoreFileList
    intent: List core files from the coremanagement endpoint
    question: Which core files have been uploaded to Intersight through the coremanagement endpoint?
  - id: GetCoremanagementCoreFileByMoid
    intent: Get one core file by Moid
    question: What device and file size does a specific core file record describe?
  - id: DeleteCoremanagementCoreFile
    intent: Delete a core file record
    question: How do I remove a core file record from coremanagement?
  - id: UpdateCoremanagementCoreFile
    intent: Replace a core file record
    question: How do I overwrite a core file record in coremanagement?
  - id: PatchCoremanagementCoreFile
    intent: Patch a core file record
    question: Can I change just the status of a core file record without resending it?
  - id: GetCoremanagementDownloadList
    intent: List core file downloads
    question: Which core file downloads have been recorded?
  - id: GetCoremanagementDownloadByMoid
    intent: Get a core management download
    question: Where can I download a core management file?
  phrasing_ops: 7
  slug: intersight-coremanagement-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The crd API from Cisco Intersight — 2 operation(s) for crd.
  name: Cisco Intersight Crd API
  phrasing_intents:
  - id: GetCrdCustomResourceList
    intent: List Kubernetes custom resources
    question: Which Kubernetes custom resources have been deployed in Intersight?
  - id: CreateCrdCustomResource
    intent: Create a Kubernetes custom resource
    question: How do I deploy a new Kubernetes custom resource for a cloud DC?
  - id: GetCrdCustomResourceByMoid
    intent: Get a Kubernetes custom resource
    question: What image and port does a specific custom resource use?
  - id: UpdateCrdCustomResource
    intent: Replace a Kubernetes custom resource
    question: How do I replace a custom resource's image or port in one full update?
  - id: PatchCrdCustomResource
    intent: Patch a Kubernetes custom resource
    question: Can I change just the image of a custom resource without resending everything?
  - id: DeleteCrdCustomResource
    intent: Delete a Kubernetes custom resource
    question: How do I delete a Kubernetes custom resource I no longer need?
  phrasing_ops: 6
  slug: intersight-crd-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The deviceconnector API from Cisco Intersight — 2 operation(s) for deviceconnector.
  name: Cisco Intersight Deviceconnector API
  phrasing_intents:
  - id: CreateDeviceconnectorPolicy
    intent: Create a device connector policy
    question: How do I create a policy that locks out configuration changes on endpoints?
  - id: GetDeviceconnectorPolicyList
    intent: List device connector policies
    question: Which device connector policies are configured for my endpoints?
  - id: GetDeviceconnectorPolicyByMoid
    intent: Get a device connector policy
    question: What lockout and profile settings does a specific device connector policy have?
  - id: UpdateDeviceconnectorPolicy
    intent: Replace a device connector policy
    question: How do I overwrite a device connector policy's settings?
  - id: PatchDeviceconnectorPolicy
    intent: Patch a device connector policy
    question: Can I change just the lockout setting on a device connector policy?
  - id: DeleteDeviceconnectorPolicy
    intent: Delete a device connector policy
    question: How do I delete a device connector policy?
  phrasing_ops: 6
  slug: intersight-deviceconnector-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The dnac API from Cisco Intersight — 20 operation(s) for dnac.
  name: Cisco Intersight Dnac API
  phrasing_intents:
  - id: GetDnacDeviceList
    intent: List devices managed by DNA Center
    question: Which devices are registered in DNA Center?
  - id: GetDnacDeviceByMoid
    intent: Get one device by DNA Center Moid
    question: How do I look up a single device by its DNA Center Moid?
  - id: GetDnacDeviceInterfaceList
    intent: List interfaces on devices
    question: What interfaces are configured on my devices?
  - id: GetDnacDeviceInterfaceByMoid
    intent: Get one device interface by Moid
    question: How do I read a single interface on a device?
  - id: GetDnacExternalBorderNodeList
    intent: List external border nodes
    question: Which external border nodes are configured?
  - id: GetDnacExternalBorderNodeByMoid
    intent: Get one external border node by Moid
    question: How do I look up a single external border node?
  - id: GetDnacExternalBorderNodeInterfaceList
    intent: List interfaces on external border nodes
    question: What interfaces are on my external border nodes?
  - id: GetDnacExternalBorderNodeInterfaceByMoid
    intent: Get one external border node interface by Moid
    question: How do I read a single interface on an external border node?
  phrasing_ops: 20
  slug: intersight-dnac-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The energy API from Cisco Intersight — 2 operation(s) for energy.
  name: Cisco Intersight Energy API
  phrasing_intents:
  - id: CreateEnergyDailyMetrics
    intent: Create daily energy metrics
    question: How do I record daily energy usage for a device?
  - id: CreateEnergyMetrics
    intent: Record energy metrics for devices
    question: How do I report energy consumption for my devices through Intersight?
  phrasing_ops: 2
  slug: intersight-energy-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ether API from Cisco Intersight — 12 operation(s) for ether.
  name: Cisco Intersight Ether API
  slug: intersight-ether-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The externalsite API from Cisco Intersight — 2 operation(s) for externalsite.
  name: Cisco Intersight Externalsite API
  phrasing_intents:
  - id: CreateExternalsiteAuthorization
    intent: Add external site authorization credentials
    question: How do I store a username and password for downloading images from Cisco?
  - id: GetExternalsiteAuthorizationList
    intent: List external site authorization credentials
    question: Which external site credentials are configured for downloading images?
  - id: UpdateExternalsiteAuthorization
    intent: Replace an external site authorization credential
    question: How do I overwrite an external site authorization record entirely?
  - id: PatchExternalsiteAuthorization
    intent: Change one field of an external site authorization
    question: Can I change just the password on an external site authorization?
  - id: GetExternalsiteAuthorizationByMoid
    intent: Get an external site authorization credential
    question: What username and repository type does a specific external site authorization use?
  phrasing_ops: 5
  slug: intersight-externalsite-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fabric API from Cisco Intersight — 111 operation(s) for fabric.
  name: Cisco Intersight Fabric API
  slug: intersight-fabric-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fault API from Cisco Intersight — 2 operation(s) for fault.
  name: Cisco Intersight Fault API
  phrasing_intents:
  - id: GetFaultInstanceList
    intent: List hardware faults
    question: Which hardware faults are showing on my servers right now?
  - id: GetFaultInstanceByMoid
    intent: Get a hardware fault
    question: What does a specific hardware fault say about the affected server?
  - id: UpdateFaultInstance
    intent: Replace a hardware fault record
    question: How do I overwrite a hardware fault record with a full payload?
  - id: PatchFaultInstance
    intent: Acknowledge or change a hardware fault
    question: Can I acknowledge a hardware fault without resending its whole record?
  phrasing_ops: 4
  slug: intersight-fault-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fc API from Cisco Intersight — 6 operation(s) for fc.
  name: Cisco Intersight Fc API
  phrasing_intents:
  - id: GetFcNeighborList
    intent: List Fibre Channel neighbors
    question: Which Fibre Channel ports are connected to my switches?
  - id: GetFcNeighborByMoid
    intent: Get a Fibre Channel neighbor
    question: What is the admin state of a specific Fibre Channel neighbor?
  - id: GetFcPhysicalPortList
    intent: List fibre channel physical ports
    question: Which fibre channel ports are attached to my fabric?
  - id: GetFcPhysicalPortByMoid
    intent: Get a Fibre Channel physical port
    question: What is the admin and operational speed of one Fibre Channel port?
  - id: UpdateFcPhysicalPort
    intent: Replace a Fibre Channel physical port
    question: How do I change the admin state of a Fibre Channel port?
  - id: PatchFcPhysicalPort
    intent: Patch a Fibre Channel physical port
    question: Can I change just the admin speed of a Fibre Channel port without resending the whole object?
  - id: GetFcPortChannelList
    intent: List fibre channel port channels
    question: What port channel instances exist on my fabric?
  - id: GetFcPortChannelByMoid
    intent: Get a fibre channel port channel
    question: How do I read a single port channel by its MO ID?
  phrasing_ops: 8
  slug: intersight-fc-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fcpool API from Cisco Intersight — 12 operation(s) for fcpool.
  name: Cisco Intersight Fcpool API
  phrasing_intents:
  - id: GetFcpoolFcBlockList
    intent: List WWN block allocations
    question: Which WWN blocks are allocated to my Fibre Channel pools?
  - id: GetFcpoolFcBlockByMoid
    intent: Get a Fibre Channel block allocation
    question: What pool and block range does a specific WWN block belong to?
  - id: GetFcpoolLeaseList
    intent: List Fibre Channel pool leases
    question: Which WWN blocks are currently leased out of my Fibre Channel pools?
  - id: GetFcpoolLeaseByMoid
    intent: Get a Fibre Channel lease
    question: Which WWN block is a particular Fibre Channel lease assigned to?
  - id: DeleteFcpoolLease
    intent: Release a Fibre Channel lease
    question: How do I free up a WWN block I no longer need from a Fibre Channel pool?
  - id: GetFcpoolPoolList
    intent: List Fibre Channel pools
    question: What WWN pools are configured for Fibre Channel zoning?
  - id: CreateFcpoolPool
    intent: Create a Fibre Channel pool
    question: How do I create a new WWN pool for Fibre Channel zoning?
  - id: GetFcpoolPoolByMoid
    intent: Get a Fibre Channel pool
    question: What WWN blocks are in a particular Fibre Channel pool?
  phrasing_ops: 21
  slug: intersight-fcpool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The firmware API from Cisco Intersight — 64 operation(s) for firmware.
  name: Cisco Intersight Firmware API
  phrasing_intents:
  - id: GetFirmwareBiosDescriptorList
    intent: List BIOS firmware descriptors
    question: Which BIOS firmware descriptors are available for firmware upgrades?
  - id: GetFirmwareBiosDescriptorByMoid
    intent: Get a BIOS firmware descriptor
    question: What version and manufacturer does a specific BIOS descriptor describe?
  - id: GetFirmwareBoardControllerDescriptorList
    intent: List board controller firmware descriptors
    question: Which board controller firmware descriptors exist?
  - id: GetFirmwareBoardControllerDescriptorByMoid
    intent: Get a board controller firmware descriptor
    question: What firmware descriptor applies to a board controller?
  - id: GetFirmwareChassisUpgradeList
    intent: List chassis firmware upgrade jobs
    question: Which chassis firmware upgrade jobs have been run?
  - id: CreateFirmwareChassisUpgrade
    intent: Start a chassis firmware upgrade
    question: How do I upgrade the firmware on a chassis?
  - id: GetFirmwareChassisUpgradeByMoid
    intent: Get a chassis firmware upgrade job
    question: What is the status of a chassis firmware upgrade job?
  - id: DeleteFirmwareChassisUpgrade
    intent: Cancel a chassis firmware upgrade job
    question: How do I cancel a chassis firmware upgrade that is in progress?
  phrasing_ops: 99
  slug: intersight-firmware-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fmc API from Cisco Intersight — 8 operation(s) for fmc.
  name: Cisco Intersight Fmc API
  phrasing_intents:
  - id: GetFmcDeviceList
    intent: List FMC devices
    question: Which Firepower Management Center devices are registered in Intersight?
  - id: GetFmcDeviceByMoid
    intent: Get one FMC device
    question: What model and status does a specific FMC device have?
  - id: GetFmcDeviceHaPairList
    intent: List FMC high availability pairs
    question: Which FMC devices are paired for high availability?
  - id: GetFmcDeviceHaPairByMoid
    intent: Get one FMC high availability pair
    question: What are the details of a specific FMC high availability pair?
  - id: GetFmcDomainList
    intent: List FMC domains
    question: Which domains are configured in Firepower Management Center?
  - id: GetFmcDomainByMoid
    intent: Get one FMC domain
    question: What are the details of a specific FMC domain?
  - id: GetFmcPhysicalInterfaceList
    intent: List FMC physical interfaces
    question: Which physical interfaces are configured on FMC devices?
  - id: GetFmcPhysicalInterfaceByMoid
    intent: Get one FMC physical interface
    question: What is the status of a specific FMC physical interface?
  phrasing_ops: 8
  slug: intersight-fmc-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The forecast API from Cisco Intersight — 6 operation(s) for forecast.
  name: Cisco Intersight Forecast API
  phrasing_intents:
  - id: GetForecastCatalogList
    intent: List forecast catalogs
    question: What forecast catalogs are available for capacity planning?
  - id: GetForecastCatalogByMoid
    intent: Get a forecast catalog
    question: How do I read one forecast catalog by its MOID?
  - id: GetForecastDefinitionList
    intent: List forecast definitions
    question: Which forecast definitions exist for a metric?
  - id: GetForecastDefinitionByMoid
    intent: Get a forecast definition
    question: How do I read one forecast definition by its MOID?
  - id: GetForecastInstanceList
    intent: List forecast instances
    question: What forecast instances have been computed for my devices?
  - id: GetForecastInstanceByMoid
    intent: Get a forecast instance
    question: How do I read one forecast instance by its MOID?
  - id: UpdateForecastInstance
    intent: Replace a forecast instance
    question: How do I fully replace a forecast instance's model and data interval?
  - id: PatchForecastInstance
    intent: Update a HyperFlex forecast instance
    question: Can I change the data interval used in a HyperFlex forecast instance?
  phrasing_ops: 8
  slug: intersight-forecast-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The graphics API from Cisco Intersight — 4 operation(s) for graphics.
  name: Cisco Intersight Graphics API
  phrasing_intents:
  - id: GetGraphicsCardList
    intent: List graphics cards
    question: Which graphics cards are installed in my servers?
  - id: GetGraphicsCardByMoid
    intent: Get a graphics card
    question: What is the firmware version of one graphics card?
  - id: UpdateGraphicsCard
    intent: Update a graphics card resource
    question: How do I change the firmware version or PCI address of a graphics card?
  - id: PatchGraphicsCard
    intent: Patch a graphics card resource
    question: Can I change a graphics card's mode or operating state with a partial update?
  - id: GetGraphicsControllerList
    intent: List graphics controllers
    question: Which graphics controllers are attached to my graphics cards?
  - id: GetGraphicsControllerByMoid
    intent: Get a graphics controller
    question: What PCI address does a graphics controller report?
  - id: UpdateGraphicsController
    intent: Update a graphics controller
    question: How do I update the PCI slot of a graphics controller?
  - id: PatchGraphicsController
    intent: Patch a graphics controller
    question: Can I change a graphics controller's PCI slot without resending the whole resource?
  phrasing_ops: 8
  slug: intersight-graphics-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The hci API from Cisco Intersight — 46 operation(s) for hci.
  name: Cisco Intersight Hci API
  phrasing_intents:
  - id: GetHciAhvVmList
    intent: List AHV VMs in HCI clusters
    question: Which AHV virtual machines are running in my HCI clusters?
  - id: GetHciAhvVmByMoid
    intent: Get one AHV VM by MOID
    question: What are the details of a specific AHV VM?
  - id: UpdateHciAhvVm
    intent: Replace an AHV VM's configuration
    question: How do I overwrite all the settings of an AHV VM at once?
  - id: PatchHciAhvVm
    intent: Patch an AHV VM's settings
    question: Can I change just one setting on an AHV VM without resending the rest?
  - id: GetHciAhvVmDiskList
    intent: List disks of AHV VMs
    question: Which disks are attached to my AHV VMs?
  - id: GetHciAhvVmDiskByMoid
    intent: Get an AHV VM disk
    question: How do I view one AHV virtual machine disk?
  - id: GetHciAhvVmGpuList
    intent: List GPUs attached to AHV VMs
    question: Which AHV VMs have GPUs attached?
  - id: GetHciAhvVmGpuByMoid
    intent: Get an AHV VM GPU
    question: How can I read an AHV virtual machine's GPU?
  phrasing_ops: 56
  slug: intersight-hci-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The hcl API from Cisco Intersight — 20 operation(s) for hcl.
  name: Cisco Intersight Hcl API
  phrasing_intents:
  - id: CreateHclCompatibilityStatus
    intent: Record a hardware compatibility check result
    question: How do I log that a firmware version is compatible with a server model?
  - id: GetHclDataImportLogList
    intent: List hardware catalog data import logs
    question: Which hardware catalog data import jobs have run?
  - id: GetHclDataImportLogByMoid
    intent: Get one hardware catalog data import log
    question: What happened in a specific hardware catalog import job?
  - id: GetHclDriverImageList
    intent: List driver images for hardware compatibility
    question: Which driver images are available for a server model?
  - id: GetHclDriverImageByMoid
    intent: Get one driver image
    question: What are the details of a specific driver image?
  - id: GetHclExemptedCatalogList
    intent: List hardware catalog exemption records
    question: Which hardware catalogs are exempted from compatibility checks?
  - id: GetHclExemptedCatalogByMoid
    intent: Get one hardware catalog exemption record
    question: What does a specific hardware catalog exemption record say?
  - id: GetHclHwCatalogInfoList
    intent: List hardware catalog information
    question: What hardware catalog information is available?
  phrasing_ops: 20
  slug: intersight-hcl-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The hyperflex API from Cisco Intersight — 136 operation(s) for hyperflex.
  name: Cisco Intersight Hyperflex API
  slug: intersight-hyperflex-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The iaas API from Cisco Intersight — 22 operation(s) for iaas.
  name: Cisco Intersight Iaas API
  phrasing_intents:
  - id: GetIaasConnectorPackList
    intent: List connector packs for UCS Director
    question: Which connector packs are installed for my UCS Director appliances?
  - id: GetIaasConnectorPackByMoid
    intent: Get one connector pack
    question: What version and status does a specific connector pack have?
  - id: GetIaasCustomTaskInfoList
    intent: List custom task definitions
    question: What custom tasks are defined for my UCS Director?
  - id: GetIaasCustomTaskInfoByMoid
    intent: Get one custom task definition
    question: What does a specific custom task definition contain?
  - id: GetIaasDeviceStatusList
    intent: List device status for UCS Director
    question: What is the status of the devices managed by my UCS Director?
  - id: GetIaasDeviceStatusByMoid
    intent: Get one device status record
    question: What is the current status of a specific device in UCS Director?
  - id: GetIaasDiagnosticMessagesList
    intent: List diagnostic messages for UCS Director
    question: What diagnostic messages have been logged for my UCS Director?
  - id: GetIaasDiagnosticMessagesByMoid
    intent: Get one diagnostic message
    question: What does a specific diagnostic message say?
  phrasing_ops: 24
  slug: intersight-iaas-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The inventory API from Cisco Intersight — 9 operation(s) for inventory.
  name: Cisco Intersight Inventory API
  phrasing_intents:
  - id: GetInventoryDeviceInfoList
    intent: List inventory device info records
    question: How do I list all the device information records in my inventory?
  - id: GetInventoryDeviceInfoByMoid
    intent: Get one device info record
    question: How do I read a single device info record by its MOID?
  - id: GetInventoryDnMoBindingList
    intent: List Distinguished Name to MOID bindings
    question: Which MOIDs are bound to which Distinguished Names in my inventory?
  - id: GetInventoryDnMoBindingByMoid
    intent: Get one DN-MOID binding
    question: How do I read a single DN-MOID binding by its MOID?
  - id: GetInventoryGenericInventoryList
    intent: List generic inventory records
    question: How do I list all generic inventory records?
  - id: GetInventoryGenericInventoryByMoid
    intent: Get one generic inventory record
    question: How do I read a single generic inventory record by its MOID?
  - id: UpdateInventoryGenericInventory
    intent: Replace a generic inventory record
    question: How do I overwrite a generic inventory record's key and value?
  - id: PatchInventoryGenericInventory
    intent: Update fields of a generic inventory record
    question: How do I change just the value of a generic inventory record?
  phrasing_ops: 13
  slug: intersight-inventory-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ipmioverlan API from Cisco Intersight — 4 operation(s) for ipmioverlan.
  name: Cisco Intersight Ipmioverlan API
  phrasing_intents:
  - id: CreateIpmioverlanPolicy
    intent: Create an IPMI over LAN policy
    question: How do I enable IPMI over LAN on a server?
  - id: GetIpmioverlanPolicyList
    intent: List IPMI over LAN policies
    question: Which IPMI over LAN policies are configured on my servers?
  - id: GetIpmioverlanPolicyByMoid
    intent: Get one IPMI over LAN policy
    question: What privilege level does a specific IPMI over LAN policy use?
  - id: UpdateIpmioverlanPolicy
    intent: Replace an IPMI over LAN policy
    question: How do I overwrite an existing IPMI over LAN policy?
  - id: PatchIpmioverlanPolicy
    intent: Patch an IPMI over LAN policy
    question: Can I change just the privilege level of an IPMI over LAN policy?
  - id: DeleteIpmioverlanPolicy
    intent: Delete an IPMI over LAN policy
    question: How do I remove an IPMI over LAN policy?
  - id: GetIpmioverlanPolicyInventoryList
    intent: List IPMI over LAN policy inventories
    question: Which servers have IPMI over LAN policies applied?
  - id: GetIpmioverlanPolicyInventoryByMoid
    intent: Get an IPMI over LAN policy inventory
    question: Where is the IPMI over LAN policy configuration stored for a server?
  phrasing_ops: 8
  slug: intersight-ipmioverlan-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The iqnpool API from Cisco Intersight — 12 operation(s) for iqnpool.
  name: Cisco Intersight Iqnpool API
  phrasing_intents:
  - id: GetIqnpoolBlockList
    intent: List IQN pool blocks
    question: Which IQN blocks are available in my IQN pools?
  - id: GetIqnpoolBlockByMoid
    intent: Get an IQN pool block
    question: What prefix and suffix does a specific IQN pool block have?
  - id: GetIqnpoolLeaseList
    intent: List IQN pool leases
    question: Which IQN addresses have been leased out of my IQN pools?
  - id: GetIqnpoolLeaseByMoid
    intent: Get an IQN pool lease
    question: Which IQN address is a particular lease assigned to?
  - id: DeleteIqnpoolLease
    intent: Release an IQN lease
    question: How do I free up an IQN address I no longer need?
  - id: GetIqnpoolPoolList
    intent: List IQN pools
    question: What IQN pools are configured in Intersight?
  - id: CreateIqnpoolPool
    intent: Create an IQN pool
    question: How do I create a new IQN pool for my servers?
  - id: GetIqnpoolPoolByMoid
    intent: Get an IQN pool
    question: What prefix and suffix blocks does a specific IQN pool have?
  phrasing_ops: 19
  slug: intersight-iqnpool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The iwotenant API from Cisco Intersight — 8 operation(s) for iwotenant.
  name: Cisco Intersight Iwotenant API
  phrasing_intents:
  - id: GetIwotenantMaintenanceNotificationList
    intent: List maintenance notifications
    question: What maintenance notifications are scheduled for my tenant?
  - id: GetIwotenantMaintenanceNotificationByMoid
    intent: Get a maintenance notification
    question: What does a specific maintenance notification say?
  - id: GetIwotenantMigrateList
    intent: List data migration jobs
    question: Which data migration jobs have been run for my tenant?
  - id: CreateIwotenantMigrate
    intent: Start a data migration job
    question: How do I start a data migration job for my tenant?
  - id: GetIwotenantMigrateByMoid
    intent: Get a data migration job
    question: What is the status of a specific data migration job?
  - id: UpdateIwotenantMigrate
    intent: Update a data migration job
    question: Can I change the URL on an existing data migration job?
  - id: PatchIwotenantMigrate
    intent: Patch a data migration job
    question: Can I patch a data migration job with a JSON patch?
  - id: GetIwotenantTenantCustomizationList
    intent: List tenant customizations
    question: What tenant customizations are configured for my tenant?
  phrasing_ops: 15
  slug: intersight-iwotenant-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The kvm API from Cisco Intersight — 10 operation(s) for kvm.
  name: Cisco Intersight Kvm API
  phrasing_intents:
  - id: GetKvmPolicyList
    intent: List KVM policies
    question: Which KVM policies are configured for my servers?
  - id: CreateKvmPolicy
    intent: Create a KVM policy
    question: How do I enable video encryption for KVM sessions?
  - id: GetKvmPolicyByMoid
    intent: Get a KVM policy
    question: What settings does one KVM policy have?
  - id: UpdateKvmPolicy
    intent: Replace a KVM policy
    question: How do I change the maximum number of KVM sessions allowed?
  - id: PatchKvmPolicy
    intent: Partially update a KVM policy
    question: Can I change just the remote port of a KVM policy?
  - id: DeleteKvmPolicy
    intent: Delete a KVM policy
    question: How do I remove a KVM policy?
  - id: GetKvmPolicyInventoryList
    intent: List KVM policy inventories
    question: Which servers have KVM policies applied?
  - id: GetKvmPolicyInventoryByMoid
    intent: Get a KVM policy inventory
    question: What does one KVM policy inventory record show?
  phrasing_ops: 22
  slug: intersight-kvm-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ls API from Cisco Intersight — 2 operation(s) for ls.
  name: Cisco Intersight Ls API
  phrasing_intents:
  - id: GetLsServiceProfileList
    intent: List service profiles
    question: Which service profiles are configured in my Intersight environment?
  - id: GetLsServiceProfileByMoid
    intent: Get a service profile
    question: What state is a particular service profile in?
  - id: UpdateLsServiceProfile
    intent: Replace a service profile
    question: How do I overwrite a service profile's configuration?
  - id: PatchLsServiceProfile
    intent: Change a service profile
    question: Can I change just the name of a service profile?
  phrasing_ops: 4
  slug: intersight-ls-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The macpool API from Cisco Intersight — 12 operation(s) for macpool.
  name: Cisco Intersight Macpool API
  phrasing_intents:
  - id: GetMacpoolIdBlockList
    intent: List MAC pool ID blocks
    question: Which MAC address blocks are in my MAC pools?
  - id: GetMacpoolIdBlockByMoid
    intent: Get one MAC pool ID block
    question: What start and end addresses does a MAC ID block cover?
  - id: GetMacpoolLeaseList
    intent: List MAC pool leases
    question: Which MAC addresses have been leased from my pools?
  - id: GetMacpoolLeaseByMoid
    intent: Get one MAC pool lease
    question: Which MAC address and pool is a particular lease assigned to?
  - id: DeleteMacpoolLease
    intent: Release a MAC pool lease
    question: How do I free up a MAC address I no longer need?
  - id: GetMacpoolPoolList
    intent: List MAC pools
    question: What MAC address pools are configured?
  - id: CreateMacpoolPool
    intent: Create a MAC pool
    question: How do I create a new MAC address pool?
  - id: GetMacpoolPoolByMoid
    intent: Get a MAC pool
    question: Which MAC addresses are in a particular MAC pool?
  phrasing_ops: 21
  slug: intersight-macpool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The management API from Cisco Intersight — 6 operation(s) for management.
  name: Cisco Intersight Management API
  phrasing_intents:
  - id: GetManagementControllerList
    intent: List management controllers
    question: Which management controllers are registered in Intersight?
  - id: GetManagementControllerByMoid
    intent: Get a management controller
    question: What model and firmware does a specific management controller run?
  - id: UpdateManagementController
    intent: Replace a management controller's settings
    question: How do I replace the certificate on a management controller?
  - id: PatchManagementController
    intent: Update a management controller
    question: How do I update a management controller's certificate?
  - id: GetManagementEntityList
    intent: List management entities
    question: Which management entities are in the fabric?
  - id: GetManagementEntityByMoid
    intent: Get a management entity
    question: What cluster state and readiness does a management entity have?
  - id: UpdateManagementEntity
    intent: Replace a management entity's settings
    question: How do I replace the cluster link state of a management entity?
  - id: PatchManagementEntity
    intent: Patch a management entity's settings
    question: Can I change just the cluster state of a management entity?
  phrasing_ops: 12
  slug: intersight-management-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The memory API from Cisco Intersight — 22 operation(s) for memory.
  name: Cisco Intersight Memory API
  phrasing_intents:
  - id: GetMemoryArrayList
    intent: List memory arrays
    question: Which memory arrays exist on my servers?
  - id: GetMemoryArrayByMoid
    intent: Get a memory array
    question: What capacity and error correction does a specific memory array have?
  - id: UpdateMemoryArray
    intent: Replace a memory array
    question: How do I overwrite a memory array's full record?
  - id: PatchMemoryArray
    intent: Change fields on a memory array
    question: Can I change just the current capacity of a memory array?
  - id: GetMemoryPersistentMemoryConfigResultList
    intent: List persistent memory config results
    question: What was the outcome of each persistent memory configuration applied to my servers?
  - id: GetMemoryPersistentMemoryConfigResultByMoid
    intent: Get a persistent memory config result
    question: Did a specific persistent memory configuration succeed on a server?
  - id: UpdateMemoryPersistentMemoryConfigResult
    intent: Replace a persistent memory config result
    question: How do I overwrite a persistent memory config result's full record?
  - id: PatchMemoryPersistentMemoryConfigResult
    intent: Change fields on a persistent memory config result
    question: Can I change just the config state of a persistent memory config result?
  phrasing_ops: 46
  slug: intersight-memory-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The meraki API from Cisco Intersight — 10 operation(s) for meraki.
  name: Cisco Intersight Meraki API
  phrasing_intents:
  - id: GetMerakiDeviceList
    intent: List Meraki devices
    question: Which Meraki devices are in my organization?
  - id: GetMerakiDeviceByMoid
    intent: Get a Meraki device
    question: What is the status of one Meraki device?
  - id: GetMerakiNetworkList
    intent: List Meraki networks
    question: Which Meraki networks exist in my organization?
  - id: GetMerakiNetworkByMoid
    intent: Get a Meraki network
    question: What are the details of one Meraki network?
  - id: GetMerakiOrganizationList
    intent: List Meraki organizations
    question: Which Meraki organizations are available to me?
  - id: GetMerakiOrganizationByMoid
    intent: Get a Meraki organization
    question: What are the details of one Meraki organization?
  - id: GetMerakiPortProfileList
    intent: List Meraki port profiles
    question: Which port profiles are defined for my Meraki networks?
  - id: GetMerakiPortProfileByMoid
    intent: Get a Meraki port profile
    question: What settings does one Meraki port profile define?
  phrasing_ops: 10
  slug: intersight-meraki-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The metrics API from Cisco Intersight — 6 operation(s) for metrics.
  name: Cisco Intersight Metrics API
  phrasing_intents:
  - id: GetMetricsConfigurationList
    intent: List metrics collection configurations
    question: Which accounts have metrics collection enabled?
  - id: GetMetricsConfigurationByMoid
    intent: Get one metrics collection configuration
    question: What granularity and limit are set for one metrics configuration?
  - id: UpdateMetricsConfiguration
    intent: Update a metrics configuration with a JSON Patch
    question: Can I change the metric collection granularity on a configuration using a JSON Patch?
  - id: PatchMetricsConfiguration
    intent: Update account metrics collection settings
    question: How do I turn metrics collection on or off for my Intersight account?
  - id: GetMetricsMetricsExplorationList
    intent: List metrics explorations
    question: Which metrics explorations have been saved for my account?
  - id: CreateMetricsMetricsExploration
    intent: Create a metrics exploration
    question: How do I save a new metrics exploration with a name and granularity?
  - id: GetMetricsMetricsExplorationByMoid
    intent: Get one metrics exploration
    question: What queries and visual config does a saved metrics exploration have?
  - id: UpdateMetricsMetricsExploration
    intent: Update a metrics exploration with a JSON Patch
    question: Can I change the visual config of a metrics exploration using a JSON Patch?
  phrasing_ops: 15
  slug: intersight-metrics-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The mgmt API from Cisco Intersight — 22 operation(s) for mgmt.
  name: Cisco Intersight Mgmt API
  phrasing_intents:
  - id: GetMgmtBackupCategoryList
    intent: List configuration backup categories
    question: What backup categories are available for configuration backups?
  - id: GetMgmtBackupCategoryByMoid
    intent: Get a configuration backup category
    question: What are the details of one backup category?
  - id: GetMgmtConfigBackupFileList
    intent: List configuration backup files
    question: Which configuration backup files have been uploaded?
  - id: CreateMgmtConfigBackupFile
    intent: Upload a configuration backup file
    question: How do I upload a configuration backup file?
  - id: GetMgmtConfigBackupFileByMoid
    intent: Get a configuration backup file
    question: What are the details of one configuration backup file?
  - id: UpdateMgmtConfigBackupFile
    intent: Replace a configuration backup file
    question: How do I overwrite a configuration backup file?
  - id: PatchMgmtConfigBackupFile
    intent: Patch a configuration backup file
    question: How do I patch a configuration backup file?
  - id: DeleteMgmtConfigBackupFile
    intent: Delete a configuration backup file
    question: How do I delete a configuration backup file?
  phrasing_ops: 39
  slug: intersight-mgmt-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The monitoring API from Cisco Intersight — 2 operation(s) for monitoring.
  name: Cisco Intersight Monitoring API
  phrasing_intents:
  - id: GetMonitoringHealthStatusList
    intent: List health status of monitored resources
    question: What is the health status of every monitored resource?
  - id: GetMonitoringHealthStatusByMoid
    intent: Get one health status by MOID
    question: How do I read a single health status by its MOID?
  phrasing_ops: 2
  slug: intersight-monitoring-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The network API from Cisco Intersight — 38 operation(s) for network.
  name: Cisco Intersight Network API
  phrasing_intents:
  - id: GetNetworkDiscoveredNeighborList
    intent: List discovered network neighbors
    question: Which devices have been discovered as neighbors on my fabric network?
  - id: GetNetworkDiscoveredNeighborByMoid
    intent: Get a discovered neighbor
    question: What details are available for one discovered neighbor?
  - id: GetNetworkDnsList
    intent: List DNS servers on the fabric network
    question: What DNS servers are configured on my fabric network?
  - id: GetNetworkDnsByMoid
    intent: Get a DNS server on the fabric network
    question: What IP and settings does a specific DNS server on the fabric network have?
  - id: GetNetworkElementList
    intent: List fabric network elements
    question: Which switches and fabric interconnects are on my fabric network?
  - id: GetNetworkElementByMoid
    intent: Get a fabric network element
    question: What is the operational state and firmware of a specific switch?
  - id: UpdateNetworkElement
    intent: Update a fabric network element
    question: How do I change the Ethernet mode on a fabric interconnect?
  - id: PatchNetworkElement
    intent: Update a fabric and secure router switch
    question: How do I enable CD or LLDP on a fabric interconnect switch?
  phrasing_ops: 52
  slug: intersight-network-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The networkconfig API from Cisco Intersight — 4 operation(s) for networkconfig.
  name: Cisco Intersight Networkconfig API
  phrasing_intents:
  - id: CreateNetworkconfigPolicy
    intent: Create a network configuration policy
    question: How do I set up DNS and IPv6 settings for a new network policy?
  - id: GetNetworkconfigPolicyList
    intent: List network configuration policies
    question: Which DNS and IPv6 settings are configured across my network policies?
  - id: GetNetworkconfigPolicyByMoid
    intent: Get a network configuration policy
    question: What DNS servers does a specific network policy use?
  - id: UpdateNetworkconfigPolicy
    intent: Replace a network configuration policy
    question: How do I overwrite an existing network config policy with new DNS settings?
  - id: PatchNetworkconfigPolicy
    intent: Patch a network configuration policy
    question: Can I change just the secondary IPv4 DNS on a network policy?
  - id: DeleteNetworkconfigPolicy
    intent: Delete a network configuration policy
    question: How do I delete a network config policy?
  - id: GetNetworkconfigPolicyInventoryList
    intent: List network policy inventories
    question: Which network policies are applied to which servers?
  - id: GetNetworkconfigPolicyInventoryByMoid
    intent: Get a network policy inventory
    question: What policy is a server currently running?
  phrasing_ops: 8
  slug: intersight-networkconfig-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The niaapi API from Cisco Intersight — 48 operation(s) for niaapi.
  name: Cisco Intersight Niaapi API
  phrasing_intents:
  - id: GetNiaapiApicCcoPostList
    intent: List APIC CCO posts
    question: What Cisco APIC Cloud Connectors have been posted recently?
  - id: GetNiaapiApicCcoPostByMoid
    intent: Get an APIC CCO post
    question: What does a specific APIC CCO post say?
  - id: GetNiaapiApicFieldNoticeList
    intent: List APIC field notices
    question: What field notices exist for APIC?
  - id: GetNiaapiApicFieldNoticeByMoid
    intent: Get an APIC field notice
    question: What does a specific APIC field notice say?
  - id: GetNiaapiApicHweolList
    intent: List APIC hardware end-of-life notices
    question: Which APIC hardware models are end of life?
  - id: GetNiaapiApicHweolByMoid
    intent: Get an APIC hardware end-of-life notice
    question: What does a specific APIC hardware end-of-life notice say?
  - id: GetNiaapiApicLatestMaintainedReleaseList
    intent: List APIC maintained releases
    question: What is the latest maintained release for APIC?
  - id: GetNiaapiApicLatestMaintainedReleaseByMoid
    intent: Get an APIC maintained release
    question: What does a specific APIC maintained release say?
  phrasing_ops: 48
  slug: intersight-niaapi-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The niatelemetry API from Cisco Intersight — 190 operation(s) for niatelemetry.
  name: Cisco Intersight Niatelemetry API
  phrasing_intents:
  - id: GetNiatelemetryAaaLdapProviderDetailsList
    intent: List LDAP provider details
    question: Which LDAP servers are configured for AAA in my Intersight tenant?
  - id: GetNiatelemetryAaaLdapProviderDetailsByMoid
    intent: Get one LDAP provider detail
    question: What are the configuration details of a specific LDAP provider?
  - id: GetNiatelemetryAaaRadiusProviderDetailsList
    intent: List RADIUS provider details
    question: Which RADIUS servers are configured for AAA in my tenant?
  - id: GetNiatelemetryAaaRadiusProviderDetailsByMoid
    intent: Get one RADIUS provider detail
    question: What are the settings of a specific RADIUS provider?
  - id: GetNiatelemetryAaaTacacsProviderDetailsList
    intent: List TACACS+ provider details
    question: Which TACACS+ servers are configured for AAA in my tenant?
  - id: GetNiatelemetryAaaTacacsProviderDetailsByMoid
    intent: Get one TACACS+ provider detail
    question: What are the settings of a specific TACACS+ provider?
  - id: GetNiatelemetryAnomalyList
    intent: List anomaly details
    question: What anomalies have been detected in my environment?
  - id: GetNiatelemetryAnomalyByMoid
    intent: Get one anomaly detail
    question: What is the full description of a detected anomaly?
  phrasing_ops: 190
  slug: intersight-niatelemetry-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ntp API from Cisco Intersight — 6 operation(s) for ntp.
  name: Cisco Intersight Ntp API
  phrasing_intents:
  - id: GetNtpNtpServerList
    intent: List NTP servers
    question: Which NTP servers are configured on my endpoints?
  - id: GetNtpNtpServerByMoid
    intent: Get an NTP server
    question: What NTP servers are configured on a specific endpoint?
  - id: CreateNtpPolicy
    intent: Create an NTP policy
    question: How do I configure NTP servers for a new policy?
  - id: GetNtpPolicyList
    intent: List NTP policies
    question: What NTP policies are configured?
  - id: GetNtpPolicyByMoid
    intent: Get an NTP policy
    question: What NTP servers and timezone does a policy use?
  - id: UpdateNtpPolicy
    intent: Replace an NTP policy
    question: How do I fully replace an NTP policy's servers and timezone?
  - id: PatchNtpPolicy
    intent: Patch an NTP policy
    question: Can I change just the NTP servers on a policy without resending the rest?
  - id: DeleteNtpPolicy
    intent: Delete an NTP policy
    question: How do I remove an NTP policy?
  phrasing_ops: 10
  slug: intersight-ntp-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The os API from Cisco Intersight — 17 operation(s) for os.
  name: Cisco Intersight Os API
  phrasing_intents:
  - id: GetOsBulkInstallInfoList
    intent: List OS bulk install jobs
    question: Which servers have OS bulk install jobs running?
  - id: CreateOsBulkInstallInfo
    intent: Create an OS bulk install job
    question: How do I install an OS on many servers at once from a CSV?
  - id: GetOsBulkInstallInfoByMoid
    intent: Get an OS bulk install job
    question: What state is a particular bulk OS install job in?
  - id: GetOsCatalogList
    intent: List OS catalogs
    question: Which OS catalogs are available for bulk install?
  - id: GetOsCatalogByMoid
    intent: Get an OS catalog
    question: What OS versions does a particular catalog support?
  - id: GetOsConfigurationFileList
    intent: List OS configuration files
    question: Which OS configuration files are stored in Intersight?
  - id: CreateOsConfigurationFile
    intent: Create an OS configuration file
    question: How do I upload a custom OS configuration file?
  - id: GetOsConfigurationFileByMoid
    intent: Get an OS configuration file
    question: What content does a stored OS configuration file hold?
  phrasing_ops: 23
  slug: intersight-os-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The pci API from Cisco Intersight — 20 operation(s) for pci.
  name: Cisco Intersight Pci API
  phrasing_intents:
  - id: GetPciCoprocessorCardList
    intent: List PCI coprocessor cards
    question: Which coprocessor cards are installed in my UCS chassis?
  - id: GetPciCoprocessorCardByMoid
    intent: Get a PCI coprocessor card
    question: What firmware version is a specific coprocessor card running?
  - id: GetPciDeviceList
    intent: List PCI devices
    question: What PCI devices are attached to my UCS chassis?
  - id: GetPciDeviceByMoid
    intent: Get a PCI device
    question: What slot and firmware version does a particular PCI device report?
  - id: UpdatePciDevice
    intent: Update a PCI device record
    question: Can I change the firmware version of a PCI device?
  - id: PatchPciDevice
    intent: Patch a PCI device record
    question: Can I partially update a PCI device record with a PATCH request?
  - id: GetPciEndpointList
    intent: List PCI endpoints
    question: Which endpoints are attached to my PCI switches?
  - id: GetPciEndpointByMoid
    intent: Get a PCI endpoint
    question: What is the status of a specific PCI endpoint?
  phrasing_ops: 30
  slug: intersight-pci-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The pool API from Cisco Intersight — 4 operation(s) for pool.
  name: Cisco Intersight Pool API
  phrasing_intents:
  - id: GetPoolIdMappingMemberList
    intent: List ID mapping members
    question: Which members are in my ID mapping pool?
  - id: GetPoolIdMappingMemberByMoid
    intent: Get an ID mapping member
    question: What selectors does one ID mapping member use?
  - id: GetPoolIdMappingPolicyList
    intent: List ID mapping policies
    question: What ID mapping policies exist for my organization?
  - id: CreatePoolIdMappingPolicy
    intent: Create an ID mapping policy
    question: How do I map selectors from one ID pool to another?
  - id: GetPoolIdMappingPolicyByMoid
    intent: Get an ID mapping policy
    question: What selectors does a given ID mapping policy define?
  - id: UpdatePoolIdMappingPolicy
    intent: Replace an ID mapping policy
    question: How do I overwrite an ID mapping policy's selectors in full?
  - id: PatchPoolIdMappingPolicy
    intent: Patch an ID mapping policy
    question: Can I change just one selector on an ID mapping policy?
  - id: DeletePoolIdMappingPolicy
    intent: Delete an ID mapping policy
    question: How do I remove an ID mapping policy?
  phrasing_ops: 8
  slug: intersight-pool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The port API from Cisco Intersight — 6 operation(s) for port.
  name: Cisco Intersight Port API
  phrasing_intents:
  - id: GetPortGroupList
    intent: List port groups
    question: Which port groups are defined on my fabric interconnect?
  - id: GetPortGroupByMoid
    intent: Get a port group
    question: What ports belong to a specific port group?
  - id: UpdatePortGroup
    intent: Replace a port group
    question: How do I replace a port group's Ethernet or Fibre Channel ports?
  - id: PatchPortGroup
    intent: Patch a port group
    question: Can I change just the transport type of a port group without resending it?
  - id: GetPortMacBindingList
    intent: List MAC bindings
    question: Which MAC addresses are bound to which ports?
  - id: GetPortMacBindingByMoid
    intent: Get a MAC binding
    question: Which device MAC is bound to a given port?
  - id: UpdatePortMacBinding
    intent: Replace a MAC binding
    question: How do I replace a MAC binding record?
  - id: PatchPortMacBinding
    intent: Patch a MAC binding
    question: Can I change just the device MAC on a MAC binding?
  phrasing_ops: 12
  slug: intersight-port-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The power API from Cisco Intersight — 10 operation(s) for power.
  name: Cisco Intersight Power API
  phrasing_intents:
  - id: GetPowerControlStateList
    intent: List power control states
    question: What power control states are available for my servers?
  - id: GetPowerControlStateByMoid
    intent: Get a power control state
    question: What is the current power control state of a server?
  - id: GetPowerPolicyList
    intent: List power policies
    question: Which power policies are configured?
  - id: CreatePowerPolicy
    intent: Create a power policy
    question: How do I cap a chassis's maximum power draw?
  - id: GetPowerPolicyByMoid
    intent: Get a power policy
    question: What settings does a specific power policy have?
  - id: UpdatePowerPolicy
    intent: Replace a power policy
    question: How do I overwrite a power policy's settings in full?
  - id: PatchPowerPolicy
    intent: Patch a power policy
    question: Can I change just the power budget of a policy without resending the rest?
  - id: DeletePowerPolicy
    intent: Delete a power policy
    question: How do I delete a power policy?
  phrasing_ops: 18
  slug: intersight-power-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The processor API from Cisco Intersight — 2 operation(s) for processor.
  name: Cisco Intersight Processor API
  phrasing_intents:
  - id: GetProcessorUnitList
    intent: List server processors
    question: Which processors are installed in my rack servers?
  - id: GetProcessorUnitByMoid
    intent: Get a server processor
    question: What speed and core count does a specific server processor have?
  - id: UpdateProcessorUnit
    intent: Replace a server processor record
    question: How do I overwrite a server processor's record with a full update?
  - id: PatchProcessorUnit
    intent: Patch a server processor's fields
    question: Can I change just the processor's speed without resending the whole record?
  phrasing_ops: 4
  slug: intersight-processor-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The rack API from Cisco Intersight — 2 operation(s) for rack.
  name: Cisco Intersight Rack API
  phrasing_intents:
  - id: GetRackUnitPersonalityList
    intent: List rack unit personalities
    question: Which software personalities are available for rack units?
  - id: GetRackUnitPersonalityByMoid
    intent: Get a rack unit personality
    question: What personality is assigned to a specific rack unit?
  - id: UpdateRackUnitPersonality
    intent: Replace a rack unit personality
    question: How do I replace a rack unit personality's personality ID?
  - id: PatchRackUnitPersonality
    intent: Patch a rack unit personality
    question: Can I change just the personality ID of a rack unit personality?
  phrasing_ops: 4
  slug: intersight-rack-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The recommendation API from Cisco Intersight — 16 operation(s) for recommendation.
  name: Cisco Intersight Recommendation API
  phrasing_intents:
  - id: GetRecommendationCapacityRunwayList
    intent: List capacity runway recommendations
    question: Which HyperFlex clusters are running low on capacity?
  - id: GetRecommendationCapacityRunwayByMoid
    intent: Get one capacity runway recommendation
    question: What does the capacity runway look like for one cluster?
  - id: GetRecommendationClusterExpansionList
    intent: List cluster expansion recommendations
    question: Which HyperFlex clusters are recommended for expansion?
  - id: GetRecommendationClusterExpansionByMoid
    intent: Get one cluster expansion recommendation
    question: What expansion is recommended for a specific cluster?
  - id: GetRecommendationHardwareExpansionRequestList
    intent: List hardware expansion requests
    question: Which hardware expansion requests have been submitted?
  - id: CreateRecommendationHardwareExpansionRequest
    intent: Submit a hardware expansion request
    question: How do I request more CPU or memory for a HyperFlex cluster?
  - id: GetRecommendationHardwareExpansionRequestByMoid
    intent: Get one hardware expansion request
    question: What is the status of a submitted hardware expansion request?
  - id: UpdateRecommendationHardwareExpansionRequest
    intent: Replace a hardware expansion request
    question: How do I overwrite an existing hardware expansion request?
  phrasing_ops: 25
  slug: intersight-recommendation-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The recovery API from Cisco Intersight — 14 operation(s) for recovery.
  name: Cisco Intersight Recovery API
  phrasing_intents:
  - id: CreateRecoveryBackupConfigPolicy
    intent: Create a recovery backup configuration policy
    question: How do I create a policy that configures which backup profiles a device uses?
  - id: GetRecoveryBackupConfigPolicyList
    intent: List recovery backup configuration policies
    question: Which backup configuration policies are set up for recovery?
  - id: GetRecoveryBackupConfigPolicyByMoid
    intent: Get a recovery backup config policy
    question: What backup profiles does a specific recovery backup config policy use?
  - id: DeleteRecoveryBackupConfigPolicy
    intent: Delete a backup configuration policy
    question: How do I remove a backup configuration policy I no longer use?
  - id: UpdateRecoveryBackupConfigPolicy
    intent: Replace a recovery backup config policy
    question: How do I overwrite a recovery backup config policy entirely?
  - id: PatchRecoveryBackupConfigPolicy
    intent: Patch a recovery backup config policy
    question: Can I disable a single backup profile on a recovery backup config policy?
  - id: CreateRecoveryBackupProfile
    intent: Create a recovery backup profile
    question: How do I create a profile that schedules device backups?
  - id: GetRecoveryBackupProfileList
    intent: List recovery backup profiles
    question: Which backup profiles are configured for recovery?
  phrasing_ops: 32
  slug: intersight-recovery-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The resourcepool API from Cisco Intersight — 18 operation(s) for resourcepool.
  name: Cisco Intersight Resourcepool API
  phrasing_intents:
  - id: GetResourcepoolChassisQualificationPolicyList
    intent: List chassis qualification policies
    question: Which chassis qualification policies are defined for my resource pools?
  - id: GetResourcepoolChassisQualificationPolicyByMoid
    intent: Get a chassis qualification policy
    question: What does one chassis qualification policy contain?
  - id: DeleteResourcepoolChassisQualificationPolicy
    intent: Delete a chassis qualification policy
    question: How do I remove a chassis qualification policy?
  - id: GetResourcepoolLeaseList
    intent: List resource leases
    question: Which resources are currently leased out?
  - id: GetResourcepoolLeaseByMoid
    intent: Get a resource lease
    question: What are the details of one resource lease?
  - id: DeleteResourcepoolLease
    intent: Delete a resource lease
    question: How do I release a leased resource by deleting its lease?
  - id: GetResourcepoolLeaseResourceList
    intent: List leased resource details
    question: Which resources are leased and where are they?
  - id: GetResourcepoolLeaseResourceByMoid
    intent: Get a leased resource detail
    question: What does one leased resource detail record contain?
  phrasing_ops: 35
  slug: intersight-resourcepool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The rproxy API from Cisco Intersight — 1 operation(s) for rproxy.
  name: Cisco Intersight Rproxy API
  phrasing_intents:
  - id: CreateRproxyReverseProxy
    intent: Create a reverse proxy
    question: How do I set up a reverse proxy for my web apps?
  phrasing_ops: 1
  slug: intersight-rproxy-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The scheduler API from Cisco Intersight — 6 operation(s) for scheduler.
  name: Cisco Intersight Scheduler API
  phrasing_intents:
  - id: GetSchedulerSchedulePolicyList
    intent: List scheduler schedule policies
    question: Which recurring schedule policies are defined in Intersight Scheduler?
  - id: CreateSchedulerSchedulePolicy
    intent: Create a scheduler schedule policy
    question: How do I define a recurring schedule policy for tasks?
  - id: GetSchedulerSchedulePolicyByMoid
    intent: Get a scheduler schedule policy
    question: What schedule parameters does one schedule policy use?
  - id: UpdateSchedulerSchedulePolicy
    intent: Update a schedule policy via POST
    question: Can I change a schedule policy's block dates with a POST request?
  - id: PatchSchedulerSchedulePolicy
    intent: Patch a schedule policy
    question: Can I patch a schedule policy's block dates with a JSON patch?
  - id: DeleteSchedulerSchedulePolicy
    intent: Delete a scheduler schedule policy
    question: How do I remove a recurring schedule policy?
  - id: GetSchedulerTaskResultList
    intent: List scheduler task results
    question: What were the outcomes of past scheduled tasks?
  - id: GetSchedulerTaskResultByMoid
    intent: Get a scheduler task result
    question: Did a specific scheduled task succeed or fail?
  phrasing_ops: 14
  slug: intersight-scheduler-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The sdaaci API from Cisco Intersight — 4 operation(s) for sdaaci.
  name: Cisco Intersight Sdaaci API
  phrasing_intents:
  - id: GetSdaaciConnectionList
    intent: List SDA-ACI connections
    question: Which SDA-ACI connections are configured in Intersight?
  - id: CreateSdaaciConnection
    intent: Create an SDA-ACI connection
    question: How do I connect a campus fabric site to an ACI tenant?
  - id: GetSdaaciConnectionByMoid
    intent: Get an SDA-ACI connection
    question: What are the details of one SDA-ACI connection?
  - id: UpdateSdaaciConnection
    intent: Update an SDA-ACI connection
    question: How do I change the status of an existing SDA-ACI connection?
  - id: PatchSdaaciConnection
    intent: Patch an SDA-ACI connection
    question: Can I change just one field on an SDA-ACI connection with a JSON patch?
  - id: DeleteSdaaciConnection
    intent: Delete an SDA-ACI connection
    question: How do I remove an SDA-ACI connection?
  - id: GetSdaaciConnectionDetailList
    intent: List SDA overlay peer connections
    question: Which overlay peer connections have been established in SDA?
  - id: CreateSdaaciConnectionDetail
    intent: Create an SDA-ACI connection detail
    question: How do I record the peer connection details for an SDA-ACI connection?
  phrasing_ops: 12
  slug: intersight-sdaaci-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The sdcard API from Cisco Intersight — 4 operation(s) for sdcard.
  name: Cisco Intersight Sdcard API
  phrasing_intents:
  - id: GetSdcardPolicyList
    intent: List SD card policies
    question: Which SD card policies are configured on my servers?
  - id: CreateSdcardPolicy
    intent: Create an SD card policy
    question: How do I configure an SD card policy for my servers?
  - id: GetSdcardPolicyByMoid
    intent: Get an SD card policy
    question: What partitions does a specific SD card policy have?
  - id: UpdateSdcardPolicy
    intent: Replace an SD card policy
    question: How do I overwrite an existing SD card policy?
  - id: PatchSdcardPolicy
    intent: Patch an SD card policy
    question: Can I change just the partitions of an SD card policy?
  - id: DeleteSdcardPolicy
    intent: Delete an SD card policy
    question: How do I remove an SD card policy?
  - id: GetSdcardPolicyInventoryList
    intent: List SD card policy inventories
    question: Which servers have SD card policies applied?
  - id: GetSdcardPolicyInventoryByMoid
    intent: Get an SD card policy inventory
    question: What does a single SD card policy inventory record show?
  phrasing_ops: 8
  slug: intersight-sdcard-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The search API from Cisco Intersight — 5 operation(s) for search.
  name: Cisco Intersight Search API
  phrasing_intents:
  - id: CreateSearchSuggestItem
    intent: Create a search suggestion item
    question: How do I add a suggestion to the Intersight search suggest list?
  - id: GetSearchSearchItemList
    intent: List search suggestion items
    question: Which items are in the Intersight search suggest list?
  - id: GetSearchSearchItemByMoid
    intent: Get a search suggestion item
    question: What does one search suggest item contain?
  - id: GetSearchTagItemList
    intent: List tag items
    question: Which tag items are available for search?
  - id: GetSearchTagItemByMoid
    intent: Get a tag item
    question: What does one tag item contain?
  phrasing_ops: 5
  slug: intersight-search-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The security API from Cisco Intersight — 2 operation(s) for security.
  name: Cisco Intersight Security API
  phrasing_intents:
  - id: GetSecurityUnitList
    intent: List security units
    question: Which security units are installed in my servers?
  - id: GetSecurityUnitByMoid
    intent: Get a security unit
    question: What is the current state of one security unit?
  - id: UpdateSecurityUnit
    intent: Replace a security unit record
    question: How do I overwrite a security unit's full record with a new one?
  - id: PatchSecurityUnit
    intent: Patch a security unit
    question: Can I change just the voltage on a security unit without resending the whole record?
  phrasing_ops: 4
  slug: intersight-security-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The server API from Cisco Intersight — 22 operation(s) for server.
  name: Cisco Intersight Server API
  phrasing_intents:
  - id: GetServerConfigChangeDetailList
    intent: List server configuration change details
    question: Which server configuration changes have been recorded?
  - id: GetServerConfigChangeDetailByMoid
    intent: Get a server config change detail
    question: What changed in a specific server config change detail?
  - id: GetServerConfigImportList
    intent: List server config import jobs
    question: Which server configuration import jobs have been run?
  - id: CreateServerConfigImport
    intent: Import a server configuration
    question: How do I import a server profile configuration into Intersight?
  - id: GetServerConfigImportByMoid
    intent: Get a server config import job
    question: What is the status of a server config import job?
  - id: GetServerConfigResultList
    intent: List server config result jobs
    question: Which server configuration result jobs have been run?
  - id: GetServerConfigResultByMoid
    intent: Get a server config result job
    question: What was the outcome of a server config result job?
  - id: GetServerConfigResultEntryList
    intent: List entries of a config result job
    question: What entries were recorded in a server config result job?
  phrasing_ops: 40
  slug: intersight-server-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The servicenow API from Cisco Intersight — 8 operation(s) for servicenow.
  name: Cisco Intersight Servicenow API
  phrasing_intents:
  - id: GetServicenowChangeRequestList
    intent: List ServiceNow change requests
    question: Which ServiceNow change requests have been raised in Intersight?
  - id: GetServicenowChangeRequestByMoid
    intent: Get a ServiceNow change request
    question: What are the details of one ServiceNow change request?
  - id: GetServicenowChangeRequestDocList
    intent: List ServiceNow change request documents
    question: Where are the documents attached to ServiceNow change requests?
  - id: GetServicenowChangeRequestDocByMoid
    intent: Get a ServiceNow change request document
    question: How do I read a ServiceNow change request document by its Moid?
  - id: GetServicenowIncidentList
    intent: List ServiceNow incidents
    question: Which ServiceNow incidents are open in Intersight?
  - id: GetServicenowIncidentByMoid
    intent: Get a ServiceNow incident
    question: What are the details of one ServiceNow incident?
  - id: GetServicenowIncidentDocList
    intent: List ServiceNow incident documents
    question: Where are the documents attached to ServiceNow incidents?
  - id: GetServicenowIncidentDocByMoid
    intent: Get a ServiceNow incident document
    question: How do I look up a ServiceNow incident document by Moid?
  phrasing_ops: 8
  slug: intersight-servicenow-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The smtp API from Cisco Intersight — 6 operation(s) for smtp.
  name: Cisco Intersight Smtp API
  phrasing_intents:
  - id: CreateSmtpPolicy
    intent: Create an SMTP notification policy
    question: How do I configure email notifications for hardware faults?
  - id: GetSmtpPolicyList
    intent: List SMTP notification policies
    question: Which SMTP policies are configured for email notifications?
  - id: GetSmtpPolicyByMoid
    intent: Get an SMTP policy
    question: What SMTP settings does a specific policy use?
  - id: UpdateSmtpPolicy
    intent: Update an SMTP policy
    question: How do I change the SMTP server on an existing policy?
  - id: PatchSmtpPolicy
    intent: Patch an SMTP policy
    question: Can I change just the sender email of an SMTP policy?
  - id: DeleteSmtpPolicy
    intent: Delete an SMTP policy
    question: How do I remove an SMTP policy?
  - id: GetSmtpPolicyInventoryList
    intent: List SMTP policy inventories
    question: Which devices are using each SMTP policy?
  - id: GetSmtpPolicyInventoryByMoid
    intent: Get an SMTP policy
    question: What's configured for my SMTP policy?
  phrasing_ops: 14
  slug: intersight-smtp-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The snmp API from Cisco Intersight — 4 operation(s) for snmp.
  name: Cisco Intersight Snmp API
  phrasing_intents:
  - id: CreateSnmpPolicy
    intent: Create an SNMP policy
    question: How do I enable SNMP traps on my servers?
  - id: GetSnmpPolicyList
    intent: List SNMP policies
    question: Which SNMP policies are configured on my servers?
  - id: GetSnmpPolicyByMoid
    intent: Get an SNMP policy
    question: What SNMP settings does a specific policy have?
  - id: UpdateSnmpPolicy
    intent: Replace an SNMP policy
    question: How do I overwrite an existing SNMP policy with new settings?
  - id: PatchSnmpPolicy
    intent: Update an SNMP policy
    question: Can I change just the contact email on an SNMP policy?
  - id: DeleteSnmpPolicy
    intent: Delete an SNMP policy
    question: How do I remove an SNMP policy?
  - id: GetSnmpPolicyInventoryList
    intent: List SNMP policy inventories
    question: Which SNMP policies are actually applied to my servers?
  - id: GetSnmpPolicyInventoryByMoid
    intent: Get an SNMP policy inventory
    question: What does a specific SNMP policy inventory record show?
  phrasing_ops: 8
  slug: intersight-snmp-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The software API from Cisco Intersight — 24 operation(s) for software.
  name: Cisco Intersight Software API
  phrasing_intents:
  - id: GetSoftwareApplianceDistributableList
    intent: List appliance software distributables
    question: Which appliance software distributables are available to download?
  - id: CreateSoftwareApplianceDistributable
    intent: Add an appliance software distributable
    question: How do I add a new appliance software distributable to a catalog?
  - id: GetSoftwareApplianceDistributableByMoid
    intent: Get an appliance software distributable
    question: What catalog and version is a specific appliance software distributable in?
  - id: UpdateSoftwareApplianceDistributable
    intent: Update an appliance software distributable
    question: Can I change the catalog of an existing appliance software distributable?
  - id: PatchSoftwareApplianceDistributable
    intent: Patch an appliance software distributable
    question: Can I patch an appliance software distributable with a JSON Pointer?
  - id: DeleteSoftwareApplianceDistributable
    intent: Delete an appliance software distributable
    question: How do I remove an appliance software distributable from a catalog?
  - id: GetSoftwareDownloadHistoryList
    intent: List software download histories
    question: Which software downloads have been recorded in Intersight?
  - id: GetSoftwareDownloadHistoryByMoid
    intent: Get a software download history
    question: What was the outcome of a particular software download?
  phrasing_ops: 64
  slug: intersight-software-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The softwarerepository API from Cisco Intersight — 20 operation(s) for softwarerepository.
  name: Cisco Intersight Softwarerepository API
  phrasing_intents:
  - id: CreateSoftwarerepositoryAuthorization
    intent: Authorize a user to pull software
    question: How do I let a user pull software from the external repository?
  - id: GetSoftwarerepositoryAuthorizationList
    intent: List software repository authorizations
    question: Which users are authorized to pull software from the external repository?
  - id: UpdateSoftwarerepositoryAuthorization
    intent: Replace a software repository authorization
    question: How do I overwrite a software repository authorization with a new user and password?
  - id: PatchSoftwarerepositoryAuthorization
    intent: Change fields on a software repository authorization
    question: Can I change just the password on a software repository authorization?
  - id: GetSoftwarerepositoryAuthorizationByMoid
    intent: Get a software repository authorization
    question: What user and password are stored in a software repository authorization?
  - id: GetSoftwarerepositoryCachedImageList
    intent: List cached software images
    question: Which software images are cached on the repository?
  - id: GetSoftwarerepositoryCachedImageByMoid
    intent: Get a cached software image
    question: What is cached about a specific software image?
  - id: GetSoftwarerepositoryCatalogList
    intent: List software repository catalogs
    question: What software catalogs are available in the repository?
  phrasing_ops: 27
  slug: intersight-softwarerepository-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The sol API from Cisco Intersight — 4 operation(s) for sol.
  name: Cisco Intersight Sol API
  phrasing_intents:
  - id: GetSolPolicyList
    intent: List Serial Over LAN policies
    question: Which Serial Over LAN policies are configured on my servers?
  - id: CreateSolPolicy
    intent: Create a Serial Over LAN policy
    question: How do I enable Serial Over LAN on a server so I can console into it remotely?
  - id: GetSolPolicyByMoid
    intent: Get a Serial Over LAN policy
    question: What baud rate and SSH port does one SOL policy use?
  - id: UpdateSolPolicy
    intent: Replace a Serial Over LAN policy
    question: How do I overwrite an existing Serial Over LAN policy with a new baud rate?
  - id: PatchSolPolicy
    intent: Change fields on a Serial Over LAN policy
    question: Can I turn off Serial Over LAN on a policy without replacing it?
  - id: DeleteSolPolicy
    intent: Delete a Serial Over LAN policy
    question: How do I remove a Serial Over LAN policy I no longer need?
  - id: GetSolPolicyInventoryList
    intent: List Serial Over LAN policy inventories
    question: Which servers have Serial Over LAN policies applied?
  - id: GetSolPolicyInventoryByMoid
    intent: Get a Serial Over LAN policy inventory
    question: What does a single Serial Over LAN policy inventory record show?
  phrasing_ops: 8
  slug: intersight-sol-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ssh API from Cisco Intersight — 4 operation(s) for ssh.
  name: Cisco Intersight Ssh API
  phrasing_intents:
  - id: CreateSshPolicy
    intent: Create an SSH policy
    question: How do I enable SSH access on my servers with a custom port and timeout?
  - id: GetSshPolicyList
    intent: List SSH policies
    question: Which SSH policies are configured on my Intersight-managed servers?
  - id: GetSshPolicyByMoid
    intent: Get an SSH policy
    question: What port and timeout does a specific SSH policy use?
  - id: UpdateSshPolicy
    intent: Replace an SSH policy
    question: How do I change the port on an existing SSH policy?
  - id: PatchSshPolicy
    intent: Patch an SSH policy
    question: Can I change just the SSH timeout on a policy without resending everything?
  - id: DeleteSshPolicy
    intent: Delete an SSH policy
    question: How do I remove an SSH policy I no longer use?
  - id: GetSshPolicyInventoryList
    intent: List SSH policy inventories
    question: Which servers have SSH policies applied to them?
  - id: GetSshPolicyInventoryByMoid
    intent: Get an SSH policy inventory
    question: How do I read an SSH policy inventory by its MOID?
  phrasing_ops: 8
  slug: intersight-ssh-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The storage API from Cisco Intersight — 274 operation(s) for storage.
  name: Cisco Intersight Storage API
  phrasing_intents:
  - id: GetStorageBatteryBackupUnitList
    intent: List battery backup units on storage controllers
    question: Which battery backup units are on my storage controllers?
  - id: GetStorageBatteryBackupUnitByMoid
    intent: Get one battery backup unit
    question: What is the capacitance and voltage of a specific battery backup unit?
  - id: UpdateStorageBatteryBackupUnit
    intent: Replace a storage battery backup unit resource via POST
    question: How do I update a storage battery backup unit with a full POST body?
  - id: PatchStorageBatteryBackupUnit
    intent: Patch a storage battery backup unit
    question: Can I send just the temperature of a battery backup unit over PATCH?
  - id: GetStorageControllerList
    intent: List storage controllers
    question: Which storage controllers are in my environment?
  - id: GetStorageControllerByMoid
    intent: Get one storage controller
    question: What is the rebuild rate and cache size of a specific storage controller?
  - id: UpdateStorageController
    intent: Replace a storage controller resource via POST
    question: How do I replace a storage controller resource with a full POST body?
  - id: PatchStorageController
    intent: Patch a storage controller
    question: Can I send just the rebuild rate of a storage controller over PATCH?
  phrasing_ops: 340
  slug: intersight-storage-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The syslog API from Cisco Intersight — 4 operation(s) for syslog.
  name: Cisco Intersight Syslog API
  phrasing_intents:
  - id: CreateSyslogPolicy
    intent: Create a syslog policy
    question: How do I send server logs to a remote syslog server?
  - id: GetSyslogPolicyList
    intent: List syslog policies
    question: Which syslog policies are configured on my Intersight account?
  - id: GetSyslogPolicyByMoid
    intent: Get a syslog policy
    question: What remote and local syslog clients does a specific policy use?
  - id: UpdateSyslogPolicy
    intent: Replace a syslog policy
    question: How do I overwrite an existing syslog policy with new remote clients?
  - id: PatchSyslogPolicy
    intent: Patch a syslog policy
    question: Can I change just the remote syslog clients of a policy without resending everything?
  - id: DeleteSyslogPolicy
    intent: Delete a syslog policy
    question: How do I remove a syslog policy I no longer use?
  - id: GetSyslogPolicyInventoryList
    intent: List syslog policy inventories
    question: Which servers have syslog policies applied to them?
  - id: GetSyslogPolicyInventoryByMoid
    intent: Get a syslog policy inventory
    question: How do I read the policy inventory for a syslog policy?
  phrasing_ops: 8
  slug: intersight-syslog-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The tam API from Cisco Intersight — 10 operation(s) for tam.
  name: Cisco Intersight Tam API
  phrasing_intents:
  - id: GetTamAdvisoryCountList
    intent: Count advisories for a device
    question: How many advisories apply to a particular device?
  - id: GetTamAdvisoryCountByMoid
    intent: Get advisory counts for one device
    question: What advisories apply to a single device?
  - id: GetTamAdvisoryDefinitionList
    intent: List advisory definitions
    question: What advisory definitions exist for a product?
  - id: GetTamAdvisoryDefinitionByMoid
    intent: Get one advisory definition
    question: What does a specific advisory definition say?
  - id: GetTamAdvisoryInfoList
    intent: List advisory info records
    question: Which advisories am I subscribed to?
  - id: CreateTamAdvisoryInfo
    intent: Subscribe to an advisory
    question: How do I subscribe to a product advisory so I get updates?
  - id: GetTamAdvisoryInfoByMoid
    intent: Get one advisory info record
    question: Is a specific advisory info record subscribed to?
  - id: UpdateTamAdvisoryInfo
    intent: Replace an advisory info record
    question: How do I fully replace an advisory info record?
  phrasing_ops: 14
  slug: intersight-tam-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The techsupportmanagement API from Cisco Intersight — 10 operation(s) for techsupportmanagement.
  name: Cisco Intersight Techsupportmanagement API
  phrasing_intents:
  - id: GetTechsupportmanagementCollectionControlPolicyList
    intent: List tech support collection policies
    question: Which accounts have tech support collection enabled?
  - id: CreateTechsupportmanagementCollectionControlPolicy
    intent: Create a tech support collection policy
    question: How do I enable tech support collection for an account?
  - id: GetTechsupportmanagementCollectionControlPolicyByMoid
    intent: Get a tech support collection policy
    question: What tech support collection setting does a policy have?
  - id: UpdateTechsupportmanagementCollectionControlPolicy
    intent: Update a tech support collection policy
    question: How do I change the tech support collection setting on a policy?
  - id: PatchTechsupportmanagementCollectionControlPolicy
    intent: Patch a tech support collection policy
    question: Can I patch a collection policy with a JSON patch?
  - id: DeleteTechsupportmanagementCollectionControlPolicy
    intent: Delete a tech support collection policy
    question: How do I delete a tech support collection policy?
  - id: GetTechsupportmanagementDownloadList
    intent: List tech support downloads
    question: Which tech support downloads have been requested?
  - id: GetTechsupportmanagementDownloadByMoid
    intent: Get a tech support download
    question: What is the status of a tech support download?
  phrasing_ops: 16
  slug: intersight-techsupportmanagement-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The telemetry API from Cisco Intersight — 8 operation(s) for telemetry.
  name: Cisco Intersight Telemetry API
  phrasing_intents:
  - id: QueryTelemetryTimeSeries
    intent: Run a Druid time series query
    question: How do I get a time series of telemetry data over a date range?
  - id: QueryTelemetryTopN
    intent: Find top N values over time
    question: How do I find the top N devices by a metric over a time range?
  - id: QueryTelemetryGroupBy
    intent: Group telemetry data by dimensions
    question: How do I group telemetry data by a dimension and sum a metric?
  - id: QueryTelemetryScan
    intent: Scan raw telemetry rows
    question: How do I read every row of telemetry data for a time range?
  - id: QueryTelemetrySearch
    intent: Search telemetry for a text pattern
    question: How do I search telemetry data for a string across dimensions?
  - id: QueryTelemetryTimeBoundary
    intent: Get time boundaries for a telemetry data source
    question: What is the earliest and latest timestamp recorded in a telemetry data source?
  - id: QueryTelemetrySegmentMetadata
    intent: Get metadata about data segments
    question: What is the cardinality and size of each segment in a data source?
  - id: QueryTelemetryDatasourceMetadata
    intent: Get metadata about a data source
    question: What columns and types does a telemetry data source have?
  phrasing_ops: 8
  slug: intersight-telemetry-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The terminal API from Cisco Intersight — 2 operation(s) for terminal.
  name: Cisco Intersight Terminal API
  phrasing_intents:
  - id: GetTerminalAuditLogList
    intent: List terminal audit log entries
    question: Who connected to the terminal and when?
  - id: GetTerminalAuditLogByMoid
    intent: Get one terminal audit log entry
    question: What happened in a specific terminal session?
  phrasing_ops: 2
  slug: intersight-terminal-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The thermal API from Cisco Intersight — 4 operation(s) for thermal.
  name: Cisco Intersight Thermal API
  phrasing_intents:
  - id: GetThermalPolicyList
    intent: List thermal policies
    question: Which thermal policies are configured for fan control?
  - id: CreateThermalPolicy
    intent: Create a thermal policy
    question: How do I create a thermal policy that sets fan control mode?
  - id: GetThermalPolicyByMoid
    intent: Get a thermal policy
    question: What fan control mode does a specific thermal policy use?
  - id: UpdateThermalPolicy
    intent: Replace a thermal policy
    question: How do I overwrite an existing thermal policy's fan control mode?
  - id: PatchThermalPolicy
    intent: Patch a thermal policy
    question: Can I change just the fan control mode of a thermal policy?
  - id: DeleteThermalPolicy
    intent: Delete a thermal policy
    question: How do I delete a thermal policy?
  - id: GetThermalPolicyInventoryList
    intent: List thermal policy inventories
    question: Which servers have thermal policies applied?
  - id: GetThermalPolicyInventoryByMoid
    intent: Read a thermal policy inventory
    question: What does a particular thermal policy inventory contain?
  phrasing_ops: 8
  slug: intersight-thermal-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The top API from Cisco Intersight — 2 operation(s) for top.
  name: Cisco Intersight Top API
  phrasing_intents:
  - id: GetTopSystemList
    intent: List top-level systems
    question: Which top-level systems are registered in Intersight?
  - id: GetTopSystemByMoid
    intent: Get a top-level system
    question: What is the name and mode of a top-level system?
  - id: UpdateTopSystem
    intent: Replace a top-level system
    question: How do I replace a top-level system's name and timezone in one call?
  - id: PatchTopSystem
    intent: Patch a top-level system
    question: Can I change just the timezone of a top-level system?
  phrasing_ops: 4
  slug: intersight-top-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ucsd API from Cisco Intersight — 2 operation(s) for ucsd.
  name: Cisco Intersight Ucsd API
  phrasing_intents:
  - id: GetUcsdBackupInfoList
    intent: List UCS Director backup info records
    question: Which backup jobs have been run in UCS Director?
  - id: GetUcsdBackupInfoByMoid
    intent: Get one UCS Director backup info record
    question: What are the details of a specific UCS Director backup job?
  - id: DeleteUcsdBackupInfo
    intent: Delete a UCS Director backup info record
    question: How do I delete a UCS Director backup job record?
  phrasing_ops: 3
  slug: intersight-ucsd-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The uuidpool API from Cisco Intersight — 12 operation(s) for uuidpool.
  name: Cisco Intersight Uuidpool API
  phrasing_intents:
  - id: GetUuidpoolBlockList
    intent: List UUID block ranges
    question: Which UUID block ranges are defined in my UUID pools?
  - id: GetUuidpoolBlockByMoid
    intent: Get one UUID block range
    question: What prefix and range does a specific UUID block use?
  - id: GetUuidpoolPoolList
    intent: List UUID pools
    question: What UUID pools exist in my organization?
  - id: CreateUuidpoolPool
    intent: Create a UUID pool
    question: How do I create a new UUID pool with a prefix?
  - id: GetUuidpoolPoolByMoid
    intent: Get one UUID pool
    question: What prefix and blocks does a UUID pool have?
  - id: UpdateUuidpoolPool
    intent: Replace a UUID pool
    question: How do I replace a UUID pool's blocks and prefix?
  - id: PatchUuidpoolPool
    intent: Update a UUID pool
    question: How do I change the prefix on an existing UUID pool?
  - id: DeleteUuidpoolPool
    intent: Delete a UUID pool
    question: How do I delete a UUID pool?
  phrasing_ops: 19
  slug: intersight-uuidpool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The view API from Cisco Intersight — 4 operation(s) for view.
  name: Cisco Intersight View API
  phrasing_intents:
  - id: GetViewHealthStatusList
    intent: List health status view entries
    question: Which health status view entries are available?
  - id: GetViewHealthStatusByMoid
    intent: Get a health status view entry
    question: What is the health status of a specific view entry?
  - id: GetViewServerList
    intent: List server view entries
    question: Which server view entries are available?
  - id: GetViewServerByMoid
    intent: Get a server view entry
    question: What is the server view entry for a given MOID?
  phrasing_ops: 4
  slug: intersight-view-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The virtualization API from Cisco Intersight — 48 operation(s) for virtualization.
  name: Cisco Intersight Virtualization API
  phrasing_intents:
  - id: CreateVirtualizationEsxiConsole
    intent: Open an ESXi console session
    question: How do I open a console session to an ESXi host?
  - id: GetVirtualizationEsxiConsoleList
    intent: List ESXi console sessions
    question: Which ESXi hosts have console sessions open?
  - id: GetVirtualizationEsxiConsoleByMoid
    intent: Get an ESXi console session
    question: What host is an ESXi console session connected to?
  - id: UpdateVirtualizationEsxiConsole
    intent: Replace an ESXi console session
    question: Can I overwrite an existing ESXi console session?
  - id: PatchVirtualizationEsxiConsole
    intent: Update an ESXi console session
    question: Can I change just the host on an existing ESXi console session?
  - id: GetVirtualizationHostList
    intent: List VMware hosts
    question: Which VMware hosts are managed in Intersight?
  - id: GetVirtualizationHostByMoid
    intent: Get a VMware host
    question: What model and serial number does a VMware host have?
  - id: UpdateVirtualizationHost
    intent: Replace a VMware host
    question: Can I overwrite a VMware host's configuration?
  phrasing_ops: 91
  slug: intersight-virtualization-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The vmedia API from Cisco Intersight — 4 operation(s) for vmedia.
  name: Cisco Intersight Vmedia API
  phrasing_intents:
  - id: CreateVmediaPolicy
    intent: Create a virtual media policy
    question: How do I enable virtual media on a server profile?
  - id: GetVmediaPolicyList
    intent: List virtual media policies
    question: Which server profiles have virtual media enabled?
  - id: GetVmediaPolicyByMoid
    intent: Get a virtual media policy
    question: What mappings does a specific virtual media policy have?
  - id: UpdateVmediaPolicy
    intent: Replace a virtual media policy
    question: How do I overwrite a virtual media policy's mappings?
  - id: PatchVmediaPolicy
    intent: Patch a virtual media policy
    question: Can I turn on low-power USB for a virtual media policy?
  - id: DeleteVmediaPolicy
    intent: Delete a virtual media policy
    question: How do I remove a virtual media policy?
  - id: GetVmediaPolicyInventoryList
    intent: List virtual media policy inventories
    question: Which servers have virtual media policies applied?
  - id: GetVmediaPolicyInventoryByMoid
    intent: Get a virtual media policy inventory
    question: What does a single virtual media policy inventory record show?
  phrasing_ops: 8
  slug: intersight-vmedia-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The vmrc API from Cisco Intersight — 2 operation(s) for vmrc.
  name: Cisco Intersight Vmrc API
  phrasing_intents:
  - id: CreateVmrcConsole
    intent: Create a VMRC console connection
    question: How do I set up a new VMRC console connection for a virtual machine?
  - id: GetVmrcConsoleList
    intent: List VMRC console connections
    question: Which VMRC console connections have been configured for remote console access?
  - id: GetVmrcConsoleByMoid
    intent: Get a VMRC console connection
    question: What VMRC console settings are configured for one connection?
  - id: UpdateVmrcConsole
    intent: Replace a VMRC console connection
    question: How do I overwrite a VMRC console connection's settings?
  - id: PatchVmrcConsole
    intent: Patch a VMRC console connection
    question: Can I change just the virtual machine on an existing VMRC console connection?
  phrasing_ops: 5
  slug: intersight-vmrc-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The vnic API from Cisco Intersight — 78 operation(s) for vnic.
  name: Cisco Intersight Vnic API
  phrasing_intents:
  - id: GetVnicEthAdapterPolicyList
    intent: List Ethernet adapter policies
    question: Which Ethernet adapter policies are configured for my vNICs?
  - id: CreateVnicEthAdapterPolicy
    intent: Create an Ethernet adapter policy
    question: How do I create a vNIC Ethernet adapter policy with RSS and interrupt settings?
  - id: GetVnicEthAdapterPolicyByMoid
    intent: Get an Ethernet adapter policy
    question: What RSS and interrupt settings does a specific Ethernet adapter policy have?
  - id: UpdateVnicEthAdapterPolicy
    intent: Replace an Ethernet adapter policy
    question: How do I overwrite an existing Ethernet adapter policy with new settings?
  - id: PatchVnicEthAdapterPolicy
    intent: Patch an Ethernet adapter policy
    question: Can I change just the RSS hash settings of an Ethernet adapter policy?
  - id: DeleteVnicEthAdapterPolicy
    intent: Delete an Ethernet adapter policy
    question: How do I delete a vNIC Ethernet adapter policy?
  - id: GetVnicEthAdapterPolicyInventoryList
    intent: List Ethernet adapter policy inventories
    question: Which Ethernet adapter policy inventories exist for my vNICs?
  - id: GetVnicEthAdapterPolicyInventoryByMoid
    intent: Get an Ethernet adapter policy inventory
    question: What does a particular vNIC Ethernet adapter policy inventory record show?
  phrasing_ops: 138
  slug: intersight-vnic-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The vrf API from Cisco Intersight — 2 operation(s) for vrf.
  name: Cisco Intersight Vrf API
  phrasing_intents:
  - id: GetVrfVrfList
    intent: List VRFs
    question: How do I list all virtual routing and forwarding instances?
  - id: CreateVrfVrf
    intent: Create a VRF
    question: How do I create a new virtual routing and forwarding instance?
  - id: GetVrfVrfByMoid
    intent: Get a VRF
    question: How do I read one VRF by its Moid?
  - id: UpdateVrfVrf
    intent: Replace a VRF
    question: How do I replace a VRF's name and description in one call?
  - id: PatchVrfVrf
    intent: Patch a VRF
    question: How do I change just the description of a VRF?
  - id: DeleteVrfVrf
    intent: Delete a VRF
    question: How do I delete a VRF?
  phrasing_ops: 6
  slug: intersight-vrf-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The webhook API from Cisco Intersight — 4 operation(s) for webhook.
  name: Cisco Intersight Webhook API
  phrasing_intents:
  - id: CreateWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I register a URL to receive Intersight webhook notifications?
  - id: GetWebhookEndpointList
    intent: List webhook endpoints
    question: Which webhook endpoints are configured in Intersight?
  - id: GetWebhookEndpointByMoid
    intent: Get a webhook endpoint
    question: What URL and name does a given webhook endpoint have?
  - id: UpdateWebhookEndpoint
    intent: Replace a webhook endpoint
    question: How do I change the URL of an existing webhook endpoint?
  - id: PatchWebhookEndpoint
    intent: Patch a webhook endpoint
    question: Can I change just the URL of a webhook endpoint without resending everything?
  - id: DeleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop Intersight from sending webhooks to a URL?
  - id: CreateWebhookSchema
    intent: Create a webhook schema
    question: How do I define a new JSON schema for webhook payloads?
  - id: GetWebhookSchemaList
    intent: List webhook schemas
    question: What JSON schemas are available for webhook payloads?
  phrasing_ops: 12
  slug: intersight-webhook-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The workflow API from Cisco Intersight — 58 operation(s) for workflow.
  name: Cisco Intersight Workflow API
  phrasing_intents:
  - id: GetWorkflowAnsibleBatchExecutorList
    intent: List Ansible batch executors
    question: Which Ansible batch executors are configured for running playbooks?
  - id: CreateWorkflowAnsibleBatchExecutor
    intent: Create an Ansible batch executor
    question: How do I create a batch executor that runs Ansible tasks on a list of targets?
  - id: GetWorkflowAnsibleBatchExecutorByMoid
    intent: Get an Ansible batch executor
    question: What task definition does a specific Ansible batch executor use?
  - id: UpdateWorkflowAnsibleBatchExecutor
    intent: Replace an Ansible batch executor
    question: How do I replace an Ansible batch executor's task definition?
  - id: PatchWorkflowAnsibleBatchExecutor
    intent: Update an Ansible batch executor
    question: Can I change just the task definition of an Ansible batch executor?
  - id: DeleteWorkflowAnsibleBatchExecutor
    intent: Delete an Ansible batch executor
    question: How do I remove an Ansible batch executor?
  - id: GetWorkflowBatchApiExecutorList
    intent: List batch API executors
    question: Which batch API executors are set up for running API calls in bulk?
  - id: CreateWorkflowBatchApiExecutor
    intent: Create a batch API executor
    question: How do I create a batch API executor to run API calls in bulk?
  phrasing_ops: 136
  slug: intersight-workflow-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The workload API from Cisco Intersight — 14 operation(s) for workload.
  name: Cisco Intersight Workload API
  phrasing_intents:
  - id: GetWorkloadBlueprintList
    intent: List workload blueprints
    question: Which workload blueprints are available to deploy?
  - id: CreateWorkloadBlueprint
    intent: Create a workload blueprint
    question: How do I create a blueprint to deploy workloads?
  - id: GetWorkloadBlueprintByMoid
    intent: Get a workload blueprint
    question: What are the details of one workload blueprint?
  - id: UpdateWorkloadBlueprint
    intent: Update a workload blueprint with a patch
    question: Can I change the input definition of a workload blueprint?
  - id: PatchWorkloadBlueprint
    intent: Patch a workload blueprint
    question: Can I change just one field of a workload blueprint?
  - id: DeleteWorkloadBlueprint
    intent: Delete a workload blueprint
    question: How do I delete a workload blueprint?
  - id: GetWorkloadClearWorkloadTagList
    intent: List workload clear tags
    question: Which tags clear workloads?
  - id: CreateWorkloadClearWorkloadTag
    intent: Clear workload tags on objects
    question: Can I clear workload tags from a list of objects in one request?
  phrasing_ops: 33
  slug: intersight-workload-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The aaa API from Cisco Intersight — 6 operation(s) for aaa.
  name: Cisco Intersight Aaa API
  phrasing_intents:
  - id: GetAaaAuditRecordList
    intent: List audit log entries
    question: What audit actions have been logged in Intersight?
  - id: GetAaaAuditRecordByMoid
    intent: Get one audit log entry
    question: How do I read a single audit record by its Moid?
  - id: GetAaaRetentionConfigList
    intent: List audit retention configs
    question: Which audit retention configurations exist?
  - id: GetAaaRetentionConfigByMoid
    intent: Get one audit retention config
    question: How do I read a single audit retention configuration?
  - id: GetAaaRetentionPolicyList
    intent: List audit retention policies
    question: Which retention policies are defined for audit logs?
  - id: CreateAaaRetentionPolicy
    intent: Create an audit retention policy
    question: How do I set how long audit logs are kept?
  - id: GetAaaRetentionPolicyByMoid
    intent: Get one audit retention policy
    question: How do I read a single audit retention policy?
  - id: UpdateAaaRetentionPolicy
    intent: Replace an audit retention policy
    question: How do I fully replace an audit retention policy?
  phrasing_ops: 9
  slug: intersight-aaa-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Asset API from Cisco Intersight — 31 operation(s) for asset.
  name: Cisco Intersight Asset API
  phrasing_intents:
  - id: GetAssetClaimTokenList
    intent: List device claim tokens
    question: Which device claim tokens have been issued for my devices?
  - id: CreateAssetClaimToken
    intent: Create a device claim token
    question: How do I generate a claim token for a new device?
  - id: GetAssetClaimTokenByMoid
    intent: Get a device claim token
    question: What is the expiration date of a specific claim token?
  - id: DeleteAssetClaimToken
    intent: Delete a device claim token
    question: How do I revoke a claim token I no longer need?
  - id: GetAssetClusterMemberList
    intent: List cluster members
    question: Which cluster members are registered in Intersight?
  - id: GetAssetClusterMemberByMoid
    intent: Get a cluster member
    question: What is the status of one cluster member?
  - id: GetAssetDeploymentList
    intent: List deployments
    question: Which deployments have been recorded for my devices?
  - id: GetAssetDeploymentByMoid
    intent: Get a deployment
    question: What is the status of one deployment?
  phrasing_ops: 48
  slug: intersight-asset-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Capability API from Cisco Intersight — 116 operation(s) for capability.
  name: Cisco Intersight Capability API
  phrasing_intents:
  - id: GetCapabilityActionsMetaDataList
    intent: List adapter action metadata
    question: What actions can I run on a particular adapter?
  - id: GetCapabilityActionsMetaDataByMoid
    intent: Get one adapter action metadata record
    question: How do I read a single adapter action metadata record by its Moid?
  - id: GetCapabilityAdapterDeprecatedDefList
    intent: List deprecated adapter definitions
    question: Which adapter definitions are deprecated?
  - id: GetCapabilityAdapterDeprecatedDefByMoid
    intent: Get one deprecated adapter definition
    question: How do I read a single deprecated adapter definition by its Moid?
  - id: GetCapabilityAdapterFirmwareRequirementList
    intent: List adapter firmware requirements
    question: What firmware versions are required for a given adapter?
  - id: GetCapabilityAdapterFirmwareRequirementByMoid
    intent: Get one adapter firmware requirement
    question: How do I read a single adapter firmware requirement by its Moid?
  - id: GetCapabilityAdapterUnitDescriptorList
    intent: List adapter unit descriptors
    question: What unit descriptors exist for adapters?
  - id: GetCapabilityAdapterUnitDescriptorByMoid
    intent: Get one adapter unit descriptor
    question: How do I read a single adapter unit descriptor by its Moid?
  phrasing_ops: 116
  slug: intersight-capability-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The certificate management API from Cisco Intersight — 4 operation(s) for certificate management.
  name: Cisco Intersight certificate management API
  phrasing_intents:
  - id: GetCertificatemanagementPolicyList
    intent: List certificate management policies
    question: Which certificate management policies are configured in Intersight?
  - id: CreateCertificatemanagementPolicy
    intent: Create a certificate management policy
    question: How do I create a policy that manages certificates on my servers?
  - id: GetCertificatemanagementPolicyByMoid
    intent: Get a certificate management policy
    question: What certificates and profiles does a specific certificate management policy hold?
  - id: UpdateCertificatemanagementPolicy
    intent: Replace a certificate management policy
    question: How do I overwrite a certificate management policy's certificates?
  - id: PatchCertificatemanagementPolicy
    intent: Patch a certificate management policy
    question: Can I change just the certificates on a certificate management policy?
  - id: DeleteCertificatemanagementPolicy
    intent: Delete a certificate management policy
    question: How do I remove a certificate management policy?
  - id: GetCertificatemanagementPolicyInventoryList
    intent: List certificate management policy inventories
    question: Which certificate management policy inventories exist?
  - id: GetCertificatemanagementPolicyInventoryByMoid
    intent: Get a certificate management policy inventory
    question: What is the current state of a certificate management policy inventory?
  phrasing_ops: 8
  slug: intersight-certificate-management-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Equipment API from Cisco Intersight — 78 operation(s) for equipment.
  name: Cisco Intersight Equipment API
  slug: intersight-equipment-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Feedback API from Cisco Intersight — 2 operation(s) for feedback.
  name: Cisco Intersight Feedback API
  phrasing_intents:
  - id: CreateFeedbackFeedbackPost
    intent: Submit a product feedback post
    question: How do I send feedback about the Intersight UI or API?
  - id: UpdateFeedbackFeedbackPost
    intent: Replace a feedback post
    question: How do I overwrite an existing feedback post entirely?
  - id: PatchFeedbackFeedbackPost
    intent: Patch a feedback post
    question: How do I change just the subject of a feedback post?
  phrasing_ops: 3
  slug: intersight-feedback-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The IAM API from Cisco Intersight — 118 operation(s) for iam.
  name: Cisco Intersight IAM API
  slug: intersight-iam-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The IP Pool API from Cisco Intersight — 16 operation(s) for ip pool.
  name: Cisco Intersight IP Pool API
  phrasing_intents:
  - id: GetIppoolBlockLeaseList
    intent: List IP block leases
    question: Which IP blocks have been leased out of an IP pool?
  - id: GetIppoolBlockLeaseByMoid
    intent: Get an IP block lease
    question: What IP block lease does a given lease MOID refer to?
  - id: GetIppoolIpLeaseList
    intent: List IP address leases from the pool
    question: Which IPv4 addresses have been assigned out of my IP pool?
  - id: GetIppoolIpLeaseByMoid
    intent: Get an IP address lease
    question: What IP address lease does a given lease MOID refer to?
  - id: DeleteIppoolIpLease
    intent: Release an IP address lease
    question: How do I release an IP address lease so it can be reused?
  - id: GetIppoolPoolList
    intent: List IP pools
    question: What IP pools are configured in Intersight?
  - id: CreateIppoolPool
    intent: Create an IP pool
    question: How do I create a new IP pool for an organization?
  - id: GetIppoolPoolByMoid
    intent: Get an IP pool
    question: What are the settings of a specific IP pool?
  phrasing_ops: 25
  slug: intersight-ip-pool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The License API from Cisco Intersight — 30 operation(s) for license.
  name: Cisco Intersight License API
  phrasing_intents:
  - id: GetLicenseAccountLicenseDataList
    intent: List license account data
    question: What license tier and sync status does my Intersight account have?
  - id: GetLicenseAccountLicenseDataByMoid
    intent: Get one license account data record
    question: What is the license state and registration status of a specific account?
  - id: UpdateLicenseAccountLicenseData
    intent: Update license account data via POST
    question: How do I change the default license tier on an account with a POST request?
  - id: PatchLicenseAccountLicenseData
    intent: Patch license account data
    question: Can I patch a single property on an account's license data?
  - id: GetLicenseCustomerOpList
    intent: List license customer operations
    question: What license operations are available for my account?
  - id: GetLicenseCustomerOpByMoid
    intent: Get one license customer operation
    question: What is the administrative state of a license operation?
  - id: UpdateLicenseCustomerOp
    intent: Update a license customer operation
    question: How do I activate license entitlements on an account?
  - id: PatchLicenseCustomerOp
    intent: Activate or update a license customer
    question: Can I change a customer license resource through a JSON Patch?
  phrasing_ops: 62
  slug: intersight-license-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Meta API from Cisco Intersight — 2 operation(s) for meta.
  name: Cisco Intersight Meta API
  phrasing_intents:
  - id: GetMetaDefinitionList
    intent: List meta definition resources
    question: What meta definition resources exist in Intersight?
  - id: GetMetaDefinitionByMoid
    intent: Get a meta definition by MOID
    question: How do I read one meta definition by its MOID?
  phrasing_ops: 2
  slug: intersight-meta-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Notification API from Cisco Intersight — 2 operation(s) for notification.
  name: Cisco Intersight Notification API
  phrasing_intents:
  - id: GetNotificationAccountSubscriptionList
    intent: List notification subscriptions
    question: Which email and webhook subscriptions are set up for notifications?
  - id: CreateNotificationAccountSubscription
    intent: Create a notification subscription
    question: How do I get email notifications when a device goes offline?
  - id: GetNotificationAccountSubscriptionByMoid
    intent: Get a notification subscription
    question: What filters and type does one notification subscription use?
  - id: UpdateNotificationAccountSubscription
    intent: Replace a notification subscription
    question: How do I change the filters on an existing subscription?
  - id: PatchNotificationAccountSubscription
    intent: Patch a notification subscription
    question: Can I change just the description of a subscription?
  - id: DeleteNotificationAccountSubscription
    intent: Delete an account notification subscription
    question: How do I stop an account from receiving notifications through a subscription?
  phrasing_ops: 6
  slug: intersight-notification-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The OAuth API from Cisco Intersight — 4 operation(s) for oauth.
  name: Cisco Intersight OAuth API
  phrasing_intents:
  - id: GetOauthAccessTokenList
    intent: List OAuth access tokens
    question: Which OAuth access tokens have been issued for my Intersight account?
  - id: GetOauthAccessTokenByMoid
    intent: Get an OAuth access token
    question: What scopes and expiration does a specific OAuth access token have?
  - id: DeleteOauthAccessToken
    intent: Revoke an OAuth access token
    question: How do I revoke an OAuth access token that leaked?
  - id: CreateOauthAuthorization
    intent: Create an OAuth authorization
    question: How do I authorize Intersight to call an external repository on my behalf?
  - id: GetOauthAuthorizationList
    intent: List OAuth authorizations
    question: Which OAuth authorizations exist for my account?
  - id: UpdateOauthAuthorization
    intent: Replace an OAuth authorization
    question: How do I overwrite an OAuth authorization with a new username and password?
  - id: PatchOauthAuthorization
    intent: Patch an OAuth authorization
    question: How do I change just the password on an OAuth authorization?
  - id: GetOauthAuthorizationByMoid
    intent: Get an OAuth authorization
    question: What API type and username does a specific OAuth authorization use?
  phrasing_ops: 8
  slug: intersight-oauth-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The On Prem API from Cisco Intersight — 8 operation(s) for on prem.
  name: Cisco Intersight On Prem API
  phrasing_intents:
  - id: GetOnpremApplianceSystemInfoList
    intent: List on-prem appliance system info
    question: What system information is available for my on-prem Intersight appliance?
  - id: GetOnpremApplianceSystemInfoByMoid
    intent: Get on-prem appliance system info
    question: How do I read one appliance system info record by its Moid?
  - id: GetOnpremAuditRecordList
    intent: List on-prem audit records
    question: Which user actions have been logged on my on-prem appliance?
  - id: GetOnpremAuditRecordByMoid
    intent: Get on-prem audit record
    question: How do I read one audit record by its Moid?
  - id: GetOnpremUpgradeList
    intent: List on-prem software upgrades
    question: What software upgrades are scheduled or in progress on my appliance?
  - id: GetOnpremUpgradeByMoid
    intent: Get on-prem software upgrade
    question: How do I read one software upgrade by its Moid?
  - id: UpdateOnpremUpgrade
    intent: Replace a software upgrade record
    question: How do I overwrite a software upgrade record with a full object?
  - id: PatchOnpremUpgrade
    intent: Patch a software upgrade record
    question: How do I change just one field on a software upgrade record?
  phrasing_ops: 12
  slug: intersight-on-prem-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Open API API from Cisco Intersight — 10 operation(s) for open api.
  name: Cisco Intersight Open API
  phrasing_intents:
  - id: GetOpenapiApiMethodMetaList
    intent: List OpenAPI method metadata
    question: Which OpenAPI methods are available for my Intersight organization?
  - id: GetOpenapiApiMethodMetaByMoid
    intent: Get one OpenAPI method metadata entry
    question: What does a single OpenAPI method metadata entry contain?
  - id: DeleteOpenapiApiMethodMeta
    intent: Delete an OpenAPI method metadata entry
    question: Can I delete an OpenAPI method metadata entry?
  - id: GetOpenapiOpenApiSpecificationList
    intent: List OpenAPI specification files
    question: Which OpenAPI specification files have been uploaded?
  - id: CreateOpenapiOpenApiSpecification
    intent: Upload an OpenAPI specification file
    question: How do I upload an OpenAPI specification file to Intersight?
  - id: GetOpenapiOpenApiSpecificationByMoid
    intent: Get one OpenAPI specification file
    question: What are the details of a single OpenAPI specification file?
  - id: UpdateOpenapiOpenApiSpecification
    intent: Replace an OpenAPI specification file
    question: How do I overwrite an existing OpenAPI specification file?
  - id: PatchOpenapiOpenApiSpecification
    intent: Patch an OpenAPI specification file
    question: Can I patch an existing OpenAPI specification file?
  phrasing_ops: 22
  slug: intersight-open-api-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The oprs API from Cisco Intersight — 4 operation(s) for oprs.
  name: Cisco Intersight Oprs API
  phrasing_intents:
  - id: GetOprsDeploymentList
    intent: List agent deployment events
    question: Which agent deployments are reporting events?
  - id: CreateOprsDeployment
    intent: Create an agent deployment event
    question: How do I record an agent deployment event?
  - id: GetOprsDeploymentByMoid
    intent: Get an agent deployment event
    question: What is the status of a specific agent deployment event?
  - id: UpdateOprsDeployment
    intent: Replace an agent deployment event
    question: How do I overwrite an agent deployment event with a full body?
  - id: PatchOprsDeployment
    intent: Patch an agent deployment event
    question: How do I change just the desired replica count on an agent deployment event?
  - id: DeleteOprsDeployment
    intent: Delete an agent deployment event
    question: How do I delete an agent deployment event?
  - id: GetOprsSyncTargetListMessageList
    intent: List sync target list messages
    question: Which sync target list messages have been sent?
  - id: CreateOprsSyncTargetListMessage
    intent: Create a sync target list message
    question: How do I send a sync target list message to an assist?
  phrasing_ops: 12
  slug: intersight-oprs-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Organization API from Cisco Intersight — 2 operation(s) for organization.
  name: Cisco Intersight Organization API
  phrasing_intents:
  - id: CreateOrganizationOrganization
    intent: Create an organization
    question: How do I create a new organization to group my resources?
  - id: GetOrganizationOrganizationList
    intent: List organizations
    question: Which organizations exist under my account?
  - id: UpdateOrganizationOrganization
    intent: Replace an organization
    question: How do I overwrite an organization's description in full?
  - id: PatchOrganizationOrganization
    intent: Patch an organization
    question: Can I change just an organization's description with a JSON patch?
  - id: DeleteOrganizationOrganization
    intent: Delete an organization
    question: How do I delete an organization I no longer use?
  - id: GetOrganizationOrganizationByMoid
    intent: Get an organization
    question: What is the description of one organization?
  phrasing_ops: 6
  slug: intersight-organization-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Partner Integration API from Cisco Intersight — 18 operation(s) for partner integration.
  name: Cisco Intersight Partner Integration API
  phrasing_intents:
  - id: GetPartnerintegrationDcLogsList
    intent: List device connector logs
    question: What logs have been generated by my device connectors?
  - id: GetPartnerintegrationDcLogsByMoid
    intent: Get one device connector log
    question: What does a specific device connector log contain?
  - id: CreatePartnerintegrationDeviceConnector
    intent: Create a device connector recipe
    question: How do I create a new device connector recipe?
  - id: GetPartnerintegrationDeviceConnectorList
    intent: List device connector recipes
    question: Which device connector recipes are configured?
  - id: GetPartnerintegrationDeviceConnectorByMoid
    intent: Get one device connector recipe
    question: What is the build status of a device connector recipe?
  - id: UpdatePartnerintegrationDeviceConnector
    intent: Replace a device connector recipe
    question: How do I overwrite a device connector recipe with a new name?
  - id: PatchPartnerintegrationDeviceConnector
    intent: Patch a device connector recipe
    question: Can I change just the name of a device connector recipe?
  - id: DeletePartnerintegrationDeviceConnector
    intent: Delete a device connector recipe
    question: How do I delete a device connector recipe?
  phrasing_ops: 42
  slug: intersight-partner-integration-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Resource API from Cisco Intersight — 16 operation(s) for resource.
  name: Cisco Intersight Resource API
  phrasing_intents:
  - id: CreateResourceGroup
    intent: Create a resource group
    question: How do I group resources together for RBAC or licensing?
  - id: GetResourceGroupList
    intent: List resource groups
    question: What resource groups are defined in my Intersight account?
  - id: UpdateResourceGroup
    intent: Replace a resource group
    question: How do I replace a resource group's selectors in a POST?
  - id: PatchResourceGroup
    intent: Patch a resource group
    question: How do I change a resource group's description with a JSON patch?
  - id: DeleteResourceGroup
    intent: Delete a resource group
    question: How do I delete a resource group?
  - id: GetResourceGroupByMoid
    intent: Get a resource group
    question: What selectors and type does a specific resource group have?
  - id: GetResourceGroupMemberList
    intent: List members of a resource group
    question: Which resources are members of a resource group?
  - id: GetResourceGroupMemberByMoid
    intent: Get a resource group member
    question: How do I look up the members of a resource group by MOID?
  phrasing_ops: 30
  slug: intersight-resource-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Task API from Cisco Intersight — 16 operation(s) for task.
  name: Cisco Intersight Task API
  phrasing_intents:
  - id: CreateTaskCatalystSdwanScopedInventory
    intent: Inventory a Catalyst SD-WAN device
    question: How do I inventory a Catalyst SD-WAN device for fabric discovery?
  - id: CreateTaskFabricMosScopedInventory
    intent: Inventory a fabric-attached device
    question: How do I inventory a device connected to a fabric switch for discovery?
  - id: CreateTaskHciScopedInventory
    intent: Inventory a HyperFlex HCI cluster
    question: How do I inventory a HyperFlex HCI cluster for discovery?
  - id: CreateTaskHitachiScopedInventory
    intent: Inventory a Hitachi storage device
    question: How do I inventory a Hitachi storage device for discovery?
  - id: CreateTaskHyperFlexManagementScopedInventory
    intent: Inventory a HyperFlex management cluster
    question: How do I inventory a HyperFlex management cluster for discovery?
  - id: CreateTaskHyperflexScopedInventory
    intent: Create a HyperFlex scoped inventory task
    question: How do I start a HyperFlex scoped inventory for a device?
  - id: CreateTaskMdsScopedInventory
    intent: Inventory a Nexus MDS fabric
    question: How do I inventory a Nexus MDS fabric for discovery?
  - id: CreateTaskMdsSystemScopedInventory
    intent: Create a managed disk system scoped inventory task
    question: Can I gather a system-level inventory for a managed disk system?
  phrasing_ops: 16
  slug: intersight-task-api
artifact_total: 426
common:
- group: company
  title: ''
  type: Website
  url: https://intersight.com
- group: other
  href: https://artifacts.apis.io/intersight/capabilities/intersight-capability-edges.yml
  title: Cisco Intersight Business Capability Map
  type: CapabilityMap
  url: capabilities/intersight-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-fabric-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-fabric-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-hyperflex-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-hyperflex-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-kubernetes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-kubernetes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-nexus-insight-advisor-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-nexus-insight-advisor-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-orchestrator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-orchestrator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-server-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-storage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-storage-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-system-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-telemetry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-telemetry-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-virtualization-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-virtualization-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-workflows-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-workflows-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/intersight/security/intersight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intersight-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/intersight/scopes/intersight-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/intersight-scopes.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://intersight.com/apidocs/introduction/overview/
- group: docs
  title: ''
  type: Documentation
  url: https://intersight.com/apidocs/introduction/overview/
- group: docs
  title: ''
  type: APIReference
  url: https://intersight.com/apidocs/apirefs/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/CiscoDevNet/intersight-python
- group: other
  title: ''
  type: Terraform
  url: https://github.com/CiscoDevNet/terraform-provider-intersight
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: build
  href: https://artifacts.apis.io/intersight/packages/intersight-packages.yml
  title: ''
  type: Packages
  url: packages/intersight-packages.yml
- group: build
  href: https://artifacts.apis.io/intersight/packages/intersight-packages.yml
  title: ''
  type: SDKs
  url: packages/intersight-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://github.com/CiscoDevNet/intersight-postman
- group: auth
  href: https://artifacts.apis.io/intersight/well-known/intersight-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intersight-security.txt
- group: agent
  href: https://artifacts.apis.io/intersight/llms/intersight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intersight-llms.txt
- group: design
  href: https://artifacts.apis.io/intersight/conformance/intersight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intersight-conformance.yml
- group: auth
  href: https://artifacts.apis.io/intersight/security/intersight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intersight-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intersight/security/intersight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intersight-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intersight/security/intersight-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/intersight-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/intersight/errors/intersight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intersight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intersight/lifecycle/intersight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/intersight-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.intersight.com/
- group: operate
  href: https://artifacts.apis.io/intersight/lifecycle/intersight-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/intersight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/intersight/conventions/intersight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intersight-conventions.yml
- group: design
  href: https://artifacts.apis.io/intersight/conventions/intersight-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/intersight-conventions.yml
- group: operate
  href: https://artifacts.apis.io/intersight/changelog/intersight-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/intersight-changelog.yml
- group: design
  href: https://artifacts.apis.io/intersight/data-model/intersight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intersight-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/intersight/plans/intersight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intersight-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cisco.com/site/us/en/products/computing/hybrid-cloud-operations/intersight-platform/licensing.html
- group: operate
  href: https://artifacts.apis.io/intersight/rate-limits/intersight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intersight-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/intersight/sandbox/intersight-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/intersight-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/intersight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/intersight/authentication/intersight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intersight-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/learning/tracks/intersight-infra/intersight-rest-api/
- group: operate
  title: ''
  type: Support
  url: https://intersight.com/help
- group: start
  title: ''
  type: SignUp
  url: https://www.cisco.com/go/intersightfreetrial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software/end_user_license_agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
created: '2026-08-19'
description: 'Cisco Intersight is Cisco''s SaaS operations platform for UCS servers, HyperFlex clusters, Nexus fabrics, third-party storage and virtualization, covering provisioning, firmware lifecycle, workload optimization, telemetry and Kubernetes service delivery. Cisco publishes the full OpenAPI 3.0.2 contract for the platform anonymously — 3,963 operations across 2,448 paths and 5,612 schemas, split into twelve per-service documents plus a combined document, served from cdn.intersight.com and refreshed on every production release. Every operation carries a summary, a tag and a unique operationId. The API uses OData-style query semantics ($filter, $top, $skip, $select, $expand, $apply), HTTP-signature or OAuth2 authorization-code authentication with 54 role scopes, RFC 7240 Prefer: respond-async for long-running work, and conditional requests (If-Match / If-None-Match) for lost-update protection.'
finops:
- has_sources: true
  method: derived
  name: Cisco Intersight Finops
  primary_unit: ''
  service_category: ''
  slug: intersight-finops
  template: true
image: https://cdn.intersight.com/components/ucs-an-common/1.0.11-20260717085249663/images/social/socialMediaPreviewImage1024.png
json_schemas:
- name: aaa.AuditRecord.Response
  property_count: 0
  slug: intersight-aaa-audit-record-response
- name: Aaa:Audit Record
  property_count: 36
  slug: intersight-aaa-audit-record
- name: aaa.RetentionConfig.Response
  property_count: 0
  slug: intersight-aaa-retention-config-response
- name: Aaa:Retention Config
  property_count: 16
  slug: intersight-aaa-retention-config
- name: aaa.RetentionPolicy.Response
  property_count: 0
  slug: intersight-aaa-retention-policy-response
- name: Audit Log Retention Policy
  property_count: 19
  slug: intersight-aaa-retention-policy
- name: access.IpAddress.Response
  property_count: 0
  slug: intersight-access-ip-address-response
- name: IP Address Lease Information
  property_count: 9
  slug: intersight-access-ip-address
- name: access.PolicyInventory.Response
  property_count: 0
  slug: intersight-access-policy-inventory-response
- name: Access Policy
  property_count: 10
  slug: intersight-access-policy-inventory
- name: access.Policy.Response
  property_count: 0
  slug: intersight-access-policy-response
- name: Access Policy
  property_count: 11
  slug: intersight-access-policy
- name: Adapter:Ext Eth Interface
  property_count: 17
  slug: intersight-adapter-ext-eth-interface
- name: Adapter:Host Eth Interface
  property_count: 31
  slug: intersight-adapter-host-eth-interface
- name: Adapter:Host Fc Interface
  property_count: 32
  slug: intersight-adapter-host-fc-interface
- name: Adapter:Host Iscsi Interface
  property_count: 24
  slug: intersight-adapter-host-iscsi-interface
- name: Adapter:Unit Expander
  property_count: 16
  slug: intersight-adapter-unit-expander
- name: Adapter:Unit
  property_count: 36
  slug: intersight-adapter-unit
- name: apiproxy.AllowList.Response
  property_count: 0
  slug: intersight-apiproxy-allow-list-response
- name: Apiproxy:Allow List
  property_count: 17
  slug: intersight-apiproxy-allow-list
- name: Appliance:Device Claim
  property_count: 30
  slug: intersight-appliance-device-claim
- name: Appliance:Device State
  property_count: 36
  slug: intersight-appliance-device-state
- name: Appliance:Image Bundle
  property_count: 40
  slug: intersight-appliance-image-bundle
- name: Appliance:Node Op Status
  property_count: 30
  slug: intersight-appliance-node-op-status
- name: Appliance:System Info
  property_count: 26
  slug: intersight-appliance-system-info
- name: Appliance:Upgrade
  property_count: 43
  slug: intersight-appliance-upgrade
- name: Asset:Deployment Device
  property_count: 31
  slug: intersight-asset-deployment-device
- name: Asset:Deployment
  property_count: 27
  slug: intersight-asset-deployment
- name: Asset:Device Contract Information
  property_count: 45
  slug: intersight-asset-device-contract-information
- name: Asset:Device Contract Notification
  property_count: 42
  slug: intersight-asset-device-contract-notification
- name: Asset:Device Registration
  property_count: 49
  slug: intersight-asset-device-registration
- name: Asset:Target
  property_count: 40
  slug: intersight-asset-target
- name: auditd.Policy.Response
  property_count: 0
  slug: intersight-auditd-policy-response
- name: AuditD Policy
  property_count: 22
  slug: intersight-auditd-policy
- name: Bios:Boot Mode
  property_count: 10
  slug: intersight-bios-boot-mode
- name: BIOS
  property_count: 478
  slug: intersight-bios-policy
- name: Bios:System Boot Order
  property_count: 17
  slug: intersight-bios-system-boot-order
- name: Bios:Token Settings
  property_count: 12
  slug: intersight-bios-token-settings
- name: Bios:Unit
  property_count: 20
  slug: intersight-bios-unit
- name: Bios:Vf Select Memory Ras Configuration
  property_count: 11
  slug: intersight-bios-vf-select-memory-ras-configuration
- name: Boot:Device Boot Mode
  property_count: 10
  slug: intersight-boot-device-boot-mode
- name: Boot:Device Boot Security
  property_count: 9
  slug: intersight-boot-device-boot-security
- name: Boot:Iscsi Device
  property_count: 19
  slug: intersight-boot-iscsi-device
- name: Boot:Pch Storage Device
  property_count: 19
  slug: intersight-boot-pch-storage-device
- name: Boot Order
  property_count: 8
  slug: intersight-boot-precision-policy
- name: Boot:Vmedia Device
  property_count: 19
  slug: intersight-boot-vmedia-device
- name: Bulk:Export
  property_count: 40
  slug: intersight-bulk-export
- name: Bulk:Exported Item
  property_count: 31
  slug: intersight-bulk-exported-item
- name: Bulk:Mo Deep Cloner
  property_count: 23
  slug: intersight-bulk-mo-deep-cloner
- name: Bulk:Request
  property_count: 35
  slug: intersight-bulk-request
- name: Bulk:Result
  property_count: 29
  slug: intersight-bulk-result
- name: Bulk:Sub Request Obj
  property_count: 30
  slug: intersight-bulk-sub-request-obj
- name: Capability:Actions Meta Data
  property_count: 11
  slug: intersight-capability-actions-meta-data
- name: Capability:Adapter Unit Descriptor
  property_count: 25
  slug: intersight-capability-adapter-unit-descriptor
- name: Capability:Server Actions Meta
  property_count: 6
  slug: intersight-capability-server-actions-meta
- name: Capability:Storage Controllers Meta Data
  property_count: 11
  slug: intersight-capability-storage-controllers-meta-data
- name: Capability:Switch Capability
  property_count: 45
  slug: intersight-capability-switch-capability
- name: Catalystsdwan:Interface
  property_count: 18
  slug: intersight-catalystsdwan-interface
- name: Catalystsdwan:Physical Port
  property_count: 23
  slug: intersight-catalystsdwan-physical-port
- name: Catalystsdwan:Port Channel
  property_count: 16
  slug: intersight-catalystsdwan-port-channel
- name: Catalystsdwan:Vedge Device
  property_count: 15
  slug: intersight-catalystsdwan-vedge-device
- name: Catalystsdwan:Vlan
  property_count: 11
  slug: intersight-catalystsdwan-vlan
- name: Catalystsdwan:Wan Edge Device
  property_count: 29
  slug: intersight-catalystsdwan-wan-edge-device
- name: Chassis:Config Change Detail
  property_count: 4
  slug: intersight-chassis-config-change-detail
- name: Chassis:Config Import
  property_count: 9
  slug: intersight-chassis-config-import
- name: Chassis:Config Result Entry
  property_count: 3
  slug: intersight-chassis-config-result-entry
- name: IOM Profile
  property_count: 8
  slug: intersight-chassis-iom-profile
- name: Chassis Profile
  property_count: 18
  slug: intersight-chassis-profile
- name: Chassis Profile Template
  property_count: 7
  slug: intersight-chassis-profile-template
- name: cli.CliPolicy.Response
  property_count: 0
  slug: intersight-cli-cli-policy-response
- name: Cli:Cli Policy
  property_count: 17
  slug: intersight-cli-cli-policy
- name: Cloud:Collect Inventory
  property_count: 17
  slug: intersight-cloud-collect-inventory
- name: cloud.TfcAgentpool.Response
  property_count: 0
  slug: intersight-cloud-tfc-agentpool-response
- name: Cloud:Tfc Agentpool
  property_count: 20
  slug: intersight-cloud-tfc-agentpool
- name: cloud.TfcOrganization.Response
  property_count: 0
  slug: intersight-cloud-tfc-organization-response
- name: Cloud:Tfc Organization
  property_count: 24
  slug: intersight-cloud-tfc-organization
- name: Cloud:Tfc Workspace
  property_count: 23
  slug: intersight-cloud-tfc-workspace
- name: comm.HttpProxyPolicy.Response
  property_count: 0
  slug: intersight-comm-http-proxy-policy-response
- name: HTTP Proxy
  property_count: 9
  slug: intersight-comm-http-proxy-policy
- name: comm.TagDefinition.Response
  property_count: 0
  slug: intersight-comm-tag-definition-response
- name: Comm:Tag Definition
  property_count: 11
  slug: intersight-comm-tag-definition
- name: Compute:Blade
  property_count: 98
  slug: intersight-compute-blade
- name: Compute:Board
  property_count: 34
  slug: intersight-compute-board
- name: PhysicalSummary
  property_count: 65
  slug: intersight-compute-physical-summary
- name: Compute:Rack Unit
  property_count: 104
  slug: intersight-compute-rack-unit
- name: Compute:Server Power Parameters
  property_count: 13
  slug: intersight-compute-server-power-parameters
- name: Server Settings
  property_count: 32
  slug: intersight-compute-server-setting
- name: Cond:Alarm
  property_count: 43
  slug: intersight-cond-alarm
- name: Alarm Suppression
  property_count: 26
  slug: intersight-cond-alarm-suppression
- name: Cond:Custom Hcl Baseline
  property_count: 31
  slug: intersight-cond-custom-hcl-baseline
- name: Cond:Custom Hcl Status
  property_count: 33
  slug: intersight-cond-custom-hcl-status
- name: Cond:Hcl Status Detail
  property_count: 32
  slug: intersight-cond-hcl-status-detail
- name: Cond:Hcl Status
  property_count: 39
  slug: intersight-cond-hcl-status
- name: connectorpack.ConnectorPackUpgrade.Response
  property_count: 0
  slug: intersight-connectorpack-connector-pack-upgrade-response
- name: Connectorpack:Connector Pack Upgrade
  property_count: 5
  slug: intersight-connectorpack-connector-pack-upgrade
- name: connectorpack.UpgradeImpact.Response
  property_count: 0
  slug: intersight-connectorpack-upgrade-impact-response
- name: Connectorpack:Upgrade Impact
  property_count: 6
  slug: intersight-connectorpack-upgrade-impact
- name: console.ConsoleConfig.Response
  property_count: 0
  slug: intersight-console-console-config-response
- name: Console:Console Config
  property_count: 8
  slug: intersight-console-console-config
- name: Convergedinfra:Adapter Compliance Details
  property_count: 14
  slug: intersight-convergedinfra-adapter-compliance-details
- name: Convergedinfra:Pod Compliance Info
  property_count: 7
  slug: intersight-convergedinfra-pod-compliance-info
- name: Convergedinfra:Pod
  property_count: 12
  slug: intersight-convergedinfra-pod
- name: Convergedinfra:Server Compliance Details
  property_count: 15
  slug: intersight-convergedinfra-server-compliance-details
- name: Convergedinfra:Storage Compliance Details
  property_count: 12
  slug: intersight-convergedinfra-storage-compliance-details
- name: Convergedinfra:Switch Compliance Details
  property_count: 11
  slug: intersight-convergedinfra-switch-compliance-details
- name: coremanagement.CoreFile.Response
  property_count: 0
  slug: intersight-coremanagement-core-file-response
- name: Coremanagement:Core File
  property_count: 28
  slug: intersight-coremanagement-core-file
- name: coremanagement.Download.Response
  property_count: 0
  slug: intersight-coremanagement-download-response
- name: Coremanagement:Download
  property_count: 16
  slug: intersight-coremanagement-download
- name: crd.CustomResource.Response
  property_count: 0
  slug: intersight-crd-custom-resource-response
- name: Crd:Custom Resource
  property_count: 12
  slug: intersight-crd-custom-resource
- name: CsvFile
  property_count: 0
  slug: intersight-csv-file
- name: deviceconnector.Policy.Response
  property_count: 0
  slug: intersight-deviceconnector-policy-response
- name: Device Connector
  property_count: 5
  slug: intersight-deviceconnector-policy
- name: Dnac:Fabric Site
  property_count: 8
  slug: intersight-dnac-fabric-site
- name: Energy:Daily Metrics
  property_count: 0
  slug: intersight-energy-daily-metrics
- name: Energy:Metrics
  property_count: 0
  slug: intersight-energy-metrics
- name: Equipment:Chassis
  property_count: 50
  slug: intersight-equipment-chassis
- name: Equipment:Enclosure Element
  property_count: 24
  slug: intersight-equipment-enclosure-element
- name: Equipment:Expander Module
  property_count: 23
  slug: intersight-equipment-expander-module
- name: Equipment:Fan Module
  property_count: 29
  slug: intersight-equipment-fan-module
- name: Equipment:Fan
  property_count: 26
  slug: intersight-equipment-fan
- name: Equipment:Psu
  property_count: 32
  slug: intersight-equipment-psu
- name: Ether:Host Port
  property_count: 31
  slug: intersight-ether-host-port
- name: Ether:Inter Switch Port
  property_count: 24
  slug: intersight-ether-inter-switch-port
- name: Ether:Lan Port
  property_count: 8
  slug: intersight-ether-lan-port
- name: Ether:Network Port
  property_count: 14
  slug: intersight-ether-network-port
- name: Ether:Physical Port
  property_count: 36
  slug: intersight-ether-physical-port
- name: Ether:Port Channel
  property_count: 27
  slug: intersight-ether-port-channel
- name: ExcelFile
  property_count: 0
  slug: intersight-excel-file
- name: externalsite.Authorization.Response
  property_count: 0
  slug: intersight-externalsite-authorization-response
- name: Externalsite:Authorization
  property_count: 21
  slug: intersight-externalsite-authorization
- name: MACsec
  property_count: 13
  slug: intersight-fabric-mac-sec-policy
- name: Fabric:Net Flow Exporter
  property_count: 14
  slug: intersight-fabric-net-flow-exporter
- name: Switch Cluster Profile
  property_count: 20
  slug: intersight-fabric-switch-cluster-profile
- name: Switch Cluster Profile Template
  property_count: 11
  slug: intersight-fabric-switch-cluster-profile-template
- name: Switch Control
  property_count: 18
  slug: intersight-fabric-switch-control-policy
- name: Switch Profile
  property_count: 19
  slug: intersight-fabric-switch-profile
- name: fault.Instance.Response
  property_count: 0
  slug: intersight-fault-instance-response
- name: Fault:Instance
  property_count: 24
  slug: intersight-fault-instance
- name: fc.Neighbor.Response
  property_count: 0
  slug: intersight-fc-neighbor-response
- name: Fc:Neighbor
  property_count: 12
  slug: intersight-fc-neighbor
- name: fc.PhysicalPort.Response
  property_count: 0
  slug: intersight-fc-physical-port-response
- name: Fc:Physical Port
  property_count: 29
  slug: intersight-fc-physical-port
- name: fc.PortChannel.Response
  property_count: 0
  slug: intersight-fc-port-channel-response
- name: Fc:Port Channel
  property_count: 19
  slug: intersight-fc-port-channel
- name: Fcpool:Fc Block
  property_count: 5
  slug: intersight-fcpool-fc-block
- name: Fcpool:Lease
  property_count: 10
  slug: intersight-fcpool-lease
- name: Fcpool:Pool Member
  property_count: 8
  slug: intersight-fcpool-pool-member
- name: Fcpool:Pool
  property_count: 7
  slug: intersight-fcpool-pool
- name: Fcpool:Reservation
  property_count: 9
  slug: intersight-fcpool-reservation
- name: Fcpool:Universe
  property_count: 3
  slug: intersight-fcpool-universe
- name: Feedback:Feedback Post
  property_count: 17
  slug: intersight-feedback-feedback-post
- name: Firmware:Firmware Summary
  property_count: 9
  slug: intersight-firmware-firmware-summary
- name: Firmware:Running Firmware
  property_count: 21
  slug: intersight-firmware-running-firmware
- name: Firmware:Switch Upgrade
  property_count: 20
  slug: intersight-firmware-switch-upgrade
- name: Firmware:Upgrade Impact
  property_count: 17
  slug: intersight-firmware-upgrade-impact
- name: Firmware:Upgrade
  property_count: 18
  slug: intersight-firmware-upgrade
- name: Firmware:Upgrade Status
  property_count: 17
  slug: intersight-firmware-upgrade-status
- name: fmc.DeviceHaPair.Response
  property_count: 0
  slug: intersight-fmc-device-ha-pair-response
- name: Fmc:Device Ha Pair
  property_count: 6
  slug: intersight-fmc-device-ha-pair
- name: Fmc:Device
  property_count: 6
  slug: intersight-fmc-device
- name: Fmc:Domain
  property_count: 5
  slug: intersight-fmc-domain
- name: fmc.PhysicalInterface.Response
  property_count: 0
  slug: intersight-fmc-physical-interface-response
- name: Fmc:Physical Interface
  property_count: 7
  slug: intersight-fmc-physical-interface
- name: forecast.Catalog.Response
  property_count: 0
  slug: intersight-forecast-catalog-response
- name: Forecast:Catalog
  property_count: 5
  slug: intersight-forecast-catalog
- name: forecast.Definition.Response
  property_count: 0
  slug: intersight-forecast-definition-response
- name: Forecast:Definition
  property_count: 9
  slug: intersight-forecast-definition
- name: forecast.Instance.Response
  property_count: 0
  slug: intersight-forecast-instance-response
- name: Forecast:Instance
  property_count: 15
  slug: intersight-forecast-instance
- name: Graphics:Card
  property_count: 43
  slug: intersight-graphics-card
- name: Graphics:Controller
  property_count: 18
  slug: intersight-graphics-controller
- name: Hci:Ahv Vm
  property_count: 58
  slug: intersight-hci-ahv-vm
- name: Hci:Cluster
  property_count: 73
  slug: intersight-hci-cluster
- name: Hci:Disk
  property_count: 54
  slug: intersight-hci-disk
- name: Hci:Node
  property_count: 76
  slug: intersight-hci-node
- name: Hci:Storage Container
  property_count: 44
  slug: intersight-hci-storage-container
- name: Hci:Virtual Gpu
  property_count: 36
  slug: intersight-hci-virtual-gpu
- name: Hcl:Compatibility Status
  property_count: 17
  slug: intersight-hcl-compatibility-status
- name: Hcl:Data Import Log
  property_count: 23
  slug: intersight-hcl-data-import-log
- name: Hcl:Exempted Catalog
  property_count: 26
  slug: intersight-hcl-exempted-catalog
- name: Hyperflex Software Compatibility Information
  property_count: 24
  slug: intersight-hcl-hyperflex-software-compatibility-info
- name: Hardware Catalog Information for HyperFlex Server
  property_count: 22
  slug: intersight-hcl-server-hw-catalog-info
- name: Hcl:Supported Driver Name
  property_count: 18
  slug: intersight-hcl-supported-driver-name
- name: HyperFlex Cluster Profile
  property_count: 37
  slug: intersight-hyperflex-cluster-profile
- name: Hyperflex:Cluster
  property_count: 46
  slug: intersight-hyperflex-cluster
- name: Hyperflex:Drive
  property_count: 20
  slug: intersight-hyperflex-drive
- name: Hyperflex:Node
  property_count: 26
  slug: intersight-hyperflex-node
- name: Hyperflex:Storage Container
  property_count: 20
  slug: intersight-hyperflex-storage-container
- name: DNS, NTP and Timezone
  property_count: 8
  slug: intersight-hyperflex-sys-config-policy
- name: Iaas:Connector Pack
  property_count: 9
  slug: intersight-iaas-connector-pack
- name: Iaas:Device Status
  property_count: 14
  slug: intersight-iaas-device-status
- name: Iaas:Diagnostic Messages
  property_count: 11
  slug: intersight-iaas-diagnostic-messages
- name: Iaas:Service Request
  property_count: 12
  slug: intersight-iaas-service-request
- name: Iaas:Ucsd Info
  property_count: 20
  slug: intersight-iaas-ucsd-info
- name: Iaas:Ucsd Managed Infra
  property_count: 14
  slug: intersight-iaas-ucsd-managed-infra
- name: Iam:Account
  property_count: 32
  slug: intersight-iam-account
- name: Iam:Api Key
  property_count: 30
  slug: intersight-iam-api-key
- name: App Registration
  property_count: 44
  slug: intersight-iam-app-registration
- name: Iam:End Point Privilege
  property_count: 19
  slug: intersight-iam-end-point-privilege
- name: Iam:End Point Role
  property_count: 21
  slug: intersight-iam-end-point-role
- name: User
  property_count: 36
  slug: intersight-iam-user
- name: Inventory:Device Info
  property_count: 11
  slug: intersight-inventory-device-info
- name: Inventory:Dn Mo Binding
  property_count: 6
  slug: intersight-inventory-dn-mo-binding
- name: inventory.GenericInventoryHolder.Response
  property_count: 0
  slug: intersight-inventory-generic-inventory-holder-response
- name: Inventory:Generic Inventory Holder
  property_count: 11
  slug: intersight-inventory-generic-inventory-holder
- name: Inventory:Generic Inventory
  property_count: 11
  slug: intersight-inventory-generic-inventory
- name: Inventory:Request
  property_count: 4
  slug: intersight-inventory-request
- name: ipmioverlan.PolicyInventory.Response
  property_count: 0
  slug: intersight-ipmioverlan-policy-inventory-response
- name: IPMI Over LAN
  property_count: 7
  slug: intersight-ipmioverlan-policy-inventory
- name: ipmioverlan.Policy.Response
  property_count: 0
  slug: intersight-ipmioverlan-policy-response
- name: IPMI Over LAN
  property_count: 8
  slug: intersight-ipmioverlan-policy
- name: Iqnpool:Block
  property_count: 6
  slug: intersight-iqnpool-block
- name: Iqnpool:Lease
  property_count: 12
  slug: intersight-iqnpool-lease
- name: Iqnpool:Pool Member
  property_count: 11
  slug: intersight-iqnpool-pool-member
- name: Iqnpool:Pool
  property_count: 7
  slug: intersight-iqnpool-pool
- name: Iqnpool:Reservation
  property_count: 11
  slug: intersight-iqnpool-reservation
- name: Iqnpool:Universe
  property_count: 3
  slug: intersight-iqnpool-universe
- name: iwotenant.MaintenanceNotification.Response
  property_count: 0
  slug: intersight-iwotenant-maintenance-notification-response
- name: Iwotenant:Maintenance Notification
  property_count: 22
  slug: intersight-iwotenant-maintenance-notification
- name: Iwotenant:Migrate
  property_count: 19
  slug: intersight-iwotenant-migrate
- name: iwotenant.TenantCustomization.Response
  property_count: 0
  slug: intersight-iwotenant-tenant-customization-response
- name: Iwotenant:Tenant Customization
  property_count: 23
  slug: intersight-iwotenant-tenant-customization
- name: Iwotenant:Tenant Status
  property_count: 19
  slug: intersight-iwotenant-tenant-status
- name: Virtual KVM
  property_count: 9
  slug: intersight-kvm-policy-inventory
- name: Virtual KVM
  property_count: 10
  slug: intersight-kvm-policy
- name: Kvm:Session
  property_count: 10
  slug: intersight-kvm-session
- name: Kvm:Tunnel
  property_count: 5
  slug: intersight-kvm-tunnel
- name: kvm.TunneledKvmPolicy.Response
  property_count: 0
  slug: intersight-kvm-tunneled-kvm-policy-response
- name: Kvm:Tunneled Kvm Policy
  property_count: 5
  slug: intersight-kvm-tunneled-kvm-policy
- name: License:Account License Data
  property_count: 57
  slug: intersight-license-account-license-data
- name: License:License Info
  property_count: 35
  slug: intersight-license-license-info
- name: ls.ServiceProfile.Response
  property_count: 0
  slug: intersight-ls-service-profile-response
- name: Ls:Service Profile
  property_count: 13
  slug: intersight-ls-service-profile
- name: Macpool:Id Block
  property_count: 5
  slug: intersight-macpool-id-block
- name: Macpool:Lease
  property_count: 9
  slug: intersight-macpool-lease
- name: Macpool:Pool Member
  property_count: 8
  slug: intersight-macpool-pool-member
- name: Macpool:Pool
  property_count: 6
  slug: intersight-macpool-pool
- name: Macpool:Reservation
  property_count: 9
  slug: intersight-macpool-reservation
- name: Macpool:Universe
  property_count: 3
  slug: intersight-macpool-universe
- name: management.Controller.Response
  property_count: 0
  slug: intersight-management-controller-response
- name: Management:Controller
  property_count: 25
  slug: intersight-management-controller
- name: management.Entity.Response
  property_count: 0
  slug: intersight-management-entity-response
- name: Management:Entity
  property_count: 13
  slug: intersight-management-entity
- name: management.Interface.Response
  property_count: 0
  slug: intersight-management-interface-response
- name: Management:Interface
  property_count: 24
  slug: intersight-management-interface
- name: Memory:Array
  property_count: 26
  slug: intersight-memory-array
- name: Memory:Persistent Memory Config Result
  property_count: 13
  slug: intersight-memory-persistent-memory-config-result
- name: Memory:Persistent Memory Configuration
  property_count: 17
  slug: intersight-memory-persistent-memory-configuration
- name: Persistent Memory
  property_count: 9
  slug: intersight-memory-persistent-memory-policy
- name: Memory:Persistent Memory Region
  property_count: 18
  slug: intersight-memory-persistent-memory-region
- name: Memory:Persistent Memory Unit
  property_count: 48
  slug: intersight-memory-persistent-memory-unit
- name: Meraki:Device
  property_count: 7
  slug: intersight-meraki-device
- name: Meraki:Network
  property_count: 9
  slug: intersight-meraki-network
- name: meraki.Organization.Response
  property_count: 0
  slug: intersight-meraki-organization-response
- name: Meraki:Organization
  property_count: 5
  slug: intersight-meraki-organization
- name: Meraki:Port Profile
  property_count: 5
  slug: intersight-meraki-port-profile
- name: Meraki:Tag
  property_count: 7
  slug: intersight-meraki-tag
- name: meta.Definition.Response
  property_count: 0
  slug: intersight-meta-definition-response
- name: Meta:Definition
  property_count: 33
  slug: intersight-meta-definition
- name: metrics.Configuration.Response
  property_count: 0
  slug: intersight-metrics-configuration-response
- name: Metrics:Configuration
  property_count: 21
  slug: intersight-metrics-configuration
- name: metrics.MetricsExploration.Response
  property_count: 0
  slug: intersight-metrics-metrics-exploration-response
- name: Metrics:Metrics Exploration
  property_count: 24
  slug: intersight-metrics-metrics-exploration
- name: metrics.ResourceConfiguration.Response
  property_count: 0
  slug: intersight-metrics-resource-configuration-response
- name: Metrics:Resource Configuration
  property_count: 18
  slug: intersight-metrics-resource-configuration
- name: Mgmt:Config Backup Instance
  property_count: 34
  slug: intersight-mgmt-config-backup-instance
- name: Mgmt:Config Backup Operation
  property_count: 36
  slug: intersight-mgmt-config-backup-operation
- name: Mgmt:Config Category Summary
  property_count: 20
  slug: intersight-mgmt-config-category-summary
- name: Mgmt:Config Restore Operation
  property_count: 33
  slug: intersight-mgmt-config-restore-operation
- name: Mgmt:Org Backup Operation
  property_count: 22
  slug: intersight-mgmt-org-backup-operation
- name: Mgmt:Org Restore Operation
  property_count: 23
  slug: intersight-mgmt-org-restore-operation
- name: monitoring.HealthStatus.Response
  property_count: 0
  slug: intersight-monitoring-health-status-response
- name: Monitoring:Health Status
  property_count: 20
  slug: intersight-monitoring-health-status
- name: Network:Element
  property_count: 109
  slug: intersight-network-element
- name: ElementSummary
  property_count: 89
  slug: intersight-network-element-summary
- name: Network:Interface List
  property_count: 21
  slug: intersight-network-interface-list
- name: Network:Secure Router
  property_count: 25
  slug: intersight-network-secure-router
- name: Network:Vethernet
  property_count: 15
  slug: intersight-network-vethernet
- name: Network:Vfc
  property_count: 15
  slug: intersight-network-vfc
- name: networkconfig.PolicyInventory.Response
  property_count: 0
  slug: intersight-networkconfig-policy-inventory-response
- name: Network Connectivity
  property_count: 12
  slug: intersight-networkconfig-policy-inventory
- name: networkconfig.Policy.Response
  property_count: 0
  slug: intersight-networkconfig-policy-response
- name: Network Connectivity
  property_count: 14
  slug: intersight-networkconfig-policy
- name: Niaapi:Nia Metadata
  property_count: 7
  slug: intersight-niaapi-nia-metadata
- name: Niaapi:Nib Metadata
  property_count: 7
  slug: intersight-niaapi-nib-metadata
- name: Niaapi:Puv Script Downloader
  property_count: 4
  slug: intersight-niaapi-puv-script-downloader
- name: Niaapi:Sn Validator Metadata
  property_count: 5
  slug: intersight-niaapi-sn-validator-metadata
- name: Niaapi:Upgrade Assist File
  property_count: 4
  slug: intersight-niaapi-upgrade-assist-file
- name: Niaapi:Version Regex
  property_count: 5
  slug: intersight-niaapi-version-regex
- name: PatchDocument
  property_count: 4
  slug: intersight-patch-document
jsonld:
- class_count: 33
  name: Intersight Context
  property_count: 76
  slug: intersight-context
layout: provider
modified: '2026-09-16'
name: Cisco Intersight
nav: Providers
network: true
overview: 'Cisco Intersight publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 117 APIs, including Access API, Adapter API, Apiproxy API, and 114 more. Tagged areas include Infrastructure, Cloud Operations, Data Center, Compute, and Networking.


  The Cisco Intersight catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cisco Intersight''s developer surface includes developer portal, documentation, API reference, changelog, pricing, sandbox, authentication, and 43 more developer resources.'
plans:
- name: Cisco Intersight Plans Pricing
  plan_count: 2
  slug: intersight-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Cisco Intersight Rate Limits
  slug: intersight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Cisco Intersight API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: intersight-rules
scopes:
- name: Cisco Intersight Scopes
  scope_count: 3317
  slug: intersight-scopes
  summary_line: 3317 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.13
      facet: regulatory
      mean: 15.1
      score: 42.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.74
  coverage:
    artifact_dirs: 39
    catalog_earned: 58.5
    catalog_earned_first_party: 8.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 72.0
    developer_ergonomics: 73.8
    discoverability: 69.6
    operational_transparency: 50.0
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 117
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intersight/intersight-2026-09-02T145914.png
security:
- kind: authentication
  name: Cisco Intersight Authentication
  slug: intersight-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Cisco Intersight Domain Security
  slug: intersight-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Cisco Intersight Vulnerability Disclosure
  slug: intersight-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Cisco Intersight Trust Center
  slug: intersight-trust-center
  summary_line: trust center published
skill_count: 6
skills:
- name: intersight-alarm-triage
  slug: intersight-alarm-triage
  url: https://artifacts.apis.io/intersight/skills/intersight-alarm-triage.md
- name: intersight-api-key-and-signing
  slug: intersight-api-key-and-signing
  url: https://artifacts.apis.io/intersight/skills/intersight-api-key-and-signing.md
- name: intersight-firmware-upgrade
  slug: intersight-firmware-upgrade
  url: https://artifacts.apis.io/intersight/skills/intersight-firmware-upgrade.md
- name: intersight-fleet-inventory
  slug: intersight-fleet-inventory
  url: https://artifacts.apis.io/intersight/skills/intersight-fleet-inventory.md
- name: intersight-server-profile-deploy
  slug: intersight-server-profile-deploy
  url: https://artifacts.apis.io/intersight/skills/intersight-server-profile-deploy.md
- name: intersight-workflow-execute
  slug: intersight-workflow-execute
  url: https://artifacts.apis.io/intersight/skills/intersight-workflow-execute.md
slug: intersight
tags:
- Infrastructure
- Cloud Operations
- Data Center
- Compute
- Networking
- Enterprise
- Storage
- Virtualization
- Kubernetes
- Orchestration
- Telemetry
- Firmware Management
- Virtual Machines
website: https://intersight.com
---
