---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 448
  human_in_the_loop: 19
  name: Azure Networking Services Agentic Access
  operation_count: 836
  slug: azure-networking-services-agentic-access
  summary_line: 836 operations · 448 acting · 19 human-in-the-loop
api_count: 19
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subnets API from Azure Networking Services — 2 operation(s) for subnets.
  name: Azure Networking Services Subnets API
  phrasing_intents:
  - id: Subnets_List
    intent: List subnets in a virtual network
    question: Which subnets exist inside a virtual network?
  - id: Subnets_Delete
    intent: Delete a subnet from a virtual network
    question: How do I delete a subnet from a virtual network?
  - id: Subnets_Get
    intent: Get a subnet in a virtual network
    question: How do I look up one subnet by name in a VNet?
  - id: Subnets_CreateOrUpdate
    intent: Create or update a subnet in a VNet
    question: How do I create a new subnet inside a virtual network?
  phrasing_ops: 4
  slug: azure-networking-services-subnets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Networking Services — 6 operation(s) for subscriptions.
  name: Azure Networking Services Subscriptions API
  slug: azure-networking-services-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkPeerings API from Azure Networking Services — 2 operation(s) for virtualnetworkpeerings.
  name: Azure Networking Services VirtualNetworkPeerings API
  phrasing_intents:
  - id: VirtualNetworkPeerings_List
    intent: List peerings on a virtual network
    question: Which virtual network peerings exist in my VNet?
  - id: VirtualNetworkPeerings_Delete
    intent: Delete a virtual network peering
    question: How do I unpeer two virtual networks?
  - id: VirtualNetworkPeerings_Get
    intent: Get a virtual network peering
    question: How do I check the status of one virtual network peering?
  - id: VirtualNetworkPeerings_CreateOrUpdate
    intent: Create or update a VNet peering
    question: How do I peer two virtual networks together?
  phrasing_ops: 4
  slug: azure-networking-services-virtualnetworkpeerings-api
- description: Distribute traffic across multiple virtual machines and services with Azure Load Balancer.
  name: Azure Load Balancer API
  slug: azure-load-balancer-api
- description: Web traffic load balancer with application-level routing and SSL termination.
  name: Azure Application Gateway API
  slug: azure-application-gateway-api
- description: Control network traffic to and from Azure resources with security rules.
  name: Azure Network Security Groups API
  slug: azure-network-security-groups-api
- description: Establish secure cross-premises connectivity between Azure and on-premises networks.
  name: Azure VPN Gateway API
  slug: azure-vpn-gateway-api
- description: DNS-based traffic load balancer for distributing traffic globally.
  name: Azure Traffic Manager API
  slug: azure-traffic-manager-api
- description: Create private connections between Azure datacenters and on-premises infrastructure.
  name: Azure ExpressRoute API
  slug: azure-expressroute-api
- description: Cloud-native network security service with built-in high availability.
  name: Azure Firewall API
  slug: azure-firewall-api
- description: Host DNS zones and manage DNS records using the Azure DNS REST API. Supports creating, updating, and deleting public DNS zones and record sets for domain name resolution within Azure-managed infrastru
  name: Azure DNS API
  slug: azure-dns-api
- description: Manage private DNS zones for name resolution within Azure virtual networks. Azure Private DNS provides a reliable and secure DNS service to manage and resolve domain names in a virtual network without
  name: Azure Private DNS API
  slug: azure-private-dns-api
- description: Global load balancer and application delivery network that provides fast, reliable, and secure access to web applications. Azure Front Door offers layer 7 load balancing, SSL offload, URL-based routin
  name: Azure Front Door API
  slug: azure-front-door-api
- description: Manage DDoS protection plans that provide enhanced DDoS mitigation capabilities for Azure Virtual Network resources. Azure DDoS Protection provides countermeasures against sophisticated DDoS threats w
  name: Azure DDoS Protection API
  slug: azure-ddos-protection-api
- description: Monitor, diagnose, and gain insights into network performance and health in Azure. Network Watcher provides tools for packet capture, connection troubleshooting, NSG flow logs, and network topology vi
  name: Azure Network Watcher API
  slug: azure-network-watcher-api
- description: Fully managed PaaS service that provides secure and seamless RDP and SSH connectivity to virtual machines directly through the Azure portal over TLS. Azure Bastion is deployed inside a virtual network
  name: Azure Bastion API
  slug: azure-bastion-api
- description: Simplify outbound-only internet connectivity for virtual networks. When configured on a subnet, all outbound connectivity uses specified static public IP addresses. NAT Gateway provides on-demand SNAT
  name: Azure NAT Gateway API
  slug: azure-nat-gateway-api
- description: Access Azure PaaS services and customer-owned services over a private endpoint in your virtual network. Azure Private Link eliminates data exposure to the public internet by keeping traffic on the Mic
  name: Azure Private Link API
  slug: azure-private-link-api
- description: Networking service that provides optimized and automated branch-to-branch connectivity through Azure. Virtual WAN brings together networking, security, and routing functionalities into a single operat
  name: Azure Virtual WAN API
  slug: azure-virtual-wan-api
- description: Cloud-native web application firewall service that provides centralized protection for web applications from common exploits and vulnerabilities. Azure WAF can be deployed with Application Gateway, Fr
  name: Azure Web Application Firewall API
  slug: azure-web-application-firewall-api
- baseURL: https://management.azure.com/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualNetworks
  baseurl_source: declared
  description: Operations operations
  name: Azure Networking Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List network management operations
    question: What management operations does the Azure Network resource provider support?
  phrasing_ops: 1
  slug: microsoft-azure-networking-operations-api
- baseURL: https://management.azure.com/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualNetworks
  baseurl_source: declared
  description: Operations for managing subnets within a virtual network, including creation, configuration, and delegation.
  name: Azure Networking Subnets API
  phrasing_intents:
  - id: Subnets_List
    intent: List subnets in a virtual network
    question: Which subnets exist inside a virtual network?
  - id: Subnets_Delete
    intent: Delete a subnet from a virtual network
    question: How do I delete a subnet from a virtual network?
  - id: Subnets_Get
    intent: Get a subnet in a virtual network
    question: How do I look up one subnet by name in a VNet?
  - id: Subnets_CreateOrUpdate
    intent: Create or update a subnet in a VNet
    question: How do I create a new subnet inside a virtual network?
  phrasing_ops: 4
  slug: microsoft-azure-networking-subnets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AddressPrefixSets API from Azure Networking Services — 2 operation(s) for addressprefixsets.
  name: Azure Networking Services Address Prefix Sets API
  phrasing_intents:
  - id: AddressPrefixSets_List
    intent: List address prefix sets in an ASG
    question: Which address prefix sets are defined in my application security group?
  - id: AddressPrefixSets_Get
    intent: Get an address prefix set
    question: What IP ranges does a particular address prefix set contain?
  - id: AddressPrefixSets_CreateOrUpdate
    intent: Create or update an address prefix set
    question: How do I define a new set of IP ranges as an address prefix set?
  - id: AddressPrefixSets_Delete
    intent: Delete an address prefix set
    question: Can I remove an address prefix set from an application security group?
  phrasing_ops: 4
  slug: azure-networking-services-addressprefixsets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AdminRuleCollections API from Azure Networking Services — 2 operation(s) for adminrulecollections.
  name: Azure Networking Services Admin Rule Collections API
  phrasing_intents:
  - id: AdminRuleCollections_List
    intent: List admin rule collections in a security configuration
    question: Which admin rule collections are in my network manager security configuration?
  - id: AdminRuleCollections_Get
    intent: Get an admin rule collection
    question: How do I read one admin rule collection in a security configuration?
  - id: AdminRuleCollections_CreateOrUpdate
    intent: Create or update an admin rule collection
    question: How do I create a new admin rule collection in a security configuration?
  - id: AdminRuleCollections_Delete
    intent: Delete a network manager admin rule collection
    question: Can I remove an admin rule collection from a network manager configuration?
  phrasing_ops: 4
  slug: azure-networking-services-adminrulecollections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AdminRules API from Azure Networking Services — 2 operation(s) for adminrules.
  name: Azure Networking Services Admin Rules API
  phrasing_intents:
  - id: AdminRules_List
    intent: List admin rules in a rule collection
    question: What admin rules are in a network manager security configuration rule collection?
  - id: AdminRules_Get
    intent: Get an admin rule
    question: How do I read one admin rule from a rule collection?
  - id: AdminRules_CreateOrUpdate
    intent: Create or update an admin rule
    question: How do I create an admin rule in a rule collection?
  - id: AdminRules_Delete
    intent: Delete an admin rule
    question: How do I delete an admin rule from a rule collection?
  phrasing_ops: 4
  slug: azure-networking-services-adminrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ApplicationGatewayPrivateEndpointConnections API from Azure Networking Services — 2 operation(s) for applicationgatewayprivateendpointconnections.
  name: Azure Networking Services Application Gateway Private Endpoint Connections API
  phrasing_intents:
  - id: ApplicationGatewayPrivateEndpointConnections_List
    intent: List private endpoint connections on an app gateway
    question: Which private endpoint connections are attached to my application gateway?
  - id: ApplicationGatewayPrivateEndpointConnections_Get
    intent: Get a private endpoint connection on an app gateway
    question: What is the approval state of one private endpoint connection on my app gateway?
  - id: ApplicationGatewayPrivateEndpointConnections_Update
    intent: Update an application gateway private endpoint connection
    question: How do I accept or reject a private endpoint connection on an application gateway?
  - id: ApplicationGatewayPrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection from an app gateway
    question: Can I remove a private endpoint connection from my application gateway?
  phrasing_ops: 4
  slug: azure-networking-services-applicationgatewayprivateendpointconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ApplicationGatewayPrivateLinkResources API from Azure Networking Services — 1 operation(s) for applicationgatewayprivatelinkresources.
  name: Azure Networking Services Application Gateway Private Link Resources API
  phrasing_intents:
  - id: ApplicationGatewayPrivateLinkResources_List
    intent: List private link resources on an application gateway
    question: Which private link resources are exposed by my application gateway?
  phrasing_ops: 1
  slug: azure-networking-services-applicationgatewayprivatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ApplicationSecurityGroups API from Azure Networking Services — 3 operation(s) for applicationsecuritygroups.
  name: Azure Networking Services Application Security Groups API
  phrasing_intents:
  - id: ApplicationSecurityGroups_ListAll
    intent: List all application security groups in a subscription
    question: Which application security groups exist across my whole subscription?
  - id: ApplicationSecurityGroups_List
    intent: List application security groups in a resource group
    question: What application security groups are in one resource group?
  - id: ApplicationSecurityGroups_Get
    intent: Get an application security group
    question: What are the details of one application security group?
  - id: ApplicationSecurityGroups_CreateOrUpdate
    intent: Create or update an application security group
    question: How do I create an application security group?
  - id: ApplicationSecurityGroups_Delete
    intent: Delete an application security group
    question: How do I delete an application security group?
  - id: ApplicationSecurityGroups_UpdateTags
    intent: Update tags on an application security group
    question: Can I change the tags on an application security group?
  phrasing_ops: 6
  slug: azure-networking-services-applicationsecuritygroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AuthenticationPolicies API from Azure Networking Services — 3 operation(s) for authenticationpolicies.
  name: Azure Networking Services Authentication Policies API
  phrasing_intents:
  - id: AuthenticationPolicies_ListAll
    intent: List all authentication policies in a subscription
    question: Which authentication policies exist across my whole subscription?
  - id: AuthenticationPolicies_List
    intent: List authentication policies in a resource group
    question: What authentication policies are in one resource group?
  - id: AuthenticationPolicies_Get
    intent: Get an authentication policy
    question: How do I read the configuration of one authentication policy?
  - id: AuthenticationPolicies_CreateOrUpdate
    intent: Create or replace an authentication policy
    question: How do I create an authentication policy for my WAF?
  - id: AuthenticationPolicies_Update
    intent: Update an authentication policy's tags and identity
    question: Can I change the tags on an existing authentication policy?
  - id: AuthenticationPolicies_Delete
    intent: Delete an authentication policy
    question: How do I delete an authentication policy?
  phrasing_ops: 6
  slug: azure-networking-services-authenticationpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureFirewallFqdnTags API from Azure Networking Services — 1 operation(s) for azurefirewallfqdntags.
  name: Azure Networking Services Azure Firewall Fqdn Tags API
  phrasing_intents:
  - id: AzureFirewallFqdnTags_ListAll
    intent: List Azure Firewall FQDN tags
    question: Which FQDN tags are configured for Azure Firewall in my subscription?
  phrasing_ops: 1
  slug: azure-networking-services-azurefirewallfqdntags-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureFirewalls API from Azure Networking Services — 5 operation(s) for azurefirewalls.
  name: Azure Networking Services Azure Firewalls API
  phrasing_intents:
  - id: AzureFirewalls_ListAll
    intent: List all Azure firewalls in a subscription
    question: Which Azure Firewall appliances exist across my whole subscription?
  - id: AzureFirewalls_List
    intent: List Azure firewalls in a resource group
    question: What Azure Firewalls are deployed in one resource group?
  - id: AzureFirewalls_Get
    intent: Get an Azure Firewall
    question: How do I view the configuration of one Azure Firewall?
  - id: AzureFirewalls_CreateOrUpdate
    intent: Create or update an Azure Firewall
    question: How do I deploy a new Azure Firewall with a control plane?
  - id: AzureFirewalls_UpdateTags
    intent: Update tags on an Azure Firewall
    question: How do I retag an Azure Firewall without touching its configuration?
  - id: AzureFirewalls_Delete
    intent: Delete an Azure Firewall
    question: How do I remove an Azure Firewall I no longer need?
  - id: AzureFirewalls_PacketCapture
    intent: Start a packet capture on an Azure Firewall
    question: How do I capture network packets from an Azure Firewall for troubleshooting?
  - id: AzureFirewalls_PacketCaptureOperation
    intent: Run a packet capture operation on an Azure Firewall
    question: Can I start a packet capture on an Azure Firewall through the packet capture operation path?
  phrasing_ops: 8
  slug: azure-networking-services-azurefirewalls-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BastionHosts API from Azure Networking Services — 9 operation(s) for bastionhosts.
  name: Azure Networking Services Bastion Hosts API
  phrasing_intents:
  - id: BastionHosts_List
    intent: List all Bastion hosts in a subscription
    question: Which Bastion hosts exist across my whole subscription?
  - id: BastionHosts_ListByResourceGroup
    intent: List Bastion hosts in a resource group
    question: What Bastion hosts are in one resource group?
  - id: BastionHosts_Get
    intent: Get a Bastion host
    question: How do I look up one Bastion host by name?
  - id: BastionHosts_CreateOrUpdate
    intent: Create or replace a Bastion host
    question: How do I create a Bastion host for my VMs?
  - id: BastionHosts_Update
    intent: Update tags or identity on a Bastion host
    question: Can I change the tags on a Bastion host?
  - id: BastionHosts_Delete
    intent: Delete a Bastion host
    question: How do I delete a Bastion host?
  - id: PutBastionShareableLink
    intent: Create shareable links for VMs via Bastion
    question: How do I generate shareable links for VMs through Bastion?
  - id: DeleteBastionShareableLink
    intent: Delete shareable links for VMs via Bastion
    question: How do I revoke Bastion shareable links for VMs?
  phrasing_ops: 12
  slug: azure-networking-services-bastionhosts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BastionShareableLink API from Azure Networking Services — 4 operation(s) for bastionshareablelink.
  name: Azure Networking Services Bastion Shareable Link API
  phrasing_intents:
  - id: PutBastionShareableLink
    intent: Create shareable links for Bastion VMs
    question: How do I generate shareable RDP links for several VMs through Bastion?
  - id: DeleteBastionShareableLink
    intent: Delete shareable links for VMs
    question: How do I revoke Bastion shareable links for a set of VMs?
  - id: DeleteBastionShareableLinkByToken
    intent: Delete shareable links by token
    question: How do I revoke Bastion shareable links using their tokens?
  - id: GetBastionShareableLink
    intent: Get shareable links for VMs
    question: What Bastion shareable links exist for my VMs?
  phrasing_ops: 4
  slug: azure-networking-services-bastionshareablelink-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BgpServiceCommunities API from Azure Networking Services — 1 operation(s) for bgpservicecommunities.
  name: Azure Networking Services Bgp Service Communities API
  phrasing_intents:
  - id: BgpServiceCommunities_List
    intent: List BGP service communities
    question: Which BGP service communities can I use for Azure virtual network gateways?
  phrasing_ops: 1
  slug: azure-networking-services-bgpservicecommunities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Commits API from Azure Networking Services — 2 operation(s) for commits.
  name: Azure Networking Services Commits API
  phrasing_intents:
  - id: Commits_List
    intent: List commits for a network manager
    question: What commits have been made to my network manager?
  - id: Commits_Get
    intent: Get a network manager commit
    question: What is recorded in a specific commit?
  - id: Commits_CreateOrUpdate
    intent: Create or update a network manager commit
    question: How do I create a new commit on a network manager?
  - id: Commits_Delete
    intent: Delete a network manager commit
    question: Can I delete a commit from a network manager?
  phrasing_ops: 4
  slug: azure-networking-services-commits-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectionAnalyzers API from Azure Networking Services — 3 operation(s) for connectionanalyzers.
  name: Azure Networking Services Connection Analyzers API
  phrasing_intents:
  - id: NetworkWatchers_ConnectionAnalyzersList
    intent: List connection analyzers in a network watcher
    question: Which connection analyzers are configured in my network watcher?
  - id: NetworkWatchers_ConnectionAnalyzersGet
    intent: Get a connection analyzer
    question: What are the settings of one connection analyzer?
  - id: NetworkWatchers_ConnectionAnalyzersCreate
    intent: Create or update a connection analyzer
    question: How do I create a connection analyzer to test connectivity?
  - id: NetworkWatchers_ConnectionAnalyzersUpdateTags
    intent: Update tags on a connection analyzer
    question: Can I change the tags on an existing connection analyzer?
  - id: NetworkWatchers_ConnectionAnalyzersDelete
    intent: Delete a connection analyzer
    question: Can I delete a connection analyzer I no longer need?
  - id: NetworkWatchers_ConnectionAnalyzersQuery
    intent: Query a connection analyzer for diagnostic results
    question: How do I run a connectivity test through a connection analyzer?
  phrasing_ops: 6
  slug: azure-networking-services-connectionanalyzers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectionMonitors API from Azure Networking Services — 3 operation(s) for connectionmonitors.
  name: Azure Networking Services Connection Monitors API
  phrasing_intents:
  - id: ConnectionMonitors_List
    intent: List connection monitors in a network watcher
    question: Which connection monitors are running in my network watcher?
  - id: ConnectionMonitors_Get
    intent: Get a connection monitor
    question: How do I view the configuration of one connection monitor?
  - id: ConnectionMonitors_CreateOrUpdate
    intent: Create or update a connection monitor
    question: How do I start monitoring traffic between two endpoints with a connection monitor?
  - id: ConnectionMonitors_UpdateTags
    intent: Update tags on a connection monitor
    question: Can I retag an existing connection monitor?
  - id: ConnectionMonitors_Delete
    intent: Delete a connection monitor
    question: How do I stop monitoring and remove a connection monitor?
  - id: ConnectionMonitors_Stop
    intent: Stop a connection monitor
    question: How do I pause a connection monitor without deleting it?
  phrasing_ops: 6
  slug: azure-networking-services-connectionmonitors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectivityConfigurations API from Azure Networking Services — 2 operation(s) for connectivityconfigurations.
  name: Azure Networking Services Connectivity Configurations API
  phrasing_intents:
  - id: ConnectivityConfigurations_List
    intent: List network manager connectivity configurations
    question: Which connectivity configurations exist in my network manager?
  - id: ConnectivityConfigurations_Get
    intent: Get a network manager connectivity configuration
    question: What are the settings of one connectivity configuration?
  - id: ConnectivityConfigurations_CreateOrUpdate
    intent: Create or update a connectivity configuration
    question: How do I create a new connectivity configuration for a network manager?
  - id: ConnectivityConfigurations_Delete
    intent: Delete a connectivity configuration
    question: How do I delete a connectivity configuration from a network manager?
  phrasing_ops: 4
  slug: azure-networking-services-connectivityconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CustomIpPrefixes API from Azure Networking Services — 3 operation(s) for customipprefixes.
  name: Azure Networking Services Custom Ip Prefixes API
  phrasing_intents:
  - id: CustomIPPrefixes_ListAll
    intent: List all custom IP prefixes in a subscription
    question: Which custom IP prefixes exist across my whole subscription?
  - id: CustomIPPrefixes_List
    intent: List custom IP prefixes in a resource group
    question: What custom IP prefixes are in one resource group?
  - id: CustomIPPrefixes_Get
    intent: Get a custom IP prefix
    question: How do I look up one custom IP prefix by name?
  - id: CustomIPPrefixes_CreateOrUpdate
    intent: Create or update a custom IP prefix
    question: How do I register a new custom IP prefix for my WAF?
  - id: CustomIPPrefixes_UpdateTags
    intent: Update tags on a custom IP prefix
    question: Can I retag a custom IP prefix without touching its address range?
  - id: CustomIPPrefixes_Delete
    intent: Delete a custom IP prefix
    question: How do I remove a custom IP prefix I no longer need?
  phrasing_ops: 6
  slug: azure-networking-services-customipprefixes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ddosCustomPolicies API from Azure Networking Services — 3 operation(s) for ddoscustompolicies.
  name: Azure Networking Services Ddos Custom Policies API
  phrasing_intents:
  - id: DdosCustomPolicies_ListAll
    intent: List all DDoS custom policies in a subscription
    question: Which DDoS custom policies exist across my whole subscription?
  - id: DdosCustomPolicies_List
    intent: List DDoS custom policies in a resource group
    question: What DDoS custom policies are in one resource group?
  - id: DdosCustomPolicies_Get
    intent: Get a DDoS custom policy
    question: How do I view the settings of one DDoS custom policy?
  - id: DdosCustomPolicies_CreateOrUpdate
    intent: Create or update a DDoS custom policy
    question: How do I create a DDoS custom policy for my network?
  - id: DdosCustomPolicies_UpdateTags
    intent: Update tags on a DDoS custom policy
    question: How do I retag a DDoS custom policy?
  - id: DdosCustomPolicies_Delete
    intent: Delete a DDoS custom policy
    question: How do I delete a DDoS custom policy?
  phrasing_ops: 6
  slug: azure-networking-services-ddoscustompolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DdosProtectionPlans API from Azure Networking Services — 3 operation(s) for ddosprotectionplans.
  name: Azure Networking Services Ddos Protection Plans API
  phrasing_intents:
  - id: DdosProtectionPlans_List
    intent: List DDoS protection plans in a subscription
    question: Which DDoS protection plans exist across my whole subscription?
  - id: DdosProtectionPlans_ListByResourceGroup
    intent: List DDoS protection plans in a resource group
    question: What DDoS protection plans are in one resource group?
  - id: DdosProtectionPlans_Get
    intent: Get a DDoS protection plan
    question: How do I look up one DDoS protection plan by name?
  - id: DdosProtectionPlans_CreateOrUpdate
    intent: Create or update a DDoS protection plan
    question: How do I create a DDoS protection plan in a resource group?
  - id: DdosProtectionPlans_UpdateTags
    intent: Update tags on a DDoS protection plan
    question: How do I retag a DDoS protection plan?
  - id: DdosProtectionPlans_Delete
    intent: Delete a DDoS protection plan
    question: How do I delete a DDoS protection plan?
  phrasing_ops: 6
  slug: azure-networking-services-ddosprotectionplans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DscpConfiguration API from Azure Networking Services — 1 operation(s) for dscpconfiguration.
  name: Azure Networking Services Dscp Configuration API
  phrasing_intents:
  - id: DscpConfiguration_Get
    intent: Get a DSCP configuration
    question: How do I read a DSCP configuration for differentiated services code points?
  - id: DscpConfiguration_CreateOrUpdate
    intent: Create or update a DSCP configuration
    question: How do I create a DSCP configuration for differentiated services code points?
  - id: DscpConfiguration_Delete
    intent: Delete a DSCP configuration
    question: How do I delete a DSCP configuration?
  phrasing_ops: 3
  slug: azure-networking-services-dscpconfiguration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DscpConfigurations API from Azure Networking Services — 2 operation(s) for dscpconfigurations.
  name: Azure Networking Services Dscp Configurations API
  phrasing_intents:
  - id: DscpConfiguration_ListAll
    intent: List all DSCP configurations in a subscription
    question: Which DSCP configurations exist across my whole subscription?
  - id: DscpConfiguration_List
    intent: List DSCP configurations in a resource group
    question: What DSCP configurations are in one resource group?
  phrasing_ops: 2
  slug: azure-networking-services-dscpconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitArpTable API from Azure Networking Services — 1 operation(s) for expressroutecircuitarptable.
  name: Azure Networking Services Express Route Circuit Arp Table API
  phrasing_intents:
  - id: ExpressRouteCircuits_ListArpTable
    intent: Get an ExpressRoute circuit's ARP table
    question: What ARP entries are currently advertised on my ExpressRoute circuit?
  phrasing_ops: 1
  slug: azure-networking-services-expressroutecircuitarptable-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitAuthorizations API from Azure Networking Services — 3 operation(s) for expressroutecircuitauthorizations.
  name: Azure Networking Services Express Route Circuit Authorizations API
  phrasing_intents:
  - id: ExpressRouteCircuitAuthorizations_List
    intent: List authorizations on an ExpressRoute circuit
    question: Which authorizations exist on my ExpressRoute circuit?
  - id: ExpressRouteCircuitAuthorizations_Get
    intent: Get an ExpressRoute circuit authorization
    question: How do I look up one authorization on an ExpressRoute circuit?
  - id: ExpressRouteCircuitAuthorizations_CreateOrUpdate
    intent: Create or update an ExpressRoute circuit authorization
    question: How do I authorize another network to connect to my ExpressRoute circuit?
  - id: ExpressRouteCircuitAuthorizations_Delete
    intent: Delete an ExpressRoute circuit authorization
    question: How do I revoke an authorization on an ExpressRoute circuit?
  - id: ExpressRouteCircuitAuthorizations_ListKeys
    intent: Get the key for an ExpressRoute circuit authorization
    question: What key is tied to an ExpressRoute circuit authorization?
  phrasing_ops: 5
  slug: azure-networking-services-expressroutecircuitauthorizations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitConnections API from Azure Networking Services — 2 operation(s) for expressroutecircuitconnections.
  name: Azure Networking Services Express Route Circuit Connections API
  phrasing_intents:
  - id: ExpressRouteCircuitConnections_List
    intent: List ExpressRoute circuit connections
    question: Which global reach connections are attached to my ExpressRoute private peering?
  - id: ExpressRouteCircuitConnections_Get
    intent: Get an ExpressRoute circuit connection
    question: How do I look up one ExpressRoute circuit connection by name?
  - id: ExpressRouteCircuitConnections_CreateOrUpdate
    intent: Create or update an ExpressRoute circuit connection
    question: How do I add a new ExpressRoute circuit connection to a peering?
  - id: ExpressRouteCircuitConnections_Delete
    intent: Delete an ExpressRoute circuit connection
    question: How do I remove a circuit connection from an ExpressRoute peering?
  phrasing_ops: 4
  slug: azure-networking-services-expressroutecircuitconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitPeerings API from Azure Networking Services — 2 operation(s) for expressroutecircuitpeerings.
  name: Azure Networking Services Express Route Circuit Peerings API
  phrasing_intents:
  - id: ExpressRouteCircuitPeerings_List
    intent: List peerings on an ExpressRoute circuit
    question: Which peerings are configured on my ExpressRoute circuit?
  - id: ExpressRouteCircuitPeerings_Get
    intent: Get an ExpressRoute peering
    question: How do I view the settings of one peering on an ExpressRoute circuit?
  - id: ExpressRouteCircuitPeerings_CreateOrUpdate
    intent: Create or update an ExpressRoute peering
    question: How do I configure an Azure or Microsoft peering on an ExpressRoute circuit?
  - id: ExpressRouteCircuitPeerings_Delete
    intent: Delete an ExpressRoute peering
    question: How do I remove a peering from an ExpressRoute circuit?
  phrasing_ops: 4
  slug: azure-networking-services-expressroutecircuitpeerings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitRoutesTable API from Azure Networking Services — 1 operation(s) for expressroutecircuitroutestable.
  name: Azure Networking Services Express Route Circuit Routes Table API
  phrasing_intents:
  - id: ExpressRouteCircuits_ListRoutesTable
    intent: Get the advertised routes table for an ExpressRoute peering
    question: Which BGP routes are currently advertised on my ExpressRoute circuit peering?
  phrasing_ops: 1
  slug: azure-networking-services-expressroutecircuitroutestable-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitRoutesTableSummary API from Azure Networking Services — 1 operation(s) for expressroutecircuitroutestablesummary.
  name: Azure Networking Services Express Route Circuit Routes Table Summary API
  phrasing_intents:
  - id: ExpressRouteCircuits_ListRoutesTableSummary
    intent: Get the advertised routes table summary
    question: Which routes are currently advertised on my ExpressRoute circuit peering?
  phrasing_ops: 1
  slug: azure-networking-services-expressroutecircuitroutestablesummary-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitStats API from Azure Networking Services — 2 operation(s) for expressroutecircuitstats.
  name: Azure Networking Services Express Route Circuit Stats API
  phrasing_intents:
  - id: ExpressRouteCircuits_GetPeeringStats
    intent: Get stats for an ExpressRoute peering
    question: How much traffic is flowing through a specific peering on my ExpressRoute circuit?
  - id: ExpressRouteCircuits_GetStats
    intent: Get overall stats for an ExpressRoute circuit
    question: What are the total ingress and egress bytes on my ExpressRoute circuit?
  phrasing_ops: 2
  slug: azure-networking-services-expressroutecircuitstats-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteConnections API from Azure Networking Services — 2 operation(s) for expressrouteconnections.
  name: Azure Networking Services Express Route Connections API
  phrasing_intents:
  - id: ExpressRouteConnections_List
    intent: List connections on an ExpressRoute gateway
    question: Which connections are attached to my ExpressRoute gateway?
  - id: ExpressRouteConnections_Get
    intent: Get an ExpressRoute connection
    question: How do I look up one ExpressRoute connection by name?
  - id: ExpressRouteConnections_CreateOrUpdate
    intent: Create or update an ExpressRoute connection
    question: How do I attach an ExpressRoute circuit to a gateway?
  - id: ExpressRouteConnections_Delete
    intent: Delete an ExpressRoute connection
    question: How do I detach an ExpressRoute circuit from a gateway?
  phrasing_ops: 4
  slug: azure-networking-services-expressrouteconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnectionArpTable API from Azure Networking Services — 1 operation(s) for expressroutecrossconnectionarptable.
  name: Azure Networking Services Express Route Cross Connection Arp Table API
  phrasing_intents:
  - id: ExpressRouteCrossConnections_ListArpTable
    intent: Get the ARP table for an ExpressRoute cross connection
    question: What ARP entries are being advertised on my ExpressRoute cross connection?
  phrasing_ops: 1
  slug: azure-networking-services-expressroutecrossconnectionarptable-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnectionPeerings API from Azure Networking Services — 2 operation(s) for expressroutecrossconnectionpeerings.
  name: Azure Networking Services Express Route Cross Connection Peerings API
  phrasing_intents:
  - id: ExpressRouteCrossConnectionPeerings_List
    intent: List peerings on an ExpressRoute cross connection
    question: Which Azure peering configurations are set up on my ExpressRoute cross connection?
  - id: ExpressRouteCrossConnectionPeerings_Get
    intent: Get a peering on an ExpressRoute cross connection
    question: What are the settings of one peering on my ExpressRoute cross connection?
  - id: ExpressRouteCrossConnectionPeerings_CreateOrUpdate
    intent: Create or update a cross-connection peering
    question: How do I add a Microsoft peering to an ExpressRoute cross connection?
  - id: ExpressRouteCrossConnectionPeerings_Delete
    intent: Delete a peering from an ExpressRoute cross connection
    question: How do I remove a peering from an ExpressRoute cross connection?
  phrasing_ops: 4
  slug: azure-networking-services-expressroutecrossconnectionpeerings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnectionRouteTable API from Azure Networking Services — 1 operation(s) for expressroutecrossconnectionroutetable.
  name: Azure Networking Services Express Route Cross Connection Route Table API
  phrasing_intents:
  - id: ExpressRouteCrossConnections_ListRoutesTable
    intent: Get advertised routes for an ExpressRoute cross connection
    question: Which prefixes are currently advertised across my ExpressRoute cross connection?
  phrasing_ops: 1
  slug: azure-networking-services-expressroutecrossconnectionroutetable-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnectionRouteTableSummary API from Azure Networking Services — 1 operation(s) for expressroutecrossconnectionroutetablesummary.
  name: Azure Networking Services Express Route Cross Connection Route Table Summary API
  phrasing_intents:
  - id: ExpressRouteCrossConnections_ListRoutesTableSummary
    intent: Summarize a cross connection's route table
    question: What routes are advertised on an ExpressRoute cross connection?
  phrasing_ops: 1
  slug: azure-networking-services-expressroutecrossconnectionroutetablesummary-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnections API from Azure Networking Services — 11 operation(s) for expressroutecrossconnections.
  name: Azure Networking Services Express Route Cross Connections API
  phrasing_intents:
  - id: ExpressRouteCrossConnections_List
    intent: List ExpressRoute cross connections in a subscription
    question: Which ExpressRoute cross connections exist in my subscription?
  - id: ExpressRouteCrossConnections_ListByResourceGroup
    intent: List ExpressRoute cross connections
    question: Which ExpressRoute cross connections are in one resource group?
  - id: ExpressRouteCrossConnections_Get
    intent: Get an ExpressRoute cross connection
    question: How do I view the details of one ExpressRoute cross connection?
  - id: ExpressRouteCrossConnections_CreateOrUpdate
    intent: Create or update an ExpressRoute cross connection
    question: How do I create a new ExpressRoute cross connection?
  - id: ExpressRouteCrossConnections_UpdateTags
    intent: Update tags on an ExpressRoute cross connection
    question: How do I change the tags on an ExpressRoute cross connection?
  - id: ExpressRouteCrossConnections_CommitCircuitMigration
    intent: Commit an ExpressRoute circuit migration
    question: How do I finalize a cross connection's circuit migration?
  - id: ExpressRouteCrossConnections_GetCircuitMigrationInfo
    intent: Get ExpressRoute circuit migration health info
    question: Is my ExpressRoute cross connection migration healthy?
  - id: ExpressRouteCrossConnections_MigrateCircuit
    intent: Migrate an ExpressRoute circuit
    question: How do I move an ExpressRoute circuit to a new peering location?
  phrasing_ops: 13
  slug: azure-networking-services-expressroutecrossconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteGateways API from Azure Networking Services — 9 operation(s) for expressroutegateways.
  name: Azure Networking Services Express Route Gateways API
  phrasing_intents:
  - id: ExpressRouteGateways_ListBySubscription
    intent: List ExpressRoute gateways in a subscription
    question: Which ExpressRoute gateways exist across my whole subscription?
  - id: ExpressRouteGateways_ListByResourceGroup
    intent: List ExpressRoute gateways in a resource group
    question: What ExpressRoute gateways are in one resource group?
  - id: ExpressRouteGateways_Get
    intent: Get an ExpressRoute gateway
    question: How do I view the details of one ExpressRoute gateway?
  - id: ExpressRouteGateways_CreateOrUpdate
    intent: Create or update an ExpressRoute gateway
    question: How do I create an ExpressRoute gateway in a resource group?
  - id: ExpressRouteGateways_UpdateTags
    intent: Update tags on an ExpressRoute gateway
    question: Can I change the tags on an ExpressRoute gateway?
  - id: ExpressRouteGateways_Delete
    intent: Delete an ExpressRoute gateway
    question: How do I delete an ExpressRoute gateway?
  - id: ExpressRouteGateways_GetFailoverAllTestsDetails
    intent: List all ExpressRoute failover tests
    question: What failover tests have been run on my ExpressRoute gateway?
  - id: ExpressRouteGateways_GetFailoverSingleTestDetails
    intent: Get details of a gateway failover test
    question: What results did a specific ExpressRoute gateway failover test return?
  phrasing_ops: 12
  slug: azure-networking-services-expressroutegateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLagAuthorizations API from Azure Networking Services — 3 operation(s) for expressroutelagauthorizations.
  name: Azure Networking Services Express Route Lag Authorizations API
  phrasing_intents:
  - id: ExpressRouteLagAuthorizations_List
    intent: List authorizations on an ExpressRoute LAG
    question: Which authorizations are granted on my ExpressRoute LAG?
  - id: ExpressRouteLagAuthorizations_Get
    intent: Get an authorization on an ExpressRoute LAG
    question: What are the details of one authorization on my LAG?
  - id: ExpressRouteLagAuthorizations_CreateOrUpdate
    intent: Create or update an authorization on a LAG
    question: How do I grant a new authorization on an ExpressRoute LAG?
  - id: ExpressRouteLagAuthorizations_Delete
    intent: Delete an authorization from a LAG
    question: How do I revoke an authorization from my ExpressRoute LAG?
  - id: ExpressRouteLagAuthorizations_ListKeys
    intent: Get the key for a LAG authorization
    question: Where do I get the authorization key for a LAG?
  phrasing_ops: 5
  slug: azure-networking-services-expressroutelagauthorizations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLagLinks API from Azure Networking Services — 2 operation(s) for expressroutelaglinks.
  name: Azure Networking Services Express Route Lag Links API
  phrasing_intents:
  - id: ExpressRouteLags_LinksList
    intent: List links on an ExpressRoute LAG
    question: Which links are attached to my ExpressRoute LAG?
  - id: ExpressRouteLags_LinksGet
    intent: Get one link on an ExpressRoute LAG
    question: How do I check the state of a single link on a LAG?
  phrasing_ops: 2
  slug: azure-networking-services-expressroutelaglinks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLagMembers API from Azure Networking Services — 2 operation(s) for expressroutelagmembers.
  name: Azure Networking Services Express Route Lag Members API
  phrasing_intents:
  - id: ExpressRouteLags_MembersList
    intent: List members of an ExpressRoute LAG link
    question: Which members are attached to a link on my ExpressRoute LAG?
  - id: ExpressRouteLags_MembersGet
    intent: Get an ExpressRoute LAG member
    question: What are the details of one member on an ExpressRoute LAG link?
  phrasing_ops: 2
  slug: azure-networking-services-expressroutelagmembers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLags API from Azure Networking Services — 4 operation(s) for expressroutelags.
  name: Azure Networking Services Express Route Lags API
  phrasing_intents:
  - id: ExpressRouteLags_List
    intent: List ExpressRoute LAGs in a subscription
    question: Which ExpressRoute LAGs exist across my subscription?
  - id: ExpressRouteLags_ListByResourceGroup
    intent: List ExpressRoute LAGs in a resource group
    question: What ExpressRoute LAGs are in one resource group?
  - id: ExpressRouteLags_Get
    intent: Get an ExpressRoute LAG
    question: How do I look up one ExpressRoute LAG by name?
  - id: ExpressRouteLags_CreateOrUpdate
    intent: Create or replace an ExpressRoute LAG
    question: How do I create an ExpressRoute LAG for a cross-connect?
  - id: ExpressRouteLags_Update
    intent: Update tags or identity on a LAG
    question: Can I change the tags on an existing ExpressRoute LAG?
  - id: ExpressRouteLags_Delete
    intent: Delete an ExpressRoute LAG
    question: How do I delete an ExpressRoute LAG?
  - id: ExpressRouteLags_GenerateLoa
    intent: Generate a letter of authorization for a LAG
    question: How do I get a letter of authorization for a cross-connect LAG?
  phrasing_ops: 7
  slug: azure-networking-services-expressroutelags-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLinks API from Azure Networking Services — 2 operation(s) for expressroutelinks.
  name: Azure Networking Services Express Route Links API
  phrasing_intents:
  - id: ExpressRouteLinks_List
    intent: List links on an ExpressRoute port
    question: Which links are attached to my ExpressRoute port?
  - id: ExpressRouteLinks_Get
    intent: Get an ExpressRoute link
    question: What are the details of one link on my ExpressRoute port?
  phrasing_ops: 2
  slug: azure-networking-services-expressroutelinks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRoutePortAuthorizations API from Azure Networking Services — 3 operation(s) for expressrouteportauthorizations.
  name: Azure Networking Services Express Route Port Authorizations API
  phrasing_intents:
  - id: ExpressRoutePortAuthorizations_List
    intent: List authorizations on an ExpressRoute port
    question: Which authorizations exist on my ExpressRoute port?
  - id: ExpressRoutePortAuthorizations_Get
    intent: Get an ExpressRoute port authorization
    question: How do I look up one authorization on an ExpressRoute port?
  - id: ExpressRoutePortAuthorizations_CreateOrUpdate
    intent: Create or update an ExpressRoute port authorization
    question: How do I authorize a peering on an ExpressRoute port?
  - id: ExpressRoutePortAuthorizations_Delete
    intent: Delete an ExpressRoute port authorization
    question: How do I revoke an authorization from an ExpressRoute port?
  - id: ExpressRoutePortAuthorizations_ListKeys
    intent: Get an ExpressRoute port authorization key
    question: Where do I get the key for an ExpressRoute port authorization?
  phrasing_ops: 5
  slug: azure-networking-services-expressrouteportauthorizations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRoutePorts API from Azure Networking Services — 4 operation(s) for expressrouteports.
  name: Azure Networking Services Express Route Ports API
  phrasing_intents:
  - id: ExpressRoutePorts_List
    intent: List ExpressRoute ports in a subscription
    question: Which ExpressRoute ports exist across my whole subscription?
  - id: ExpressRoutePorts_ListByResourceGroup
    intent: List ExpressRoute ports in a resource group
    question: What ExpressRoute ports are in one resource group?
  - id: ExpressRoutePorts_Get
    intent: Get an ExpressRoute port
    question: How do I look up one ExpressRoute port by name?
  - id: ExpressRoutePorts_CreateOrUpdate
    intent: Create or update an ExpressRoute port
    question: How do I create an ExpressRoute port for a cross-connect?
  - id: ExpressRoutePorts_UpdateTags
    intent: Update tags on an ExpressRoute port
    question: Can I change the tags on an ExpressRoute port?
  - id: ExpressRoutePorts_Delete
    intent: Delete an ExpressRoute port
    question: How do I delete an ExpressRoute port?
  - id: ExpressRoutePorts_GenerateLOA
    intent: Generate a letter of authorization for an ExpressRoute port
    question: How do I generate a LOA for an ExpressRoute port?
  phrasing_ops: 7
  slug: azure-networking-services-expressrouteports-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRoutePortsLocations API from Azure Networking Services — 2 operation(s) for expressrouteportslocations.
  name: Azure Networking Services Express Route Ports Locations API
  phrasing_intents:
  - id: ExpressRoutePortsLocations_List
    intent: List ExpressRoutePort peering locations
    question: Which locations support ExpressRoutePort peering?
  - id: ExpressRoutePortsLocations_Get
    intent: Get an ExpressRoutePort location with its bandwidths
    question: What bandwidths are available at a specific ExpressRoutePort location?
  phrasing_ops: 2
  slug: azure-networking-services-expressrouteportslocations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteProviderPorts API from Azure Networking Services — 2 operation(s) for expressrouteproviderports.
  name: Azure Networking Services Express Route Provider Ports API
  phrasing_intents:
  - id: ExpressRouteProviderPortsLocation_List
    intent: List ExpressRoute provider ports
    question: Which ExpressRoute provider ports exist in my subscription?
  - id: ExpressRouteProviderPort
    intent: Get an ExpressRoute provider port
    question: What are the details of one provider port?
  phrasing_ops: 2
  slug: azure-networking-services-expressrouteproviderports-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteServiceProviders API from Azure Networking Services — 1 operation(s) for expressrouteserviceproviders.
  name: Azure Networking Services Express Route Service Providers API
  phrasing_intents:
  - id: ExpressRouteServiceProviders_List
    intent: List available ExpressRoute service providers
    question: Which carriers can I order an ExpressRoute circuit through?
  phrasing_ops: 1
  slug: azure-networking-services-expressrouteserviceproviders-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirewallPolicies API from Azure Networking Services — 3 operation(s) for firewallpolicies.
  name: Azure Networking Services Firewall Policies API
  phrasing_intents:
  - id: FirewallPolicies_ListAll
    intent: List all firewall policies in a subscription
    question: Which Azure Firewall Policies exist across my whole subscription?
  - id: FirewallPolicies_List
    intent: List firewall policies in a resource group
    question: What firewall policies are in one resource group?
  - id: FirewallPolicies_Get
    intent: Get a firewall policy
    question: What are the settings of a specific Azure Firewall Policy?
  - id: FirewallPolicies_CreateOrUpdate
    intent: Create or update a firewall policy
    question: How do I create a new Azure Firewall Policy?
  - id: FirewallPolicies_UpdateTags
    intent: Update tags on a firewall policy
    question: How do I retag an Azure Firewall Policy?
  - id: FirewallPolicies_Delete
    intent: Delete a firewall policy
    question: How do I delete an Azure Firewall Policy?
  phrasing_ops: 6
  slug: azure-networking-services-firewallpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirewallPolicyKubeSelectorGroups API from Azure Networking Services — 2 operation(s) for firewallpolicykubeselectorgroups.
  name: Azure Networking Services Firewall Policy Kube Selector Groups API
  phrasing_intents:
  - id: FirewallPolicyKubeSelectorGroups_List
    intent: List Kubernetes selector groups in a firewall policy
    question: Which Kubernetes selector groups are defined on my firewall policy?
  - id: FirewallPolicyKubeSelectorGroups_Get
    intent: Get a Kubernetes selector group
    question: What selectors does one kube selector group on my firewall policy contain?
  - id: FirewallPolicyKubeSelectorGroups_CreateOrUpdate
    intent: Create or update a Kubernetes selector group
    question: How do I add a Kubernetes selector group to a firewall policy?
  - id: FirewallPolicyKubeSelectorGroups_Delete
    intent: Delete a Kubernetes selector group
    question: Can I remove a Kubernetes selector group from a firewall policy?
  phrasing_ops: 4
  slug: azure-networking-services-firewallpolicykubeselectorgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirewallPolicyRuleCollectionGroups API from Azure Networking Services — 2 operation(s) for firewallpolicyrulecollectiongroups.
  name: Azure Networking Services Firewall Policy Rule Collection Groups API
  phrasing_intents:
  - id: FirewallPolicyRuleCollectionGroups_List
    intent: List rule collection groups in a firewall policy
    question: Which rule collection groups are in my Azure Firewall policy?
  - id: FirewallPolicyRuleCollectionGroups_Get
    intent: Get a firewall policy rule collection group
    question: What rules are in a specific rule collection group?
  - id: FirewallPolicyRuleCollectionGroups_CreateOrUpdate
    intent: Create or update a firewall policy rule collection group
    question: How do I add a new rule collection group to a firewall policy?
  - id: FirewallPolicyRuleCollectionGroups_Delete
    intent: Delete a firewall policy rule collection group
    question: Can I remove a rule collection group from a firewall policy?
  phrasing_ops: 4
  slug: azure-networking-services-firewallpolicyrulecollectiongroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirstPartyServiceTags API from Azure Networking Services — 3 operation(s) for firstpartyservicetags.
  name: Azure Networking Services First Party Service Tags API
  phrasing_intents:
  - id: FirstPartyServiceTags_ListAll
    intent: List all first-party service tags in a subscription
    question: Which first-party service tags exist across my whole subscription?
  - id: FirstPartyServiceTags_List
    intent: List first-party service tags in a resource group
    question: What first-party service tags are defined in one resource group?
  - id: FirstPartyServiceTags_Get
    intent: Get a first-party service tag
    question: How do I look up one first-party service tag by name?
  - id: FirstPartyServiceTags_CreateOrUpdate
    intent: Create or update a first-party service tag
    question: How do I create a new first-party service tag for my network?
  - id: FirstPartyServiceTags_UpdateTags
    intent: Update tags on a first-party service tag
    question: Can I change the tags on an existing service tag?
  - id: FirstPartyServiceTags_Delete
    intent: Delete a first-party service tag
    question: How do I delete a first-party service tag I no longer use?
  phrasing_ops: 6
  slug: azure-networking-services-firstpartyservicetags-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FlowLogs API from Azure Networking Services — 2 operation(s) for flowlogs.
  name: Azure Networking Services Flow Logs API
  phrasing_intents:
  - id: FlowLogs_List
    intent: List flow log resources in a Network Watcher
    question: Which flow logs are configured for my network security group?
  - id: FlowLogs_Get
    intent: Get a flow log resource
    question: How do I read one flow log's configuration?
  - id: FlowLogs_CreateOrUpdate
    intent: Create or update a flow log
    question: How do I enable flow logs for a network security group?
  - id: FlowLogs_UpdateTags
    intent: Update tags on a flow log
    question: Can I retag a flow log resource?
  - id: FlowLogs_Delete
    intent: Delete a flow log
    question: How do I stop flow logs for a network security group?
  phrasing_ops: 5
  slug: azure-networking-services-flowlogs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The InterconnectGroups API from Azure Networking Services — 4 operation(s) for interconnectgroups.
  name: Azure Networking Services Interconnect Groups API
  phrasing_intents:
  - id: InterconnectGroups_ListAll
    intent: List interconnect groups in a subscription
    question: Which interconnect groups exist across my whole subscription?
  - id: InterconnectGroups_List
    intent: List interconnect groups in a resource group
    question: What interconnect groups are in one resource group?
  - id: InterconnectGroups_Get
    intent: Get an interconnect group
    question: How do I view the details of one interconnect group?
  - id: InterconnectGroups_CreateOrUpdate
    intent: Create or update an interconnect group
    question: How do I create an interconnect group to connect to a network?
  - id: InterconnectGroups_UpdateTags
    intent: Update tags on an interconnect group
    question: Can I change the tags on an interconnect group?
  - id: InterconnectGroups_Delete
    intent: Delete an interconnect group
    question: How do I remove an interconnect group I no longer need?
  - id: InterconnectGroups_GetNodeAvailability
    intent: Check node availability in an interconnect group
    question: Which nodes in my interconnect group are available?
  phrasing_ops: 7
  slug: azure-networking-services-interconnectgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IpAllocations API from Azure Networking Services — 3 operation(s) for ipallocations.
  name: Azure Networking Services Ip Allocations API
  phrasing_intents:
  - id: IpAllocations_List
    intent: List IP allocations in a subscription
    question: Which IP allocations exist across my whole subscription?
  - id: IpAllocations_ListByResourceGroup
    intent: List IP allocations in a resource group
    question: What IP allocations are in one resource group?
  - id: IpAllocations_Get
    intent: Get an IP allocation
    question: How do I look up one IP allocation by name?
  - id: IpAllocations_CreateOrUpdate
    intent: Create or update an IP allocation
    question: How do I create a new IP allocation for my WAF?
  - id: IpAllocations_UpdateTags
    intent: Update tags on an IP allocation
    question: How do I retag an existing IP allocation?
  - id: IpAllocations_Delete
    intent: Delete an IP allocation
    question: Can I delete an IP allocation I no longer need?
  phrasing_ops: 6
  slug: azure-networking-services-ipallocations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IpamPools API from Azure Networking Services — 4 operation(s) for ipampools.
  name: Azure Networking Services Ipam Pools API
  phrasing_intents:
  - id: IpamPools_List
    intent: List IP address pools in a network manager
    question: Which IP address pools are defined in my network manager?
  - id: IpamPools_Get
    intent: Get an IP address pool
    question: What are the properties of one IP address pool?
  - id: IpamPools_Create
    intent: Create an IP address pool
    question: How do I define a new IP address pool in my network manager?
  - id: IpamPools_Update
    intent: Update an IP address pool
    question: Can I change the tags on an existing IP address pool?
  - id: IpamPools_Delete
    intent: Delete an IP address pool
    question: Can I remove an IP address pool from a network manager?
  - id: IpamPools_GetPoolUsage
    intent: Get usage of an IP address pool
    question: How much of my IP address pool is in use?
  - id: IpamPools_ListAssociatedResources
    intent: List resources using an IP address pool
    question: Which resources are assigned addresses from a given IPAM pool?
  phrasing_ops: 7
  slug: azure-networking-services-ipampools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IpGroups API from Azure Networking Services — 3 operation(s) for ipgroups.
  name: Azure Networking Services Ip Groups API
  phrasing_intents:
  - id: IpGroups_List
    intent: List IP address groups in a subscription
    question: Which IP address groups exist across my whole subscription?
  - id: IpGroups_ListByResourceGroup
    intent: List IP address groups in a resource group
    question: What IP address groups are in one resource group?
  - id: IpGroups_Get
    intent: Get an IP address group
    question: How do I read the IP addresses in one IP group?
  - id: IpGroups_CreateOrUpdate
    intent: Create or update an IP address group
    question: How do I create an IP address group to group firewall IPs?
  - id: IpGroups_UpdateGroups
    intent: Update tags on an IP address group
    question: How do I change the tags on an IP address group?
  - id: IpGroups_Delete
    intent: Delete an IP address group
    question: How do I delete an IP address group?
  phrasing_ops: 6
  slug: azure-networking-services-ipgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LocalNetworkGateways API from Azure Networking Services — 2 operation(s) for localnetworkgateways.
  name: Azure Networking Services Local Network Gateways API
  phrasing_intents:
  - id: LocalNetworkGateways_List
    intent: List local network gateways
    question: Which local network gateways exist in my resource group?
  - id: LocalNetworkGateways_Get
    intent: Get a local network gateway
    question: What address prefix and location does a specific local network gateway have?
  - id: LocalNetworkGateways_CreateOrUpdate
    intent: Create or update a local network gateway
    question: How do I add an on-premises gateway for a VPN connection?
  - id: LocalNetworkGateways_UpdateTags
    intent: Update tags on a local network gateway
    question: Can I retag an existing local network gateway?
  - id: LocalNetworkGateways_Delete
    intent: Delete a local network gateway
    question: Can I remove an on-premises gateway I no longer need?
  phrasing_ops: 5
  slug: azure-networking-services-localnetworkgateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NatGateways API from Azure Networking Services — 3 operation(s) for natgateways.
  name: Azure Networking Services Nat Gateways API
  phrasing_intents:
  - id: NatGateways_ListAll
    intent: List NAT gateways in a subscription
    question: Which NAT gateways exist across my whole subscription?
  - id: NatGateways_List
    intent: List NAT gateways in a resource group
    question: What NAT gateways are in one resource group?
  - id: NatGateways_Get
    intent: Get a NAT gateway
    question: How do I read the configuration of one NAT gateway?
  - id: NatGateways_CreateOrUpdate
    intent: Create or update a NAT gateway
    question: How do I create a NAT gateway for outbound SNAT?
  - id: NatGateways_UpdateTags
    intent: Update tags on a NAT gateway
    question: Can I change the tags on an existing NAT gateway?
  - id: NatGateways_Delete
    intent: Delete a NAT gateway
    question: How do I delete a NAT gateway I no longer need?
  phrasing_ops: 6
  slug: azure-networking-services-natgateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Network Interfaces API from Azure Networking Services — 1 operation(s) for network interfaces.
  name: Azure Networking Services Network Interfaces API
  phrasing_intents:
  - id: NetworkInterfaceTapConfigurations_CreateOrUpdate
    intent: Create or update a network interface tap
    question: How do I start capturing traffic from a network interface to a virtual network tap?
  - id: NetworkInterfaceTapConfigurations_Delete
    intent: Delete a network interface tap
    question: How do I stop traffic capture by removing a tap from a network interface?
  - id: NetworkInterfaceTapConfigurations_Get
    intent: Get a network interface's tap configuration
    question: How do I see the configuration of one virtual network tap on a network interface?
  - id: NetworkInterfaces_ListAll
    intent: List all network interfaces in a subscription
    question: Which network interfaces exist across my whole subscription?
  - id: NetworkInterfaces_List
    intent: List network interfaces in a resource group
    question: What network interfaces are in one resource group?
  - id: NetworkInterfaces_Get
    intent: Get a network interface
    question: How do I look up a single network interface by name?
  - id: NetworkInterfaces_CreateOrUpdate
    intent: Create or update a network interface
    question: How do I create a new network interface in a resource group?
  - id: NetworkInterfaces_UpdateTags
    intent: Update tags on a network interface
    question: How do I change the tags on a network interface?
  phrasing_ops: 18
  slug: azure-networking-services-network-interfaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkGroups API from Azure Networking Services — 2 operation(s) for networkgroups.
  name: Azure Networking Services Network Groups API
  phrasing_intents:
  - id: NetworkGroups_List
    intent: List network groups in a network manager
    question: Which network groups are defined in my network manager?
  - id: NetworkGroups_Get
    intent: Get a network group
    question: What is configured on one network group?
  - id: NetworkGroups_CreateOrUpdate
    intent: Create or update a network group
    question: How do I define a new network group in a network manager?
  - id: NetworkGroups_Delete
    intent: Delete a network group
    question: How do I remove a network group from a network manager?
  phrasing_ops: 4
  slug: azure-networking-services-networkgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerActiveConfigurations API from Azure Networking Services — 1 operation(s) for networkmanageractiveconfigurations.
  name: Azure Networking Services Network Manager Active Configurations API
  phrasing_intents:
  - id: ListActiveSecurityAdminRules
    intent: List active security admin rules
    question: Which security admin rules are currently active in my network manager?
  phrasing_ops: 1
  slug: azure-networking-services-networkmanageractiveconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerActiveConnectivityConfigurations API from Azure Networking Services — 1 operation(s) for networkmanageractiveconnectivityconfigurations.
  name: Azure Networking Services Network Manager Active Connectivity Configurations API
  phrasing_intents:
  - id: ListActiveConnectivityConfigurations
    intent: List active connectivity configurations
    question: Which connectivity configurations are active in my network manager?
  phrasing_ops: 1
  slug: azure-networking-services-networkmanageractiveconnectivityconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerConnections API from Azure Networking Services — 4 operation(s) for networkmanagerconnections.
  name: Azure Networking Services Network Manager Connections API
  phrasing_intents:
  - id: ManagementGroupNetworkManagerConnections_List
    intent: List network manager connections for a management group
    question: Which network manager connections has my management group created?
  - id: ManagementGroupNetworkManagerConnections_Get
    intent: Get a network manager connection in a management group
    question: What are the properties of one network manager connection in my management group?
  - id: ManagementGroupNetworkManagerConnections_CreateOrUpdate
    intent: Create a network manager connection in a management group
    question: How do I connect a Network Manager across a management group?
  - id: ManagementGroupNetworkManagerConnections_Delete
    intent: Delete a network manager connection in a management group
    question: Can I delete a network manager connection my management group created?
  - id: SubscriptionNetworkManagerConnections_List
    intent: List network manager connections for a subscription
    question: Which network manager connections exist in my subscription?
  - id: SubscriptionNetworkManagerConnections_Get
    intent: Get a network manager connection in a subscription
    question: What is the state of one network manager connection in my subscription?
  - id: SubscriptionNetworkManagerConnections_CreateOrUpdate
    intent: Create a network manager connection in a subscription
    question: Can I create a network manager connection scoped to a single subscription?
  - id: SubscriptionNetworkManagerConnections_Delete
    intent: Delete a network manager connection in a subscription
    question: Can I delete a network manager connection my subscription created?
  phrasing_ops: 8
  slug: azure-networking-services-networkmanagerconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerEffectiveConnectivityConfiguration API from Azure Networking Services — 1 operation(s) for networkmanagereffectiveconnectivityconfiguration.
  name: Azure Networking Services Network Manager Effective Connectivity Configuration API
  phrasing_intents:
  - id: ListNetworkManagerEffectiveConnectivityConfigurations
    intent: List effective connectivity configurations on a VNet
    question: Which Network Manager connectivity configurations are actually applied to my virtual network?
  phrasing_ops: 1
  slug: azure-networking-services-networkmanagereffectiveconnectivityconfiguration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerEffectiveSecurityAdminRules API from Azure Networking Services — 1 operation(s) for networkmanagereffectivesecurityadminrules.
  name: Azure Networking Services Network Manager Effective Security Admin Rules API
  phrasing_intents:
  - id: ListNetworkManagerEffectiveSecurityAdminRules
    intent: List effective security admin rules on a VNet
    question: Which network manager security admin rules are actually applied to my virtual network?
  phrasing_ops: 1
  slug: azure-networking-services-networkmanagereffectivesecurityadminrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerRoutingConfigurations API from Azure Networking Services — 2 operation(s) for networkmanagerroutingconfigurations.
  name: Azure Networking Services Network Manager Routing Configurations API
  phrasing_intents:
  - id: NetworkManagerRoutingConfigurations_List
    intent: List routing configurations in a network manager
    question: Which routing configurations are defined in my network manager?
  - id: NetworkManagerRoutingConfigurations_Get
    intent: Get a routing configuration
    question: How do I read one routing configuration by name?
  - id: NetworkManagerRoutingConfigurations_CreateOrUpdate
    intent: Create or update a routing configuration
    question: How do I create a routing configuration for a network manager?
  - id: NetworkManagerRoutingConfigurations_Delete
    intent: Delete a routing configuration
    question: How do I delete a routing configuration from a network manager?
  phrasing_ops: 4
  slug: azure-networking-services-networkmanagerroutingconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagers API from Azure Networking Services — 5 operation(s) for networkmanagers.
  name: Azure Networking Services Network Managers API
  phrasing_intents:
  - id: NetworkManagers_ListBySubscription
    intent: List network managers in a subscription
    question: Which network managers exist across my whole subscription?
  - id: NetworkManagers_List
    intent: List network managers in a resource group
    question: What network managers are in one resource group?
  - id: NetworkManagers_Get
    intent: Get a network manager
    question: How do I read the configuration of one network manager?
  - id: NetworkManagers_CreateOrUpdate
    intent: Create or update a network manager
    question: How do I create a network manager to manage my network configurations?
  - id: NetworkManagers_Patch
    intent: Update tags on a network manager
    question: Can I change just the tags on a network manager?
  - id: NetworkManagers_Delete
    intent: Delete a network manager
    question: How do I delete a network manager I no longer use?
  - id: NetworkManagerCommits_Post
    intent: Commit a network manager configuration
    question: How do I commit a network manager's configuration to target regions?
  - id: NetworkManagerDeploymentStatus_List
    intent: List deployment status of a network manager
    question: Which regions has my network manager been deployed to, and what is the status?
  phrasing_ops: 8
  slug: azure-networking-services-networkmanagers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkProfiles API from Azure Networking Services — 3 operation(s) for networkprofiles.
  name: Azure Networking Services Network Profiles API
  phrasing_intents:
  - id: NetworkProfiles_ListAll
    intent: List all network profiles in a subscription
    question: Which network profiles exist across my whole subscription?
  - id: NetworkProfiles_List
    intent: List network profiles in a resource group
    question: What network profiles are in one resource group?
  - id: NetworkProfiles_Get
    intent: Get a network profile
    question: How do I view one network profile's settings?
  - id: NetworkProfiles_CreateOrUpdate
    intent: Create or update a network profile
    question: How do I create a network profile for a WAF deployment?
  - id: NetworkProfiles_UpdateTags
    intent: Update tags on a network profile
    question: How do I retag a network profile?
  - id: NetworkProfiles_Delete
    intent: Delete a network profile
    question: Can I delete a network profile I no longer use?
  phrasing_ops: 6
  slug: azure-networking-services-networkprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityGroups API from Azure Networking Services — 3 operation(s) for networksecuritygroups.
  name: Azure Networking Services Network Security Groups API
  phrasing_intents:
  - id: NetworkSecurityGroups_ListAll
    intent: List all network security groups in a subscription
    question: Which network security groups exist across my whole subscription?
  - id: NetworkSecurityGroups_List
    intent: List network security groups in a resource group
    question: What network security groups are in one resource group?
  - id: NetworkSecurityGroups_Get
    intent: Get a network security group
    question: What are the rules of a specific network security group?
  - id: NetworkSecurityGroups_CreateOrUpdate
    intent: Create or update a network security group
    question: How do I create a network security group with rules?
  - id: NetworkSecurityGroups_UpdateTags
    intent: Update tags on a network security group
    question: Can I change the tags on an existing NSG?
  - id: NetworkSecurityGroups_Delete
    intent: Delete a network security group
    question: How do I delete a network security group?
  phrasing_ops: 6
  slug: azure-networking-services-networksecuritygroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterAccessRules API from Azure Networking Services — 3 operation(s) for networksecurityperimeteraccessrules.
  name: Azure Networking Services Network Security Perimeter Access Rules API
  phrasing_intents:
  - id: NetworkSecurityPerimeterAccessRules_List
    intent: List network security perimeter access rules
    question: Which network access rules are defined in my network security perimeter profile?
  - id: NetworkSecurityPerimeterAccessRules_Get
    intent: Get a network security perimeter access rule
    question: What does one access rule in my perimeter profile allow or deny?
  - id: NetworkSecurityPerimeterAccessRules_CreateOrUpdate
    intent: Create or update a network security perimeter access rule
    question: How do I add a new network access rule to a perimeter profile?
  - id: NetworkSecurityPerimeterAccessRules_Delete
    intent: Delete a network security perimeter access rule
    question: How do I remove an access rule from a perimeter profile?
  - id: NetworkSecurityPerimeterAccessRules_Reconcile
    intent: Reconcile a network security perimeter access rule
    question: How do I reconcile a perimeter access rule with its actual state?
  phrasing_ops: 5
  slug: azure-networking-services-networksecurityperimeteraccessrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterAssociableResourceTypes API from Azure Networking Services — 1 operation(s) for networksecurityperimeterassociableresourcetypes.
  name: Azure Networking Services Network Security Perimeter Associable Resource Types API
  phrasing_intents:
  - id: NetworkSecurityPerimeterAssociableResourceTypes_List
    intent: List resources that can join a network security perimeter
    question: Which resource types can be associated with a network security perimeter?
  phrasing_ops: 1
  slug: azure-networking-services-networksecurityperimeterassociableresourcetypes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterAssociations API from Azure Networking Services — 3 operation(s) for networksecurityperimeterassociations.
  name: Azure Networking Services Network Security Perimeter Associations API
  phrasing_intents:
  - id: NetworkSecurityPerimeterAssociations_List
    intent: List resources associated with a network security perimeter
    question: Which resources are associated with a network security perimeter?
  - id: NetworkSecurityPerimeterAssociations_Get
    intent: Get a network security perimeter association
    question: What does a specific perimeter association look like?
  - id: NetworkSecurityPerimeterAssociations_CreateOrUpdate
    intent: Associate a resource with a network security perimeter
    question: How do I associate a resource with a network security perimeter?
  - id: NetworkSecurityPerimeterAssociations_Delete
    intent: Delete a network security perimeter association
    question: How do I remove a resource from a network security perimeter?
  - id: NetworkSecurityPerimeterAssociations_Reconcile
    intent: Reconcile a network security perimeter association
    question: How do I reconcile an NSP association?
  phrasing_ops: 5
  slug: azure-networking-services-networksecurityperimeterassociations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterLinkReferences API from Azure Networking Services — 2 operation(s) for networksecurityperimeterlinkreferences.
  name: Azure Networking Services Network Security Perimeter Link References API
  phrasing_intents:
  - id: NetworkSecurityPerimeterLinkReferences_List
    intent: List link references on a network security perimeter
    question: Which link references are attached to a network security perimeter?
  - id: NetworkSecurityPerimeterLinkReferences_Get
    intent: Get a link reference on a perimeter
    question: What does one link reference on a network security perimeter contain?
  - id: NetworkSecurityPerimeterLinkReferences_Delete
    intent: Delete a link reference from a perimeter
    question: How do I detach a link reference from a network security perimeter?
  phrasing_ops: 3
  slug: azure-networking-services-networksecurityperimeterlinkreferences-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterLinks API from Azure Networking Services — 2 operation(s) for networksecurityperimeterlinks.
  name: Azure Networking Services Network Security Perimeter Links API
  phrasing_intents:
  - id: NetworkSecurityPerimeterLinks_List
    intent: List links on a network security perimeter
    question: Which links are attached to my network security perimeter?
  - id: NetworkSecurityPerimeterLinks_Get
    intent: Get a network security perimeter link
    question: What are the properties of one link on my perimeter?
  - id: NetworkSecurityPerimeterLinks_CreateOrUpdate
    intent: Create or update a network security perimeter link
    question: How do I attach a new link to a network security perimeter?
  - id: NetworkSecurityPerimeterLinks_Delete
    intent: Delete a network security perimeter link
    question: How do I detach a link from a network security perimeter?
  phrasing_ops: 4
  slug: azure-networking-services-networksecurityperimeterlinks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterLoggingConfigurations API from Azure Networking Services — 2 operation(s) for networksecurityperimeterloggingconfigurations.
  name: Azure Networking Services Network Security Perimeter Logging Configurations API
  phrasing_intents:
  - id: NetworkSecurityPerimeterLoggingConfigurations_List
    intent: List logging configurations for a network security perimeter
    question: Which logging configurations are set up on my network security perimeter?
  - id: NetworkSecurityPerimeterLoggingConfigurations_Get
    intent: Get a network security perimeter logging configuration
    question: What are the log settings of one perimeter logging configuration?
  - id: NetworkSecurityPerimeterLoggingConfigurations_CreateOrUpdate
    intent: Create or update network perimeter logging
    question: How do I turn on logging for a network security perimeter?
  - id: NetworkSecurityPerimeterLoggingConfigurations_Delete
    intent: Delete a network security perimeter logging configuration
    question: Can I remove a logging configuration from a network security perimeter?
  phrasing_ops: 4
  slug: azure-networking-services-networksecurityperimeterloggingconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterOperationStatuses API from Azure Networking Services — 1 operation(s) for networksecurityperimeteroperationstatuses.
  name: Azure Networking Services Network Security Perimeter Operation Statuses API
  phrasing_intents:
  - id: NetworkSecurityPerimeterOperationStatuses_Get
    intent: Check a network security perimeter operation
    question: Has my network security perimeter operation finished?
  phrasing_ops: 1
  slug: azure-networking-services-networksecurityperimeteroperationstatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterProfiles API from Azure Networking Services — 2 operation(s) for networksecurityperimeterprofiles.
  name: Azure Networking Services Network Security Perimeter Profiles API
  phrasing_intents:
  - id: NetworkSecurityPerimeterProfiles_List
    intent: List network security perimeter profiles
    question: Which network security perimeter profiles are defined in my perimeter?
  - id: NetworkSecurityPerimeterProfiles_Get
    intent: Get a network security perimeter profile
    question: What properties does a specific network security perimeter profile have?
  - id: NetworkSecurityPerimeterProfiles_CreateOrUpdate
    intent: Create or update a network security perimeter profile
    question: How do I create a network security perimeter profile?
  - id: NetworkSecurityPerimeterProfiles_Delete
    intent: Delete a network security perimeter profile
    question: How do I delete a network security perimeter profile?
  phrasing_ops: 4
  slug: azure-networking-services-networksecurityperimeterprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeters API from Azure Networking Services — 3 operation(s) for networksecurityperimeters.
  name: Azure Networking Services Network Security Perimeters API
  phrasing_intents:
  - id: NetworkSecurityPerimeters_ListBySubscription
    intent: List network security perimeters in a subscription
    question: Which network security perimeters exist across my whole subscription?
  - id: NetworkSecurityPerimeters_List
    intent: List network security perimeters in a resource group
    question: What network security perimeters are in one resource group?
  - id: NetworkSecurityPerimeters_Get
    intent: Get a network security perimeter
    question: How do I look up one network security perimeter by name?
  - id: NetworkSecurityPerimeters_CreateOrUpdate
    intent: Create or update a network security perimeter
    question: How do I create a network security perimeter?
  - id: NetworkSecurityPerimeters_Patch
    intent: Patch tags on a network security perimeter
    question: Can I change just the tags on a perimeter?
  - id: NetworkSecurityPerimeters_Delete
    intent: Delete a network security perimeter
    question: How do I delete a network security perimeter?
  phrasing_ops: 6
  slug: azure-networking-services-networksecurityperimeters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterServiceTags API from Azure Networking Services — 1 operation(s) for networksecurityperimeterservicetags.
  name: Azure Networking Services Network Security Perimeter Service Tags API
  phrasing_intents:
  - id: NetworkSecurityPerimeterServiceTags_List
    intent: List NSP service tags for a region
    question: Which service tags can I use in network security perimeters for a region?
  phrasing_ops: 1
  slug: azure-networking-services-networksecurityperimeterservicetags-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkVirtualAppliances API from Azure Networking Services — 10 operation(s) for networkvirtualappliances.
  name: Azure Networking Services Network Virtual Appliances API
  phrasing_intents:
  - id: NetworkVirtualAppliances_List
    intent: List network virtual appliances in a subscription
    question: Which network virtual appliances exist across my whole subscription?
  - id: NetworkVirtualAppliances_ListByResourceGroup
    intent: List network virtual appliances in a resource group
    question: What network virtual appliances are in one resource group?
  - id: NetworkVirtualAppliances_Get
    intent: Get a network virtual appliance
    question: How do I look up one network virtual appliance by name?
  - id: NetworkVirtualAppliances_CreateOrUpdate
    intent: Create or update a network virtual appliance
    question: How do I deploy a new network virtual appliance?
  - id: NetworkVirtualAppliances_UpdateTags
    intent: Update tags on a network virtual appliance
    question: Can I change the tags on a network virtual appliance?
  - id: NetworkVirtualAppliances_Delete
    intent: Delete a network virtual appliance
    question: How do I delete a network virtual appliance?
  - id: NetworkVirtualAppliances_AbortMigration
    intent: Abort a network virtual appliance migration
    question: How do I roll back a network virtual appliance migration that is in progress?
  - id: NetworkVirtualAppliances_CommitMigration
    intent: Commit a network virtual appliance migration
    question: How do I finalize a network virtual appliance migration?
  phrasing_ops: 13
  slug: azure-networking-services-networkvirtualappliances-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkWatchers API from Azure Networking Services — 15 operation(s) for networkwatchers.
  name: Azure Networking Services Network Watchers API
  phrasing_intents:
  - id: NetworkWatchers_ListAll
    intent: List network watchers across a subscription
    question: Which network watchers exist in my whole subscription?
  - id: NetworkWatchers_List
    intent: List network watchers in a resource group
    question: What network watchers are in one resource group?
  - id: NetworkWatchers_Get
    intent: Get a network watcher
    question: How do I look up one network watcher by name?
  - id: NetworkWatchers_CreateOrUpdate
    intent: Create or update a network watcher
    question: How do I create a network watcher in a resource group?
  - id: NetworkWatchers_UpdateTags
    intent: Update tags on a network watcher
    question: Can I change the tags on a network watcher?
  - id: NetworkWatchers_Delete
    intent: Delete a network watcher
    question: How do I delete a network watcher I no longer need?
  - id: NetworkWatchers_ListAvailableProviders
    intent: List available internet providers for a network watcher
    question: Which internet service providers can I choose from for a network watcher?
  - id: NetworkWatchers_GetAzureReachabilityReport
    intent: Get latency to Azure for selected providers
    question: How reachable is Azure from my location through a given internet service provider?
  phrasing_ops: 18
  slug: azure-networking-services-networkwatchers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The P2SVpnGateways API from Azure Networking Services — 6 operation(s) for p2svpngateways.
  name: Azure Networking Services P2S Vpn Gateways API
  phrasing_intents:
  - id: P2sVpnGateways_UpdateTags
    intent: Update tags on a P2S VPN gateway
    question: How do I retag a P2S VPN gateway in a resource group?
  - id: P2sVpnGateways_DisconnectP2sVpnConnections
    intent: Disconnect P2S VPN connections
    question: How do I disconnect specific P2S VPN connections from a gateway?
  - id: P2sVpnGateways_GenerateVpnProfile
    intent: Generate a P2S VPN profile
    question: How do I generate a VPN profile for P2S clients?
  - id: P2sVpnGateways_GetP2sVpnConnectionHealth
    intent: Get P2S VPN connection health
    question: Are my P2S VPN users connected?
  - id: P2sVpnGateways_GetP2sVpnConnectionHealthDetailed
    intent: Get detailed P2S VPN connection health
    question: Can I get a detailed health report for specific P2S VPN users?
  - id: P2SVpnGateways_Reset
    intent: Reset a P2S VPN gateway
    question: How do I reset the primary of a P2S VPN gateway?
  phrasing_ops: 6
  slug: azure-networking-services-p2svpngateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PacketCaptures API from Azure Networking Services — 4 operation(s) for packetcaptures.
  name: Azure Networking Services Packet Captures API
  phrasing_intents:
  - id: PacketCaptures_List
    intent: List packet capture sessions
    question: Which packet captures are running in my network watcher?
  - id: PacketCaptures_Get
    intent: Get a packet capture session
    question: How do I check the settings of one packet capture?
  - id: PacketCaptures_Create
    intent: Create and start a packet capture on a VM
    question: How do I capture network packets from a virtual machine in Azure?
  - id: PacketCaptures_Delete
    intent: Delete a packet capture session
    question: How do I stop and delete a packet capture?
  - id: PacketCaptures_GetStatus
    intent: Check a running packet capture's status
    question: Is my packet capture still running?
  - id: PacketCaptures_Stop
    intent: Stop a packet capture session
    question: How do I stop a packet capture early?
  phrasing_ops: 6
  slug: azure-networking-services-packetcaptures-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PeerExpressRouteCircuitConnections API from Azure Networking Services — 2 operation(s) for peerexpressroutecircuitconnections.
  name: Azure Networking Services Peer Express Route Circuit Connections API
  phrasing_intents:
  - id: PeerExpressRouteCircuitConnections_List
    intent: List global reach peer connections on a peering
    question: Which global reach peer connections are attached to a private peering?
  - id: PeerExpressRouteCircuitConnections_Get
    intent: Get a global reach peer connection
    question: How do I look up one global reach peer connection on a peering?
  phrasing_ops: 2
  slug: azure-networking-services-peerexpressroutecircuitconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateDnsZoneGroups API from Azure Networking Services — 2 operation(s) for privatednszonegroups.
  name: Azure Networking Services Private Dns Zone Groups API
  phrasing_intents:
  - id: PrivateDnsZoneGroups_List
    intent: List private DNS zone groups on a private endpoint
    question: Which private DNS zone groups are attached to my private endpoint?
  - id: PrivateDnsZoneGroups_Get
    intent: Get a private endpoint's zone group
    question: Which private DNS zones are linked to a private endpoint?
  - id: PrivateDnsZoneGroups_CreateOrUpdate
    intent: Create or update a private DNS zone group
    question: How do I attach a private DNS zone group to a private endpoint?
  - id: PrivateDnsZoneGroups_Delete
    intent: Delete a private DNS zone group
    question: How do I detach a private DNS zone group from a private endpoint?
  phrasing_ops: 4
  slug: azure-networking-services-privatednszonegroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkService API from Azure Networking Services — 1 operation(s) for privatelinkservice.
  name: Azure Networking Services Private Link Service API
  phrasing_intents:
  - id: PrivateLinkServices_CreateOrUpdate
    intent: Create or update a private link service
    question: How do I create a private link service to expose a backend to private endpoints?
  phrasing_ops: 1
  slug: azure-networking-services-privatelinkservice-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkServices API from Azure Networking Services — 9 operation(s) for privatelinkservices.
  name: Azure Networking Services Private Link Services API
  phrasing_intents:
  - id: PrivateLinkServices_ListAutoApprovedPrivateLinkServices
    intent: List private link services auto-approved in a region
    question: Which private link service IDs can I auto-approve in a region?
  - id: PrivateLinkServices_CheckPrivateLinkServiceVisibility
    intent: Check whether a subscription can see a private link service
    question: Is my subscription visible to a private link service alias?
  - id: PrivateLinkServices_ListBySubscription
    intent: List all private link services in a subscription
    question: What private link services exist across my whole subscription?
  - id: PrivateLinkServices_ListAutoApprovedPrivateLinkServicesByResourceGroup
    intent: List private link services auto-approved in a region
    question: Which private link service IDs can my subscription auto-approve in a region?
  - id: PrivateLinkServices_CheckPrivateLinkServiceVisibilityByResourceGroup
    intent: Check alias visibility for a resource group
    question: Is my subscription able to see a private link service alias through a specific resource group?
  - id: PrivateLinkServices_List
    intent: List private link services in a resource group
    question: What private link services are in a resource group?
  - id: PrivateLinkServices_Get
    intent: Get a private link service
    question: How do I look up one private link service by name?
  - id: PrivateLinkServices_Delete
    intent: Delete a private link service
    question: How do I delete a private link service?
  phrasing_ops: 12
  slug: azure-networking-services-privatelinkservices-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PublicIPAddresses API from Azure Networking Services — 6 operation(s) for publicipaddresses.
  name: Azure Networking Services Public IP Addresses API
  phrasing_intents:
  - id: PublicIPAddresses_ListAll
    intent: List all public IP addresses in a subscription
    question: Which public IP addresses exist across my whole subscription?
  - id: PublicIPAddresses_List
    intent: List public IP addresses in a resource group
    question: What public IP addresses live in one resource group?
  - id: PublicIPAddresses_Get
    intent: Get a public IP address
    question: How do I look up one public IP address by name?
  - id: PublicIPAddresses_CreateOrUpdate
    intent: Create or update a public IP address
    question: How do I create a static public IP address for a load balancer?
  - id: PublicIPAddresses_UpdateTags
    intent: Update tags on a public IP address
    question: How do I retag a public IP address?
  - id: PublicIPAddresses_Delete
    intent: Delete a public IP address
    question: How do I release a public IP address I no longer need?
  - id: PublicIPAddresses_DdosProtectionStatus
    intent: Check DDoS protection status of a public IP
    question: Is DDoS protection enabled on this public IP address?
  - id: PublicIPAddresses_DisassociateCloudServiceReservedPublicIp
    intent: Swap a cloud service's reserved IP for a standalone IP
    question: How do I move a cloud service from its reserved IP to a standalone public IP?
  phrasing_ops: 9
  slug: azure-networking-services-publicipaddresses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PublicIPPrefixes API from Azure Networking Services — 3 operation(s) for publicipprefixes.
  name: Azure Networking Services Public IP Prefixes API
  phrasing_intents:
  - id: PublicIPPrefixes_ListAll
    intent: List all public IP prefixes in a subscription
    question: Which public IP prefixes exist across my whole subscription?
  - id: PublicIPPrefixes_List
    intent: List public IP prefixes in a resource group
    question: What public IP prefixes are in one resource group?
  - id: PublicIPPrefixes_Get
    intent: Get a public IP prefix
    question: How do I look up one public IP prefix by name?
  - id: PublicIPPrefixes_CreateOrUpdate
    intent: Create or update a public IP prefix
    question: How do I create a static or dynamic public IP prefix?
  - id: PublicIPPrefixes_UpdateTags
    intent: Update tags on a public IP prefix
    question: How do I retag an existing public IP prefix?
  - id: PublicIPPrefixes_Delete
    intent: Delete a public IP prefix
    question: How do I delete a public IP prefix I no longer need?
  phrasing_ops: 6
  slug: azure-networking-services-publicipprefixes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ReachabilityAnalysisIntent API from Azure Networking Services — 1 operation(s) for reachabilityanalysisintent.
  name: Azure Networking Services Reachability Analysis Intent API
  phrasing_intents:
  - id: ReachabilityAnalysisIntents_Delete
    intent: Delete a reachability analysis intent
    question: How do I remove a reachability analysis intent from a network manager workspace?
  phrasing_ops: 1
  slug: azure-networking-services-reachabilityanalysisintent-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ReachabilityAnalysisIntents API from Azure Networking Services — 2 operation(s) for reachabilityanalysisintents.
  name: Azure Networking Services Reachability Analysis Intents API
  phrasing_intents:
  - id: ReachabilityAnalysisIntents_List
    intent: List reachability analysis intents
    question: Which reachability analysis intents exist in my network manager workspace?
  - id: ReachabilityAnalysisIntents_Get
    intent: Get a reachability analysis intent
    question: What are the properties of one reachability analysis intent?
  - id: ReachabilityAnalysisIntents_Create
    intent: Create a reachability analysis intent
    question: How do I define a new reachability analysis intent?
  phrasing_ops: 3
  slug: azure-networking-services-reachabilityanalysisintents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ReachabilityAnalysisRuns API from Azure Networking Services — 2 operation(s) for reachabilityanalysisruns.
  name: Azure Networking Services Reachability Analysis Runs API
  phrasing_intents:
  - id: ReachabilityAnalysisRuns_List
    intent: List reachability analysis runs
    question: Which reachability analysis runs have been run in my network manager workspace?
  - id: ReachabilityAnalysisRuns_Get
    intent: Get a reachability analysis run
    question: What did a specific reachability analysis run find?
  - id: ReachabilityAnalysisRuns_Create
    intent: Run a reachability analysis
    question: How do I kick off a reachability analysis in my network manager workspace?
  - id: ReachabilityAnalysisRuns_Delete
    intent: Delete a reachability analysis run
    question: Can I delete an old reachability analysis run?
  phrasing_ops: 4
  slug: azure-networking-services-reachabilityanalysisruns-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RouteFilterRules API from Azure Networking Services — 2 operation(s) for routefilterrules.
  name: Azure Networking Services Route Filter Rules API
  phrasing_intents:
  - id: RouteFilterRules_ListByRouteFilter
    intent: List rules in a route filter
    question: Which rules are in my route filter?
  - id: RouteFilterRules_Get
    intent: Get a route filter rule
    question: What does one rule in my route filter contain?
  - id: RouteFilterRules_CreateOrUpdate
    intent: Create or update a route filter rule
    question: How do I add a rule to a route filter?
  - id: RouteFilterRules_Delete
    intent: Delete a route filter rule
    question: How do I remove a rule from a route filter?
  phrasing_ops: 4
  slug: azure-networking-services-routefilterrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RouteFilters API from Azure Networking Services — 3 operation(s) for routefilters.
  name: Azure Networking Services Route Filters API
  phrasing_intents:
  - id: RouteFilters_List
    intent: List route filters in a subscription
    question: Which route filters exist across my whole subscription?
  - id: RouteFilters_ListByResourceGroup
    intent: List route filters in a resource group
    question: What route filters are in one resource group?
  - id: RouteFilters_Get
    intent: Get a route filter
    question: How do I read the prefixes and properties of one route filter?
  - id: RouteFilters_CreateOrUpdate
    intent: Create or update a route filter
    question: How do I create a route filter to group BGP prefixes?
  - id: RouteFilters_UpdateTags
    intent: Update tags on a route filter
    question: How do I retag a route filter?
  - id: RouteFilters_Delete
    intent: Delete a route filter
    question: How do I delete a route filter I no longer need?
  phrasing_ops: 6
  slug: azure-networking-services-routefilters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Routes API from Azure Networking Services — 2 operation(s) for routes.
  name: Azure Networking Services Routes API
  phrasing_intents:
  - id: Routes_List
    intent: List routes in a route table
    question: What routes are in my route table?
  - id: Routes_Get
    intent: Get a route from a route table
    question: How do I read one route from a route table?
  - id: Routes_CreateOrUpdate
    intent: Create or update a route in a route table
    question: How do I add a new route to a route table?
  - id: Routes_Delete
    intent: Delete a route from a route table
    question: How do I remove a route from a route table?
  phrasing_ops: 4
  slug: azure-networking-services-routes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RoutingRuleCollections API from Azure Networking Services — 2 operation(s) for routingrulecollections.
  name: Azure Networking Services Routing Rule Collections API
  phrasing_intents:
  - id: RoutingRuleCollections_List
    intent: List routing rule collections in a configuration
    question: Which routing rule collections are in my network manager routing configuration?
  - id: RoutingRuleCollections_Get
    intent: Get a routing rule collection
    question: What rules are in one routing rule collection?
  - id: RoutingRuleCollections_CreateOrUpdate
    intent: Create or update a routing rule collection
    question: How do I add a new routing rule collection to a configuration?
  - id: RoutingRuleCollections_Delete
    intent: Delete a routing rule collection
    question: How do I remove a routing rule collection from a configuration?
  phrasing_ops: 4
  slug: azure-networking-services-routingrulecollections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ScopeConnections API from Azure Networking Services — 2 operation(s) for scopeconnections.
  name: Azure Networking Services Scope Connections API
  phrasing_intents:
  - id: ScopeConnections_List
    intent: List scope connections for a network manager
    question: Which scope connections has my network manager created?
  - id: ScopeConnections_Get
    intent: Get a scope connection
    question: How do I look up one scope connection by name?
  - id: ScopeConnections_CreateOrUpdate
    intent: Create or update a scope connection
    question: How do I create a cross-tenant scope connection?
  - id: ScopeConnections_Delete
    intent: Delete a scope connection
    question: How do I delete a scope connection my network manager created?
  phrasing_ops: 4
  slug: azure-networking-services-scopeconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityAdminConfigurations API from Azure Networking Services — 2 operation(s) for securityadminconfigurations.
  name: Azure Networking Services Security Admin Configurations API
  phrasing_intents:
  - id: SecurityAdminConfigurations_List
    intent: List network manager security admin configurations
    question: Which security admin configurations exist on my network manager?
  - id: SecurityAdminConfigurations_Get
    intent: Get a network manager security admin configuration
    question: What properties does one security admin configuration on my network manager have?
  - id: SecurityAdminConfigurations_CreateOrUpdate
    intent: Create or update a network manager security admin config
    question: How do I set up a security admin configuration on a network manager?
  - id: SecurityAdminConfigurations_Delete
    intent: Delete a network manager security admin configuration
    question: How do I delete a security admin configuration from a network manager?
  phrasing_ops: 4
  slug: azure-networking-services-securityadminconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityPartnerProviders API from Azure Networking Services — 3 operation(s) for securitypartnerproviders.
  name: Azure Networking Services Security Partner Providers API
  phrasing_intents:
  - id: SecurityPartnerProviders_List
    intent: List security partner providers in a subscription
    question: Which security partner providers are registered in my subscription?
  - id: SecurityPartnerProviders_ListByResourceGroup
    intent: List security partner providers in a resource group
    question: What security partner providers exist in one resource group?
  - id: SecurityPartnerProviders_Get
    intent: Get a security partner provider
    question: How do I look up one security partner provider by name?
  - id: SecurityPartnerProviders_CreateOrUpdate
    intent: Create or update a security partner provider
    question: How do I register a new security partner provider?
  - id: SecurityPartnerProviders_UpdateTags
    intent: Update tags on a security partner provider
    question: Can I change the tags on a partner provider?
  - id: SecurityPartnerProviders_Delete
    intent: Delete a security partner provider
    question: How do I remove a security partner provider I no longer use?
  phrasing_ops: 6
  slug: azure-networking-services-securitypartnerproviders-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityUserConfigurations API from Azure Networking Services — 2 operation(s) for securityuserconfigurations.
  name: Azure Networking Services Security User Configurations API
  phrasing_intents:
  - id: SecurityUserConfigurations_List
    intent: List user security configurations in a network manager
    question: Which user security configurations are defined in my network manager?
  - id: SecurityUserConfigurations_Get
    intent: Get a user security configuration
    question: How do I read one user security configuration from a network manager?
  - id: SecurityUserConfigurations_CreateOrUpdate
    intent: Create or update a user security configuration
    question: How do I create a user security configuration in a network manager?
  - id: SecurityUserConfigurations_Delete
    intent: Delete a user security configuration
    question: How do I delete a user security configuration from a network manager?
  phrasing_ops: 4
  slug: azure-networking-services-securityuserconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityUserRuleCollections API from Azure Networking Services — 2 operation(s) for securityuserrulecollections.
  name: Azure Networking Services Security User Rule Collections API
  phrasing_intents:
  - id: SecurityUserRuleCollections_List
    intent: List user rule collections in a network manager config
    question: Which user rule collections are defined in my network manager security configuration?
  - id: SecurityUserRuleCollections_Get
    intent: Get a user rule collection
    question: What rules are in a particular user rule collection?
  - id: SecurityUserRuleCollections_CreateOrUpdate
    intent: Create or update a security user rule collection
    question: How do I create a User Rule Collection that defines security rules for an Azure Virtual Network Manager configuration?
  - id: SecurityUserRuleCollections_Delete
    intent: Delete a user rule collection
    question: How do I remove a user rule collection from a network manager configuration?
  phrasing_ops: 4
  slug: azure-networking-services-securityuserrulecollections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityUserRules API from Azure Networking Services — 2 operation(s) for securityuserrules.
  name: Azure Networking Services Security User Rules API
  phrasing_intents:
  - id: SecurityUserRules_List
    intent: List user rule collection rules
    question: What user rules are in a network manager rule collection?
  - id: SecurityUserRules_Get
    intent: Get a user rule
    question: How do I read one user rule from a rule collection?
  - id: SecurityUserRules_CreateOrUpdate
    intent: Create or update a user rule
    question: How do I add a user rule to a rule collection?
  - id: SecurityUserRules_Delete
    intent: Delete a user rule
    question: How do I delete a user rule from a rule collection?
  phrasing_ops: 4
  slug: azure-networking-services-securityuserrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServiceEndpointPolicies API from Azure Networking Services — 3 operation(s) for serviceendpointpolicies.
  name: Azure Networking Services Service Endpoint Policies API
  phrasing_intents:
  - id: ServiceEndpointPolicies_List
    intent: List service endpoint policies in a subscription
    question: Which service endpoint policies exist across my whole subscription?
  - id: ServiceEndpointPolicies_ListByResourceGroup
    intent: List service endpoint policies in a resource group
    question: What service endpoint policies are in one resource group?
  - id: ServiceEndpointPolicies_Get
    intent: Get a service endpoint policy
    question: How do I read the definition of one service endpoint policy?
  - id: ServiceEndpointPolicies_CreateOrUpdate
    intent: Create or update a service endpoint policy
    question: How do I create a service endpoint policy to control access to Azure resources?
  - id: ServiceEndpointPolicies_UpdateTags
    intent: Update tags on a service endpoint policy
    question: Can I change the tags on an existing service endpoint policy?
  - id: ServiceEndpointPolicies_Delete
    intent: Delete a service endpoint policy
    question: How do I delete a service endpoint policy?
  phrasing_ops: 6
  slug: azure-networking-services-serviceendpointpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServiceEndpointPolicyDefinitions API from Azure Networking Services — 2 operation(s) for serviceendpointpolicydefinitions.
  name: Azure Networking Services Service Endpoint Policy Definitions API
  phrasing_intents:
  - id: ServiceEndpointPolicyDefinitions_ListByResourceGroup
    intent: List definitions in a service endpoint policy
    question: What service endpoint policy definitions are in my service endpoint policy?
  - id: ServiceEndpointPolicyDefinitions_Delete
    intent: Delete a service endpoint policy definition
    question: How do I remove a definition from a service endpoint policy?
  - id: ServiceEndpointPolicyDefinitions_Get
    intent: Get a service endpoint policy definition
    question: How do I read one definition inside a service endpoint policy?
  - id: ServiceEndpointPolicyDefinitions_CreateOrUpdate
    intent: Create or update a service endpoint policy definition
    question: How do I add a new definition to a service endpoint policy?
  phrasing_ops: 4
  slug: azure-networking-services-serviceendpointpolicydefinitions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServiceGateways API from Azure Networking Services — 7 operation(s) for servicegateways.
  name: Azure Networking Services Service Gateways API
  phrasing_intents:
  - id: ServiceGateways_ListAll
    intent: List all service gateways in a subscription
    question: Which service gateways exist across my whole subscription?
  - id: ServiceGateways_List
    intent: List service gateways in a resource group
    question: What service gateways are in one resource group?
  - id: ServiceGateways_Get
    intent: Get a service gateway
    question: How do I look up one service gateway by name?
  - id: ServiceGateways_CreateOrUpdate
    intent: Create or update a service gateway
    question: How do I create a service gateway in a resource group?
  - id: ServiceGateways_UpdateTags
    intent: Update tags on a service gateway
    question: How do I retag an existing service gateway?
  - id: ServiceGateways_Delete
    intent: Delete a service gateway
    question: How do I delete a service gateway?
  - id: ServiceGateways_GetAddressLocations
    intent: Get address locations of a service gateway
    question: Which address locations does a service gateway have?
  - id: ServiceGateways_GetServices
    intent: List services in a service gateway
    question: What services are attached to a service gateway?
  phrasing_ops: 10
  slug: azure-networking-services-servicegateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The StaticCidrs API from Azure Networking Services — 2 operation(s) for staticcidrs.
  name: Azure Networking Services Static Cidrs API
  phrasing_intents:
  - id: StaticCidrs_List
    intent: List static CIDR blocks in an IPAM pool
    question: Which static CIDR blocks are in my IPAM pool?
  - id: StaticCidrs_Get
    intent: Get a static CIDR block in an IPAM pool
    question: What are the details of one static CIDR in my IPAM pool?
  - id: StaticCidrs_Create
    intent: Create or update a static CIDR block in an IPAM pool
    question: How do I add a static CIDR block to an IPAM pool?
  - id: StaticCidrs_Delete
    intent: Delete a static CIDR block from an IPAM pool
    question: How do I remove a static CIDR block from an IPAM pool?
  phrasing_ops: 4
  slug: azure-networking-services-staticcidrs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The StaticMembers API from Azure Networking Services — 2 operation(s) for staticmembers.
  name: Azure Networking Services Static Members API
  phrasing_intents:
  - id: StaticMembers_List
    intent: List static members in a network group
    question: Which static members are in my network group?
  - id: StaticMembers_Get
    intent: Get a static member
    question: What properties does a particular static member have?
  - id: StaticMembers_CreateOrUpdate
    intent: Create or update a static member
    question: How do I add a static member to a network group?
  - id: StaticMembers_Delete
    intent: Delete a static member
    question: How do I remove a static member from a network group?
  phrasing_ops: 4
  slug: azure-networking-services-staticmembers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subgroups API from Azure Networking Services — 2 operation(s) for subgroups.
  name: Azure Networking Services Subgroups API
  phrasing_intents:
  - id: Subgroups_List
    intent: List subgroups in an interconnect group
    question: Which subgroups are in my interconnect group?
  - id: Subgroups_Get
    intent: Get a subgroup in an interconnect group
    question: How do I look up one subgroup by name?
  phrasing_ops: 2
  slug: azure-networking-services-subgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TrafficAnalytics API from Azure Networking Services — 2 operation(s) for trafficanalytics.
  name: Azure Networking Services Traffic Analytics API
  phrasing_intents:
  - id: NetworkWatchers_SetFlowLogConfiguration
    intent: Enable flow log and traffic analytics on a resource
    question: How do I turn on flow log for an Azure virtual network?
  - id: NetworkWatchers_GetFlowLogStatus
    intent: Check flow log and traffic analytics status on a resource
    question: Is flow log turned on for my resource, and what traffic analytics status does it have?
  phrasing_ops: 2
  slug: azure-networking-services-trafficanalytics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Usages API from Azure Networking Services — 1 operation(s) for usages.
  name: Azure Networking Services Usages API
  phrasing_intents:
  - id: Usages_List
    intent: List network resource usages in a region
    question: How much of my network resources have I used in a given Azure region?
  phrasing_ops: 1
  slug: azure-networking-services-usages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VerifierWorkspaces API from Azure Networking Services — 2 operation(s) for verifierworkspaces.
  name: Azure Networking Services Verifier Workspaces API
  phrasing_intents:
  - id: VerifierWorkspaces_List
    intent: List verifier workspaces in a network manager
    question: Which verifier workspaces exist in my network manager?
  - id: VerifierWorkspaces_Get
    intent: Get a verifier workspace
    question: What are the details of one verifier workspace?
  - id: VerifierWorkspaces_Create
    intent: Create a verifier workspace
    question: How do I create a verifier workspace for my network manager?
  - id: VerifierWorkspaces_Update
    intent: Update a verifier workspace
    question: Can I change the tags on an existing verifier workspace?
  - id: VerifierWorkspaces_Delete
    intent: Delete a verifier workspace
    question: Can I delete a verifier workspace from my network manager?
  phrasing_ops: 5
  slug: azure-networking-services-verifierworkspaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VipSwap API from Azure Networking Services — 2 operation(s) for vipswap.
  name: Azure Networking Services Vip Swap API
  phrasing_intents:
  - id: VipSwap_List
    intent: List staging and production slots of a cloud service
    question: Which slot type, staging or production, does my cloud service use?
  - id: VipSwap_Get
    intent: Get the slot type of a cloud service
    question: Is my cloud service currently in staging or production?
  - id: VipSwap_Create
    intent: Swap VIPs between cloud service slots
    question: How do I swap the IP address between staging and production slots of a cloud service?
  phrasing_ops: 3
  slug: azure-networking-services-vipswap-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualApplianceSites API from Azure Networking Services — 2 operation(s) for virtualappliancesites.
  name: Azure Networking Services Virtual Appliance Sites API
  phrasing_intents:
  - id: VirtualApplianceSites_List
    intent: List sites of a network virtual appliance
    question: Which sites are configured on my network virtual appliance?
  - id: VirtualApplianceSites_Get
    intent: Get a virtual appliance site
    question: What are the details of one site on my network virtual appliance?
  - id: VirtualApplianceSites_CreateOrUpdate
    intent: Create or update a virtual appliance site
    question: How do I add a new site to my network virtual appliance?
  - id: VirtualApplianceSites_Delete
    intent: Delete a virtual appliance site
    question: Can I remove a site from my network virtual appliance?
  phrasing_ops: 4
  slug: azure-networking-services-virtualappliancesites-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualApplianceSkus API from Azure Networking Services — 2 operation(s) for virtualapplianceskus.
  name: Azure Networking Services Virtual Appliance Skus API
  phrasing_intents:
  - id: VirtualApplianceSkus_List
    intent: List network virtual appliance SKUs
    question: Which virtual appliance SKUs can I deploy in my subscription?
  - id: VirtualApplianceSkus_Get
    intent: Get one network virtual appliance SKU
    question: What does a specific virtual appliance SKU include?
  phrasing_ops: 2
  slug: azure-networking-services-virtualapplianceskus-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkApplianceCapabilities API from Azure Networking Services — 2 operation(s) for virtualnetworkappliancecapabilities.
  name: Azure Networking Services Virtual Network Appliance Capabilities API
  phrasing_intents:
  - id: VirtualNetworkApplianceCapabilities_List
    intent: List capabilities of a virtual network appliance
    question: What capabilities does my virtual network appliance support?
  - id: VirtualNetworkApplianceCapabilities_Get
    intent: Get one capability of a virtual network appliance
    question: How do I read a single capability of a virtual network appliance?
  - id: VirtualNetworkApplianceCapabilities_CreateOrUpdate
    intent: Create or update a capability on a virtual network appliance
    question: How do I add a new capability to a virtual network appliance?
  - id: VirtualNetworkApplianceCapabilities_Delete
    intent: Delete a capability from a virtual network appliance
    question: How do I remove a capability from a virtual network appliance?
  phrasing_ops: 4
  slug: azure-networking-services-virtualnetworkappliancecapabilities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkAppliances API from Azure Networking Services — 3 operation(s) for virtualnetworkappliances.
  name: Azure Networking Services Virtual Network Appliances API
  phrasing_intents:
  - id: VirtualNetworkAppliances_ListAll
    intent: List all virtual network appliances in a subscription
    question: Which virtual network appliances exist across my whole subscription?
  - id: VirtualNetworkAppliances_List
    intent: List virtual network appliances in a resource group
    question: What virtual network appliances are in one resource group?
  - id: VirtualNetworkAppliances_Get
    intent: Get a virtual network appliance
    question: What are the details of a specific virtual network appliance?
  - id: VirtualNetworkAppliances_CreateOrUpdate
    intent: Create or update a virtual network appliance
    question: How do I create a new virtual network appliance?
  - id: VirtualNetworkAppliances_UpdateTags
    intent: Update tags on a virtual network appliance
    question: Can I change the tags on a virtual network appliance?
  - id: VirtualNetworkAppliances_Delete
    intent: Delete a virtual network appliance
    question: How do I delete a virtual network appliance?
  phrasing_ops: 6
  slug: azure-networking-services-virtualnetworkappliances-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkGatewayConnections API from Azure Networking Services — 8 operation(s) for virtualnetworkgatewayconnections.
  name: Azure Networking Services Virtual Network Gateway Connections API
  phrasing_intents:
  - id: VirtualNetworkGatewayConnections_List
    intent: List virtual network gateway connections
    question: Which VPN connections have I created between my virtual network gateways?
  - id: VirtualNetworkGatewayConnections_Get
    intent: Get a virtual network gateway connection
    question: What are the settings of one virtual network gateway connection?
  - id: VirtualNetworkGatewayConnections_CreateOrUpdate
    intent: Create or update a virtual network gateway connection
    question: How do I create a new site-to-site VPN connection between gateways?
  - id: VirtualNetworkGatewayConnections_UpdateTags
    intent: Update tags on a virtual network gateway connection
    question: Can I change the tags on a virtual network gateway connection?
  - id: VirtualNetworkGatewayConnections_Delete
    intent: Delete a virtual network gateway connection
    question: How do I remove a VPN connection between virtual network gateways?
  - id: VirtualNetworkGatewayConnections_GetIkeSas
    intent: List IKE security associations for a gateway connection
    question: What IKE security associations are established on a virtual network gateway connection?
  - id: VirtualNetworkGatewayConnections_ResetConnection
    intent: Reset a virtual network gateway connection
    question: How do I reset a VPN connection between gateways?
  - id: VirtualNetworkGatewayConnections_GetSharedKey
    intent: Get a virtual network gateway connection shared key
    question: Where do I find the shared key for a virtual network gateway connection?
  phrasing_ops: 12
  slug: azure-networking-services-virtualnetworkgatewayconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkGateways API from Azure Networking Services — 27 operation(s) for virtualnetworkgateways.
  name: Azure Networking Services Virtual Network Gateways API
  phrasing_intents:
  - id: VirtualNetworkGateways_VpnDeviceConfigurationScript
    intent: Get a VPN device configuration script
    question: How do I get the XML configuration script for a VPN device on my virtual network gateway?
  - id: VirtualNetworkGateways_List
    intent: List virtual network gateways in a resource group
    question: Which virtual network gateways exist in my resource group?
  - id: VirtualNetworkGateways_Get
    intent: Get a virtual network gateway
    question: What are the settings of a specific virtual network gateway?
  - id: VirtualNetworkGateways_CreateOrUpdate
    intent: Create or update a virtual network gateway
    question: How do I create a new virtual network gateway in a resource group?
  - id: VirtualNetworkGateways_UpdateTags
    intent: Update tags on a virtual network gateway
    question: How do I change the tags on a virtual network gateway?
  - id: VirtualNetworkGateways_Delete
    intent: Delete a virtual network gateway
    question: How do I delete a virtual network gateway?
  - id: VirtualNetworkGateways_ListConnections
    intent: List connections on a virtual network gateway
    question: Which connections are attached to my virtual network gateway?
  - id: VirtualNetworkGateways_DisconnectVirtualNetworkGatewayVpnConnections
    intent: Disconnect VPN connections on a gateway
    question: How do I disconnect specific P2S VPN connections from a gateway?
  phrasing_ops: 30
  slug: azure-networking-services-virtualnetworkgateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkTap API from Azure Networking Services — 1 operation(s) for virtualnetworktap.
  name: Azure Networking Services Virtual Network Tap API
  phrasing_intents:
  - id: VirtualNetworkTaps_Get
    intent: Get a virtual network tap
    question: How do I look up a virtual network tap by name?
  - id: VirtualNetworkTaps_CreateOrUpdate
    intent: Create or update a virtual network tap
    question: How do I create a virtual network tap to mirror traffic?
  - id: VirtualNetworkTaps_UpdateTags
    intent: Update tags on a virtual network tap
    question: How do I change the tags on a virtual network tap?
  - id: VirtualNetworkTaps_Delete
    intent: Delete a virtual network tap
    question: How do I remove a virtual network tap?
  phrasing_ops: 4
  slug: azure-networking-services-virtualnetworktap-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkTaps API from Azure Networking Services — 2 operation(s) for virtualnetworktaps.
  name: Azure Networking Services Virtual Network Taps API
  phrasing_intents:
  - id: VirtualNetworkTaps_ListAll
    intent: List all virtual network taps in a subscription
    question: Which virtual network taps exist across my whole subscription?
  - id: VirtualNetworkTaps_ListByResourceGroup
    intent: List virtual network taps in a resource group
    question: What virtual network taps are in one resource group?
  phrasing_ops: 2
  slug: azure-networking-services-virtualnetworktaps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualRouterPeerings API from Azure Networking Services — 2 operation(s) for virtualrouterpeerings.
  name: Azure Networking Services Virtual Router Peerings API
  phrasing_intents:
  - id: VirtualRouterPeerings_List
    intent: List peerings on a virtual router
    question: Which BGP peerings are configured on my virtual router?
  - id: VirtualRouterPeerings_Get
    intent: Get a virtual router peering
    question: What are the settings of one peering on my virtual router?
  - id: VirtualRouterPeerings_CreateOrUpdate
    intent: Create or update a virtual router peering
    question: How do I add a BGP peering to my virtual router?
  - id: VirtualRouterPeerings_Delete
    intent: Delete a virtual router peering
    question: How do I remove a BGP peering from my virtual router?
  phrasing_ops: 4
  slug: azure-networking-services-virtualrouterpeerings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualRouters API from Azure Networking Services — 3 operation(s) for virtualrouters.
  name: Azure Networking Services Virtual Routers API
  phrasing_intents:
  - id: VirtualRouters_List
    intent: List virtual routers in a subscription
    question: Which virtual routers exist across my whole subscription?
  - id: VirtualRouters_ListByResourceGroup
    intent: List virtual routers in a resource group
    question: What virtual routers are in one resource group?
  - id: VirtualRouters_Get
    intent: Get a virtual router
    question: How do I view one virtual router's settings?
  - id: VirtualRouters_CreateOrUpdate
    intent: Create or update a virtual router
    question: How do I create a virtual router?
  - id: VirtualRouters_Delete
    intent: Delete a virtual router
    question: How do I delete a virtual router?
  phrasing_ops: 5
  slug: azure-networking-services-virtualrouters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualWANs API from Azure Networking Services — 2 operation(s) for virtualwans.
  name: Azure Networking Services Virtual WANs API
  phrasing_intents:
  - id: VirtualHubs_UpdateTags
    intent: Update tags on a virtual hub
    question: How do I retag a virtual hub?
  - id: VirtualWans_UpdateTags
    intent: Update tags on a virtual WAN
    question: How do I retag a virtual WAN?
  phrasing_ops: 2
  slug: azure-networking-services-virtualwans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VpnGateways API from Azure Networking Services — 4 operation(s) for vpngateways.
  name: Azure Networking Services Vpn Gateways API
  phrasing_intents:
  - id: VpnGateways_UpdateTags
    intent: Update tags on a VPN gateway
    question: How do I retag a virtual WAN VPN gateway?
  - id: VpnGateways_Reset
    intent: Reset a VPN gateway's primary instance
    question: How do I reset the primary instance of a VPN gateway?
  - id: VpnGateways_StartPacketCapture
    intent: Start packet capture on a VPN gateway
    question: How do I capture packets on a VPN gateway for troubleshooting?
  - id: VpnGateways_StopPacketCapture
    intent: Stop packet capture on a VPN gateway
    question: How do I stop packet capture on a VPN gateway?
  phrasing_ops: 4
  slug: azure-networking-services-vpngateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The vpnLinkConnections API from Azure Networking Services — 1 operation(s) for vpnlinkconnections.
  name: Azure Networking Services Vpn Link Connections API
  phrasing_intents:
  - id: VpnLinkConnections_ResetConnection
    intent: Reset a VPN link connection
    question: How do I reset a failed VPN link connection?
  phrasing_ops: 1
  slug: azure-networking-services-vpnlinkconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VpnServerConfigurations API from Azure Networking Services — 2 operation(s) for vpnserverconfigurations.
  name: Azure Networking Services Vpn Server Configurations API
  phrasing_intents:
  - id: VpnServerConfigurations_UpdateTags
    intent: Update tags on a VPN server configuration
    question: How do I retag a VPN server configuration?
  - id: VpnServerConfigurations_ListRadiusSecrets
    intent: List RADIUS secrets for a VPN server configuration
    question: What RADIUS secrets are configured on my VPN server configuration?
  phrasing_ops: 2
  slug: azure-networking-services-vpnserverconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VpnSites API from Azure Networking Services — 1 operation(s) for vpnsites.
  name: Azure Networking Services Vpn Sites API
  phrasing_intents:
  - id: VpnSites_UpdateTags
    intent: Update tags on a VPN site
    question: How do I retag a VPN site in Azure?
  phrasing_ops: 1
  slug: azure-networking-services-vpnsites-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebApplicationFirewallPolicies API from Azure Networking Services — 3 operation(s) for webapplicationfirewallpolicies.
  name: Azure Networking Services Web Application Firewall Policies API
  phrasing_intents:
  - id: WebApplicationFirewallPolicies_ListAll
    intent: List all WAF policies in a subscription
    question: Which web application firewall policies exist across my whole subscription?
  - id: WebApplicationFirewallPolicies_List
    intent: List WAF policies in a resource group
    question: What WAF policies are in one resource group?
  - id: WebApplicationFirewallPolicies_Get
    intent: Get a WAF policy
    question: How do I view the rules of a specific web application firewall policy?
  - id: WebApplicationFirewallPolicies_CreateOrUpdate
    intent: Create or update a WAF policy
    question: How do I create a web application firewall policy?
  - id: WebApplicationFirewallPolicies_Delete
    intent: Delete a WAF policy
    question: How do I delete a web application firewall policy?
  phrasing_ops: 5
  slug: azure-networking-services-webapplicationfirewallpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebCategories API from Azure Networking Services — 2 operation(s) for webcategories.
  name: Azure Networking Services Web Categories API
  phrasing_intents:
  - id: WebCategories_ListBySubscription
    intent: List Azure Web Categories in a subscription
    question: Which Azure Web Categories are available in my subscription?
  - id: WebCategories_Get
    intent: Get an Azure Web Category
    question: What are the details of one Azure Web Category by name?
  phrasing_ops: 2
  slug: azure-networking-services-webcategories-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Application Gateways API from Azure Networking Services — 14 operation(s) for application gateways.
  name: Azure Networking Services Application Gateways API
  phrasing_intents:
  - id: ApplicationGateways_ListAvailableRequestHeaders
    intent: List request headers available for app gateways
    question: Which HTTP request headers can I set on an application gateway?
  - id: ApplicationGateways_ListAvailableResponseHeaders
    intent: List response headers available for app gateways
    question: Which HTTP response headers can I set on an application gateway?
  - id: ApplicationGateways_ListAvailableServerVariables
    intent: List server variables for app gateways
    question: What server variables can I use in application gateway rules?
  - id: ApplicationGateways_ListAvailableSslOptions
    intent: List SSL options for app gateways
    question: Which SSL options can I choose for an application gateway?
  - id: ApplicationGateways_ListAvailableSslPredefinedPolicies
    intent: List predefined SSL policies for app gateways
    question: What predefined SSL policies exist for application gateways?
  - id: ApplicationGateways_GetSslPredefinedPolicy
    intent: Get one predefined SSL policy
    question: What settings does a specific predefined SSL policy have?
  - id: ApplicationGateways_ListAvailableWafRuleSets
    intent: List WAF rule sets for app gateways
    question: Which web application firewall rule sets can I use on an application gateway?
  - id: ApplicationGateways_ListAll
    intent: List all application gateways in a subscription
    question: Which application gateways exist across my whole subscription?
  phrasing_ops: 17
  slug: azure-networking-services-application-gateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRoute Circuits API from Azure Networking Services — 7 operation(s) for expressroute circuits.
  name: Azure Networking Services ExpressRoute Circuits API
  phrasing_intents:
  - id: ExpressRouteCircuits_ListAll
    intent: List all ExpressRoute circuits in a subscription
    question: Which ExpressRoute circuits exist across my whole subscription?
  - id: ExpressRouteCircuits_List
    intent: List ExpressRoute circuits in a resource group
    question: What ExpressRoute circuits are in one resource group?
  - id: ExpressRouteCircuits_Get
    intent: Get an ExpressRoute circuit
    question: How do I view the details of one ExpressRoute circuit?
  - id: ExpressRouteCircuits_CreateOrUpdate
    intent: Create or update an ExpressRoute circuit
    question: How do I create a new ExpressRoute circuit?
  - id: ExpressRouteCircuits_UpdateTags
    intent: Update tags on an ExpressRoute circuit
    question: How do I retag an ExpressRoute circuit?
  - id: ExpressRouteCircuits_Delete
    intent: Delete an ExpressRoute circuit
    question: How do I delete an ExpressRoute circuit?
  - id: ExpressRouteCircuits_GetCircuitLinkFailoverAllTestsDetails
    intent: List all ExpressRoute link failover tests
    question: What link failover tests have been run on my ExpressRoute circuit?
  - id: ExpressRouteCircuits_GetCircuitLinkFailoverSingleTestDetails
    intent: Get one ExpressRoute link failover test
    question: What were the results of a specific link failover test?
  phrasing_ops: 10
  slug: azure-networking-services-expressroute-circuits-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Load Balancers API from Azure Networking Services — 20 operation(s) for load balancers.
  name: Azure Networking Services Load Balancers API
  phrasing_intents:
  - id: LoadBalancers_ListAll
    intent: List all load balancers in a subscription
    question: Which load balancers exist across my whole subscription?
  - id: LoadBalancers_SwapPublicIpAddresses
    intent: Swap VIPs between two load balancers
    question: Can I swap the public IP addresses of two load balancers?
  - id: LoadBalancers_List
    intent: List load balancers in a resource group
    question: What load balancers are in one resource group?
  - id: LoadBalancers_Get
    intent: Get a load balancer
    question: How do I view the configuration of one load balancer?
  - id: LoadBalancers_CreateOrUpdate
    intent: Create or update a load balancer
    question: How do I create a new load balancer?
  - id: LoadBalancers_UpdateTags
    intent: Update tags on a load balancer
    question: How do I retag an existing load balancer?
  - id: LoadBalancers_Delete
    intent: Delete a load balancer
    question: Can I delete a load balancer I no longer use?
  - id: LoadBalancerBackendAddressPools_List
    intent: List backend address pools of a load balancer
    question: Which backend address pools does a load balancer have?
  phrasing_ops: 27
  slug: azure-networking-services-load-balancers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoints API from Azure Networking Services — 3 operation(s) for private endpoints.
  name: Azure Networking Services Private Endpoints API
  phrasing_intents:
  - id: PrivateEndpoints_ListBySubscription
    intent: List private endpoints in a subscription
    question: Which private endpoints exist across my whole subscription?
  - id: PrivateEndpoints_List
    intent: List private endpoints in a resource group
    question: What private endpoints are in one resource group?
  - id: PrivateEndpoints_Get
    intent: Get a private endpoint
    question: How do I look up one private endpoint by name?
  - id: PrivateEndpoints_CreateOrUpdate
    intent: Create or update a private endpoint
    question: How do I create a private endpoint in a resource group?
  - id: PrivateEndpoints_Delete
    intent: Delete a private endpoint
    question: How do I delete a private endpoint?
  phrasing_ops: 5
  slug: azure-networking-services-private-endpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Route Tables API from Azure Networking Services — 3 operation(s) for route tables.
  name: Azure Networking Services Route Tables API
  phrasing_intents:
  - id: RouteTables_ListAll
    intent: List all route tables in a subscription
    question: Which route tables exist across my whole subscription?
  - id: RouteTables_List
    intent: List route tables in a resource group
    question: What route tables live in one resource group?
  - id: RouteTables_Get
    intent: Get a route table
    question: How do I view one route table's routes?
  - id: RouteTables_CreateOrUpdate
    intent: Create or update a route table
    question: How do I create a route table to control subnet traffic?
  - id: RouteTables_UpdateTags
    intent: Update tags on a route table
    question: Can I retag an existing route table?
  - id: RouteTables_Delete
    intent: Delete a route table
    question: Can I delete a route table I no longer need?
  phrasing_ops: 6
  slug: azure-networking-services-route-tables-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Routing Rules API from Azure Networking Services — 2 operation(s) for routing rules.
  name: Azure Networking Services Routing Rules API
  phrasing_intents:
  - id: RoutingRules_List
    intent: List routing rules in a rule collection
    question: What routing rules are in a network manager routing configuration rule collection?
  - id: RoutingRules_Get
    intent: Get a routing rule
    question: How do I read one routing rule from a rule collection?
  - id: RoutingRules_CreateOrUpdate
    intent: Create or update a routing rule
    question: How do I add a new routing rule to a rule collection?
  - id: RoutingRules_Delete
    intent: Delete a routing rule
    question: How do I remove a routing rule from a rule collection?
  phrasing_ops: 4
  slug: azure-networking-services-routing-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Security Rules API from Azure Networking Services — 4 operation(s) for security rules.
  name: Azure Networking Services Security Rules API
  phrasing_intents:
  - id: DefaultSecurityRules_List
    intent: List default security rules of a NSG
    question: Which default inbound and outbound rules come with a new network security group?
  - id: DefaultSecurityRules_Get
    intent: Get a default security rule
    question: How do I read one default rule in a network security group?
  - id: SecurityRules_List
    intent: List custom security rules in a group
    question: What custom security rules have I added to my network security group?
  - id: SecurityRules_Get
    intent: Get a custom security rule
    question: How do I read one custom rule in a network security group?
  - id: SecurityRules_CreateOrUpdate
    intent: Create or update a custom security rule
    question: How do I add a custom rule to allow RDP into a subnet?
  - id: SecurityRules_Delete
    intent: Delete a custom security rule
    question: How do I remove a custom rule from a network security group?
  phrasing_ops: 6
  slug: azure-networking-services-security-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Virtual Networks API from Azure Networking Services — 4 operation(s) for virtual networks.
  name: Azure Networking Services Virtual Networks API
  phrasing_intents:
  - id: VirtualNetworks_ListAll
    intent: List all virtual networks in a subscription
    question: Which virtual networks exist across my whole subscription?
  - id: VirtualNetworks_List
    intent: List virtual networks in a resource group
    question: What virtual networks live in a particular resource group?
  - id: VirtualNetworks_Get
    intent: Get a virtual network
    question: How do I look up one virtual network by name?
  - id: VirtualNetworks_CreateOrUpdate
    intent: Create or update a virtual network
    question: How do I create a new virtual network in a resource group?
  - id: VirtualNetworks_UpdateTags
    intent: Update tags on a virtual network
    question: How do I retag an existing virtual network?
  - id: VirtualNetworks_Delete
    intent: Delete a virtual network
    question: How do I delete a virtual network I no longer need?
  - id: VirtualNetworks_MoveIpConfigurations
    intent: Move IP configurations between VNets
    question: How do I move IP configurations from one VNet to another?
  phrasing_ops: 7
  slug: azure-networking-services-virtual-networks-api
artifact_total: 465
collections:
- collection_type: postman
  name: NetworkManagementClient LoadBalancers API
  slug: postman-azure-networking-services-loadbalancers-api
- collection_type: postman
  name: NetworkManagementClient LoadBalancers Subnets API
  slug: postman-azure-networking-services-subnets-api
- collection_type: postman
  name: NetworkManagementClient LoadBalancers Subscriptions API
  slug: postman-azure-networking-services-subscriptions-api
- collection_type: postman
  name: NetworkManagementClient LoadBalancers VirtualNetworkPeerings API
  slug: postman-azure-networking-services-virtualnetworkpeerings-api
- collection_type: postman
  name: NetworkManagementClient LoadBalancers VirtualNetworks API
  slug: postman-azure-networking-services-virtualnetworks-api
- collection_type: open
  name: NetworkManagementClient LoadBalancers API
  slug: open-azure-networking-services-loadbalancers-api
- collection_type: open
  name: NetworkManagementClient LoadBalancers Subnets API
  slug: open-azure-networking-services-subnets-api
- collection_type: open
  name: NetworkManagementClient LoadBalancers Subscriptions API
  slug: open-azure-networking-services-subscriptions-api
- collection_type: open
  name: NetworkManagementClient LoadBalancers VirtualNetworkPeerings API
  slug: open-azure-networking-services-virtualnetworkpeerings-api
- collection_type: open
  name: NetworkManagementClient LoadBalancers VirtualNetworks API
  slug: open-azure-networking-services-virtualnetworks-api
common:
- group: agent
  href: https://artifacts.apis.io/azure-networking-services/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azure-networking-services/rules/azure-networking-services-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-networking-services-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-networking-services/rules/azure-networking-services-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-networking-services-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-networking-services/rules/azure-networking-services-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/azure-networking-services-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/azure-networking-services/json-ld/azure-networking-services-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-networking-services-context.jsonld
- group: design
  href: https://artifacts.apis.io/azure-networking-services/vocabulary/azure-networking-services-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azure-networking-services-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/azure-networking-services/data-model/azure-networking-services-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azure-networking-services-data-model.yml
- group: build
  href: https://artifacts.apis.io/azure-networking-services/cli/azure-networking-services-cli.yml
  title: ''
  type: CLI
  url: cli/azure-networking-services-cli.yml
- group: design
  href: https://artifacts.apis.io/azure-networking-services/conventions/azure-networking-services-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azure-networking-services-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/azure-networking-services/lifecycle/azure-networking-services-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azure-networking-services-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azure-networking-services/errors/azure-networking-services-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azure-networking-services-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azure-networking-services/conformance/azure-networking-services-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azure-networking-services-conformance.yml
- group: agent
  href: https://artifacts.apis.io/azure-networking-services/llms/azure-networking-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azure-networking-services-llms.txt
- group: auth
  href: https://artifacts.apis.io/azure-networking-services/well-known/azure-networking-services-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azure-networking-services-security.txt
- group: agent
  href: https://artifacts.apis.io/azure-networking-services/well-known/azure-networking-services-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azure-networking-services-well-known.yml
- group: other
  href: https://artifacts.apis.io/azure-networking-services/hosts/azure-networking-services-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azure-networking-services-hosts.yml
- group: other
  href: https://artifacts.apis.io/azure-networking-services/vendors/azure-networking-services-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azure-networking-services-vendors.yml
- group: build
  href: https://artifacts.apis.io/azure-networking-services/packages/azure-networking-services-packages.yml
  title: ''
  type: Packages
  url: packages/azure-networking-services-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: auth
  href: https://artifacts.apis.io/azure-networking-services/security/azure-networking-services-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/azure-networking-services-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/azure-networking-services/security/azure-networking-services-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/azure-networking-services-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/azure-networking-services/rate-limits/azure-networking-services-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/azure-networking-services-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/azure-networking-services/finops/azure-networking-services-finops.yml
  title: ''
  type: FinOps
  url: finops/azure-networking-services-finops.yml
- group: commercial
  href: https://artifacts.apis.io/azure-networking-services/plans/azure-networking-services-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azure-networking-services-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Azure/azure-rest-api-specs/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Azure/azure-rest-api-specs/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Azure/azure-rest-api-specs/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Azure/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Azure/azure-rest-api-specs/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/Azure/azure-rest-api-specs/blob/main/LICENSE
- group: start
  title: ''
  type: X-portal
  url: https://portal.azure.com
- group: operate
  title: ''
  type: X-support
  url: https://azure.microsoft.com/en-us/support/
- group: operate
  title: ''
  type: X-status
  url: https://status.azure.com/
- group: commercial
  title: ''
  type: X-terms-of-service
  url: https://azure.microsoft.com/en-us/support/legal/
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/developer/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Azure/azure-rest-api-specs
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azure-virtual-network
- group: operate
  title: ''
  type: ChangeLog
  url: https://azure.microsoft.com/en-us/updates/?query=networking
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com/#home
- group: other
  href: https://artifacts.apis.io/azure-networking-services/capabilities/azure-networking-services-capability-edges.yml
  title: Azure Networking Services Business Capability Map
  type: CapabilityMap
  url: capabilities/azure-networking-services-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-networking-services/overview
- group: agent
  href: https://artifacts.apis.io/azure-networking-services/agentic-access/azure-networking-services-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azure-networking-services-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azure-networking-services/security/azure-networking-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azure-networking-services-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/azure-networking-services/authentication/azure-networking-services-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azure-networking-services-authentication.yml
- group: auth
  href: https://artifacts.apis.io/azure-networking-services/scopes/azure-networking-services-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azure-networking-services-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/networking/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/networking/
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/rest/api/azure/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=AzureNetworkingBlog
created: '2024-01-15'
description: A comprehensive collection of Azure networking APIs for managing virtual networks, load balancers, application gateways, VPN gateways, DNS, and other networking resources in the Microsoft Azure cloud.
examples:
- key_count: 1
  name: Azure Networking Services Address Space Example
  slug: azure-networking-services-address-space-example
- key_count: 3
  name: Azure Networking Services Backend Address Pool Example
  slug: azure-networking-services-backend-address-pool-example
- key_count: 5
  name: Azure Networking Services Backend Address Pool Properties Format Example
  slug: azure-networking-services-backend-address-pool-properties-format-example
- key_count: 3
  name: Azure Networking Services Delegation Example
  slug: azure-networking-services-delegation-example
- key_count: 1
  name: Azure Networking Services Dhcp Options Example
  slug: azure-networking-services-dhcp-options-example
- key_count: 4
  name: Azure Networking Services Frontend Ip Configuration Example
  slug: azure-networking-services-frontend-ip-configuration-example
- key_count: 9
  name: Azure Networking Services Frontend Ip Configuration Properties Format Example
  slug: azure-networking-services-frontend-ip-configuration-properties-format-example
- key_count: 3
  name: Azure Networking Services Inbound Nat Pool Example
  slug: azure-networking-services-inbound-nat-pool-example
- key_count: 8
  name: Azure Networking Services Inbound Nat Pool Properties Format Example
  slug: azure-networking-services-inbound-nat-pool-properties-format-example
- key_count: 3
  name: Azure Networking Services Inbound Nat Rule Example
  slug: azure-networking-services-inbound-nat-rule-example
- key_count: 2
  name: Azure Networking Services Inbound Nat Rule List Result Example
  slug: azure-networking-services-inbound-nat-rule-list-result-example
- key_count: 8
  name: Azure Networking Services Inbound Nat Rule Properties Format Example
  slug: azure-networking-services-inbound-nat-rule-properties-format-example
- key_count: 2
  name: Azure Networking Services Ip Address Availability Result Example
  slug: azure-networking-services-ip-address-availability-result-example
- key_count: 2
  name: Azure Networking Services Load Balancer Backend Address Pool List Result Example
  slug: azure-networking-services-load-balancer-backend-address-pool-list-result-example
- key_count: 1
  name: Azure Networking Services Load Balancer Example
  slug: azure-networking-services-load-balancer-example
- key_count: 2
  name: Azure Networking Services Load Balancer Frontend Ip Configuration List Result Example
  slug: azure-networking-services-load-balancer-frontend-ip-configuration-list-result-example
- key_count: 2
  name: Azure Networking Services Load Balancer List Result Example
  slug: azure-networking-services-load-balancer-list-result-example
- key_count: 2
  name: Azure Networking Services Load Balancer Load Balancing Rule List Result Example
  slug: azure-networking-services-load-balancer-load-balancing-rule-list-result-example
- key_count: 2
  name: Azure Networking Services Load Balancer Outbound Rule List Result Example
  slug: azure-networking-services-load-balancer-outbound-rule-list-result-example
- key_count: 2
  name: Azure Networking Services Load Balancer Probe List Result Example
  slug: azure-networking-services-load-balancer-probe-list-result-example
- key_count: 9
  name: Azure Networking Services Load Balancer Properties Format Example
  slug: azure-networking-services-load-balancer-properties-format-example
- key_count: 1
  name: Azure Networking Services Load Balancer Sku Example
  slug: azure-networking-services-load-balancer-sku-example
- key_count: 3
  name: Azure Networking Services Load Balancing Rule Example
  slug: azure-networking-services-load-balancing-rule-example
- key_count: 11
  name: Azure Networking Services Load Balancing Rule Properties Format Example
  slug: azure-networking-services-load-balancing-rule-properties-format-example
- key_count: 1
  name: Azure Networking Services Network Intent Policy Configuration Example
  slug: azure-networking-services-network-intent-policy-configuration-example
- key_count: 1
  name: Azure Networking Services Network Intent Policy Example
  slug: azure-networking-services-network-intent-policy-example
- key_count: 0
  name: Azure Networking Services Network Interface Properties Format Example
  slug: azure-networking-services-network-interface-properties-format-example
- key_count: 3
  name: Azure Networking Services Outbound Rule Example
  slug: azure-networking-services-outbound-rule-example
- key_count: 7
  name: Azure Networking Services Outbound Rule Properties Format Example
  slug: azure-networking-services-outbound-rule-properties-format-example
- key_count: 2
  name: Azure Networking Services Prepare Network Policies Request Example
  slug: azure-networking-services-prepare-network-policies-request-example
- key_count: 3
  name: Azure Networking Services Probe Example
  slug: azure-networking-services-probe-example
- key_count: 7
  name: Azure Networking Services Probe Properties Format Example
  slug: azure-networking-services-probe-properties-format-example
- key_count: 5
  name: Azure Networking Services Resource Navigation Link Example
  slug: azure-networking-services-resource-navigation-link-example
- key_count: 3
  name: Azure Networking Services Resource Navigation Link Format Example
  slug: azure-networking-services-resource-navigation-link-format-example
- key_count: 2
  name: Azure Networking Services Resource Navigation Links List Result Example
  slug: azure-networking-services-resource-navigation-links-list-result-example
- key_count: 4
  name: Azure Networking Services Service Association Link Example
  slug: azure-networking-services-service-association-link-example
- key_count: 5
  name: Azure Networking Services Service Association Link Properties Format Example
  slug: azure-networking-services-service-association-link-properties-format-example
- key_count: 2
  name: Azure Networking Services Service Association Links List Result Example
  slug: azure-networking-services-service-association-links-list-result-example
- key_count: 3
  name: Azure Networking Services Service Delegation Properties Format Example
  slug: azure-networking-services-service-delegation-properties-format-example
- key_count: 3
  name: Azure Networking Services Service Endpoint Properties Format Example
  slug: azure-networking-services-service-endpoint-properties-format-example
- key_count: 2
  name: Azure Networking Services Subnet Example
  slug: azure-networking-services-subnet-example
- key_count: 2
  name: Azure Networking Services Subnet List Result Example
  slug: azure-networking-services-subnet-list-result-example
- key_count: 15
  name: Azure Networking Services Subnet Properties Format Example
  slug: azure-networking-services-subnet-properties-format-example
- key_count: 1
  name: Azure Networking Services Unprepare Network Policies Request Example
  slug: azure-networking-services-unprepare-network-policies-request-example
- key_count: 2
  name: Azure Networking Services Virtual Network Bgp Communities Example
  slug: azure-networking-services-virtual-network-bgp-communities-example
- key_count: 1
  name: Azure Networking Services Virtual Network Example
  slug: azure-networking-services-virtual-network-example
- key_count: 2
  name: Azure Networking Services Virtual Network List Result Example
  slug: azure-networking-services-virtual-network-list-result-example
- key_count: 2
  name: Azure Networking Services Virtual Network List Usage Result Example
  slug: azure-networking-services-virtual-network-list-usage-result-example
- key_count: 2
  name: Azure Networking Services Virtual Network Peering Example
  slug: azure-networking-services-virtual-network-peering-example
- key_count: 2
  name: Azure Networking Services Virtual Network Peering List Result Example
  slug: azure-networking-services-virtual-network-peering-list-result-example
- key_count: 7
  name: Azure Networking Services Virtual Network Peering Properties Format Example
  slug: azure-networking-services-virtual-network-peering-properties-format-example
- key_count: 7
  name: Azure Networking Services Virtual Network Properties Format Example
  slug: azure-networking-services-virtual-network-properties-format-example
- key_count: 4
  name: Azure Networking Services Virtual Network Usage Example
  slug: azure-networking-services-virtual-network-usage-example
- key_count: 2
  name: Azure Networking Services Virtual Network Usage Name Example
  slug: azure-networking-services-virtual-network-usage-name-example
finops:
- has_sources: true
  method: derived
  name: Azure Networking Services Finops
  primary_unit: ''
  service_category: ''
  slug: azure-networking-services-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azure-networking-services.png
json_schemas:
- name: AddressPrefixSetListResult
  property_count: 2
  slug: azure-networking-services-address-prefix-set-list-result
- name: AddressPrefixSet
  property_count: 5
  slug: azure-networking-services-address-prefix-set
- name: AddressSpace
  property_count: 1
  slug: azure-networking-services-address-space
- name: AdminRuleCollectionListResult
  property_count: 2
  slug: azure-networking-services-admin-rule-collection-list-result
- name: AdminRuleCollection
  property_count: 6
  slug: azure-networking-services-admin-rule-collection
- name: AdminRuleListResult
  property_count: 2
  slug: azure-networking-services-admin-rule-list-result
- name: ApplicationGatewayPrivateEndpointConnectionListResult
  property_count: 2
  slug: azure-networking-services-application-gateway-private-endpoint-connection-list-result
- name: ApplicationGatewayPrivateEndpointConnection
  property_count: 5
  slug: azure-networking-services-application-gateway-private-endpoint-connection
- name: ApplicationGatewayPrivateLinkResourceListResult
  property_count: 2
  slug: azure-networking-services-application-gateway-private-link-resource-list-result
- name: ApplicationSecurityGroupListResult
  property_count: 2
  slug: azure-networking-services-application-security-group-list-result
- name: ApplicationSecurityGroup
  property_count: 7
  slug: azure-networking-services-application-security-group
- name: AuthenticationPolicyListResult
  property_count: 2
  slug: azure-networking-services-authentication-policy-list-result
- name: AuthenticationPolicy
  property_count: 9
  slug: azure-networking-services-authentication-policy
- name: AuthenticationPolicyUpdateParameters
  property_count: 2
  slug: azure-networking-services-authentication-policy-update-parameters
- name: AuthorizationListResult
  property_count: 2
  slug: azure-networking-services-authorization-list-result
- name: AzureFirewallFqdnTagListResult
  property_count: 2
  slug: azure-networking-services-azure-firewall-fqdn-tag-list-result
- name: AzureFirewallListResult
  property_count: 2
  slug: azure-networking-services-azure-firewall-list-result
- name: AzureFirewallPacketCaptureResponse
  property_count: 2
  slug: azure-networking-services-azure-firewall-packet-capture-response
- name: AzureFirewall
  property_count: 9
  slug: azure-networking-services-azure-firewall
- name: BackendAddressPoolPropertiesFormat
  property_count: 5
  slug: azure-networking-services-backend-address-pool-properties-format
- name: BackendAddressPool
  property_count: 4
  slug: azure-networking-services-backend-address-pool
- name: BaseAdminRule
  property_count: 6
  slug: azure-networking-services-base-admin-rule
- name: BastionActiveSessionListResult
  property_count: 2
  slug: azure-networking-services-bastion-active-session-list-result
- name: BastionHostListResult
  property_count: 2
  slug: azure-networking-services-bastion-host-list-result
- name: BastionHost
  property_count: 10
  slug: azure-networking-services-bastion-host
- name: BastionHostUpdate
  property_count: 2
  slug: azure-networking-services-bastion-host-update
- name: BastionSessionDeleteResult
  property_count: 2
  slug: azure-networking-services-bastion-session-delete-result
- name: BastionShareableLinkListRequest
  property_count: 1
  slug: azure-networking-services-bastion-shareable-link-list-request
- name: BastionShareableLinkListResult
  property_count: 2
  slug: azure-networking-services-bastion-shareable-link-list-result
- name: BastionShareableLinkTokenListRequest
  property_count: 1
  slug: azure-networking-services-bastion-shareable-link-token-list-request
- name: BgpServiceCommunityListResult
  property_count: 2
  slug: azure-networking-services-bgp-service-community-list-result
- name: CommitListResult
  property_count: 2
  slug: azure-networking-services-commit-list-result
- name: Commit
  property_count: 6
  slug: azure-networking-services-commit
- name: ConnectionAnalyzerListResult
  property_count: 2
  slug: azure-networking-services-connection-analyzer-list-result
- name: ConnectionAnalyzerQueryStatusResult
  property_count: 6
  slug: azure-networking-services-connection-analyzer-query-status-result
- name: ConnectionAnalyzer
  property_count: 8
  slug: azure-networking-services-connection-analyzer
- name: ConnectionMonitorListResult
  property_count: 2
  slug: azure-networking-services-connection-monitor-list-result
- name: ConnectionMonitorResult
  property_count: 7
  slug: azure-networking-services-connection-monitor-result
- name: ConnectionMonitor
  property_count: 3
  slug: azure-networking-services-connection-monitor
- name: ConnectivityConfigurationListResult
  property_count: 2
  slug: azure-networking-services-connectivity-configuration-list-result
- name: ConnectivityConfiguration
  property_count: 6
  slug: azure-networking-services-connectivity-configuration
- name: CustomIpPrefixListResult
  property_count: 2
  slug: azure-networking-services-custom-ip-prefix-list-result
- name: CustomIpPrefix
  property_count: 9
  slug: azure-networking-services-custom-ip-prefix
- name: DdosCustomPolicyListResult
  property_count: 2
  slug: azure-networking-services-ddos-custom-policy-list-result
- name: DdosCustomPolicy
  property_count: 7
  slug: azure-networking-services-ddos-custom-policy
- name: DdosProtectionPlanListResult
  property_count: 2
  slug: azure-networking-services-ddos-protection-plan-list-result
- name: DdosProtectionPlan
  property_count: 7
  slug: azure-networking-services-ddos-protection-plan
- name: Delegation
  property_count: 3
  slug: azure-networking-services-delegation
- name: DhcpOptions
  property_count: 1
  slug: azure-networking-services-dhcp-options
- name: DscpConfigurationListResult
  property_count: 2
  slug: azure-networking-services-dscp-configuration-list-result
- name: DscpConfiguration
  property_count: 7
  slug: azure-networking-services-dscp-configuration
- name: ExpressRouteAuthorizationKey
  property_count: 1
  slug: azure-networking-services-express-route-authorization-key
- name: ExpressRouteCircuitAuthorization
  property_count: 5
  slug: azure-networking-services-express-route-circuit-authorization
- name: ExpressRouteCircuitConnectionListResult
  property_count: 2
  slug: azure-networking-services-express-route-circuit-connection-list-result
- name: ExpressRouteCircuitConnection
  property_count: 5
  slug: azure-networking-services-express-route-circuit-connection
- name: ExpressRouteCircuitPeeringListResult
  property_count: 2
  slug: azure-networking-services-express-route-circuit-peering-list-result
- name: ExpressRouteCircuitPeering
  property_count: 5
  slug: azure-networking-services-express-route-circuit-peering
- name: ExpressRouteCircuitStats
  property_count: 4
  slug: azure-networking-services-express-route-circuit-stats
- name: ExpressRouteCircuitsArpTableListResult
  property_count: 2
  slug: azure-networking-services-express-route-circuits-arp-table-list-result
- name: ExpressRouteCircuitsRoutesTableListResult
  property_count: 2
  slug: azure-networking-services-express-route-circuits-routes-table-list-result
- name: ExpressRouteCircuitsRoutesTableSummaryListResult
  property_count: 2
  slug: azure-networking-services-express-route-circuits-routes-table-summary-list-result
- name: ExpressRouteConnectionList
  property_count: 1
  slug: azure-networking-services-express-route-connection-list
- name: ExpressRouteConnection
  property_count: 3
  slug: azure-networking-services-express-route-connection
- name: ExpressRouteCrossConnectionListResult
  property_count: 2
  slug: azure-networking-services-express-route-cross-connection-list-result
- name: ExpressRouteCrossConnectionPeeringList
  property_count: 2
  slug: azure-networking-services-express-route-cross-connection-peering-list
- name: ExpressRouteCrossConnectionPeering
  property_count: 4
  slug: azure-networking-services-express-route-cross-connection-peering
- name: ExpressRouteCrossConnection
  property_count: 7
  slug: azure-networking-services-express-route-cross-connection
- name: ExpressRouteCrossConnectionsRoutesTableSummaryListResult
  property_count: 2
  slug: azure-networking-services-express-route-cross-connections-routes-table-summary-list-result
- name: ExpressRouteFailoverSingleTestDetails
  property_count: 8
  slug: azure-networking-services-express-route-failover-single-test-details
- name: ExpressRouteFailoverStopApiParameters
  property_count: 3
  slug: azure-networking-services-express-route-failover-stop-api-parameters
- name: ExpressRouteFailoverTestDetails
  property_count: 9
  slug: azure-networking-services-express-route-failover-test-details
- name: ExpressRouteGateway
  property_count: 7
  slug: azure-networking-services-express-route-gateway
- name: ExpressRoute Lag Authorization List Result
  property_count: 2
  slug: azure-networking-services-express-route-lag-authorization-list-result
- name: ExpressRoute Lag Authorization
  property_count: 5
  slug: azure-networking-services-express-route-lag-authorization
- name: ExpressRoute LAG Link List Result
  property_count: 2
  slug: azure-networking-services-express-route-lag-link-list-result
- name: ExpressRouteLagLink
  property_count: 5
  slug: azure-networking-services-express-route-lag-link
- name: ExpressRoute LAG List Result
  property_count: 2
  slug: azure-networking-services-express-route-lag-list-result
- name: ExpressRoute LAG Member List Result
  property_count: 2
  slug: azure-networking-services-express-route-lag-member-list-result
- name: ExpressRouteLagMember
  property_count: 5
  slug: azure-networking-services-express-route-lag-member
- name: ExpressRoute LAG
  property_count: 8
  slug: azure-networking-services-express-route-lag
- name: ExpressRouteLag Update Tags or Identity Request
  property_count: 2
  slug: azure-networking-services-express-route-lag-update-tags-or-identity-request
- name: ExpressRouteLink List Result
  property_count: 2
  slug: azure-networking-services-express-route-link-list-result
- name: ExpressRouteLink
  property_count: 4
  slug: azure-networking-services-express-route-link
- name: ExpressRoute Port Authorization List Result
  property_count: 2
  slug: azure-networking-services-express-route-port-authorization-list-result
- name: ExpressRoute Port Authorization
  property_count: 5
  slug: azure-networking-services-express-route-port-authorization
- name: ExpressRoute Port List Result
  property_count: 2
  slug: azure-networking-services-express-route-port-list-result
- name: ExpressRoute Port
  property_count: 8
  slug: azure-networking-services-express-route-port
- name: ExpressRoutePorts Location List Result
  property_count: 2
  slug: azure-networking-services-express-route-ports-location-list-result
- name: ExpressRoutePorts Peering Location
  property_count: 6
  slug: azure-networking-services-express-route-ports-location
- name: ExpressRouteProviderPortListResult
  property_count: 2
  slug: azure-networking-services-express-route-provider-port-list-result
- name: ExpressRouteProviderPort
  property_count: 7
  slug: azure-networking-services-express-route-provider-port
- name: ExpressRouteServiceProviderListResult
  property_count: 2
  slug: azure-networking-services-express-route-service-provider-list-result
- name: FirewallPacketCaptureParameters
  property_count: 8
  slug: azure-networking-services-firewall-packet-capture-parameters
- name: FirewallPolicyKubeSelectorGroupListResult
  property_count: 2
  slug: azure-networking-services-firewall-policy-kube-selector-group-list-result
- name: FirewallPolicyKubeSelectorGroup
  property_count: 5
  slug: azure-networking-services-firewall-policy-kube-selector-group
- name: FirewallPolicyListResult
  property_count: 2
  slug: azure-networking-services-firewall-policy-list-result
- name: FirewallPolicyRuleCollectionGroupListResult
  property_count: 2
  slug: azure-networking-services-firewall-policy-rule-collection-group-list-result
- name: FirewallPolicyRuleCollectionGroup
  property_count: 5
  slug: azure-networking-services-firewall-policy-rule-collection-group
- name: FirewallPolicy
  property_count: 8
  slug: azure-networking-services-firewall-policy
- name: FirstPartyServiceTagListResult
  property_count: 2
  slug: azure-networking-services-first-party-service-tag-list-result
- name: FirstPartyServiceTag
  property_count: 7
  slug: azure-networking-services-first-party-service-tag
- name: FlowLogListResult
  property_count: 2
  slug: azure-networking-services-flow-log-list-result
- name: FlowLog
  property_count: 8
  slug: azure-networking-services-flow-log
- name: FrontendIPConfigurationPropertiesFormat
  property_count: 11
  slug: azure-networking-services-frontend-ip-configuration-properties-format
- name: FrontendIPConfiguration
  property_count: 5
  slug: azure-networking-services-frontend-ip-configuration
- name: FrontendIPConfiguration
  property_count: 6
  slug: azure-networking-services-frontend-ipconfiguration
- name: GatewayResiliencyInformation
  property_count: 7
  slug: azure-networking-services-gateway-resiliency-information
- name: GatewayRouteSetsInformation
  property_count: 5
  slug: azure-networking-services-gateway-route-sets-information
- name: GenerateExpressRouteLagsLOARequest
  property_count: 2
  slug: azure-networking-services-generate-express-route-lags-loarequest
- name: GenerateExpressRouteLagsLOAResult
  property_count: 1
  slug: azure-networking-services-generate-express-route-lags-loaresult
- name: GenerateExpressRoutePortsLOARequest
  property_count: 1
  slug: azure-networking-services-generate-express-route-ports-loarequest
- name: GenerateExpressRoutePortsLOAResult
  property_count: 1
  slug: azure-networking-services-generate-express-route-ports-loaresult
- name: InboundNatPoolPropertiesFormat
  property_count: 9
  slug: azure-networking-services-inbound-nat-pool-properties-format
- name: InboundNatPool
  property_count: 4
  slug: azure-networking-services-inbound-nat-pool
- name: InboundNatRuleListResult
  property_count: 2
  slug: azure-networking-services-inbound-nat-rule-list-result
- name: InboundNatRulePropertiesFormat
  property_count: 9
  slug: azure-networking-services-inbound-nat-rule-properties-format
- name: InboundNatRule
  property_count: 4
  slug: azure-networking-services-inbound-nat-rule
- name: InterconnectGroupListResult
  property_count: 2
  slug: azure-networking-services-interconnect-group-list-result
- name: InterconnectGroupNodeAvailability
  property_count: 1
  slug: azure-networking-services-interconnect-group-node-availability
- name: InterconnectGroup
  property_count: 7
  slug: azure-networking-services-interconnect-group
- name: IPAddressAvailabilityResult
  property_count: 2
  slug: azure-networking-services-ip-address-availability-result
- name: IpAllocationListResult
  property_count: 2
  slug: azure-networking-services-ip-allocation-list-result
- name: IpAllocation
  property_count: 7
  slug: azure-networking-services-ip-allocation
- name: IPAddressAvailabilityResult
  property_count: 2
  slug: azure-networking-services-ipaddress-availability-result
- name: IpamPool
  property_count: 4
  slug: azure-networking-services-ipam-pool
- name: IpamPoolUpdate
  property_count: 2
  slug: azure-networking-services-ipam-pool-update
- name: LoadBalancerBackendAddressPoolListResult
  property_count: 2
  slug: azure-networking-services-load-balancer-backend-address-pool-list-result
- name: LoadBalancerFrontendIPConfigurationListResult
  property_count: 2
  slug: azure-networking-services-load-balancer-frontend-ip-configuration-list-result
- name: LoadBalancerListResult
  property_count: 2
  slug: azure-networking-services-load-balancer-list-result
- name: LoadBalancerLoadBalancingRuleListResult
  property_count: 2
  slug: azure-networking-services-load-balancer-load-balancing-rule-list-result
- name: LoadBalancerOutboundRuleListResult
  property_count: 2
  slug: azure-networking-services-load-balancer-outbound-rule-list-result
- name: LoadBalancerProbeListResult
  property_count: 2
  slug: azure-networking-services-load-balancer-probe-list-result
- name: LoadBalancerPropertiesFormat
  property_count: 9
  slug: azure-networking-services-load-balancer-properties-format
- name: LoadBalancer
  property_count: 3
  slug: azure-networking-services-load-balancer
- name: LoadBalancerSku
  property_count: 1
  slug: azure-networking-services-load-balancer-sku
- name: LoadBalancingRulePropertiesFormat
  property_count: 12
  slug: azure-networking-services-load-balancing-rule-properties-format
- name: LoadBalancingRule
  property_count: 4
  slug: azure-networking-services-load-balancing-rule
- name: MigrateExpressRouteCircuitHealthCheckResponse
  property_count: 9
  slug: azure-networking-services-migrate-express-route-circuit-health-check-response
- name: MigrateExpressRouteCircuitRequest
  property_count: 3
  slug: azure-networking-services-migrate-express-route-circuit-request
- name: MigrateExpressRouteCircuitValidateAndHealthCheckRequest
  property_count: 2
  slug: azure-networking-services-migrate-express-route-circuit-validate-and-health-check-request
- name: NetworkIntentPolicyConfiguration
  property_count: 2
  slug: azure-networking-services-network-intent-policy-configuration
- name: NetworkIntentPolicy
  property_count: 1
  slug: azure-networking-services-network-intent-policy
- name: NetworkInterfacePropertiesFormat
  property_count: 0
  slug: azure-networking-services-network-interface-properties-format
- name: OperationList
  property_count: 2
  slug: azure-networking-services-operation-list
- name: OutboundRulePropertiesFormat
  property_count: 7
  slug: azure-networking-services-outbound-rule-properties-format
- name: OutboundRule
  property_count: 4
  slug: azure-networking-services-outbound-rule
- name: PoolUsage
  property_count: 9
  slug: azure-networking-services-pool-usage
- name: PrepareNetworkPoliciesRequest
  property_count: 2
  slug: azure-networking-services-prepare-network-policies-request
- name: ProbePropertiesFormat
  property_count: 7
  slug: azure-networking-services-probe-properties-format
- name: Probe
  property_count: 4
  slug: azure-networking-services-probe
- name: ResourceNavigationLinkFormat
  property_count: 3
  slug: azure-networking-services-resource-navigation-link-format
- name: ResourceNavigationLink
  property_count: 5
  slug: azure-networking-services-resource-navigation-link
- name: ResourceNavigationLinksListResult
  property_count: 2
  slug: azure-networking-services-resource-navigation-links-list-result
- name: Resource
  property_count: 6
  slug: azure-networking-services-resource
- name: ServiceAssociationLinkPropertiesFormat
  property_count: 5
  slug: azure-networking-services-service-association-link-properties-format
- name: ServiceAssociationLink
  property_count: 4
  slug: azure-networking-services-service-association-link
- name: ServiceAssociationLinksListResult
  property_count: 2
  slug: azure-networking-services-service-association-links-list-result
- name: ServiceDelegationPropertiesFormat
  property_count: 3
  slug: azure-networking-services-service-delegation-properties-format
- name: ServiceEndpointPropertiesFormat
  property_count: 3
  slug: azure-networking-services-service-endpoint-properties-format
- name: SubnetListResult
  property_count: 2
  slug: azure-networking-services-subnet-list-result
- name: SubnetPropertiesFormat
  property_count: 17
  slug: azure-networking-services-subnet-properties-format
- name: Subnet
  property_count: 3
  slug: azure-networking-services-subnet
- name: TagsObject
  property_count: 1
  slug: azure-networking-services-tags-object
- name: TransportProtocol
  property_count: 0
  slug: azure-networking-services-transport-protocol
- name: UnprepareNetworkPoliciesRequest
  property_count: 1
  slug: azure-networking-services-unprepare-network-policies-request
- name: VirtualNetworkBgpCommunities
  property_count: 2
  slug: azure-networking-services-virtual-network-bgp-communities
- name: VirtualNetworkListResult
  property_count: 2
  slug: azure-networking-services-virtual-network-list-result
- name: VirtualNetworkListUsageResult
  property_count: 2
  slug: azure-networking-services-virtual-network-list-usage-result
- name: VirtualNetworkPeeringListResult
  property_count: 2
  slug: azure-networking-services-virtual-network-peering-list-result
- name: VirtualNetworkPeeringPropertiesFormat
  property_count: 8
  slug: azure-networking-services-virtual-network-peering-properties-format
- name: VirtualNetworkPeering
  property_count: 3
  slug: azure-networking-services-virtual-network-peering
- name: VirtualNetworkPropertiesFormat
  property_count: 10
  slug: azure-networking-services-virtual-network-properties-format
- name: VirtualNetwork
  property_count: 2
  slug: azure-networking-services-virtual-network
- name: VirtualNetworkUsageName
  property_count: 2
  slug: azure-networking-services-virtual-network-usage-name
- name: VirtualNetworkUsage
  property_count: 5
  slug: azure-networking-services-virtual-network-usage
json_structures:
- name: Azure Networking Services Address Space Structure
  property_count: 1
  slug: azure-networking-services-address-space-structure
- name: Azure Networking Services Backend Address Pool Properties Format Structure
  property_count: 5
  slug: azure-networking-services-backend-address-pool-properties-format-structure
- name: Azure Networking Services Backend Address Pool Structure
  property_count: 4
  slug: azure-networking-services-backend-address-pool-structure
- name: Azure Networking Services Delegation Structure
  property_count: 3
  slug: azure-networking-services-delegation-structure
- name: Azure Networking Services Dhcp Options Structure
  property_count: 1
  slug: azure-networking-services-dhcp-options-structure
- name: Azure Networking Services Frontend Ip Configuration Properties Format Structure
  property_count: 11
  slug: azure-networking-services-frontend-ip-configuration-properties-format-structure
- name: Azure Networking Services Frontend Ip Configuration Structure
  property_count: 5
  slug: azure-networking-services-frontend-ip-configuration-structure
- name: Azure Networking Services Inbound Nat Pool Properties Format Structure
  property_count: 9
  slug: azure-networking-services-inbound-nat-pool-properties-format-structure
- name: Azure Networking Services Inbound Nat Pool Structure
  property_count: 4
  slug: azure-networking-services-inbound-nat-pool-structure
- name: Azure Networking Services Inbound Nat Rule List Result Structure
  property_count: 2
  slug: azure-networking-services-inbound-nat-rule-list-result-structure
- name: Azure Networking Services Inbound Nat Rule Properties Format Structure
  property_count: 9
  slug: azure-networking-services-inbound-nat-rule-properties-format-structure
- name: Azure Networking Services Inbound Nat Rule Structure
  property_count: 4
  slug: azure-networking-services-inbound-nat-rule-structure
- name: Azure Networking Services Ip Address Availability Result Structure
  property_count: 2
  slug: azure-networking-services-ip-address-availability-result-structure
- name: Azure Networking Services Load Balancer Backend Address Pool List Result Structure
  property_count: 2
  slug: azure-networking-services-load-balancer-backend-address-pool-list-result-structure
- name: Azure Networking Services Load Balancer Frontend Ip Configuration List Result Structure
  property_count: 2
  slug: azure-networking-services-load-balancer-frontend-ip-configuration-list-result-structure
- name: Azure Networking Services Load Balancer List Result Structure
  property_count: 2
  slug: azure-networking-services-load-balancer-list-result-structure
- name: Azure Networking Services Load Balancer Load Balancing Rule List Result Structure
  property_count: 2
  slug: azure-networking-services-load-balancer-load-balancing-rule-list-result-structure
- name: Azure Networking Services Load Balancer Outbound Rule List Result Structure
  property_count: 2
  slug: azure-networking-services-load-balancer-outbound-rule-list-result-structure
- name: Azure Networking Services Load Balancer Probe List Result Structure
  property_count: 2
  slug: azure-networking-services-load-balancer-probe-list-result-structure
- name: Azure Networking Services Load Balancer Properties Format Structure
  property_count: 9
  slug: azure-networking-services-load-balancer-properties-format-structure
- name: Azure Networking Services Load Balancer Sku Structure
  property_count: 1
  slug: azure-networking-services-load-balancer-sku-structure
- name: Azure Networking Services Load Balancer Structure
  property_count: 3
  slug: azure-networking-services-load-balancer-structure
- name: Azure Networking Services Load Balancing Rule Properties Format Structure
  property_count: 12
  slug: azure-networking-services-load-balancing-rule-properties-format-structure
- name: Azure Networking Services Load Balancing Rule Structure
  property_count: 4
  slug: azure-networking-services-load-balancing-rule-structure
- name: Azure Networking Services Network Intent Policy Configuration Structure
  property_count: 2
  slug: azure-networking-services-network-intent-policy-configuration-structure
- name: Azure Networking Services Network Intent Policy Structure
  property_count: 1
  slug: azure-networking-services-network-intent-policy-structure
- name: Azure Networking Services Network Interface Properties Format Structure
  property_count: 0
  slug: azure-networking-services-network-interface-properties-format-structure
- name: Azure Networking Services Outbound Rule Properties Format Structure
  property_count: 7
  slug: azure-networking-services-outbound-rule-properties-format-structure
- name: Azure Networking Services Outbound Rule Structure
  property_count: 4
  slug: azure-networking-services-outbound-rule-structure
- name: Azure Networking Services Prepare Network Policies Request Structure
  property_count: 2
  slug: azure-networking-services-prepare-network-policies-request-structure
- name: Azure Networking Services Probe Properties Format Structure
  property_count: 7
  slug: azure-networking-services-probe-properties-format-structure
- name: Azure Networking Services Probe Structure
  property_count: 4
  slug: azure-networking-services-probe-structure
- name: Azure Networking Services Resource Navigation Link Format Structure
  property_count: 3
  slug: azure-networking-services-resource-navigation-link-format-structure
- name: Azure Networking Services Resource Navigation Link Structure
  property_count: 5
  slug: azure-networking-services-resource-navigation-link-structure
- name: Azure Networking Services Resource Navigation Links List Result Structure
  property_count: 2
  slug: azure-networking-services-resource-navigation-links-list-result-structure
- name: Azure Networking Services Service Association Link Properties Format Structure
  property_count: 5
  slug: azure-networking-services-service-association-link-properties-format-structure
- name: Azure Networking Services Service Association Link Structure
  property_count: 4
  slug: azure-networking-services-service-association-link-structure
- name: Azure Networking Services Service Association Links List Result Structure
  property_count: 2
  slug: azure-networking-services-service-association-links-list-result-structure
- name: Azure Networking Services Service Delegation Properties Format Structure
  property_count: 3
  slug: azure-networking-services-service-delegation-properties-format-structure
- name: Azure Networking Services Service Endpoint Properties Format Structure
  property_count: 3
  slug: azure-networking-services-service-endpoint-properties-format-structure
- name: Azure Networking Services Subnet List Result Structure
  property_count: 2
  slug: azure-networking-services-subnet-list-result-structure
- name: Azure Networking Services Subnet Properties Format Structure
  property_count: 17
  slug: azure-networking-services-subnet-properties-format-structure
- name: Azure Networking Services Subnet Structure
  property_count: 3
  slug: azure-networking-services-subnet-structure
- name: Azure Networking Services Transport Protocol Structure
  property_count: 0
  slug: azure-networking-services-transport-protocol-structure
- name: Azure Networking Services Unprepare Network Policies Request Structure
  property_count: 1
  slug: azure-networking-services-unprepare-network-policies-request-structure
- name: Azure Networking Services Virtual Network Bgp Communities Structure
  property_count: 2
  slug: azure-networking-services-virtual-network-bgp-communities-structure
- name: Azure Networking Services Virtual Network List Result Structure
  property_count: 2
  slug: azure-networking-services-virtual-network-list-result-structure
- name: Azure Networking Services Virtual Network List Usage Result Structure
  property_count: 2
  slug: azure-networking-services-virtual-network-list-usage-result-structure
- name: Azure Networking Services Virtual Network Peering List Result Structure
  property_count: 2
  slug: azure-networking-services-virtual-network-peering-list-result-structure
- name: Azure Networking Services Virtual Network Peering Properties Format Structure
  property_count: 8
  slug: azure-networking-services-virtual-network-peering-properties-format-structure
- name: Azure Networking Services Virtual Network Peering Structure
  property_count: 3
  slug: azure-networking-services-virtual-network-peering-structure
- name: Azure Networking Services Virtual Network Properties Format Structure
  property_count: 10
  slug: azure-networking-services-virtual-network-properties-format-structure
- name: Azure Networking Services Virtual Network Structure
  property_count: 2
  slug: azure-networking-services-virtual-network-structure
- name: Azure Networking Services Virtual Network Usage Name Structure
  property_count: 2
  slug: azure-networking-services-virtual-network-usage-name-structure
- name: Azure Networking Services Virtual Network Usage Structure
  property_count: 5
  slug: azure-networking-services-virtual-network-usage-structure
jsonld:
- class_count: 21
  name: Azure Networking Services Context
  property_count: 36
  slug: azure-networking-services-context
layout: provider
modified: '2026-05-19'
name: Azure Networking Services
nav: Providers
network: true
overview: 'Azure Networking Services publishes 19 API contracts, indexed on the [APIs.io](https://apis.io/) network as 157 APIs, including Subnets API, Subscriptions API, VirtualNetworkPeerings API, and 154 more. Tagged areas include Microsoft Azure, Cloud, Infrastructure, Microsoft, and Networking.


  The Azure Networking Services catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Azure Networking Services'' developer surface includes CLI, Stack Overflow tag, changelog, pricing, signup flow, authentication, developer portal, and 53 more developer resources.'
plans:
- name: Azure Networking Services Plans Pricing
  plan_count: 9
  slug: azure-networking-services-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 6
  name: Azure Networking Services Rate Limits
  slug: azure-networking-services-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Azure Networking Services — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: azure-networking-services-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Azure Networking Services API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 13
  slug: azure-networking-services-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Azure Networking Services API Rules
  rule_count: 18
  severity_counts:
    error: 5
    hint: 0
    info: 4
    warn: 9
  slug: azure-networking-services-spectral-rules
scopes:
- name: Azure Networking Services Scopes
  scope_count: 1
  slug: azure-networking-services-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 72.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.22
  coverage:
    artifact_dirs: 40
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.1
    contract_governance: 31.8
    contract_quality: 61.4
    developer_ergonomics: 68.0
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 72.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 139
    mcp: derived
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
    score: 33.3
screenshot: https://apis.io/screenshots/azure-networking-services/azure-networking-services-2026-06-20T172903.png
security:
- kind: authentication
  name: Azure Networking Services Authentication
  slug: azure-networking-services-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Networking Services Domain Security
  slug: azure-networking-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Networking Services Vulnerability Disclosure
  slug: azure-networking-services-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Networking Services Trust Center
  slug: azure-networking-services-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: provision-virtual-network
  slug: azure-networking-services-provision-virtual-network
  url: https://artifacts.apis.io/azure-networking-services/skills/azure-networking-services-provision-virtual-network.md
slug: azure-networking-services
tags:
- Microsoft Azure
- Cloud
- Infrastructure
- Microsoft
- Networking
website: https://www.microsoft.com/
---
