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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 448
  human_in_the_loop: 19
  name: Azure Networking Services Agentic Access
  operation_count: 836
  slug: azure-networking-services-agentic-access
  summary_line: 836 operations · 448 acting · 19 human-in-the-loop
api_count: 21
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subnets API from Azure Networking Services — 2 operation(s) for subnets.
  name: Azure Networking Services Subnets API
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
  slug: microsoft-azure-networking-operations-api
- baseURL: https://management.azure.com/subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Network/virtualNetworks
  baseurl_source: declared
  description: Operations for managing subnets within a virtual network, including creation, configuration, and delegation.
  name: Azure Networking Subnets API
  slug: microsoft-azure-networking-subnets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AddressPrefixSets API from Azure Networking Services — 2 operation(s) for addressprefixsets.
  name: Azure Networking Services Address Prefix Sets API
  slug: azure-networking-services-addressprefixsets-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AdminRuleCollections API from Azure Networking Services — 2 operation(s) for adminrulecollections.
  name: Azure Networking Services Admin Rule Collections API
  slug: azure-networking-services-adminrulecollections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AdminRules API from Azure Networking Services — 2 operation(s) for adminrules.
  name: Azure Networking Services Admin Rules API
  slug: azure-networking-services-adminrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ApplicationGatewayPrivateEndpointConnections API from Azure Networking Services — 2 operation(s) for applicationgatewayprivateendpointconnections.
  name: Azure Networking Services Application Gateway Private Endpoint Connections API
  slug: azure-networking-services-applicationgatewayprivateendpointconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ApplicationGatewayPrivateLinkResources API from Azure Networking Services — 1 operation(s) for applicationgatewayprivatelinkresources.
  name: Azure Networking Services Application Gateway Private Link Resources API
  slug: azure-networking-services-applicationgatewayprivatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ApplicationSecurityGroups API from Azure Networking Services — 3 operation(s) for applicationsecuritygroups.
  name: Azure Networking Services Application Security Groups API
  slug: azure-networking-services-applicationsecuritygroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AuthenticationPolicies API from Azure Networking Services — 3 operation(s) for authenticationpolicies.
  name: Azure Networking Services Authentication Policies API
  slug: azure-networking-services-authenticationpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureFirewallFqdnTags API from Azure Networking Services — 1 operation(s) for azurefirewallfqdntags.
  name: Azure Networking Services Azure Firewall Fqdn Tags API
  slug: azure-networking-services-azurefirewallfqdntags-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AzureFirewalls API from Azure Networking Services — 5 operation(s) for azurefirewalls.
  name: Azure Networking Services Azure Firewalls API
  slug: azure-networking-services-azurefirewalls-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BastionHosts API from Azure Networking Services — 9 operation(s) for bastionhosts.
  name: Azure Networking Services Bastion Hosts API
  slug: azure-networking-services-bastionhosts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BastionShareableLink API from Azure Networking Services — 4 operation(s) for bastionshareablelink.
  name: Azure Networking Services Bastion Shareable Link API
  slug: azure-networking-services-bastionshareablelink-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BgpServiceCommunities API from Azure Networking Services — 1 operation(s) for bgpservicecommunities.
  name: Azure Networking Services Bgp Service Communities API
  slug: azure-networking-services-bgpservicecommunities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Commits API from Azure Networking Services — 2 operation(s) for commits.
  name: Azure Networking Services Commits API
  slug: azure-networking-services-commits-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectionAnalyzers API from Azure Networking Services — 3 operation(s) for connectionanalyzers.
  name: Azure Networking Services Connection Analyzers API
  slug: azure-networking-services-connectionanalyzers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectionMonitors API from Azure Networking Services — 3 operation(s) for connectionmonitors.
  name: Azure Networking Services Connection Monitors API
  slug: azure-networking-services-connectionmonitors-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ConnectivityConfigurations API from Azure Networking Services — 2 operation(s) for connectivityconfigurations.
  name: Azure Networking Services Connectivity Configurations API
  slug: azure-networking-services-connectivityconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CustomIpPrefixes API from Azure Networking Services — 3 operation(s) for customipprefixes.
  name: Azure Networking Services Custom Ip Prefixes API
  slug: azure-networking-services-customipprefixes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ddosCustomPolicies API from Azure Networking Services — 3 operation(s) for ddoscustompolicies.
  name: Azure Networking Services Ddos Custom Policies API
  slug: azure-networking-services-ddoscustompolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DdosProtectionPlans API from Azure Networking Services — 3 operation(s) for ddosprotectionplans.
  name: Azure Networking Services Ddos Protection Plans API
  slug: azure-networking-services-ddosprotectionplans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DscpConfiguration API from Azure Networking Services — 1 operation(s) for dscpconfiguration.
  name: Azure Networking Services Dscp Configuration API
  slug: azure-networking-services-dscpconfiguration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DscpConfigurations API from Azure Networking Services — 2 operation(s) for dscpconfigurations.
  name: Azure Networking Services Dscp Configurations API
  slug: azure-networking-services-dscpconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitArpTable API from Azure Networking Services — 1 operation(s) for expressroutecircuitarptable.
  name: Azure Networking Services Express Route Circuit Arp Table API
  slug: azure-networking-services-expressroutecircuitarptable-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitAuthorizations API from Azure Networking Services — 3 operation(s) for expressroutecircuitauthorizations.
  name: Azure Networking Services Express Route Circuit Authorizations API
  slug: azure-networking-services-expressroutecircuitauthorizations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitConnections API from Azure Networking Services — 2 operation(s) for expressroutecircuitconnections.
  name: Azure Networking Services Express Route Circuit Connections API
  slug: azure-networking-services-expressroutecircuitconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitPeerings API from Azure Networking Services — 2 operation(s) for expressroutecircuitpeerings.
  name: Azure Networking Services Express Route Circuit Peerings API
  slug: azure-networking-services-expressroutecircuitpeerings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitRoutesTable API from Azure Networking Services — 1 operation(s) for expressroutecircuitroutestable.
  name: Azure Networking Services Express Route Circuit Routes Table API
  slug: azure-networking-services-expressroutecircuitroutestable-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitRoutesTableSummary API from Azure Networking Services — 1 operation(s) for expressroutecircuitroutestablesummary.
  name: Azure Networking Services Express Route Circuit Routes Table Summary API
  slug: azure-networking-services-expressroutecircuitroutestablesummary-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCircuitStats API from Azure Networking Services — 2 operation(s) for expressroutecircuitstats.
  name: Azure Networking Services Express Route Circuit Stats API
  slug: azure-networking-services-expressroutecircuitstats-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteConnections API from Azure Networking Services — 2 operation(s) for expressrouteconnections.
  name: Azure Networking Services Express Route Connections API
  slug: azure-networking-services-expressrouteconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnectionArpTable API from Azure Networking Services — 1 operation(s) for expressroutecrossconnectionarptable.
  name: Azure Networking Services Express Route Cross Connection Arp Table API
  slug: azure-networking-services-expressroutecrossconnectionarptable-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnectionPeerings API from Azure Networking Services — 2 operation(s) for expressroutecrossconnectionpeerings.
  name: Azure Networking Services Express Route Cross Connection Peerings API
  slug: azure-networking-services-expressroutecrossconnectionpeerings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnectionRouteTable API from Azure Networking Services — 1 operation(s) for expressroutecrossconnectionroutetable.
  name: Azure Networking Services Express Route Cross Connection Route Table API
  slug: azure-networking-services-expressroutecrossconnectionroutetable-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnectionRouteTableSummary API from Azure Networking Services — 1 operation(s) for expressroutecrossconnectionroutetablesummary.
  name: Azure Networking Services Express Route Cross Connection Route Table Summary API
  slug: azure-networking-services-expressroutecrossconnectionroutetablesummary-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteCrossConnections API from Azure Networking Services — 11 operation(s) for expressroutecrossconnections.
  name: Azure Networking Services Express Route Cross Connections API
  slug: azure-networking-services-expressroutecrossconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteGateways API from Azure Networking Services — 9 operation(s) for expressroutegateways.
  name: Azure Networking Services Express Route Gateways API
  slug: azure-networking-services-expressroutegateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLagAuthorizations API from Azure Networking Services — 3 operation(s) for expressroutelagauthorizations.
  name: Azure Networking Services Express Route Lag Authorizations API
  slug: azure-networking-services-expressroutelagauthorizations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLagLinks API from Azure Networking Services — 2 operation(s) for expressroutelaglinks.
  name: Azure Networking Services Express Route Lag Links API
  slug: azure-networking-services-expressroutelaglinks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLagMembers API from Azure Networking Services — 2 operation(s) for expressroutelagmembers.
  name: Azure Networking Services Express Route Lag Members API
  slug: azure-networking-services-expressroutelagmembers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLags API from Azure Networking Services — 4 operation(s) for expressroutelags.
  name: Azure Networking Services Express Route Lags API
  slug: azure-networking-services-expressroutelags-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteLinks API from Azure Networking Services — 2 operation(s) for expressroutelinks.
  name: Azure Networking Services Express Route Links API
  slug: azure-networking-services-expressroutelinks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRoutePortAuthorizations API from Azure Networking Services — 3 operation(s) for expressrouteportauthorizations.
  name: Azure Networking Services Express Route Port Authorizations API
  slug: azure-networking-services-expressrouteportauthorizations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRoutePorts API from Azure Networking Services — 4 operation(s) for expressrouteports.
  name: Azure Networking Services Express Route Ports API
  slug: azure-networking-services-expressrouteports-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRoutePortsLocations API from Azure Networking Services — 2 operation(s) for expressrouteportslocations.
  name: Azure Networking Services Express Route Ports Locations API
  slug: azure-networking-services-expressrouteportslocations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteProviderPorts API from Azure Networking Services — 2 operation(s) for expressrouteproviderports.
  name: Azure Networking Services Express Route Provider Ports API
  slug: azure-networking-services-expressrouteproviderports-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRouteServiceProviders API from Azure Networking Services — 1 operation(s) for expressrouteserviceproviders.
  name: Azure Networking Services Express Route Service Providers API
  slug: azure-networking-services-expressrouteserviceproviders-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirewallPolicies API from Azure Networking Services — 3 operation(s) for firewallpolicies.
  name: Azure Networking Services Firewall Policies API
  slug: azure-networking-services-firewallpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirewallPolicyKubeSelectorGroups API from Azure Networking Services — 2 operation(s) for firewallpolicykubeselectorgroups.
  name: Azure Networking Services Firewall Policy Kube Selector Groups API
  slug: azure-networking-services-firewallpolicykubeselectorgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirewallPolicyRuleCollectionGroups API from Azure Networking Services — 2 operation(s) for firewallpolicyrulecollectiongroups.
  name: Azure Networking Services Firewall Policy Rule Collection Groups API
  slug: azure-networking-services-firewallpolicyrulecollectiongroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FirstPartyServiceTags API from Azure Networking Services — 3 operation(s) for firstpartyservicetags.
  name: Azure Networking Services First Party Service Tags API
  slug: azure-networking-services-firstpartyservicetags-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FlowLogs API from Azure Networking Services — 2 operation(s) for flowlogs.
  name: Azure Networking Services Flow Logs API
  slug: azure-networking-services-flowlogs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The InterconnectGroups API from Azure Networking Services — 4 operation(s) for interconnectgroups.
  name: Azure Networking Services Interconnect Groups API
  slug: azure-networking-services-interconnectgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IpAllocations API from Azure Networking Services — 3 operation(s) for ipallocations.
  name: Azure Networking Services Ip Allocations API
  slug: azure-networking-services-ipallocations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IpamPools API from Azure Networking Services — 4 operation(s) for ipampools.
  name: Azure Networking Services Ipam Pools API
  slug: azure-networking-services-ipampools-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The IpGroups API from Azure Networking Services — 3 operation(s) for ipgroups.
  name: Azure Networking Services Ip Groups API
  slug: azure-networking-services-ipgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The LocalNetworkGateways API from Azure Networking Services — 2 operation(s) for localnetworkgateways.
  name: Azure Networking Services Local Network Gateways API
  slug: azure-networking-services-localnetworkgateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NatGateways API from Azure Networking Services — 3 operation(s) for natgateways.
  name: Azure Networking Services Nat Gateways API
  slug: azure-networking-services-natgateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Network Interfaces API from Azure Networking Services — 1 operation(s) for network interfaces.
  name: Azure Networking Services Network Interfaces API
  slug: azure-networking-services-network-interfaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkGroups API from Azure Networking Services — 2 operation(s) for networkgroups.
  name: Azure Networking Services Network Groups API
  slug: azure-networking-services-networkgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerActiveConfigurations API from Azure Networking Services — 1 operation(s) for networkmanageractiveconfigurations.
  name: Azure Networking Services Network Manager Active Configurations API
  slug: azure-networking-services-networkmanageractiveconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerActiveConnectivityConfigurations API from Azure Networking Services — 1 operation(s) for networkmanageractiveconnectivityconfigurations.
  name: Azure Networking Services Network Manager Active Connectivity Configurations API
  slug: azure-networking-services-networkmanageractiveconnectivityconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerConnections API from Azure Networking Services — 4 operation(s) for networkmanagerconnections.
  name: Azure Networking Services Network Manager Connections API
  slug: azure-networking-services-networkmanagerconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerEffectiveConnectivityConfiguration API from Azure Networking Services — 1 operation(s) for networkmanagereffectiveconnectivityconfiguration.
  name: Azure Networking Services Network Manager Effective Connectivity Configuration API
  slug: azure-networking-services-networkmanagereffectiveconnectivityconfiguration-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerEffectiveSecurityAdminRules API from Azure Networking Services — 1 operation(s) for networkmanagereffectivesecurityadminrules.
  name: Azure Networking Services Network Manager Effective Security Admin Rules API
  slug: azure-networking-services-networkmanagereffectivesecurityadminrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagerRoutingConfigurations API from Azure Networking Services — 2 operation(s) for networkmanagerroutingconfigurations.
  name: Azure Networking Services Network Manager Routing Configurations API
  slug: azure-networking-services-networkmanagerroutingconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkManagers API from Azure Networking Services — 5 operation(s) for networkmanagers.
  name: Azure Networking Services Network Managers API
  slug: azure-networking-services-networkmanagers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkProfiles API from Azure Networking Services — 3 operation(s) for networkprofiles.
  name: Azure Networking Services Network Profiles API
  slug: azure-networking-services-networkprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityGroups API from Azure Networking Services — 3 operation(s) for networksecuritygroups.
  name: Azure Networking Services Network Security Groups API
  slug: azure-networking-services-networksecuritygroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterAccessRules API from Azure Networking Services — 3 operation(s) for networksecurityperimeteraccessrules.
  name: Azure Networking Services Network Security Perimeter Access Rules API
  slug: azure-networking-services-networksecurityperimeteraccessrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterAssociableResourceTypes API from Azure Networking Services — 1 operation(s) for networksecurityperimeterassociableresourcetypes.
  name: Azure Networking Services Network Security Perimeter Associable Resource Types API
  slug: azure-networking-services-networksecurityperimeterassociableresourcetypes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterAssociations API from Azure Networking Services — 3 operation(s) for networksecurityperimeterassociations.
  name: Azure Networking Services Network Security Perimeter Associations API
  slug: azure-networking-services-networksecurityperimeterassociations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterLinkReferences API from Azure Networking Services — 2 operation(s) for networksecurityperimeterlinkreferences.
  name: Azure Networking Services Network Security Perimeter Link References API
  slug: azure-networking-services-networksecurityperimeterlinkreferences-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterLinks API from Azure Networking Services — 2 operation(s) for networksecurityperimeterlinks.
  name: Azure Networking Services Network Security Perimeter Links API
  slug: azure-networking-services-networksecurityperimeterlinks-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterLoggingConfigurations API from Azure Networking Services — 2 operation(s) for networksecurityperimeterloggingconfigurations.
  name: Azure Networking Services Network Security Perimeter Logging Configurations API
  slug: azure-networking-services-networksecurityperimeterloggingconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterOperationStatuses API from Azure Networking Services — 1 operation(s) for networksecurityperimeteroperationstatuses.
  name: Azure Networking Services Network Security Perimeter Operation Statuses API
  slug: azure-networking-services-networksecurityperimeteroperationstatuses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterProfiles API from Azure Networking Services — 2 operation(s) for networksecurityperimeterprofiles.
  name: Azure Networking Services Network Security Perimeter Profiles API
  slug: azure-networking-services-networksecurityperimeterprofiles-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeters API from Azure Networking Services — 3 operation(s) for networksecurityperimeters.
  name: Azure Networking Services Network Security Perimeters API
  slug: azure-networking-services-networksecurityperimeters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkSecurityPerimeterServiceTags API from Azure Networking Services — 1 operation(s) for networksecurityperimeterservicetags.
  name: Azure Networking Services Network Security Perimeter Service Tags API
  slug: azure-networking-services-networksecurityperimeterservicetags-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkVirtualAppliances API from Azure Networking Services — 10 operation(s) for networkvirtualappliances.
  name: Azure Networking Services Network Virtual Appliances API
  slug: azure-networking-services-networkvirtualappliances-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The NetworkWatchers API from Azure Networking Services — 15 operation(s) for networkwatchers.
  name: Azure Networking Services Network Watchers API
  slug: azure-networking-services-networkwatchers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The P2SVpnGateways API from Azure Networking Services — 6 operation(s) for p2svpngateways.
  name: Azure Networking Services P2S Vpn Gateways API
  slug: azure-networking-services-p2svpngateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PacketCaptures API from Azure Networking Services — 4 operation(s) for packetcaptures.
  name: Azure Networking Services Packet Captures API
  slug: azure-networking-services-packetcaptures-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PeerExpressRouteCircuitConnections API from Azure Networking Services — 2 operation(s) for peerexpressroutecircuitconnections.
  name: Azure Networking Services Peer Express Route Circuit Connections API
  slug: azure-networking-services-peerexpressroutecircuitconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateDnsZoneGroups API from Azure Networking Services — 2 operation(s) for privatednszonegroups.
  name: Azure Networking Services Private Dns Zone Groups API
  slug: azure-networking-services-privatednszonegroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkService API from Azure Networking Services — 1 operation(s) for privatelinkservice.
  name: Azure Networking Services Private Link Service API
  slug: azure-networking-services-privatelinkservice-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkServices API from Azure Networking Services — 9 operation(s) for privatelinkservices.
  name: Azure Networking Services Private Link Services API
  slug: azure-networking-services-privatelinkservices-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PublicIPAddresses API from Azure Networking Services — 6 operation(s) for publicipaddresses.
  name: Azure Networking Services Public IP Addresses API
  slug: azure-networking-services-publicipaddresses-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PublicIPPrefixes API from Azure Networking Services — 3 operation(s) for publicipprefixes.
  name: Azure Networking Services Public IP Prefixes API
  slug: azure-networking-services-publicipprefixes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ReachabilityAnalysisIntent API from Azure Networking Services — 1 operation(s) for reachabilityanalysisintent.
  name: Azure Networking Services Reachability Analysis Intent API
  slug: azure-networking-services-reachabilityanalysisintent-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ReachabilityAnalysisIntents API from Azure Networking Services — 2 operation(s) for reachabilityanalysisintents.
  name: Azure Networking Services Reachability Analysis Intents API
  slug: azure-networking-services-reachabilityanalysisintents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ReachabilityAnalysisRuns API from Azure Networking Services — 2 operation(s) for reachabilityanalysisruns.
  name: Azure Networking Services Reachability Analysis Runs API
  slug: azure-networking-services-reachabilityanalysisruns-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RouteFilterRules API from Azure Networking Services — 2 operation(s) for routefilterrules.
  name: Azure Networking Services Route Filter Rules API
  slug: azure-networking-services-routefilterrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RouteFilters API from Azure Networking Services — 3 operation(s) for routefilters.
  name: Azure Networking Services Route Filters API
  slug: azure-networking-services-routefilters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Routes API from Azure Networking Services — 2 operation(s) for routes.
  name: Azure Networking Services Routes API
  slug: azure-networking-services-routes-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The RoutingRuleCollections API from Azure Networking Services — 2 operation(s) for routingrulecollections.
  name: Azure Networking Services Routing Rule Collections API
  slug: azure-networking-services-routingrulecollections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ScopeConnections API from Azure Networking Services — 2 operation(s) for scopeconnections.
  name: Azure Networking Services Scope Connections API
  slug: azure-networking-services-scopeconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityAdminConfigurations API from Azure Networking Services — 2 operation(s) for securityadminconfigurations.
  name: Azure Networking Services Security Admin Configurations API
  slug: azure-networking-services-securityadminconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityPartnerProviders API from Azure Networking Services — 3 operation(s) for securitypartnerproviders.
  name: Azure Networking Services Security Partner Providers API
  slug: azure-networking-services-securitypartnerproviders-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityUserConfigurations API from Azure Networking Services — 2 operation(s) for securityuserconfigurations.
  name: Azure Networking Services Security User Configurations API
  slug: azure-networking-services-securityuserconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityUserRuleCollections API from Azure Networking Services — 2 operation(s) for securityuserrulecollections.
  name: Azure Networking Services Security User Rule Collections API
  slug: azure-networking-services-securityuserrulecollections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SecurityUserRules API from Azure Networking Services — 2 operation(s) for securityuserrules.
  name: Azure Networking Services Security User Rules API
  slug: azure-networking-services-securityuserrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServiceEndpointPolicies API from Azure Networking Services — 3 operation(s) for serviceendpointpolicies.
  name: Azure Networking Services Service Endpoint Policies API
  slug: azure-networking-services-serviceendpointpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServiceEndpointPolicyDefinitions API from Azure Networking Services — 2 operation(s) for serviceendpointpolicydefinitions.
  name: Azure Networking Services Service Endpoint Policy Definitions API
  slug: azure-networking-services-serviceendpointpolicydefinitions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServiceGateways API from Azure Networking Services — 7 operation(s) for servicegateways.
  name: Azure Networking Services Service Gateways API
  slug: azure-networking-services-servicegateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The StaticCidrs API from Azure Networking Services — 2 operation(s) for staticcidrs.
  name: Azure Networking Services Static Cidrs API
  slug: azure-networking-services-staticcidrs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The StaticMembers API from Azure Networking Services — 2 operation(s) for staticmembers.
  name: Azure Networking Services Static Members API
  slug: azure-networking-services-staticmembers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subgroups API from Azure Networking Services — 2 operation(s) for subgroups.
  name: Azure Networking Services Subgroups API
  slug: azure-networking-services-subgroups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TrafficAnalytics API from Azure Networking Services — 2 operation(s) for trafficanalytics.
  name: Azure Networking Services Traffic Analytics API
  slug: azure-networking-services-trafficanalytics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Usages API from Azure Networking Services — 1 operation(s) for usages.
  name: Azure Networking Services Usages API
  slug: azure-networking-services-usages-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VerifierWorkspaces API from Azure Networking Services — 2 operation(s) for verifierworkspaces.
  name: Azure Networking Services Verifier Workspaces API
  slug: azure-networking-services-verifierworkspaces-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VipSwap API from Azure Networking Services — 2 operation(s) for vipswap.
  name: Azure Networking Services Vip Swap API
  slug: azure-networking-services-vipswap-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualApplianceSites API from Azure Networking Services — 2 operation(s) for virtualappliancesites.
  name: Azure Networking Services Virtual Appliance Sites API
  slug: azure-networking-services-virtualappliancesites-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualApplianceSkus API from Azure Networking Services — 2 operation(s) for virtualapplianceskus.
  name: Azure Networking Services Virtual Appliance Skus API
  slug: azure-networking-services-virtualapplianceskus-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkApplianceCapabilities API from Azure Networking Services — 2 operation(s) for virtualnetworkappliancecapabilities.
  name: Azure Networking Services Virtual Network Appliance Capabilities API
  slug: azure-networking-services-virtualnetworkappliancecapabilities-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkAppliances API from Azure Networking Services — 3 operation(s) for virtualnetworkappliances.
  name: Azure Networking Services Virtual Network Appliances API
  slug: azure-networking-services-virtualnetworkappliances-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkGatewayConnections API from Azure Networking Services — 8 operation(s) for virtualnetworkgatewayconnections.
  name: Azure Networking Services Virtual Network Gateway Connections API
  slug: azure-networking-services-virtualnetworkgatewayconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkGateways API from Azure Networking Services — 27 operation(s) for virtualnetworkgateways.
  name: Azure Networking Services Virtual Network Gateways API
  slug: azure-networking-services-virtualnetworkgateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkTap API from Azure Networking Services — 1 operation(s) for virtualnetworktap.
  name: Azure Networking Services Virtual Network Tap API
  slug: azure-networking-services-virtualnetworktap-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualNetworkTaps API from Azure Networking Services — 2 operation(s) for virtualnetworktaps.
  name: Azure Networking Services Virtual Network Taps API
  slug: azure-networking-services-virtualnetworktaps-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualRouterPeerings API from Azure Networking Services — 2 operation(s) for virtualrouterpeerings.
  name: Azure Networking Services Virtual Router Peerings API
  slug: azure-networking-services-virtualrouterpeerings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualRouters API from Azure Networking Services — 3 operation(s) for virtualrouters.
  name: Azure Networking Services Virtual Routers API
  slug: azure-networking-services-virtualrouters-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualWANs API from Azure Networking Services — 2 operation(s) for virtualwans.
  name: Azure Networking Services Virtual WANs API
  slug: azure-networking-services-virtualwans-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VpnGateways API from Azure Networking Services — 4 operation(s) for vpngateways.
  name: Azure Networking Services Vpn Gateways API
  slug: azure-networking-services-vpngateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The vpnLinkConnections API from Azure Networking Services — 1 operation(s) for vpnlinkconnections.
  name: Azure Networking Services Vpn Link Connections API
  slug: azure-networking-services-vpnlinkconnections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VpnServerConfigurations API from Azure Networking Services — 2 operation(s) for vpnserverconfigurations.
  name: Azure Networking Services Vpn Server Configurations API
  slug: azure-networking-services-vpnserverconfigurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VpnSites API from Azure Networking Services — 1 operation(s) for vpnsites.
  name: Azure Networking Services Vpn Sites API
  slug: azure-networking-services-vpnsites-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebApplicationFirewallPolicies API from Azure Networking Services — 3 operation(s) for webapplicationfirewallpolicies.
  name: Azure Networking Services Web Application Firewall Policies API
  slug: azure-networking-services-webapplicationfirewallpolicies-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WebCategories API from Azure Networking Services — 2 operation(s) for webcategories.
  name: Azure Networking Services Web Categories API
  slug: azure-networking-services-webcategories-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Application Gateways API from Azure Networking Services — 14 operation(s) for application gateways.
  name: Azure Networking Services Application Gateways API
  slug: azure-networking-services-application-gateways-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ExpressRoute Circuits API from Azure Networking Services — 7 operation(s) for expressroute circuits.
  name: Azure Networking Services ExpressRoute Circuits API
  slug: azure-networking-services-expressroute-circuits-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Load Balancers API from Azure Networking Services — 20 operation(s) for load balancers.
  name: Azure Networking Services Load Balancers API
  slug: azure-networking-services-load-balancers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoints API from Azure Networking Services — 3 operation(s) for private endpoints.
  name: Azure Networking Services Private Endpoints API
  slug: azure-networking-services-private-endpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Route Tables API from Azure Networking Services — 3 operation(s) for route tables.
  name: Azure Networking Services Route Tables API
  slug: azure-networking-services-route-tables-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Routing Rules API from Azure Networking Services — 2 operation(s) for routing rules.
  name: Azure Networking Services Routing Rules API
  slug: azure-networking-services-routing-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Security Rules API from Azure Networking Services — 4 operation(s) for security rules.
  name: Azure Networking Services Security Rules API
  slug: azure-networking-services-security-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Virtual Networks API from Azure Networking Services — 4 operation(s) for virtual networks.
  name: Azure Networking Services Virtual Networks API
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
  title: ''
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
overview: 'Azure Networking Services publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 157 APIs, including Subnets API, Subscriptions API, VirtualNetworkPeerings API, and 154 more. Tagged areas include Microsoft Azure, Cloud, Infrastructure, Microsoft, and Networking.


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
  composite: 71.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.94
  coverage:
    artifact_dirs: 39
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.1
    contract_governance: 31.8
    contract_quality: 61.3
    developer_ergonomics: 67.3
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 280
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
slug: azure-networking-services
tags:
- Microsoft Azure
- Cloud
- Infrastructure
- Microsoft
- Networking
website: https://www.microsoft.com/
---
