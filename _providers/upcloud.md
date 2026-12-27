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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 260
  human_in_the_loop: 8
  name: UpCloud Agentic Access
  operation_count: 487
  slug: upcloud-agentic-access
  summary_line: 487 operations · 260 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Account management and authentication
  name: UpCloud Account API
  phrasing_intents:
  - id: accountDetails
    intent: Get my account details
    question: What account details are available for the user I'm authenticated as?
  - id: getMonthlyDetailedBillingSummary
    intent: Get a monthly billing summary with resource details
    question: How much did each of my resources cost last month?
  - id: getMonthlyBillingSummary
    intent: Get a monthly billing summary
    question: How much did my account cost last month?
  - id: getCurrentNetworkUsage
    intent: Get the latest network transfer pool usage
    question: How much network transfer pool have I used recently?
  - id: listAccounts
    intent: List my main account and subaccounts
    question: Which subaccounts belong to my main account?
  - id: createMSLMASigningLink
    intent: Create a Microsoft LMA signing link
    question: How do I create a signing link for Microsoft LMA?
  - id: getAccountNetworkTopUsage
    intent: Get the top network usage by resource
    question: Which resources used the most network transfer in a period?
  - id: getAccountNetworkUsage
    intent: Get network transfer statistics
    question: How much network transfer has my account used?
  phrasing_ops: 13
  slug: upcloud-account-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: 'UpCloud API calls can be authenticated with HTTP Bearer (token) authentication. The token API requests below allow creation, management and deletion of bearer tokens. The bearer token can be used for '
  name: UpCloud Account Tokens API
  phrasing_intents:
  - id: listTokens
    intent: List my API tokens
    question: Which API tokens have I created for my account?
  - id: createToken
    intent: Create an API token
    question: How do I generate a new API token for my account?
  - id: getToken
    intent: Get an API token's details
    question: When does a particular API token expire?
  - id: revokeToken
    intent: Revoke an API token
    question: How do I revoke an API token I no longer trust?
  phrasing_ops: 4
  slug: upcloud-account-tokens-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: The Audit Log Service API allows customers to query and export their audit logs. Audit logs track all actions performed on customer accounts, including resource creation, modification, and deletion. T
  name: UpCloud Audit Logs API
  phrasing_intents:
  - id: listAuditLogs
    intent: List audit log events
    question: Who changed what in my account and when?
  - id: exportAuditLogs
    intent: Export audit logs
    question: Can I download all my audit logs as CSV or JSON?
  - id: getAuditLog
    intent: Get one audit log event
    question: What exactly happened in a single audit log event?
  - id: getFilterOptions
    intent: List filter options for audit logs
    question: Which actions, origins and resource types can I filter audit logs by?
  phrasing_ops: 4
  slug: upcloud-audit-logs-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Currency management
  name: UpCloud Currency API
  phrasing_intents:
  - id: listCurrencies
    intent: List supported currencies and exchange rates
    question: Which currencies can I bill in and what are their exchange rates?
  phrasing_ops: 1
  slug: upcloud-currency-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: A Managed Database is a database-as-a-service that lets customers use a database without setting up servers or database software. The service configuration defines high availability, resources, the da
  name: UpCloud Database API
  phrasing_intents:
  - id: listDatabaseTypes
    intent: List database types and their plans
    question: Which database types and plans are available for Managed Databases?
  - id: listDatabasePlans
    intent: List componentised database plans
    question: What componentised database plans are available for PostgreSQL and MySQL?
  - id: getDatabaseType
    intent: Get details of a database type
    question: What plans and zones support a given database type?
  - id: listDatabases
    intent: List Managed Database services
    question: Which Managed Database services do I have?
  - id: createDatabase
    intent: Create a Managed Database instance
    question: How do I spin up a new PostgreSQL or MySQL database?
  - id: getDatabase
    intent: Get a Managed Database service
    question: What are the details of one Managed Database service?
  - id: deleteDatabase
    intent: Delete a Managed Database service
    question: How do I permanently delete a Managed Database?
  - id: modifyDatabase
    intent: Modify a Managed Database service
    question: Can I change a database's plan or zone?
  phrasing_ops: 70
  slug: upcloud-database-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Device management
  name: UpCloud Device API
  phrasing_intents:
  - id: getAvailablePassthroughDevices
    intent: List passthrough devices available for PCI passthrough
    question: Which GPU passthrough devices are available in a zone?
  phrasing_ops: 1
  slug: upcloud-device-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Event management
  name: UpCloud Events API
  phrasing_intents:
  - id: listEvents
    intent: List events for a server
    question: What events happened on a server in the last hour?
  phrasing_ops: 1
  slug: upcloud-events-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: File Storage is a scalable file storage service that provides shared access to files over a network using the NFS protocol. The File Storage API allows the creation, configuration, and deletion of fil
  name: UpCloud File Storage API
  phrasing_intents:
  - id: listFileStorages
    intent: List file storage services
    question: Which file storage services do I have?
  - id: createFileStorage
    intent: Create a file storage service
    question: How do I create a new file storage service?
  - id: getFileStorage
    intent: Get a file storage service
    question: What are the details of one file storage service?
  - id: replaceFileStorage
    intent: Replace a file storage service
    question: How do I fully replace a file storage service's name, size and status?
  - id: deleteFileStorage
    intent: Delete a file storage service
    question: How do I delete a file storage service?
  - id: modifyFileStorage
    intent: Modify a file storage service
    question: Can I resize a file storage service?
  - id: listFileStorageNetworks
    intent: List networks on a file storage service
    question: Which networks are attached to my file storage service?
  - id: createFileStorageNetwork
    intent: Add a network to a file storage service
    question: How do I attach a new network to a file storage service?
  phrasing_ops: 27
  slug: upcloud-file-storage-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: UpCloud SDN Firewall API. Allows creation, management and deletion of Firewall rulesets and Firewall rules.
  name: UpCloud Firewall Ruleset API
  phrasing_intents:
  - id: listFirewallRulesets
    intent: List firewall rulesets
    question: Which firewall rulesets are defined in my account?
  - id: createFirewallRuleset
    intent: Create a firewall ruleset
    question: How do I create a new firewall ruleset with a name?
  - id: getFirewallRuleset
    intent: Get a firewall ruleset
    question: What are the details of one firewall ruleset?
  - id: deleteFirewallRuleset
    intent: Delete a firewall ruleset
    question: How do I delete a firewall ruleset I no longer use?
  - id: modifyFirewallRuleset
    intent: Enable, disable or rename a firewall ruleset
    question: How do I turn a firewall ruleset on or off?
  - id: restoreFirewallRuleset
    intent: Restore a firewall ruleset from a version
    question: How do I roll back a firewall ruleset to an earlier version?
  - id: listFirewallRulesetRules
    intent: List the rules in a firewall ruleset
    question: What rules are in a given firewall ruleset?
  - id: createMultipleFirewallRulesetRule
    intent: Add several rules to a firewall ruleset at once
    question: How do I bulk-add firewall rules to a ruleset in one call?
  phrasing_ops: 23
  slug: upcloud-firewall-ruleset-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: UpCloud Gateway API. Allows creation, management and deletion of gateways.
  name: UpCloud Gateway API
  phrasing_intents:
  - id: listGatewayPlans
    intent: List available gateway plans
    question: Which plans can I use for a new gateway service?
  - id: getGatewayPlan
    intent: Get a gateway plan's details
    question: What does a specific gateway plan offer?
  - id: listGatewayServices
    intent: List gateway services
    question: Which gateway services are running?
  - id: createGatewayService
    intent: Create a gateway service
    question: How do I spin up a new gateway service?
  - id: getGatewayService
    intent: Get a gateway service's details
    question: What is the status of a gateway service?
  - id: replaceGatewayService
    intent: Replace a gateway service's configuration
    question: How do I fully overwrite a gateway service's configuration?
  - id: deleteGatewayService
    intent: Delete a gateway service
    question: How do I delete a gateway service?
  - id: modifyGatewayService
    intent: Modify a gateway service's configuration
    question: How do I change just the labels on a gateway service?
  phrasing_ops: 30
  slug: upcloud-gateway-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: The UpCloud network has public and private IP addresses. Public IP addresses are used to connect to the server from the Internet. Private Utility network addresses are available for all servers within
  name: UpCloud Ip Address API
  phrasing_intents:
  - id: listIPAddresses
    intent: List IP addresses
    question: Which public IP addresses are in use on my account?
  - id: addIPAddress
    intent: Add an IP address
    question: How do I get a new public IP address for a server?
  - id: bulkModifyIPAddresses
    intent: Modify several IP addresses at once
    question: Can I change attributes of many IP addresses in one request?
  - id: getIPAddressDetails
    intent: Get details of an IP address
    question: What are the details of a specific IP address?
  - id: modifyIPAddress
    intent: Replace an IP address's attributes
    question: How do I fully replace the attributes of an IP address?
  - id: deleteIPAddress
    intent: Delete an IP address
    question: How do I release a public IP address I no longer need?
  - id: patchModifyIPAddress
    intent: Patch an IP address's attributes
    question: Can I change just one attribute of an IP address without resending the rest?
  phrasing_ops: 7
  slug: upcloud-ip-address-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: 'Kubernetes is a container orchestration system for automating, managing and scaling software deployment. Managed Kubernetes allows you to easily create Kubernetes clusters without having to take care '
  name: UpCloud Kubernetes API
  phrasing_intents:
  - id: listKubernetesClusters
    intent: List Kubernetes clusters
    question: Which managed Kubernetes clusters do I have?
  - id: createKubernetesCluster
    intent: Create a Kubernetes cluster
    question: How do I provision a managed Kubernetes cluster?
  - id: getKubernetesCluster
    intent: Get a Kubernetes cluster
    question: What are the details of one Kubernetes cluster?
  - id: deleteKubernetesCluster
    intent: Delete a Kubernetes cluster
    question: How do I delete a managed Kubernetes cluster?
  - id: modifyKubernetesCluster
    intent: Upgrade or downgrade a Kubernetes cluster
    question: Can I change the plan of an existing Kubernetes cluster?
  - id: getKubernetesClusterKubeconfig
    intent: Get a cluster's kubeconfig
    question: How do I get the kubeconfig for a Kubernetes cluster?
  - id: getKubernetesClusterAvailableUpgrades
    intent: List available Kubernetes upgrades
    question: Which Kubernetes versions can I upgrade my cluster to?
  - id: upgradeKubernetesCluster
    intent: Upgrade a Kubernetes cluster
    question: How do I upgrade a Kubernetes cluster to a newer version?
  phrasing_ops: 24
  slug: upcloud-kubernetes-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: A Managed load balancer works as the network level frontend of customer application by directing connections to the backend servers. The Managed load balancer API allows customer to manage their servi
  name: UpCloud Load Balancer API
  phrasing_intents:
  - id: listLoadBalancers
    intent: List load balancer services
    question: Which load balancer services are available in my account?
  - id: createLoadBalancer
    intent: Create a load balancer service
    question: How do I create a new load balancer service?
  - id: getLoadBalancer
    intent: Get a load balancer service
    question: What are the details of one load balancer service?
  - id: replaceLoadBalancer
    intent: Replace a load balancer service
    question: How do I fully replace an existing load balancer service?
  - id: deleteLoadBalancer
    intent: Delete a load balancer service
    question: How do I delete a load balancer service?
  - id: modifyLoadBalancer
    intent: Modify a load balancer service
    question: Can I change just the maintenance window of a load balancer?
  - id: listLoadBalancerFrontends
    intent: List frontends of a load balancer
    question: Which frontends does a load balancer have?
  - id: createLoadBalancerFrontend
    intent: Add a frontend to a load balancer
    question: How do I add a new frontend to a load balancer?
  phrasing_ops: 73
  slug: upcloud-load-balancer-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: 'The network API calls present the different networks attached to cloud servers and allow the configuration of SDN private networks. Networks define a secure connections between attached cloud servers '
  name: UpCloud Network API
  phrasing_intents:
  - id: listNetworks
    intent: List SDN private networks
    question: Which private networks exist in my zone?
  - id: createNetwork
    intent: Create an SDN private network
    question: How do I create a private network for cloud servers in the same zone?
  - id: listNetworkInterfaces
    intent: List network interfaces
    question: What network interfaces are attached to my servers?
  - id: createNetworkInterface
    intent: Create a network interface
    question: How do I attach a new interface to a server?
  - id: getNetworkInterfaceDetails
    intent: Get a network interface
    question: What are the details of one network interface?
  - id: deleteNetworkInterface
    intent: Delete a network interface
    question: How do I detach a network interface from a server?
  - id: getNetworkDetails
    intent: Get an SDN private network
    question: What are the details of a private network?
  - id: modifyNetwork
    intent: Modify an SDN private network
    question: How do I change the settings of a private network?
  phrasing_ops: 9
  slug: upcloud-network-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Network peering management
  name: UpCloud Network Peering API
  phrasing_intents:
  - id: listNetworkPeerings
    intent: List network peerings
    question: Which private networks are peered with mine?
  - id: createNetworkPeering
    intent: Create a network peering
    question: How do I connect two private networks across accounts?
  - id: getNetworkPeering
    intent: Get a network peering
    question: Is my network peering active yet?
  - id: deleteNetworkPeering
    intent: Delete a network peering
    question: How do I remove a network peering?
  - id: modifyNetworkPeering
    intent: Rename or disable a network peering
    question: Can I rename an existing network peering?
  phrasing_ops: 5
  slug: upcloud-network-peering-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Object Storage is a computer data storage architecture that manages data as objects as opposed to block storage which manages data as blocks within sectors and tracks. Managed Object storage is common
  name: UpCloud Object Storage 2 API
  phrasing_intents:
  - id: listObjectStorages
    intent: List object storage services
    question: Which object storage services do I have?
  - id: createObjectStorage
    intent: Create an object storage service
    question: How do I create a new object storage service?
  - id: getObjectStorage
    intent: Get an object storage service
    question: What are the details of one object storage service?
  - id: replaceObjectStorage
    intent: Replace an object storage service
    question: How do I fully replace an object storage service's settings?
  - id: deleteObjectStorage
    intent: Delete an object storage service
    question: How do I delete an object storage service?
  - id: modifyObjectStorage
    intent: Modify an object storage service
    question: How do I change the custom domains on an object storage service?
  - id: listObjectStorageNetworks
    intent: List networks attached to an object storage service
    question: Which networks are attached to my object storage service?
  - id: createObjectStorageNetwork
    intent: Create a network on an object storage service
    question: How do I create a private network on an object storage service?
  phrasing_ops: 94
  slug: upcloud-object-storage-2-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Partner API gives UpCloud partners the ability manage accounts for their customers. Note that use of this API is available only to accounts provisioned as partner accounts. Please contact your account
  name: UpCloud Partner API
  phrasing_intents:
  - id: listPartnerAccounts
    intent: List accounts linked to my partner
    question: Which accounts are linked to my partner account?
  - id: createPartnerAccount
    intent: Create a new account under my partner
    question: How do I create a new account under my partner account?
  phrasing_ops: 2
  slug: upcloud-partner-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Manage permissions for sub-accounts to access resources owned by the main account.
  name: UpCloud Permission API
  phrasing_intents:
  - id: listPermissions
    intent: List sub-account permissions
    question: Which resources can my sub-accounts access?
  - id: replacePermissions
    intent: Replace all sub-account permissions
    question: How do I overwrite every permission a sub-account has?
  - id: grantPermission
    intent: Grant a sub-account permission to a resource
    question: How do I let a sub-account access one of my resources?
  - id: revokePermission
    intent: Revoke a sub-account permission
    question: How do I take away a sub-account's access to a resource?
  - id: revokeAllPermissionsByTarget
    intent: Revoke all sub-account access to a resource
    question: How do I revoke every sub-account's access to one server?
  - id: revokeAllPermissionsByUser
    intent: Revoke all permissions for a sub-account
    question: How do I revoke every permission for one sub-account?
  phrasing_ops: 6
  slug: upcloud-permission-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Plans are preconfigured server configurations with fixed price. Each plan includes certain number of CPU cores, memory amount, storage and transfer quota. Most plans also include one public IPv4 addre
  name: UpCloud Plan API
  phrasing_intents:
  - id: listPlans
    intent: List available server plans
    question: Which server plans can I order?
  phrasing_ops: 1
  slug: upcloud-plan-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Retrieve pricing information for UpCloud resources and services.
  name: UpCloud Price API
  phrasing_intents:
  - id: getPrice
    intent: Get the price list
    question: What does a virtual machine cost in each zone?
  phrasing_ops: 1
  slug: upcloud-price-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Router management
  name: UpCloud Router API
  phrasing_intents:
  - id: listRouters
    intent: List routers
    question: Which routers exist in my account?
  - id: createRouter
    intent: Create a router
    question: How do I connect several private networks with a router?
  - id: getRouter
    intent: Get a router
    question: What are the details of one router?
  - id: deleteRouter
    intent: Delete a router
    question: How do I remove a router I no longer need?
  - id: modifyRouter
    intent: Modify a router
    question: Can I change a router's attributes?
  phrasing_ops: 5
  slug: upcloud-router-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Manages Cloud Servers
  name: UpCloud Server API
  phrasing_intents:
  - id: listServers
    intent: List my Cloud Servers
    question: Which Cloud Servers do I have running in my account?
  - id: createServer
    intent: Create a Cloud Server
    question: How do I spin up a new Cloud Server from a template?
  - id: listFirewallRulesetRelationships
    intent: List servers using a private firewall ruleset
    question: Which Cloud Servers are using a particular private firewall ruleset?
  - id: getLabels
    intent: List Cloud Server label keys and values
    question: What label keys and values are used across my Cloud Servers?
  - id: getServer
    intent: Get a Cloud Server's details
    question: What are the details of one Cloud Server?
  - id: modifyServer
    intent: Modify a Cloud Server's configuration
    question: How do I change the CPU, memory or network settings of a server?
  - id: deleteServer
    intent: Delete a stopped Cloud Server
    question: How do I delete a stopped server and release its IP addresses?
  - id: attachPrivateFirewallRuleset
    intent: Attach a private firewall ruleset to a server
    question: How do I attach a private, stateful firewall ruleset to a server?
  phrasing_ops: 41
  slug: upcloud-server-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Server group management
  name: UpCloud Server Group API
  phrasing_intents:
  - id: listServerGroups
    intent: List server groups
    question: Which server groups exist in my account?
  - id: createServerGroup
    intent: Create a server group
    question: How do I group several servers together?
  - id: getServerGroup
    intent: Get a server group
    question: What are the details of one server group?
  - id: deleteServerGroup
    intent: Delete a server group
    question: How do I delete a server group?
  - id: modifyServerGroup
    intent: Modify a server group
    question: Can I change an existing server group's settings?
  - id: listServerGroupMembers
    intent: List servers in a server group
    question: Which servers belong to a particular server group?
  - id: addServerToGroup
    intent: Add a server to a server group
    question: How do I put a server into a server group?
  - id: removeServerFromGroup
    intent: Remove a server from a server group
    question: Can I take a server out of a server group?
  phrasing_ops: 8
  slug: upcloud-server-group-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Server size management
  name: UpCloud Server Size API
  phrasing_intents:
  - id: listServerSizes
    intent: List available server sizes
    question: Which CPU and memory combinations can I choose for a new server?
  - id: getServerSizeLimits
    intent: Get server size limits
    question: What is the smallest and largest server size I can order?
  phrasing_ops: 2
  slug: upcloud-server-size-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Block Storage is similar to a physical hard disk. It can be used to install an operating system or hold another filesystem for a Cloud Server. Writable Block Storage and CD-ROM resources can be freely
  name: UpCloud Storage API
  phrasing_intents:
  - id: getStorageList
    intent: List all block storage resources
    question: Which block storage volumes do I have in my account?
  - id: createStorage
    intent: Create a block storage volume
    question: How do I create a new block storage volume in a specific zone?
  - id: getStorageListByBackup
    intent: List backup storage resources
    question: What backups of my block storage exist?
  - id: getStorageListByCdrom
    intent: List CD-ROM images
    question: Which CD-ROM images are available to me?
  - id: getFavoriteStorageList
    intent: List favorite storage resources
    question: Which storage templates and CD-ROM images have I marked as favorites?
  - id: getStorageListByNormal
    intent: List normal block storage
    question: Which of my block storage volumes are of type normal?
  - id: getStorageListByPrivateAccess
    intent: List private storage resources
    question: Which private storage resources do I have access to?
  - id: getStorageListByPublicAccess
    intent: List public storage resources
    question: Which public storage resources am I allowed to access?
  phrasing_ops: 26
  slug: upcloud-storage-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: User can define a set of free-form tags to group and identify a subset of their servers. Tags can be for example _webserver_, _database_, _PROD_, _QA_, _DEV_ etc. A server can have several tags. API c
  name: UpCloud Tag API
  phrasing_intents:
  - id: listTags
    intent: List all tags
    question: What tags exist in my UpCloud account?
  - id: createTag
    intent: Create a tag
    question: How do I create a new tag to group my servers?
  - id: getTag
    intent: Get a tag's details
    question: What attributes does a specific tag have?
  - id: modifyTag
    intent: Change an existing tag
    question: Can I rename or change an existing tag?
  - id: deleteTag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  phrasing_ops: 5
  slug: upcloud-tag-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Timezone management
  name: UpCloud Timezone API
  phrasing_intents:
  - id: listTimezones
    intent: List supported timezones
    question: Which timezone names can I set on my servers?
  phrasing_ops: 1
  slug: upcloud-timezone-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: VNC keymap management
  name: UpCloud Vnc Keymap API
  phrasing_intents:
  - id: listVNCKeymaps
    intent: List VNC keymaps
    question: Which keyboard layouts can I use for VNC access?
  phrasing_ops: 1
  slug: upcloud-vnc-keymap-api
- baseURL: https://api.upcloud.com
  baseurl_source: declared
  description: Operations for managing zones.
  name: UpCloud Zone API
  phrasing_intents:
  - id: listZones
    intent: List data centers and zones
    question: Which data centers and zones are available for my account?
  - id: listZoneVLANs
    intent: List VLANs in a zone
    question: What VLANs exist in a particular zone?
  phrasing_ops: 2
  slug: upcloud-zone-api
artifact_total: 37
common:
- group: commercial
  href: https://artifacts.apis.io/upcloud/plans/upcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upcloud-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/upcloud/capabilities/upcloud-capability-edges.yml
  title: UpCloud Business Capability Map
  type: CapabilityMap
  url: capabilities/upcloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/upcloud/agentic-access/upcloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upcloud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/upcloud/rules/upcloud-rules.yml
  title: ''
  type: Spectral
  url: rules/upcloud-rules.yml
- group: design
  href: https://artifacts.apis.io/upcloud/json-ld/upcloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upcloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/upcloud/vocabulary/upcloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upcloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/upcloud/data-model/upcloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upcloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/upcloud/cli/upcloud-cli.yml
  title: ''
  type: CLI
  url: cli/upcloud-cli.yml
- group: design
  href: https://artifacts.apis.io/upcloud/errors/upcloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upcloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upcloud/conformance/upcloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upcloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upcloud/llms/upcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upcloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/upcloud/well-known/upcloud-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/upcloud-status-security.txt
- group: agent
  href: https://artifacts.apis.io/upcloud/well-known/upcloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upcloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/upcloud/hosts/upcloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upcloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/upcloud/vendors/upcloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upcloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/upcloud/packages/upcloud-packages.yml
  title: ''
  type: SDKs
  url: packages/upcloud-packages.yml
- group: build
  href: https://artifacts.apis.io/upcloud/packages/upcloud-packages.yml
  title: ''
  type: Packages
  url: packages/upcloud-packages.yml
- group: auth
  href: https://artifacts.apis.io/upcloud/authentication/upcloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upcloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upcloud/security/upcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upcloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upcloud.com
- group: company
  title: ''
  type: Blog
  url: https://upcloud.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://upcloud.com/docs/changelog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.upcloud.com/api/1.3
- group: docs
  title: ''
  type: Documentation
  url: https://upcloud.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.upcloud.com/api/1.3/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UpCloudLtd
- group: start
  title: ''
  type: Login
  url: https://hub.upcloud.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://upcloud.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upcloud.com/privacy-notice/
- group: start
  title: ''
  type: SignUp
  url: https://signup.upcloud.com/?promo=goupcloud
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upcloud.com/
- group: operate
  title: ''
  type: Support
  url: https://upcloud.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upcloud.com/terms-of-service/
- group: commercial
  href: https://artifacts.apis.io/upcloud/terms/upcloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upcloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upcloud/privacy/upcloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upcloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upcloud/eligibility/upcloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upcloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/upcloud/ai-preferences/upcloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/upcloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/upcloud/data-license/upcloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upcloud-data-license.yml
created: '2026-10-13'
description: UpCloud is a Finnish cloud infrastructure provider offering cloud servers, block and object storage, managed databases, managed Kubernetes (UKS), load balancers and private networking from data centres in Europe, North America, Asia and Australia. Its public REST API (version 1.3, api.upcloud.com) is documented at developers.upcloud.com with a published OpenAPI 3.1 contract, and is backed by official Go, Python and PHP clients, the upctl CLI and a Terraform provider.
finops:
- has_sources: true
  method: derived
  name: UpCloud Finops
  primary_unit: hour
  service_category: ''
  slug: upcloud-finops
  template: false
jsonld:
- class_count: 120
  name: Upcloud Context
  property_count: 168
  slug: upcloud-context
layout: provider
modified: '2026-10-13'
name: UpCloud
nav: Providers
network: true
overview: 'UpCloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Account API, Account Tokens API, Audit Logs API, and 26 more. Tagged areas include Company, Cloud, Infrastructure, Object Storage, and Kubernetes.


  The UpCloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UpCloud''s developer surface includes CLI, authentication, engineering blog, changelog, documentation, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: UpCloud Plans Pricing
  plan_count: 22
  slug: upcloud-plans-pricing
- name: UpCloud Price Estimates
  plan_count: 0
  slug: upcloud-price-estimates
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: UpCloud API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: upcloud-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.84
  coverage:
    artifact_dirs: 35
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 58.1
    discoverability: 80.4
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upcloud/upcloud-2026-11-03T145458.png
security:
- kind: authentication
  name: UpCloud Authentication
  slug: upcloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: UpCloud Domain Security
  slug: upcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upcloud
tags:
- Company
- Cloud
- Infrastructure
- Object Storage
- Kubernetes
- Database
- Servers
- Networking
website: https://upcloud.com
---
