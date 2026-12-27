---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 0
  name: Amazon Network Firewall Agentic Access
  operation_count: 85
  slug: amazon-network-firewall-agentic-access
  summary_line: 85 operations · 71 acting
api_count: 10
apis:
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The AWS Network Firewall API from Amazon Network Firewall — 36 operation(s) for aws network firewall.
  name: Amazon Network Firewall AWS Network Firewall API
  phrasing_intents:
  - id: post#AssociateFirewallPolicy
    intent: Attach a firewall policy to a firewall
    question: How do I attach a firewall policy to an existing firewall?
  - id: post#CreateFirewallPolicy
    intent: Create a firewall policy
    question: How do I define the inspection behavior of a firewall with a firewall policy?
  - id: post#DeleteFirewallPolicy
    intent: Delete a firewall policy
    question: How do I delete a firewall policy I no longer use?
  - id: post#DescribeFirewallPolicy
    intent: Get a firewall policy's settings
    question: What rule groups and settings make up a firewall policy?
  - id: post#ListFirewallPolicies
    intent: List firewall policies
    question: Which firewall policies have I defined in Network Firewall?
  - id: post#UpdateFirewallPolicy
    intent: Update a firewall policy
    question: How do I change the rule groups in an existing firewall policy?
  - id: post#AssociateSubnets
    intent: Add subnets to a firewall
    question: How do I enable a firewall by associating it with VPC subnets?
  - id: post#DisassociateSubnets
    intent: Remove subnets from a firewall
    question: How do I stop a firewall from protecting a subnet?
  phrasing_ops: 36
  slug: amazon-network-firewall-aws-network-firewall-api
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The Network Firewall Network Firewall Transit Gateway Attachment API from Amazon Network Firewall — 3 operation(s) for network firewall network firewall transit gateway attachment.
  name: Amazon Network Firewall Network Firewall Network Firewall Transit Gateway Attachment API
  phrasing_intents:
  - id: AcceptNetworkFirewallTransitGatewayAttachment
    intent: Accept a transit gateway attachment to a firewall
    question: How do I accept a transit gateway attachment request so traffic flows through my firewall?
  - id: DeleteNetworkFirewallTransitGatewayAttachment
    intent: Delete a transit gateway attachment from a firewall
    question: How do I remove a transit gateway attachment from my firewall?
  - id: RejectNetworkFirewallTransitGatewayAttachment
    intent: Reject a transit gateway attachment to a firewall
    question: How do I reject a transit gateway attachment request for a firewall?
  phrasing_ops: 3
  slug: amazon-network-firewall-network-firewall-transit-gateway-attachment-api
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The Network Firewall Container Association API from Amazon Network Firewall — 5 operation(s) for network firewall container association.
  name: Amazon Network Firewall Network Firewall Container Association API
  phrasing_intents:
  - id: CreateContainerAssociation
    intent: Monitor containers for firewall rules
    question: How do I get Network Firewall to monitor my Amazon ECS or EKS containers?
  - id: DeleteContainerAssociation
    intent: Delete a container association
    question: How do I stop monitoring a container association?
  - id: DescribeContainerAssociation
    intent: Get a container association's status
    question: Is my container association still monitoring containers?
  - id: ListContainerAssociations
    intent: List container associations
    question: Which container associations exist in my account?
  - id: UpdateContainerAssociation
    intent: Update a container association's monitoring
    question: How do I change which clusters a container association monitors?
  phrasing_ops: 5
  slug: amazon-network-firewall-container-association-api
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The Network Firewall Operations API from Amazon Network Firewall — 19 operation(s) for network firewall operations.
  name: Amazon Network Firewall Network Firewall Operations API
  phrasing_intents:
  - id: AssociateAvailabilityZones
    intent: Add Availability Zones to a transit gateway firewall
    question: How do I deploy a Network Firewall into new Availability Zones on my transit gateway?
  - id: DisassociateAvailabilityZones
    intent: Remove Availability Zones from a transit gateway firewall
    question: How do I take a transit gateway firewall out of an Availability Zone?
  - id: AttachRuleGroupsToProxyConfiguration
    intent: Attach rule groups to a proxy configuration
    question: How do I add proxy rule groups to a proxy configuration?
  - id: DetachRuleGroupsFromProxyConfiguration
    intent: Detach rule groups from a proxy configuration
    question: How do I remove proxy rule groups from a proxy configuration?
  - id: DescribeFirewallMetadata
    intent: Get a firewall's metadata and AZ usage
    question: Which Availability Zones is my Network Firewall currently deployed in?
  - id: DescribeFlowOperation
    intent: Describe a flow operation
    question: What is the status of a flow operation I started?
  - id: ListFlowOperations
    intent: List flow operations on a firewall
    question: What flow operations have been run on my firewall recently?
  - id: DescribeRuleGroupSummary
    intent: Summarize a stateful rule group
    question: What protections does a stateful rule group enable?
  phrasing_ops: 20
  slug: amazon-network-firewall-operations-api
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The Network Firewall Proxy API from Amazon Network Firewall — 5 operation(s) for network firewall proxy.
  name: Amazon Network Firewall Network Firewall Proxy API
  phrasing_intents:
  - id: CreateProxy
    intent: Attach a proxy configuration to a NAT gateway
    question: How do I attach a proxy configuration to a NAT gateway?
  - id: DeleteProxy
    intent: Detach a proxy from a NAT gateway
    question: How do I detach a proxy configuration from a NAT gateway?
  - id: DescribeProxy
    intent: Get a proxy's configuration
    question: What TLS intercept and listener settings does a proxy have?
  - id: ListProxies
    intent: List proxies
    question: What proxies have I set up in Network Firewall?
  - id: UpdateProxy
    intent: Update a proxy's settings
    question: How do I change the TLS intercept settings of an existing proxy?
  phrasing_ops: 5
  slug: amazon-network-firewall-proxy-api
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The Network Firewall Proxy Configuration API from Amazon Network Firewall — 5 operation(s) for network firewall proxy configuration.
  name: Amazon Network Firewall Network Firewall Proxy Configuration API
  phrasing_intents:
  - id: CreateProxyConfiguration
    intent: Create a proxy configuration
    question: How do I define monitoring and protection behavior for a proxy?
  - id: DeleteProxyConfiguration
    intent: Delete a proxy configuration
    question: How do I remove a proxy configuration?
  - id: DescribeProxyConfiguration
    intent: Describe a proxy configuration
    question: What rule groups and actions are in a proxy configuration?
  - id: ListProxyConfigurations
    intent: List proxy configurations
    question: Which proxy configurations have I defined?
  - id: UpdateProxyConfiguration
    intent: Update a proxy configuration
    question: How do I change the default actions on a proxy configuration?
  phrasing_ops: 5
  slug: amazon-network-firewall-proxy-configuration-api
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The Network Firewall Proxy Rule API from Amazon Network Firewall — 4 operation(s) for network firewall proxy rule.
  name: Amazon Network Firewall Network Firewall Proxy Rule API
  phrasing_intents:
  - id: CreateProxyRules
    intent: Add proxy rules to a proxy rule group
    question: How do I add new proxy rules to a proxy rule group?
  - id: DeleteProxyRules
    intent: Remove proxy rules from a proxy rule group
    question: How do I remove proxy rules from a proxy rule group?
  - id: DescribeProxyRule
    intent: Get a proxy rule in a proxy rule group
    question: What action and conditions does a specific proxy rule have?
  - id: UpdateProxyRule
    intent: Update a proxy rule's action or conditions
    question: How do I change the action or conditions of an existing proxy rule?
  phrasing_ops: 4
  slug: amazon-network-firewall-proxy-rule-api
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The Network Firewall Proxy Rule Group API from Amazon Network Firewall — 4 operation(s) for network firewall proxy rule group.
  name: Amazon Network Firewall Network Firewall Proxy Rule Group API
  phrasing_intents:
  - id: CreateProxyRuleGroup
    intent: Create a proxy rule group
    question: How do I group proxy filtering rules together for reuse?
  - id: DeleteProxyRuleGroup
    intent: Delete a proxy rule group
    question: How do I delete a proxy rule group?
  - id: DescribeProxyRuleGroup
    intent: Describe a proxy rule group
    question: What rules are in a proxy rule group?
  - id: ListProxyRuleGroups
    intent: List proxy rule groups
    question: Which proxy rule groups have I defined?
  phrasing_ops: 4
  slug: amazon-network-firewall-proxy-rule-group-api
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The Network Firewall Vpc Endpoint Association API from Amazon Network Firewall — 4 operation(s) for network firewall vpc endpoint association.
  name: Amazon Network Firewall Network Firewall Vpc Endpoint Association API
  phrasing_intents:
  - id: CreateVpcEndpointAssociation
    intent: Associate a VPC with a firewall endpoint
    question: How do I attach a VPC to a Network Firewall for traffic inspection?
  - id: DeleteVpcEndpointAssociation
    intent: Delete a VPC endpoint association
    question: How do I remove a VPC endpoint association from a firewall?
  - id: DescribeVpcEndpointAssociation
    intent: Get a VPC endpoint association
    question: What subnets and VPC does a given endpoint association use?
  - id: ListVpcEndpointAssociations
    intent: List VPC endpoint associations
    question: Which VPCs have endpoint associations with my firewall?
  phrasing_ops: 4
  slug: amazon-network-firewall-vpc-endpoint-association-api
- baseURL: https://network-firewall.amazonaws.com
  baseurl_source: declared
  description: The Network Firewall Firewall Policy V2 API from Amazon Network Firewall — 4 operation(s) for network firewall firewall policy v2.
  name: Amazon Network Firewall Network Firewall Firewall Policy V2 API
  phrasing_intents:
  - id: CreateFirewallPolicyV2
    intent: Create a Next Generation firewall policy
    question: How do I create a Next Generation firewall policy with engine and IPS rule groups?
  - id: DeleteFirewallPolicyV2
    intent: Delete a Next Generation firewall policy
    question: How do I delete a Next Generation firewall policy I no longer use?
  - id: DescribeFirewallPolicyV2
    intent: Describe a Next Generation firewall policy
    question: What rule groups and settings make up a Next Generation firewall policy?
  - id: UpdateFirewallPolicyV2
    intent: Update a Next Generation firewall policy
    question: How do I change the rule groups in a Next Generation firewall policy?
  phrasing_ops: 4
  slug: amazon-network-firewall-firewall-policy-v2-api
artifact_total: 846
collections:
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-associatefirewallpolicy-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateSubnets API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-associatesubnets-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.CreateFirewall API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-createfirewall-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.CreateFirewallPolicy API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-createfirewallpolicy-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.CreateRuleGroup API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-createrulegroup-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.CreateTLSInspectionConfiguration API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-createtlsinspectionconfiguration-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteFirewall API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deletefirewall-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteFirewallPolicy API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deletefirewallpolicy-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteResourcePolicy API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deleteresourcepolicy-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteRuleGroup API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deleterulegroup-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteTLSInspectionConfiguration API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deletetlsinspectionconfiguration-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeFirewall API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describefirewall-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeFirewallPolicy API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describefirewallpolicy-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeLoggingConfiguration API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describeloggingconfiguration-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeResourcePolicy API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describeresourcepolicy-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeRuleGroup API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describerulegroup-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeRuleGroupMetadata API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describerulegroupmetadata-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeTLSInspectionConfiguration API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describetlsinspectionconfiguration-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DisassociateSubnets API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-disassociatesubnets-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListFirewallPolicies API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listfirewallpolicies-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListFirewalls API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listfirewalls-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListRuleGroups API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listrulegroups-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListTagsForResource API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listtagsforresource-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListTLSInspectionConfigurations API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listtlsinspectionconfigurations-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.PutResourcePolicy API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-putresourcepolicy-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.TagResource API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-tagresource-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UntagResource API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-untagresource-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallDeleteProtection API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewalldeleteprotection-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallDescription API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewalldescription-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallEncryptionConfiguration API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewallencryptionconfiguration-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallPolicy API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewallpolicy-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallPolicyChangeProtection API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewallpolicychangeprotection-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateLoggingConfiguration API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updateloggingconfiguration-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateRuleGroup API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updaterulegroup-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateSubnetChangeProtection API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatesubnetchangeprotection-api
- collection_type: postman
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateTLSInspectionConfiguration API'
  slug: postman-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatetlsinspectionconfiguration-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-associatefirewallpolicy-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateSubnets API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-associatesubnets-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.CreateFirewall API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-createfirewall-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.CreateFirewallPolicy API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-createfirewallpolicy-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.CreateRuleGroup API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-createrulegroup-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.CreateTLSInspectionConfiguration API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-createtlsinspectionconfiguration-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteFirewall API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deletefirewall-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteFirewallPolicy API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deletefirewallpolicy-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteResourcePolicy API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deleteresourcepolicy-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteRuleGroup API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deleterulegroup-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DeleteTLSInspectionConfiguration API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-deletetlsinspectionconfiguration-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeFirewall API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describefirewall-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeFirewallPolicy API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describefirewallpolicy-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeLoggingConfiguration API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describeloggingconfiguration-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeResourcePolicy API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describeresourcepolicy-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeRuleGroup API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describerulegroup-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeRuleGroupMetadata API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describerulegroupmetadata-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DescribeTLSInspectionConfiguration API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-describetlsinspectionconfiguration-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.DisassociateSubnets API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-disassociatesubnets-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListFirewallPolicies API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listfirewallpolicies-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListFirewalls API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listfirewalls-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListRuleGroups API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listrulegroups-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListTagsForResource API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listtagsforresource-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.ListTLSInspectionConfigurations API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-listtlsinspectionconfigurations-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.PutResourcePolicy API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-putresourcepolicy-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.TagResource API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-tagresource-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UntagResource API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-untagresource-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallDeleteProtection API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewalldeleteprotection-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallDescription API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewalldescription-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallEncryptionConfiguration API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewallencryptionconfiguration-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallPolicy API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewallpolicy-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateFirewallPolicyChangeProtection API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatefirewallpolicychangeprotection-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateLoggingConfiguration API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updateloggingconfiguration-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateRuleGroup API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updaterulegroup-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateSubnetChangeProtection API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatesubnetchangeprotection-api
- collection_type: open
  name: 'AWS Network Firewall #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.AssociateFirewallPolicy #X Amz Target=NetworkFirewall 20201112.UpdateTLSInspectionConfiguration API'
  slug: open-amazon-network-firewall-x-amz-target-networkfirewall-20201112-updatetlsinspectionconfiguration-api
- collection_type: open
  name: AWS Network Firewall
  slug: open-amazon-network-firewall
common:
- group: other
  href: https://artifacts.apis.io/amazon-network-firewall/overlays/amazon-network-firewall-aws-network-firewall-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-network-firewall-aws-network-firewall-api-phrasing-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/rules/amazon-network-firewall-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-network-firewall-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/rules/amazon-network-firewall-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-network-firewall-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/rules/amazon-network-firewall-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-network-firewall-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/json-ld/amazon-network-firewall-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-network-firewall-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/vocabulary/amazon-network-firewall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-network-firewall-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-network-firewall/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/data-model/amazon-network-firewall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-network-firewall-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-network-firewall/cli/amazon-network-firewall-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-network-firewall-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/conventions/amazon-network-firewall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-network-firewall-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/lifecycle/amazon-network-firewall-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-network-firewall-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/errors/amazon-network-firewall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-network-firewall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/conformance/amazon-network-firewall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-network-firewall-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-network-firewall/llms/amazon-network-firewall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-network-firewall-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-network-firewall/well-known/amazon-network-firewall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-network-firewall-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-network-firewall/well-known/amazon-network-firewall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-network-firewall-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-network-firewall/hosts/amazon-network-firewall-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amazon-network-firewall-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-network-firewall/vendors/amazon-network-firewall-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amazon-network-firewall-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-network-firewall/packages/amazon-network-firewall-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-network-firewall-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-network-firewall/packages/amazon-network-firewall-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-network-firewall-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-network-firewall/plans/amazon-network-firewall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-network-firewall-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-network-firewall/rate-limits/amazon-network-firewall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-network-firewall-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-network-firewall/finops/amazon-network-firewall-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-network-firewall-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-network-firewall/capabilities/amazon-network-firewall-capability-edges.yml
  title: Amazon Network Firewall Business Capability Map
  type: X-CapabilityMap
  url: capabilities/amazon-network-firewall-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-network-firewall/overview
- group: agent
  href: https://artifacts.apis.io/amazon-network-firewall/agentic-access/amazon-network-firewall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-network-firewall-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-network-firewall/security/amazon-network-firewall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-network-firewall-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-network-firewall/security/amazon-network-firewall-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-network-firewall-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-network-firewall/security/amazon-network-firewall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-network-firewall-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-network-firewall/authentication/amazon-network-firewall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-network-firewall-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/network-firewall/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/network-firewall/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/network-firewall/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/networking-and-content-delivery/tag/aws-network-firewall/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/vpc/network-firewall/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/rules/amazon-network-firewall-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-network-firewall-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/vocabulary/amazon-network-firewall-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-network-firewall-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-network-firewall/json-ld/amazon-network-firewall-openapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-network-firewall-openapi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-network-firewall/json-schema/openapi-action-definition-schema.json
  title: Openapi Action Definition
  type: JSONSchema
  url: json-schema/openapi-action-definition-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-network-firewall/json-schema/openapi-action-name-schema.json
  title: Openapi Action Name
  type: JSONSchema
  url: json-schema/openapi-action-name-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-network-firewall/json-schema/openapi-address-definition-schema.json
  title: Openapi Address Definition
  type: JSONSchema
  url: json-schema/openapi-address-definition-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-network-firewall/json-schema/openapi-address-schema.json
  title: Openapi Address
  type: JSONSchema
  url: json-schema/openapi-address-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-network-firewall/json-schema/openapi-addresses-schema.json
  title: Openapi Addresses
  type: JSONSchema
  url: json-schema/openapi-addresses-schema.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-network-firewall/terms/amazon-network-firewall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-network-firewall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-network-firewall/privacy/amazon-network-firewall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-network-firewall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-network-firewall/compliance/amazon-network-firewall-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-network-firewall-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-network-firewall/eligibility/amazon-network-firewall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-network-firewall-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-network-firewall/ai-preferences/amazon-network-firewall-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-network-firewall-ai-preferences.yml
created: '2026-03-16'
description: AWS Network Firewall is a stateful, managed, network firewall and intrusion detection and prevention service for your virtual private cloud (VPC). It enables you to filter traffic at the perimeter of your VPC with a flexible rules engine with support for thousands of custom rules.
examples:
- key_count: 1
  name: Openapi Action Definition Example
  slug: openapi-action-definition-example
- key_count: 0
  name: Openapi Action Name Example
  slug: openapi-action-name-example
- key_count: 0
  name: Openapi Address Definition Example
  slug: openapi-address-definition-example
- key_count: 1
  name: Openapi Address Example
  slug: openapi-address-example
- key_count: 4
  name: Openapi Associate Firewall Policy Request Example
  slug: openapi-associate-firewall-policy-request-example
- key_count: 4
  name: Openapi Associate Firewall Policy Response Example
  slug: openapi-associate-firewall-policy-response-example
- key_count: 4
  name: Openapi Associate Subnets Request Example
  slug: openapi-associate-subnets-request-example
- key_count: 4
  name: Openapi Associate Subnets Response Example
  slug: openapi-associate-subnets-response-example
- key_count: 4
  name: Openapi Attachment Example
  slug: openapi-attachment-example
- key_count: 0
  name: Openapi Attachment Status Example
  slug: openapi-attachment-status-example
- key_count: 0
  name: Openapi Availability Zone Example
  slug: openapi-availability-zone-example
- key_count: 0
  name: Openapi Az Subnet Example
  slug: openapi-az-subnet-example
- key_count: 0
  name: Openapi Boolean Example
  slug: openapi-boolean-example
- key_count: 1
  name: Openapi Capacity Usage Summary Example
  slug: openapi-capacity-usage-summary-example
- key_count: 0
  name: Openapi Cidr Count Example
  slug: openapi-cidr-count-example
- key_count: 3
  name: Openapi Cidr Summary Example
  slug: openapi-cidr-summary-example
- key_count: 0
  name: Openapi Collection Member  String Example
  slug: openapi-collection-member--string-example
- key_count: 0
  name: Openapi Configuration Sync State Example
  slug: openapi-configuration-sync-state-example
- key_count: 6
  name: Openapi Create Firewall Policy Request Example
  slug: openapi-create-firewall-policy-request-example
- key_count: 2
  name: Openapi Create Firewall Policy Response Example
  slug: openapi-create-firewall-policy-response-example
- key_count: 10
  name: Openapi Create Firewall Request Example
  slug: openapi-create-firewall-request-example
- key_count: 2
  name: Openapi Create Firewall Response Example
  slug: openapi-create-firewall-response-example
- key_count: 10
  name: Openapi Create Rule Group Request Example
  slug: openapi-create-rule-group-request-example
- key_count: 2
  name: Openapi Create Rule Group Response Example
  slug: openapi-create-rule-group-response-example
- key_count: 5
  name: Openapi Create Tls Inspection Configuration Request Example
  slug: openapi-create-tls-inspection-configuration-request-example
- key_count: 2
  name: Openapi Create Tls Inspection Configuration Response Example
  slug: openapi-create-tls-inspection-configuration-response-example
- key_count: 2
  name: Openapi Custom Action Example
  slug: openapi-custom-action-example
- key_count: 2
  name: Openapi Delete Firewall Policy Request Example
  slug: openapi-delete-firewall-policy-request-example
- key_count: 1
  name: Openapi Delete Firewall Policy Response Example
  slug: openapi-delete-firewall-policy-response-example
- key_count: 2
  name: Openapi Delete Firewall Request Example
  slug: openapi-delete-firewall-request-example
- key_count: 2
  name: Openapi Delete Firewall Response Example
  slug: openapi-delete-firewall-response-example
- key_count: 1
  name: Openapi Delete Resource Policy Request Example
  slug: openapi-delete-resource-policy-request-example
- key_count: 0
  name: Openapi Delete Resource Policy Response Example
  slug: openapi-delete-resource-policy-response-example
- key_count: 3
  name: Openapi Delete Rule Group Request Example
  slug: openapi-delete-rule-group-request-example
- key_count: 1
  name: Openapi Delete Rule Group Response Example
  slug: openapi-delete-rule-group-response-example
- key_count: 2
  name: Openapi Delete Tls Inspection Configuration Request Example
  slug: openapi-delete-tls-inspection-configuration-request-example
- key_count: 1
  name: Openapi Delete Tls Inspection Configuration Response Example
  slug: openapi-delete-tls-inspection-configuration-response-example
- key_count: 2
  name: Openapi Describe Firewall Policy Request Example
  slug: openapi-describe-firewall-policy-request-example
- key_count: 3
  name: Openapi Describe Firewall Policy Response Example
  slug: openapi-describe-firewall-policy-response-example
- key_count: 2
  name: Openapi Describe Firewall Request Example
  slug: openapi-describe-firewall-request-example
- key_count: 3
  name: Openapi Describe Firewall Response Example
  slug: openapi-describe-firewall-response-example
- key_count: 2
  name: Openapi Describe Logging Configuration Request Example
  slug: openapi-describe-logging-configuration-request-example
- key_count: 2
  name: Openapi Describe Logging Configuration Response Example
  slug: openapi-describe-logging-configuration-response-example
- key_count: 1
  name: Openapi Describe Resource Policy Request Example
  slug: openapi-describe-resource-policy-request-example
- key_count: 1
  name: Openapi Describe Resource Policy Response Example
  slug: openapi-describe-resource-policy-response-example
- key_count: 3
  name: Openapi Describe Rule Group Metadata Request Example
  slug: openapi-describe-rule-group-metadata-request-example
- key_count: 7
  name: Openapi Describe Rule Group Metadata Response Example
  slug: openapi-describe-rule-group-metadata-response-example
- key_count: 3
  name: Openapi Describe Rule Group Request Example
  slug: openapi-describe-rule-group-request-example
- key_count: 3
  name: Openapi Describe Rule Group Response Example
  slug: openapi-describe-rule-group-response-example
- key_count: 2
  name: Openapi Describe Tls Inspection Configuration Request Example
  slug: openapi-describe-tls-inspection-configuration-request-example
- key_count: 3
  name: Openapi Describe Tls Inspection Configuration Response Example
  slug: openapi-describe-tls-inspection-configuration-response-example
- key_count: 0
  name: Openapi Description Example
  slug: openapi-description-example
- key_count: 0
  name: Openapi Destination Example
  slug: openapi-destination-example
- key_count: 1
  name: Openapi Dimension Example
  slug: openapi-dimension-example
- key_count: 0
  name: Openapi Dimension Value Example
  slug: openapi-dimension-value-example
- key_count: 4
  name: Openapi Disassociate Subnets Request Example
  slug: openapi-disassociate-subnets-request-example
- key_count: 4
  name: Openapi Disassociate Subnets Response Example
  slug: openapi-disassociate-subnets-response-example
- key_count: 2
  name: Openapi Encryption Configuration Example
  slug: openapi-encryption-configuration-example
- key_count: 0
  name: Openapi Encryption Type Example
  slug: openapi-encryption-type-example
- key_count: 0
  name: Openapi Endpoint Id Example
  slug: openapi-endpoint-id-example
- key_count: 12
  name: Openapi Firewall Example
  slug: openapi-firewall-example
- key_count: 2
  name: Openapi Firewall Metadata Example
  slug: openapi-firewall-metadata-example
- key_count: 8
  name: Openapi Firewall Policy Example
  slug: openapi-firewall-policy-example
- key_count: 2
  name: Openapi Firewall Policy Metadata Example
  slug: openapi-firewall-policy-metadata-example
- key_count: 11
  name: Openapi Firewall Policy Response Example
  slug: openapi-firewall-policy-response-example
- key_count: 4
  name: Openapi Firewall Status Example
  slug: openapi-firewall-status-example
- key_count: 0
  name: Openapi Firewall Status Value Example
  slug: openapi-firewall-status-value-example
- key_count: 0
  name: Openapi Generated Rules Type Example
  slug: openapi-generated-rules-type-example
- key_count: 0
  name: Openapi Hash Map Key Example
  slug: openapi-hash-map-key-example
- key_count: 0
  name: Openapi Hash Map Value Example
  slug: openapi-hash-map-value-example
- key_count: 6
  name: Openapi Header Example
  slug: openapi-header-example
- key_count: 0
  name: Openapi Insufficient Capacity Exception Example
  slug: openapi-insufficient-capacity-exception-example
- key_count: 0
  name: Openapi Internal Server Error Example
  slug: openapi-internal-server-error-example
- key_count: 0
  name: Openapi Invalid Operation Exception Example
  slug: openapi-invalid-operation-exception-example
- key_count: 0
  name: Openapi Invalid Request Exception Example
  slug: openapi-invalid-request-exception-example
- key_count: 0
  name: Openapi Invalid Resource Policy Exception Example
  slug: openapi-invalid-resource-policy-exception-example
- key_count: 0
  name: Openapi Invalid Token Exception Example
  slug: openapi-invalid-token-exception-example
- key_count: 0
  name: Openapi Ip Address Type Example
  slug: openapi-ip-address-type-example
- key_count: 0
  name: Openapi Ip Set Arn Example
  slug: openapi-ip-set-arn-example
- key_count: 1
  name: Openapi Ip Set Example
  slug: openapi-ip-set-example
- key_count: 1
  name: Openapi Ip Set Metadata Example
  slug: openapi-ip-set-metadata-example
- key_count: 0
  name: Openapi Ip Set Metadata Map Example
  slug: openapi-ip-set-metadata-map-example
- key_count: 1
  name: Openapi Ip Set Reference Example
  slug: openapi-ip-set-reference-example
- key_count: 0
  name: Openapi Ip Set Reference Map Example
  slug: openapi-ip-set-reference-map-example
- key_count: 0
  name: Openapi Ip Set Reference Name Example
  slug: openapi-ip-set-reference-name-example
- key_count: 0
  name: Openapi Ip Sets Example
  slug: openapi-ip-sets-example
- key_count: 0
  name: Openapi Key Id Example
  slug: openapi-key-id-example
- key_count: 0
  name: Openapi Keyword Example
  slug: openapi-keyword-example
- key_count: 0
  name: Openapi Last Update Time Example
  slug: openapi-last-update-time-example
- key_count: 0
  name: Openapi Limit Exceeded Exception Example
  slug: openapi-limit-exceeded-exception-example
- key_count: 2
  name: Openapi List Firewall Policies Request Example
  slug: openapi-list-firewall-policies-request-example
- key_count: 2
  name: Openapi List Firewall Policies Response Example
  slug: openapi-list-firewall-policies-response-example
- key_count: 3
  name: Openapi List Firewalls Request Example
  slug: openapi-list-firewalls-request-example
- key_count: 2
  name: Openapi List Firewalls Response Example
  slug: openapi-list-firewalls-response-example
- key_count: 5
  name: Openapi List Rule Groups Request Example
  slug: openapi-list-rule-groups-request-example
- key_count: 2
  name: Openapi List Rule Groups Response Example
  slug: openapi-list-rule-groups-response-example
- key_count: 3
  name: Openapi List Tags For Resource Request Example
  slug: openapi-list-tags-for-resource-request-example
- key_count: 2
  name: Openapi List Tags For Resource Response Example
  slug: openapi-list-tags-for-resource-response-example
- key_count: 2
  name: Openapi List Tls Inspection Configurations Request Example
  slug: openapi-list-tls-inspection-configurations-request-example
- key_count: 2
  name: Openapi List Tls Inspection Configurations Response Example
  slug: openapi-list-tls-inspection-configurations-response-example
- key_count: 3
  name: Openapi Log Destination Config Example
  slug: openapi-log-destination-config-example
- key_count: 0
  name: Openapi Log Destination Map Example
  slug: openapi-log-destination-map-example
- key_count: 0
  name: Openapi Log Destination Permission Exception Example
  slug: openapi-log-destination-permission-exception-example
- key_count: 0
  name: Openapi Log Destination Type Example
  slug: openapi-log-destination-type-example
- key_count: 0
  name: Openapi Log Type Example
  slug: openapi-log-type-example
- key_count: 1
  name: Openapi Logging Configuration Example
  slug: openapi-logging-configuration-example
- key_count: 6
  name: Openapi Match Attributes Example
  slug: openapi-match-attributes-example
- key_count: 0
  name: Openapi Number Of Associations Example
  slug: openapi-number-of-associations-example
- key_count: 0
  name: Openapi Override Action Example
  slug: openapi-override-action-example
- key_count: 0
  name: Openapi Pagination Max Results Example
  slug: openapi-pagination-max-results-example
- key_count: 0
  name: Openapi Pagination Token Example
  slug: openapi-pagination-token-example
- key_count: 2
  name: Openapi Per Object Status Example
  slug: openapi-per-object-status-example
- key_count: 0
  name: Openapi Per Object Sync Status Example
  slug: openapi-per-object-sync-status-example
- key_count: 0
  name: Openapi Policy String Example
  slug: openapi-policy-string-example
- key_count: 0
  name: Openapi Port Example
  slug: openapi-port-example
- key_count: 0
  name: Openapi Port Range Bound Example
  slug: openapi-port-range-bound-example
- key_count: 2
  name: Openapi Port Range Example
  slug: openapi-port-range-example
- key_count: 1
  name: Openapi Port Set Example
  slug: openapi-port-set-example
- key_count: 0
  name: Openapi Port Sets Example
  slug: openapi-port-sets-example
- key_count: 0
  name: Openapi Priority Example
  slug: openapi-priority-example
- key_count: 0
  name: Openapi Protocol Number Example
  slug: openapi-protocol-number-example
- key_count: 1
  name: Openapi Publish Metric Action Example
  slug: openapi-publish-metric-action-example
- key_count: 2
  name: Openapi Put Resource Policy Request Example
  slug: openapi-put-resource-policy-request-example
- key_count: 0
  name: Openapi Put Resource Policy Response Example
  slug: openapi-put-resource-policy-response-example
- key_count: 1
  name: Openapi Reference Sets Example
  slug: openapi-reference-sets-example
- key_count: 0
  name: Openapi Resource Arn Example
  slug: openapi-resource-arn-example
- key_count: 0
  name: Openapi Resource Id Example
  slug: openapi-resource-id-example
- key_count: 0
  name: Openapi Resource Managed Status Example
  slug: openapi-resource-managed-status-example
- key_count: 0
  name: Openapi Resource Managed Type Example
  slug: openapi-resource-managed-type-example
- key_count: 0
  name: Openapi Resource Name Example
  slug: openapi-resource-name-example
- key_count: 0
  name: Openapi Resource Not Found Exception Example
  slug: openapi-resource-not-found-exception-example
- key_count: 0
  name: Openapi Resource Owner Check Exception Example
  slug: openapi-resource-owner-check-exception-example
- key_count: 0
  name: Openapi Resource Status Example
  slug: openapi-resource-status-example
- key_count: 0
  name: Openapi Rule Capacity Example
  slug: openapi-rule-capacity-example
- key_count: 2
  name: Openapi Rule Definition Example
  slug: openapi-rule-definition-example
- key_count: 4
  name: Openapi Rule Group Example
  slug: openapi-rule-group-example
- key_count: 2
  name: Openapi Rule Group Metadata Example
  slug: openapi-rule-group-metadata-example
- key_count: 14
  name: Openapi Rule Group Response Example
  slug: openapi-rule-group-response-example
- key_count: 0
  name: Openapi Rule Group Type Example
  slug: openapi-rule-group-type-example
- key_count: 2
  name: Openapi Rule Option Example
  slug: openapi-rule-option-example
- key_count: 0
  name: Openapi Rule Order Example
  slug: openapi-rule-order-example
- key_count: 0
  name: Openapi Rule Variable Name Example
  slug: openapi-rule-variable-name-example
- key_count: 2
  name: Openapi Rule Variables Example
  slug: openapi-rule-variables-example
- key_count: 4
  name: Openapi Rules Source Example
  slug: openapi-rules-source-example
- key_count: 3
  name: Openapi Rules Source List Example
  slug: openapi-rules-source-list-example
- key_count: 0
  name: Openapi Rules String Example
  slug: openapi-rules-string-example
- key_count: 2
  name: Openapi Server Certificate Configuration Example
  slug: openapi-server-certificate-configuration-example
- key_count: 1
  name: Openapi Server Certificate Example
  slug: openapi-server-certificate-example
- key_count: 5
  name: Openapi Server Certificate Scope Example
  slug: openapi-server-certificate-scope-example
- key_count: 0
  name: Openapi Setting Example
  slug: openapi-setting-example
- key_count: 0
  name: Openapi Source Example
  slug: openapi-source-example
- key_count: 2
  name: Openapi Source Metadata Example
  slug: openapi-source-metadata-example
- key_count: 0
  name: Openapi Stateful Action Example
  slug: openapi-stateful-action-example
- key_count: 2
  name: Openapi Stateful Engine Options Example
  slug: openapi-stateful-engine-options-example
- key_count: 0
  name: Openapi Stateful Rule Direction Example
  slug: openapi-stateful-rule-direction-example
- key_count: 3
  name: Openapi Stateful Rule Example
  slug: openapi-stateful-rule-example
- key_count: 1
  name: Openapi Stateful Rule Group Override Example
  slug: openapi-stateful-rule-group-override-example
- key_count: 3
  name: Openapi Stateful Rule Group Reference Example
  slug: openapi-stateful-rule-group-reference-example
- key_count: 1
  name: Openapi Stateful Rule Options Example
  slug: openapi-stateful-rule-options-example
- key_count: 0
  name: Openapi Stateful Rule Protocol Example
  slug: openapi-stateful-rule-protocol-example
- key_count: 2
  name: Openapi Stateless Rule Example
  slug: openapi-stateless-rule-example
- key_count: 2
  name: Openapi Stateless Rule Group Reference Example
  slug: openapi-stateless-rule-group-reference-example
- key_count: 2
  name: Openapi Stateless Rules And Custom Actions Example
  slug: openapi-stateless-rules-and-custom-actions-example
- key_count: 0
  name: Openapi Status Message Example
  slug: openapi-status-message-example
- key_count: 0
  name: Openapi Status Reason Example
  slug: openapi-status-reason-example
- key_count: 0
  name: Openapi Stream Exception Policy Example
  slug: openapi-stream-exception-policy-example
- key_count: 2
  name: Openapi Subnet Mapping Example
  slug: openapi-subnet-mapping-example
- key_count: 0
  name: Openapi Sync State Config Example
  slug: openapi-sync-state-config-example
- key_count: 2
  name: Openapi Sync State Example
  slug: openapi-sync-state-example
- key_count: 0
  name: Openapi Sync States Example
  slug: openapi-sync-states-example
- key_count: 2
  name: Openapi Tag Example
  slug: openapi-tag-example
- key_count: 0
  name: Openapi Tag Key Example
  slug: openapi-tag-key-example
- key_count: 2
  name: Openapi Tag Resource Request Example
  slug: openapi-tag-resource-request-example
- key_count: 0
  name: Openapi Tag Resource Response Example
  slug: openapi-tag-resource-response-example
- key_count: 0
  name: Openapi Tag Value Example
  slug: openapi-tag-value-example
- key_count: 0
  name: Openapi Tags Pagination Max Results Example
  slug: openapi-tags-pagination-max-results-example
- key_count: 0
  name: Openapi Target Type Example
  slug: openapi-target-type-example
- key_count: 0
  name: Openapi Tcp Flag Example
  slug: openapi-tcp-flag-example
- key_count: 2
  name: Openapi Tcp Flag Field Example
  slug: openapi-tcp-flag-field-example
- key_count: 0
  name: Openapi Throttling Exception Example
  slug: openapi-throttling-exception-example
- key_count: 4
  name: Openapi Tls Certificate Data Example
  slug: openapi-tls-certificate-data-example
- key_count: 1
  name: Openapi Tls Inspection Configuration Example
  slug: openapi-tls-inspection-configuration-example
- key_count: 2
  name: Openapi Tls Inspection Configuration Metadata Example
  slug: openapi-tls-inspection-configuration-metadata-example
- key_count: 10
  name: Openapi Tls Inspection Configuration Response Example
  slug: openapi-tls-inspection-configuration-response-example
- key_count: 0
  name: Openapi Unsupported Operation Exception Example
  slug: openapi-unsupported-operation-exception-example
- key_count: 2
  name: Openapi Untag Resource Request Example
  slug: openapi-untag-resource-request-example
- key_count: 0
  name: Openapi Untag Resource Response Example
  slug: openapi-untag-resource-response-example
- key_count: 4
  name: Openapi Update Firewall Delete Protection Request Example
  slug: openapi-update-firewall-delete-protection-request-example
- key_count: 4
  name: Openapi Update Firewall Delete Protection Response Example
  slug: openapi-update-firewall-delete-protection-response-example
- key_count: 4
  name: Openapi Update Firewall Description Request Example
  slug: openapi-update-firewall-description-request-example
- key_count: 4
  name: Openapi Update Firewall Description Response Example
  slug: openapi-update-firewall-description-response-example
- key_count: 4
  name: Openapi Update Firewall Encryption Configuration Request Example
  slug: openapi-update-firewall-encryption-configuration-request-example
- key_count: 4
  name: Openapi Update Firewall Encryption Configuration Response Example
  slug: openapi-update-firewall-encryption-configuration-response-example
- key_count: 4
  name: Openapi Update Firewall Policy Change Protection Request Example
  slug: openapi-update-firewall-policy-change-protection-request-example
- key_count: 4
  name: Openapi Update Firewall Policy Change Protection Response Example
  slug: openapi-update-firewall-policy-change-protection-response-example
- key_count: 7
  name: Openapi Update Firewall Policy Request Example
  slug: openapi-update-firewall-policy-request-example
- key_count: 2
  name: Openapi Update Firewall Policy Response Example
  slug: openapi-update-firewall-policy-response-example
- key_count: 3
  name: Openapi Update Logging Configuration Request Example
  slug: openapi-update-logging-configuration-request-example
- key_count: 3
  name: Openapi Update Logging Configuration Response Example
  slug: openapi-update-logging-configuration-response-example
- key_count: 10
  name: Openapi Update Rule Group Request Example
  slug: openapi-update-rule-group-request-example
- key_count: 2
  name: Openapi Update Rule Group Response Example
  slug: openapi-update-rule-group-response-example
- key_count: 4
  name: Openapi Update Subnet Change Protection Request Example
  slug: openapi-update-subnet-change-protection-request-example
- key_count: 4
  name: Openapi Update Subnet Change Protection Response Example
  slug: openapi-update-subnet-change-protection-response-example
- key_count: 6
  name: Openapi Update Tls Inspection Configuration Request Example
  slug: openapi-update-tls-inspection-configuration-request-example
- key_count: 2
  name: Openapi Update Tls Inspection Configuration Response Example
  slug: openapi-update-tls-inspection-configuration-response-example
- key_count: 0
  name: Openapi Update Token Example
  slug: openapi-update-token-example
- key_count: 0
  name: Openapi Variable Definition Example
  slug: openapi-variable-definition-example
- key_count: 0
  name: Openapi Vpc Id Example
  slug: openapi-vpc-id-example
finops:
- has_sources: true
  method: derived
  name: Amazon Network Firewall Finops
  primary_unit: endpoint-hour
  service_category: ''
  slug: amazon-network-firewall-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-network-firewall.png
json_schemas:
- name: AcceptNetworkFirewallTransitGatewayAttachmentRequest
  property_count: 1
  slug: amazon-network-firewall-accept-network-firewall-transit-gateway-attachment-request
- name: AcceptNetworkFirewallTransitGatewayAttachmentResponse
  property_count: 2
  slug: amazon-network-firewall-accept-network-firewall-transit-gateway-attachment-response
- name: CreateContainerAssociationRequest
  property_count: 5
  slug: amazon-network-firewall-create-container-association-request
- name: CreateContainerAssociationResponse
  property_count: 8
  slug: amazon-network-firewall-create-container-association-response
- name: CreateFirewallPolicyV2Request
  property_count: 6
  slug: amazon-network-firewall-create-firewall-policy-v2-request
- name: CreateFirewallPolicyV2Response
  property_count: 2
  slug: amazon-network-firewall-create-firewall-policy-v2-response
- name: CreateFirewallRequest
  property_count: 18
  slug: amazon-network-firewall-create-firewall-request
- name: CreateProxyConfigurationRequest
  property_count: 6
  slug: amazon-network-firewall-create-proxy-configuration-request
- name: CreateProxyConfigurationResponse
  property_count: 2
  slug: amazon-network-firewall-create-proxy-configuration-response
- name: CreateProxyRequest
  property_count: 7
  slug: amazon-network-firewall-create-proxy-request
- name: CreateProxyResponse
  property_count: 2
  slug: amazon-network-firewall-create-proxy-response
- name: CreateProxyRuleGroupRequest
  property_count: 4
  slug: amazon-network-firewall-create-proxy-rule-group-request
- name: CreateProxyRuleGroupResponse
  property_count: 2
  slug: amazon-network-firewall-create-proxy-rule-group-response
- name: CreateProxyRulesResponse
  property_count: 2
  slug: amazon-network-firewall-create-proxy-rules-response
- name: CreateRuleGroupRequest
  property_count: 14
  slug: amazon-network-firewall-create-rule-group-request
- name: CreateVpcEndpointAssociationRequest
  property_count: 5
  slug: amazon-network-firewall-create-vpc-endpoint-association-request
- name: CreateVpcEndpointAssociationResponse
  property_count: 2
  slug: amazon-network-firewall-create-vpc-endpoint-association-response
- name: DeleteNetworkFirewallTransitGatewayAttachmentRequest
  property_count: 1
  slug: amazon-network-firewall-delete-network-firewall-transit-gateway-attachment-request
- name: DeleteNetworkFirewallTransitGatewayAttachmentResponse
  property_count: 2
  slug: amazon-network-firewall-delete-network-firewall-transit-gateway-attachment-response
- name: DeleteProxyRuleGroupRequest
  property_count: 2
  slug: amazon-network-firewall-delete-proxy-rule-group-request
- name: DeleteProxyRulesRequest
  property_count: 3
  slug: amazon-network-firewall-delete-proxy-rules-request
- name: DeleteVpcEndpointAssociationResponse
  property_count: 2
  slug: amazon-network-firewall-delete-vpc-endpoint-association-response
- name: DescribeContainerAssociationResponse
  property_count: 10
  slug: amazon-network-firewall-describe-container-association-response
- name: DescribeFirewallPolicyV2Request
  property_count: 3
  slug: amazon-network-firewall-describe-firewall-policy-v2-request
- name: DescribeFirewallPolicyV2Response
  property_count: 3
  slug: amazon-network-firewall-describe-firewall-policy-v2-response
- name: DescribeFlowOperationResponse
  property_count: 11
  slug: amazon-network-firewall-describe-flow-operation-response
- name: DescribeProxyConfigurationResponse
  property_count: 2
  slug: amazon-network-firewall-describe-proxy-configuration-response
- name: DescribeProxyResponse
  property_count: 2
  slug: amazon-network-firewall-describe-proxy-response
- name: DescribeProxyRuleGroupResponse
  property_count: 2
  slug: amazon-network-firewall-describe-proxy-rule-group-response
- name: DescribeProxyRuleRequest
  property_count: 3
  slug: amazon-network-firewall-describe-proxy-rule-request
- name: DescribeProxyRuleResponse
  property_count: 2
  slug: amazon-network-firewall-describe-proxy-rule-response
- name: DescribeRuleGroupMetadataResponse
  property_count: 10
  slug: amazon-network-firewall-describe-rule-group-metadata-response
- name: DescribeRuleGroupRequest
  property_count: 5
  slug: amazon-network-firewall-describe-rule-group-request
- name: DescribeVpcEndpointAssociationResponse
  property_count: 2
  slug: amazon-network-firewall-describe-vpc-endpoint-association-response
- name: ListContainerAssociationsRequest
  property_count: 2
  slug: amazon-network-firewall-list-container-associations-request
- name: ListFlowOperationResultsRequest
  property_count: 8
  slug: amazon-network-firewall-list-flow-operation-results-request
- name: ListFlowOperationResultsResponse
  property_count: 11
  slug: amazon-network-firewall-list-flow-operation-results-response
- name: ListFlowOperationsRequest
  property_count: 8
  slug: amazon-network-firewall-list-flow-operations-request
- name: ListProxiesRequest
  property_count: 2
  slug: amazon-network-firewall-list-proxies-request
- name: ListProxyConfigurationsRequest
  property_count: 2
  slug: amazon-network-firewall-list-proxy-configurations-request
- name: ListProxyRuleGroupsRequest
  property_count: 2
  slug: amazon-network-firewall-list-proxy-rule-groups-request
- name: ListProxyRuleGroupsResponse
  property_count: 2
  slug: amazon-network-firewall-list-proxy-rule-groups-response
- name: ListVpcEndpointAssociationsRequest
  property_count: 3
  slug: amazon-network-firewall-list-vpc-endpoint-associations-request
- name: ListVpcEndpointAssociationsResponse
  property_count: 2
  slug: amazon-network-firewall-list-vpc-endpoint-associations-response
- name: RejectNetworkFirewallTransitGatewayAttachmentRequest
  property_count: 1
  slug: amazon-network-firewall-reject-network-firewall-transit-gateway-attachment-request
- name: RejectNetworkFirewallTransitGatewayAttachmentResponse
  property_count: 2
  slug: amazon-network-firewall-reject-network-firewall-transit-gateway-attachment-response
- name: StartFlowCaptureRequest
  property_count: 7
  slug: amazon-network-firewall-start-flow-capture-request
- name: UpdateContainerAssociationRequest
  property_count: 7
  slug: amazon-network-firewall-update-container-association-request
- name: UpdateContainerAssociationResponse
  property_count: 8
  slug: amazon-network-firewall-update-container-association-response
- name: UpdateFirewallPolicyRequest
  property_count: 7
  slug: amazon-network-firewall-update-firewall-policy-request
- name: UpdateFirewallPolicyV2Request
  property_count: 7
  slug: amazon-network-firewall-update-firewall-policy-v2-request
- name: UpdateFirewallPolicyV2Response
  property_count: 2
  slug: amazon-network-firewall-update-firewall-policy-v2-response
- name: UpdateProxyConfigurationRequest
  property_count: 4
  slug: amazon-network-firewall-update-proxy-configuration-request
- name: UpdateProxyConfigurationResponse
  property_count: 2
  slug: amazon-network-firewall-update-proxy-configuration-response
- name: UpdateProxyRequest
  property_count: 7
  slug: amazon-network-firewall-update-proxy-request
- name: UpdateProxyResponse
  property_count: 2
  slug: amazon-network-firewall-update-proxy-response
- name: UpdateProxyRulePrioritiesRequest
  property_count: 5
  slug: amazon-network-firewall-update-proxy-rule-priorities-request
- name: UpdateProxyRuleRequest
  property_count: 8
  slug: amazon-network-firewall-update-proxy-rule-request
- name: UpdateProxyRuleResponse
  property_count: 3
  slug: amazon-network-firewall-update-proxy-rule-response
- name: UpdateRuleGroupRequest
  property_count: 14
  slug: amazon-network-firewall-update-rule-group-request
- name: ActionDefinition
  property_count: 1
  slug: openapi-action-definition
- name: ActionName
  property_count: 0
  slug: openapi-action-name
- name: AddressDefinition
  property_count: 0
  slug: openapi-address-definition
- name: Address
  property_count: 1
  slug: openapi-address
- name: Addresses
  property_count: 0
  slug: openapi-addresses
- name: AssociateFirewallPolicyRequest
  property_count: 4
  slug: openapi-associate-firewall-policy-request
- name: AssociateFirewallPolicyResponse
  property_count: 4
  slug: openapi-associate-firewall-policy-response
- name: AssociateSubnetsRequest
  property_count: 4
  slug: openapi-associate-subnets-request
- name: AssociateSubnetsResponse
  property_count: 4
  slug: openapi-associate-subnets-response
- name: Attachment
  property_count: 4
  slug: openapi-attachment
- name: AttachmentStatus
  property_count: 0
  slug: openapi-attachment-status
- name: AvailabilityZone
  property_count: 0
  slug: openapi-availability-zone
- name: AzSubnet
  property_count: 0
  slug: openapi-az-subnet
- name: AzSubnets
  property_count: 0
  slug: openapi-az-subnets
- name: Boolean
  property_count: 0
  slug: openapi-boolean
- name: CapacityUsageSummary
  property_count: 1
  slug: openapi-capacity-usage-summary
- name: Certificates
  property_count: 0
  slug: openapi-certificates
- name: CIDRCount
  property_count: 0
  slug: openapi-cidr-count
- name: CIDRSummary
  property_count: 3
  slug: openapi-cidr-summary
- name: CollectionMember_String
  property_count: 0
  slug: openapi-collection-member--string
- name: ConfigurationSyncState
  property_count: 0
  slug: openapi-configuration-sync-state
- name: CreateFirewallPolicyRequest
  property_count: 6
  slug: openapi-create-firewall-policy-request
- name: CreateFirewallPolicyResponse
  property_count: 2
  slug: openapi-create-firewall-policy-response
- name: CreateFirewallRequest
  property_count: 10
  slug: openapi-create-firewall-request
- name: CreateFirewallResponse
  property_count: 2
  slug: openapi-create-firewall-response
- name: CreateRuleGroupRequest
  property_count: 10
  slug: openapi-create-rule-group-request
- name: CreateRuleGroupResponse
  property_count: 2
  slug: openapi-create-rule-group-response
- name: CreateTLSInspectionConfigurationRequest
  property_count: 5
  slug: openapi-create-tls-inspection-configuration-request
- name: CreateTLSInspectionConfigurationResponse
  property_count: 2
  slug: openapi-create-tls-inspection-configuration-response
- name: CustomAction
  property_count: 2
  slug: openapi-custom-action
- name: CustomActions
  property_count: 0
  slug: openapi-custom-actions
- name: DeleteFirewallPolicyRequest
  property_count: 2
  slug: openapi-delete-firewall-policy-request
- name: DeleteFirewallPolicyResponse
  property_count: 1
  slug: openapi-delete-firewall-policy-response
- name: DeleteFirewallRequest
  property_count: 2
  slug: openapi-delete-firewall-request
- name: DeleteFirewallResponse
  property_count: 2
  slug: openapi-delete-firewall-response
- name: DeleteResourcePolicyRequest
  property_count: 1
  slug: openapi-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 0
  slug: openapi-delete-resource-policy-response
- name: DeleteRuleGroupRequest
  property_count: 3
  slug: openapi-delete-rule-group-request
- name: DeleteRuleGroupResponse
  property_count: 1
  slug: openapi-delete-rule-group-response
- name: DeleteTLSInspectionConfigurationRequest
  property_count: 2
  slug: openapi-delete-tls-inspection-configuration-request
- name: DeleteTLSInspectionConfigurationResponse
  property_count: 1
  slug: openapi-delete-tls-inspection-configuration-response
- name: DescribeFirewallPolicyRequest
  property_count: 2
  slug: openapi-describe-firewall-policy-request
- name: DescribeFirewallPolicyResponse
  property_count: 3
  slug: openapi-describe-firewall-policy-response
- name: DescribeFirewallRequest
  property_count: 2
  slug: openapi-describe-firewall-request
- name: DescribeFirewallResponse
  property_count: 3
  slug: openapi-describe-firewall-response
- name: DescribeLoggingConfigurationRequest
  property_count: 2
  slug: openapi-describe-logging-configuration-request
- name: DescribeLoggingConfigurationResponse
  property_count: 2
  slug: openapi-describe-logging-configuration-response
- name: DescribeResourcePolicyRequest
  property_count: 1
  slug: openapi-describe-resource-policy-request
- name: DescribeResourcePolicyResponse
  property_count: 1
  slug: openapi-describe-resource-policy-response
- name: DescribeRuleGroupMetadataRequest
  property_count: 3
  slug: openapi-describe-rule-group-metadata-request
- name: DescribeRuleGroupMetadataResponse
  property_count: 7
  slug: openapi-describe-rule-group-metadata-response
- name: DescribeRuleGroupRequest
  property_count: 3
  slug: openapi-describe-rule-group-request
- name: DescribeRuleGroupResponse
  property_count: 3
  slug: openapi-describe-rule-group-response
- name: DescribeTLSInspectionConfigurationRequest
  property_count: 2
  slug: openapi-describe-tls-inspection-configuration-request
- name: DescribeTLSInspectionConfigurationResponse
  property_count: 3
  slug: openapi-describe-tls-inspection-configuration-response
- name: Description
  property_count: 0
  slug: openapi-description
- name: Destination
  property_count: 0
  slug: openapi-destination
- name: Dimension
  property_count: 1
  slug: openapi-dimension
- name: DimensionValue
  property_count: 0
  slug: openapi-dimension-value
- name: Dimensions
  property_count: 0
  slug: openapi-dimensions
- name: DisassociateSubnetsRequest
  property_count: 4
  slug: openapi-disassociate-subnets-request
- name: DisassociateSubnetsResponse
  property_count: 4
  slug: openapi-disassociate-subnets-response
- name: EncryptionConfiguration
  property_count: 2
  slug: openapi-encryption-configuration
- name: EncryptionType
  property_count: 0
  slug: openapi-encryption-type
- name: EndpointId
  property_count: 0
  slug: openapi-endpoint-id
- name: FirewallMetadata
  property_count: 2
  slug: openapi-firewall-metadata
- name: FirewallPolicies
  property_count: 0
  slug: openapi-firewall-policies
- name: FirewallPolicyMetadata
  property_count: 2
  slug: openapi-firewall-policy-metadata
- name: FirewallPolicyResponse
  property_count: 11
  slug: openapi-firewall-policy-response
- name: FirewallPolicy
  property_count: 8
  slug: openapi-firewall-policy
- name: Firewall
  property_count: 12
  slug: openapi-firewall
- name: FirewallStatus
  property_count: 4
  slug: openapi-firewall-status
- name: FirewallStatusValue
  property_count: 0
  slug: openapi-firewall-status-value
- name: Firewalls
  property_count: 0
  slug: openapi-firewalls
- name: Flags
  property_count: 0
  slug: openapi-flags
- name: GeneratedRulesType
  property_count: 0
  slug: openapi-generated-rules-type
- name: HashMapKey
  property_count: 0
  slug: openapi-hash-map-key
- name: HashMapValue
  property_count: 0
  slug: openapi-hash-map-value
- name: Header
  property_count: 6
  slug: openapi-header
- name: InsufficientCapacityException
  property_count: 0
  slug: openapi-insufficient-capacity-exception
- name: InternalServerError
  property_count: 0
  slug: openapi-internal-server-error
- name: InvalidOperationException
  property_count: 0
  slug: openapi-invalid-operation-exception
- name: InvalidRequestException
  property_count: 0
  slug: openapi-invalid-request-exception
- name: InvalidResourcePolicyException
  property_count: 0
  slug: openapi-invalid-resource-policy-exception
- name: InvalidTokenException
  property_count: 0
  slug: openapi-invalid-token-exception
- name: IPAddressType
  property_count: 0
  slug: openapi-ip-address-type
- name: IPSetArn
  property_count: 0
  slug: openapi-ip-set-arn
- name: IPSetMetadataMap
  property_count: 0
  slug: openapi-ip-set-metadata-map
- name: IPSetMetadata
  property_count: 1
  slug: openapi-ip-set-metadata
- name: IPSetReferenceMap
  property_count: 0
  slug: openapi-ip-set-reference-map
- name: IPSetReferenceName
  property_count: 0
  slug: openapi-ip-set-reference-name
- name: IPSetReference
  property_count: 1
  slug: openapi-ip-set-reference
- name: IPSet
  property_count: 1
  slug: openapi-ip-set
- name: IPSets
  property_count: 0
  slug: openapi-ip-sets
- name: KeyId
  property_count: 0
  slug: openapi-key-id
- name: Keyword
  property_count: 0
  slug: openapi-keyword
- name: LastUpdateTime
  property_count: 0
  slug: openapi-last-update-time
- name: LimitExceededException
  property_count: 0
  slug: openapi-limit-exceeded-exception
- name: ListFirewallPoliciesRequest
  property_count: 2
  slug: openapi-list-firewall-policies-request
- name: ListFirewallPoliciesResponse
  property_count: 2
  slug: openapi-list-firewall-policies-response
- name: ListFirewallsRequest
  property_count: 3
  slug: openapi-list-firewalls-request
- name: ListFirewallsResponse
  property_count: 2
  slug: openapi-list-firewalls-response
- name: ListRuleGroupsRequest
  property_count: 5
  slug: openapi-list-rule-groups-request
- name: ListRuleGroupsResponse
  property_count: 2
  slug: openapi-list-rule-groups-response
- name: ListTagsForResourceRequest
  property_count: 3
  slug: openapi-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 2
  slug: openapi-list-tags-for-resource-response
- name: ListTLSInspectionConfigurationsRequest
  property_count: 2
  slug: openapi-list-tls-inspection-configurations-request
- name: ListTLSInspectionConfigurationsResponse
  property_count: 2
  slug: openapi-list-tls-inspection-configurations-response
- name: LogDestinationConfig
  property_count: 3
  slug: openapi-log-destination-config
- name: LogDestinationConfigs
  property_count: 0
  slug: openapi-log-destination-configs
- name: LogDestinationMap
  property_count: 0
  slug: openapi-log-destination-map
- name: LogDestinationPermissionException
  property_count: 0
  slug: openapi-log-destination-permission-exception
- name: LogDestinationType
  property_count: 0
  slug: openapi-log-destination-type
- name: LogType
  property_count: 0
  slug: openapi-log-type
- name: LoggingConfiguration
  property_count: 1
  slug: openapi-logging-configuration
- name: MatchAttributes
  property_count: 6
  slug: openapi-match-attributes
- name: NumberOfAssociations
  property_count: 0
  slug: openapi-number-of-associations
- name: OverrideAction
  property_count: 0
  slug: openapi-override-action
- name: PaginationMaxResults
  property_count: 0
  slug: openapi-pagination-max-results
- name: PaginationToken
  property_count: 0
  slug: openapi-pagination-token
- name: PerObjectStatus
  property_count: 2
  slug: openapi-per-object-status
- name: PerObjectSyncStatus
  property_count: 0
  slug: openapi-per-object-sync-status
- name: PolicyString
  property_count: 0
  slug: openapi-policy-string
- name: PortRangeBound
  property_count: 0
  slug: openapi-port-range-bound
- name: PortRange
  property_count: 2
  slug: openapi-port-range
- name: PortRanges
  property_count: 0
  slug: openapi-port-ranges
- name: Port
  property_count: 0
  slug: openapi-port
- name: PortSet
  property_count: 1
  slug: openapi-port-set
- name: PortSets
  property_count: 0
  slug: openapi-port-sets
- name: Priority
  property_count: 0
  slug: openapi-priority
- name: ProtocolNumber
  property_count: 0
  slug: openapi-protocol-number
- name: ProtocolNumbers
  property_count: 0
  slug: openapi-protocol-numbers
- name: PublishMetricAction
  property_count: 1
  slug: openapi-publish-metric-action
- name: PutResourcePolicyRequest
  property_count: 2
  slug: openapi-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 0
  slug: openapi-put-resource-policy-response
- name: ReferenceSets
  property_count: 1
  slug: openapi-reference-sets
- name: ResourceArn
  property_count: 0
  slug: openapi-resource-arn
- name: ResourceId
  property_count: 0
  slug: openapi-resource-id
- name: ResourceManagedStatus
  property_count: 0
  slug: openapi-resource-managed-status
- name: ResourceManagedType
  property_count: 0
  slug: openapi-resource-managed-type
- name: ResourceName
  property_count: 0
  slug: openapi-resource-name
- name: ResourceNotFoundException
  property_count: 0
  slug: openapi-resource-not-found-exception
- name: ResourceOwnerCheckException
  property_count: 0
  slug: openapi-resource-owner-check-exception
- name: ResourceStatus
  property_count: 0
  slug: openapi-resource-status
- name: RuleCapacity
  property_count: 0
  slug: openapi-rule-capacity
- name: RuleDefinition
  property_count: 2
  slug: openapi-rule-definition
- name: RuleGroupMetadata
  property_count: 2
  slug: openapi-rule-group-metadata
- name: RuleGroupResponse
  property_count: 14
  slug: openapi-rule-group-response
- name: RuleGroup
  property_count: 4
  slug: openapi-rule-group
- name: RuleGroupType
  property_count: 0
  slug: openapi-rule-group-type
- name: RuleGroups
  property_count: 0
  slug: openapi-rule-groups
- name: RuleOption
  property_count: 2
  slug: openapi-rule-option
- name: RuleOptions
  property_count: 0
  slug: openapi-rule-options
- name: RuleOrder
  property_count: 0
  slug: openapi-rule-order
- name: RuleTargets
  property_count: 0
  slug: openapi-rule-targets
- name: RuleVariableName
  property_count: 0
  slug: openapi-rule-variable-name
- name: RuleVariables
  property_count: 2
  slug: openapi-rule-variables
- name: RulesSourceList
  property_count: 3
  slug: openapi-rules-source-list
- name: RulesSource
  property_count: 4
  slug: openapi-rules-source
- name: RulesString
  property_count: 0
  slug: openapi-rules-string
- name: ServerCertificateConfiguration
  property_count: 2
  slug: openapi-server-certificate-configuration
- name: ServerCertificateConfigurations
  property_count: 0
  slug: openapi-server-certificate-configurations
- name: ServerCertificate
  property_count: 1
  slug: openapi-server-certificate
- name: ServerCertificateScope
  property_count: 5
  slug: openapi-server-certificate-scope
- name: ServerCertificateScopes
  property_count: 0
  slug: openapi-server-certificate-scopes
- name: ServerCertificates
  property_count: 0
  slug: openapi-server-certificates
- name: Setting
  property_count: 0
  slug: openapi-setting
- name: Settings
  property_count: 0
  slug: openapi-settings
- name: SourceMetadata
  property_count: 2
  slug: openapi-source-metadata
- name: Source
  property_count: 0
  slug: openapi-source
- name: StatefulAction
  property_count: 0
  slug: openapi-stateful-action
- name: StatefulActions
  property_count: 0
  slug: openapi-stateful-actions
- name: StatefulEngineOptions
  property_count: 2
  slug: openapi-stateful-engine-options
- name: StatefulRuleDirection
  property_count: 0
  slug: openapi-stateful-rule-direction
- name: StatefulRuleGroupOverride
  property_count: 1
  slug: openapi-stateful-rule-group-override
- name: StatefulRuleGroupReference
  property_count: 3
  slug: openapi-stateful-rule-group-reference
- name: StatefulRuleGroupReferences
  property_count: 0
  slug: openapi-stateful-rule-group-references
- name: StatefulRuleOptions
  property_count: 1
  slug: openapi-stateful-rule-options
- name: StatefulRuleProtocol
  property_count: 0
  slug: openapi-stateful-rule-protocol
- name: StatefulRule
  property_count: 3
  slug: openapi-stateful-rule
- name: StatefulRules
  property_count: 0
  slug: openapi-stateful-rules
- name: StatelessActions
  property_count: 0
  slug: openapi-stateless-actions
- name: StatelessRuleGroupReference
  property_count: 2
  slug: openapi-stateless-rule-group-reference
- name: StatelessRuleGroupReferences
  property_count: 0
  slug: openapi-stateless-rule-group-references
- name: StatelessRule
  property_count: 2
  slug: openapi-stateless-rule
- name: StatelessRulesAndCustomActions
  property_count: 2
  slug: openapi-stateless-rules-and-custom-actions
- name: StatelessRules
  property_count: 0
  slug: openapi-stateless-rules
- name: StatusMessage
  property_count: 0
  slug: openapi-status-message
- name: StatusReason
  property_count: 0
  slug: openapi-status-reason
- name: StreamExceptionPolicy
  property_count: 0
  slug: openapi-stream-exception-policy
- name: SubnetMapping
  property_count: 2
  slug: openapi-subnet-mapping
- name: SubnetMappings
  property_count: 0
  slug: openapi-subnet-mappings
- name: SyncStateConfig
  property_count: 0
  slug: openapi-sync-state-config
- name: SyncState
  property_count: 2
  slug: openapi-sync-state
- name: SyncStates
  property_count: 0
  slug: openapi-sync-states
- name: TagKeyList
  property_count: 0
  slug: openapi-tag-key-list
- name: TagKey
  property_count: 0
  slug: openapi-tag-key
- name: TagList
  property_count: 0
  slug: openapi-tag-list
- name: TagResourceRequest
  property_count: 2
  slug: openapi-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: openapi-tag-resource-response
- name: Tag
  property_count: 2
  slug: openapi-tag
- name: TagValue
  property_count: 0
  slug: openapi-tag-value
- name: TagsPaginationMaxResults
  property_count: 0
  slug: openapi-tags-pagination-max-results
- name: TargetType
  property_count: 0
  slug: openapi-target-type
- name: TargetTypes
  property_count: 0
  slug: openapi-target-types
- name: TCPFlagField
  property_count: 2
  slug: openapi-tcp-flag-field
- name: TCPFlag
  property_count: 0
  slug: openapi-tcp-flag
- name: TCPFlags
  property_count: 0
  slug: openapi-tcp-flags
- name: ThrottlingException
  property_count: 0
  slug: openapi-throttling-exception
- name: TlsCertificateData
  property_count: 4
  slug: openapi-tls-certificate-data
- name: TLSInspectionConfigurationMetadata
  property_count: 2
  slug: openapi-tls-inspection-configuration-metadata
- name: TLSInspectionConfigurationResponse
  property_count: 10
  slug: openapi-tls-inspection-configuration-response
- name: TLSInspectionConfiguration
  property_count: 1
  slug: openapi-tls-inspection-configuration
- name: TLSInspectionConfigurations
  property_count: 0
  slug: openapi-tls-inspection-configurations
- name: UnsupportedOperationException
  property_count: 0
  slug: openapi-unsupported-operation-exception
- name: UntagResourceRequest
  property_count: 2
  slug: openapi-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: openapi-untag-resource-response
- name: UpdateFirewallDeleteProtectionRequest
  property_count: 4
  slug: openapi-update-firewall-delete-protection-request
- name: UpdateFirewallDeleteProtectionResponse
  property_count: 4
  slug: openapi-update-firewall-delete-protection-response
- name: UpdateFirewallDescriptionRequest
  property_count: 4
  slug: openapi-update-firewall-description-request
- name: UpdateFirewallDescriptionResponse
  property_count: 4
  slug: openapi-update-firewall-description-response
- name: UpdateFirewallEncryptionConfigurationRequest
  property_count: 4
  slug: openapi-update-firewall-encryption-configuration-request
- name: UpdateFirewallEncryptionConfigurationResponse
  property_count: 4
  slug: openapi-update-firewall-encryption-configuration-response
- name: UpdateFirewallPolicyChangeProtectionRequest
  property_count: 4
  slug: openapi-update-firewall-policy-change-protection-request
- name: UpdateFirewallPolicyChangeProtectionResponse
  property_count: 4
  slug: openapi-update-firewall-policy-change-protection-response
- name: UpdateFirewallPolicyRequest
  property_count: 7
  slug: openapi-update-firewall-policy-request
- name: UpdateFirewallPolicyResponse
  property_count: 2
  slug: openapi-update-firewall-policy-response
- name: UpdateLoggingConfigurationRequest
  property_count: 3
  slug: openapi-update-logging-configuration-request
- name: UpdateLoggingConfigurationResponse
  property_count: 3
  slug: openapi-update-logging-configuration-response
- name: UpdateRuleGroupRequest
  property_count: 10
  slug: openapi-update-rule-group-request
- name: UpdateRuleGroupResponse
  property_count: 2
  slug: openapi-update-rule-group-response
- name: UpdateSubnetChangeProtectionRequest
  property_count: 4
  slug: openapi-update-subnet-change-protection-request
- name: UpdateSubnetChangeProtectionResponse
  property_count: 4
  slug: openapi-update-subnet-change-protection-response
- name: UpdateTLSInspectionConfigurationRequest
  property_count: 6
  slug: openapi-update-tls-inspection-configuration-request
- name: UpdateTLSInspectionConfigurationResponse
  property_count: 2
  slug: openapi-update-tls-inspection-configuration-response
- name: UpdateToken
  property_count: 0
  slug: openapi-update-token
- name: VariableDefinitionList
  property_count: 0
  slug: openapi-variable-definition-list
- name: VariableDefinition
  property_count: 0
  slug: openapi-variable-definition
- name: VpcId
  property_count: 0
  slug: openapi-vpc-id
- name: VpcIds
  property_count: 0
  slug: openapi-vpc-ids
json_structures:
- name: Openapi Action Definition Structure
  property_count: 1
  slug: openapi-action-definition-structure
- name: Openapi Action Name Structure
  property_count: 0
  slug: openapi-action-name-structure
- name: Openapi Address Definition Structure
  property_count: 0
  slug: openapi-address-definition-structure
- name: Openapi Address Structure
  property_count: 1
  slug: openapi-address-structure
- name: Openapi Addresses Structure
  property_count: 0
  slug: openapi-addresses-structure
- name: Openapi Associate Firewall Policy Request Structure
  property_count: 4
  slug: openapi-associate-firewall-policy-request-structure
- name: Openapi Associate Firewall Policy Response Structure
  property_count: 4
  slug: openapi-associate-firewall-policy-response-structure
- name: Openapi Associate Subnets Request Structure
  property_count: 4
  slug: openapi-associate-subnets-request-structure
- name: Openapi Associate Subnets Response Structure
  property_count: 4
  slug: openapi-associate-subnets-response-structure
- name: Openapi Attachment Status Structure
  property_count: 0
  slug: openapi-attachment-status-structure
- name: Openapi Attachment Structure
  property_count: 4
  slug: openapi-attachment-structure
- name: Openapi Availability Zone Structure
  property_count: 0
  slug: openapi-availability-zone-structure
- name: Openapi Az Subnet Structure
  property_count: 0
  slug: openapi-az-subnet-structure
- name: Openapi Az Subnets Structure
  property_count: 0
  slug: openapi-az-subnets-structure
- name: Openapi Boolean Structure
  property_count: 0
  slug: openapi-boolean-structure
- name: Openapi Capacity Usage Summary Structure
  property_count: 1
  slug: openapi-capacity-usage-summary-structure
- name: Openapi Certificates Structure
  property_count: 0
  slug: openapi-certificates-structure
- name: Openapi Cidr Count Structure
  property_count: 0
  slug: openapi-cidr-count-structure
- name: Openapi Cidr Summary Structure
  property_count: 3
  slug: openapi-cidr-summary-structure
- name: Openapi Collection Member  String Structure
  property_count: 0
  slug: openapi-collection-member--string-structure
- name: Openapi Configuration Sync State Structure
  property_count: 0
  slug: openapi-configuration-sync-state-structure
- name: Openapi Create Firewall Policy Request Structure
  property_count: 6
  slug: openapi-create-firewall-policy-request-structure
- name: Openapi Create Firewall Policy Response Structure
  property_count: 2
  slug: openapi-create-firewall-policy-response-structure
- name: Openapi Create Firewall Request Structure
  property_count: 10
  slug: openapi-create-firewall-request-structure
- name: Openapi Create Firewall Response Structure
  property_count: 2
  slug: openapi-create-firewall-response-structure
- name: Openapi Create Rule Group Request Structure
  property_count: 10
  slug: openapi-create-rule-group-request-structure
- name: Openapi Create Rule Group Response Structure
  property_count: 2
  slug: openapi-create-rule-group-response-structure
- name: Openapi Create Tls Inspection Configuration Request Structure
  property_count: 5
  slug: openapi-create-tls-inspection-configuration-request-structure
- name: Openapi Create Tls Inspection Configuration Response Structure
  property_count: 2
  slug: openapi-create-tls-inspection-configuration-response-structure
- name: Openapi Custom Action Structure
  property_count: 2
  slug: openapi-custom-action-structure
- name: Openapi Custom Actions Structure
  property_count: 0
  slug: openapi-custom-actions-structure
- name: Openapi Delete Firewall Policy Request Structure
  property_count: 2
  slug: openapi-delete-firewall-policy-request-structure
- name: Openapi Delete Firewall Policy Response Structure
  property_count: 1
  slug: openapi-delete-firewall-policy-response-structure
- name: Openapi Delete Firewall Request Structure
  property_count: 2
  slug: openapi-delete-firewall-request-structure
- name: Openapi Delete Firewall Response Structure
  property_count: 2
  slug: openapi-delete-firewall-response-structure
- name: Openapi Delete Resource Policy Request Structure
  property_count: 1
  slug: openapi-delete-resource-policy-request-structure
- name: Openapi Delete Resource Policy Response Structure
  property_count: 0
  slug: openapi-delete-resource-policy-response-structure
- name: Openapi Delete Rule Group Request Structure
  property_count: 3
  slug: openapi-delete-rule-group-request-structure
- name: Openapi Delete Rule Group Response Structure
  property_count: 1
  slug: openapi-delete-rule-group-response-structure
- name: Openapi Delete Tls Inspection Configuration Request Structure
  property_count: 2
  slug: openapi-delete-tls-inspection-configuration-request-structure
- name: Openapi Delete Tls Inspection Configuration Response Structure
  property_count: 1
  slug: openapi-delete-tls-inspection-configuration-response-structure
- name: Openapi Describe Firewall Policy Request Structure
  property_count: 2
  slug: openapi-describe-firewall-policy-request-structure
- name: Openapi Describe Firewall Policy Response Structure
  property_count: 3
  slug: openapi-describe-firewall-policy-response-structure
- name: Openapi Describe Firewall Request Structure
  property_count: 2
  slug: openapi-describe-firewall-request-structure
- name: Openapi Describe Firewall Response Structure
  property_count: 3
  slug: openapi-describe-firewall-response-structure
- name: Openapi Describe Logging Configuration Request Structure
  property_count: 2
  slug: openapi-describe-logging-configuration-request-structure
- name: Openapi Describe Logging Configuration Response Structure
  property_count: 2
  slug: openapi-describe-logging-configuration-response-structure
- name: Openapi Describe Resource Policy Request Structure
  property_count: 1
  slug: openapi-describe-resource-policy-request-structure
- name: Openapi Describe Resource Policy Response Structure
  property_count: 1
  slug: openapi-describe-resource-policy-response-structure
- name: Openapi Describe Rule Group Metadata Request Structure
  property_count: 3
  slug: openapi-describe-rule-group-metadata-request-structure
- name: Openapi Describe Rule Group Metadata Response Structure
  property_count: 7
  slug: openapi-describe-rule-group-metadata-response-structure
- name: Openapi Describe Rule Group Request Structure
  property_count: 3
  slug: openapi-describe-rule-group-request-structure
- name: Openapi Describe Rule Group Response Structure
  property_count: 3
  slug: openapi-describe-rule-group-response-structure
- name: Openapi Describe Tls Inspection Configuration Request Structure
  property_count: 2
  slug: openapi-describe-tls-inspection-configuration-request-structure
- name: Openapi Describe Tls Inspection Configuration Response Structure
  property_count: 3
  slug: openapi-describe-tls-inspection-configuration-response-structure
- name: Openapi Description Structure
  property_count: 0
  slug: openapi-description-structure
- name: Openapi Destination Structure
  property_count: 0
  slug: openapi-destination-structure
- name: Openapi Dimension Structure
  property_count: 1
  slug: openapi-dimension-structure
- name: Openapi Dimension Value Structure
  property_count: 0
  slug: openapi-dimension-value-structure
- name: Openapi Dimensions Structure
  property_count: 0
  slug: openapi-dimensions-structure
- name: Openapi Disassociate Subnets Request Structure
  property_count: 4
  slug: openapi-disassociate-subnets-request-structure
- name: Openapi Disassociate Subnets Response Structure
  property_count: 4
  slug: openapi-disassociate-subnets-response-structure
- name: Openapi Encryption Configuration Structure
  property_count: 2
  slug: openapi-encryption-configuration-structure
- name: Openapi Encryption Type Structure
  property_count: 0
  slug: openapi-encryption-type-structure
- name: Openapi Endpoint Id Structure
  property_count: 0
  slug: openapi-endpoint-id-structure
- name: Openapi Firewall Metadata Structure
  property_count: 2
  slug: openapi-firewall-metadata-structure
- name: Openapi Firewall Policies Structure
  property_count: 0
  slug: openapi-firewall-policies-structure
- name: Openapi Firewall Policy Metadata Structure
  property_count: 2
  slug: openapi-firewall-policy-metadata-structure
- name: Openapi Firewall Policy Response Structure
  property_count: 11
  slug: openapi-firewall-policy-response-structure
- name: Openapi Firewall Policy Structure
  property_count: 8
  slug: openapi-firewall-policy-structure
- name: Openapi Firewall Status Structure
  property_count: 4
  slug: openapi-firewall-status-structure
- name: Openapi Firewall Status Value Structure
  property_count: 0
  slug: openapi-firewall-status-value-structure
- name: Openapi Firewall Structure
  property_count: 12
  slug: openapi-firewall-structure
- name: Openapi Firewalls Structure
  property_count: 0
  slug: openapi-firewalls-structure
- name: Openapi Flags Structure
  property_count: 0
  slug: openapi-flags-structure
- name: Openapi Generated Rules Type Structure
  property_count: 0
  slug: openapi-generated-rules-type-structure
- name: Openapi Hash Map Key Structure
  property_count: 0
  slug: openapi-hash-map-key-structure
- name: Openapi Hash Map Value Structure
  property_count: 0
  slug: openapi-hash-map-value-structure
- name: Openapi Header Structure
  property_count: 6
  slug: openapi-header-structure
- name: Openapi Insufficient Capacity Exception Structure
  property_count: 0
  slug: openapi-insufficient-capacity-exception-structure
- name: Openapi Internal Server Error Structure
  property_count: 0
  slug: openapi-internal-server-error-structure
- name: Openapi Invalid Operation Exception Structure
  property_count: 0
  slug: openapi-invalid-operation-exception-structure
- name: Openapi Invalid Request Exception Structure
  property_count: 0
  slug: openapi-invalid-request-exception-structure
- name: Openapi Invalid Resource Policy Exception Structure
  property_count: 0
  slug: openapi-invalid-resource-policy-exception-structure
- name: Openapi Invalid Token Exception Structure
  property_count: 0
  slug: openapi-invalid-token-exception-structure
- name: Openapi Ip Address Type Structure
  property_count: 0
  slug: openapi-ip-address-type-structure
- name: Openapi Ip Set Arn Structure
  property_count: 0
  slug: openapi-ip-set-arn-structure
- name: Openapi Ip Set Metadata Map Structure
  property_count: 0
  slug: openapi-ip-set-metadata-map-structure
- name: Openapi Ip Set Metadata Structure
  property_count: 1
  slug: openapi-ip-set-metadata-structure
- name: Openapi Ip Set Reference Map Structure
  property_count: 0
  slug: openapi-ip-set-reference-map-structure
- name: Openapi Ip Set Reference Name Structure
  property_count: 0
  slug: openapi-ip-set-reference-name-structure
- name: Openapi Ip Set Reference Structure
  property_count: 1
  slug: openapi-ip-set-reference-structure
- name: Openapi Ip Set Structure
  property_count: 1
  slug: openapi-ip-set-structure
- name: Openapi Ip Sets Structure
  property_count: 0
  slug: openapi-ip-sets-structure
- name: Openapi Key Id Structure
  property_count: 0
  slug: openapi-key-id-structure
- name: Openapi Keyword Structure
  property_count: 0
  slug: openapi-keyword-structure
- name: Openapi Last Update Time Structure
  property_count: 0
  slug: openapi-last-update-time-structure
- name: Openapi Limit Exceeded Exception Structure
  property_count: 0
  slug: openapi-limit-exceeded-exception-structure
- name: Openapi List Firewall Policies Request Structure
  property_count: 2
  slug: openapi-list-firewall-policies-request-structure
- name: Openapi List Firewall Policies Response Structure
  property_count: 2
  slug: openapi-list-firewall-policies-response-structure
- name: Openapi List Firewalls Request Structure
  property_count: 3
  slug: openapi-list-firewalls-request-structure
- name: Openapi List Firewalls Response Structure
  property_count: 2
  slug: openapi-list-firewalls-response-structure
- name: Openapi List Rule Groups Request Structure
  property_count: 5
  slug: openapi-list-rule-groups-request-structure
- name: Openapi List Rule Groups Response Structure
  property_count: 2
  slug: openapi-list-rule-groups-response-structure
- name: Openapi List Tags For Resource Request Structure
  property_count: 3
  slug: openapi-list-tags-for-resource-request-structure
- name: Openapi List Tags For Resource Response Structure
  property_count: 2
  slug: openapi-list-tags-for-resource-response-structure
- name: Openapi List Tls Inspection Configurations Request Structure
  property_count: 2
  slug: openapi-list-tls-inspection-configurations-request-structure
- name: Openapi List Tls Inspection Configurations Response Structure
  property_count: 2
  slug: openapi-list-tls-inspection-configurations-response-structure
- name: Openapi Log Destination Config Structure
  property_count: 3
  slug: openapi-log-destination-config-structure
- name: Openapi Log Destination Configs Structure
  property_count: 0
  slug: openapi-log-destination-configs-structure
- name: Openapi Log Destination Map Structure
  property_count: 0
  slug: openapi-log-destination-map-structure
- name: Openapi Log Destination Permission Exception Structure
  property_count: 0
  slug: openapi-log-destination-permission-exception-structure
- name: Openapi Log Destination Type Structure
  property_count: 0
  slug: openapi-log-destination-type-structure
- name: Openapi Log Type Structure
  property_count: 0
  slug: openapi-log-type-structure
- name: Openapi Logging Configuration Structure
  property_count: 1
  slug: openapi-logging-configuration-structure
- name: Openapi Match Attributes Structure
  property_count: 6
  slug: openapi-match-attributes-structure
- name: Openapi Number Of Associations Structure
  property_count: 0
  slug: openapi-number-of-associations-structure
- name: Openapi Override Action Structure
  property_count: 0
  slug: openapi-override-action-structure
- name: Openapi Pagination Max Results Structure
  property_count: 0
  slug: openapi-pagination-max-results-structure
- name: Openapi Pagination Token Structure
  property_count: 0
  slug: openapi-pagination-token-structure
- name: Openapi Per Object Status Structure
  property_count: 2
  slug: openapi-per-object-status-structure
- name: Openapi Per Object Sync Status Structure
  property_count: 0
  slug: openapi-per-object-sync-status-structure
- name: Openapi Policy String Structure
  property_count: 0
  slug: openapi-policy-string-structure
- name: Openapi Port Range Bound Structure
  property_count: 0
  slug: openapi-port-range-bound-structure
- name: Openapi Port Range Structure
  property_count: 2
  slug: openapi-port-range-structure
- name: Openapi Port Ranges Structure
  property_count: 0
  slug: openapi-port-ranges-structure
- name: Openapi Port Set Structure
  property_count: 1
  slug: openapi-port-set-structure
- name: Openapi Port Sets Structure
  property_count: 0
  slug: openapi-port-sets-structure
- name: Openapi Port Structure
  property_count: 0
  slug: openapi-port-structure
- name: Openapi Priority Structure
  property_count: 0
  slug: openapi-priority-structure
- name: Openapi Protocol Number Structure
  property_count: 0
  slug: openapi-protocol-number-structure
- name: Openapi Protocol Numbers Structure
  property_count: 0
  slug: openapi-protocol-numbers-structure
- name: Openapi Publish Metric Action Structure
  property_count: 1
  slug: openapi-publish-metric-action-structure
- name: Openapi Put Resource Policy Request Structure
  property_count: 2
  slug: openapi-put-resource-policy-request-structure
- name: Openapi Put Resource Policy Response Structure
  property_count: 0
  slug: openapi-put-resource-policy-response-structure
- name: Openapi Reference Sets Structure
  property_count: 1
  slug: openapi-reference-sets-structure
- name: Openapi Resource Arn Structure
  property_count: 0
  slug: openapi-resource-arn-structure
- name: Openapi Resource Id Structure
  property_count: 0
  slug: openapi-resource-id-structure
- name: Openapi Resource Managed Status Structure
  property_count: 0
  slug: openapi-resource-managed-status-structure
- name: Openapi Resource Managed Type Structure
  property_count: 0
  slug: openapi-resource-managed-type-structure
- name: Openapi Resource Name Structure
  property_count: 0
  slug: openapi-resource-name-structure
- name: Openapi Resource Not Found Exception Structure
  property_count: 0
  slug: openapi-resource-not-found-exception-structure
- name: Openapi Resource Owner Check Exception Structure
  property_count: 0
  slug: openapi-resource-owner-check-exception-structure
- name: Openapi Resource Status Structure
  property_count: 0
  slug: openapi-resource-status-structure
- name: Openapi Rule Capacity Structure
  property_count: 0
  slug: openapi-rule-capacity-structure
- name: Openapi Rule Definition Structure
  property_count: 2
  slug: openapi-rule-definition-structure
- name: Openapi Rule Group Metadata Structure
  property_count: 2
  slug: openapi-rule-group-metadata-structure
- name: Openapi Rule Group Response Structure
  property_count: 14
  slug: openapi-rule-group-response-structure
- name: Openapi Rule Group Structure
  property_count: 4
  slug: openapi-rule-group-structure
- name: Openapi Rule Group Type Structure
  property_count: 0
  slug: openapi-rule-group-type-structure
- name: Openapi Rule Groups Structure
  property_count: 0
  slug: openapi-rule-groups-structure
- name: Openapi Rule Option Structure
  property_count: 2
  slug: openapi-rule-option-structure
- name: Openapi Rule Options Structure
  property_count: 0
  slug: openapi-rule-options-structure
- name: Openapi Rule Order Structure
  property_count: 0
  slug: openapi-rule-order-structure
- name: Openapi Rule Targets Structure
  property_count: 0
  slug: openapi-rule-targets-structure
- name: Openapi Rule Variable Name Structure
  property_count: 0
  slug: openapi-rule-variable-name-structure
- name: Openapi Rule Variables Structure
  property_count: 2
  slug: openapi-rule-variables-structure
- name: Openapi Rules Source List Structure
  property_count: 3
  slug: openapi-rules-source-list-structure
- name: Openapi Rules Source Structure
  property_count: 4
  slug: openapi-rules-source-structure
- name: Openapi Rules String Structure
  property_count: 0
  slug: openapi-rules-string-structure
- name: Openapi Server Certificate Configuration Structure
  property_count: 2
  slug: openapi-server-certificate-configuration-structure
- name: Openapi Server Certificate Configurations Structure
  property_count: 0
  slug: openapi-server-certificate-configurations-structure
- name: Openapi Server Certificate Scope Structure
  property_count: 5
  slug: openapi-server-certificate-scope-structure
- name: Openapi Server Certificate Scopes Structure
  property_count: 0
  slug: openapi-server-certificate-scopes-structure
- name: Openapi Server Certificate Structure
  property_count: 1
  slug: openapi-server-certificate-structure
- name: Openapi Server Certificates Structure
  property_count: 0
  slug: openapi-server-certificates-structure
- name: Openapi Setting Structure
  property_count: 0
  slug: openapi-setting-structure
- name: Openapi Settings Structure
  property_count: 0
  slug: openapi-settings-structure
- name: Openapi Source Metadata Structure
  property_count: 2
  slug: openapi-source-metadata-structure
- name: Openapi Source Structure
  property_count: 0
  slug: openapi-source-structure
- name: Openapi Stateful Action Structure
  property_count: 0
  slug: openapi-stateful-action-structure
- name: Openapi Stateful Actions Structure
  property_count: 0
  slug: openapi-stateful-actions-structure
- name: Openapi Stateful Engine Options Structure
  property_count: 2
  slug: openapi-stateful-engine-options-structure
- name: Openapi Stateful Rule Direction Structure
  property_count: 0
  slug: openapi-stateful-rule-direction-structure
- name: Openapi Stateful Rule Group Override Structure
  property_count: 1
  slug: openapi-stateful-rule-group-override-structure
- name: Openapi Stateful Rule Group Reference Structure
  property_count: 3
  slug: openapi-stateful-rule-group-reference-structure
- name: Openapi Stateful Rule Group References Structure
  property_count: 0
  slug: openapi-stateful-rule-group-references-structure
- name: Openapi Stateful Rule Options Structure
  property_count: 1
  slug: openapi-stateful-rule-options-structure
- name: Openapi Stateful Rule Protocol Structure
  property_count: 0
  slug: openapi-stateful-rule-protocol-structure
- name: Openapi Stateful Rule Structure
  property_count: 3
  slug: openapi-stateful-rule-structure
- name: Openapi Stateful Rules Structure
  property_count: 0
  slug: openapi-stateful-rules-structure
- name: Openapi Stateless Actions Structure
  property_count: 0
  slug: openapi-stateless-actions-structure
- name: Openapi Stateless Rule Group Reference Structure
  property_count: 2
  slug: openapi-stateless-rule-group-reference-structure
- name: Openapi Stateless Rule Group References Structure
  property_count: 0
  slug: openapi-stateless-rule-group-references-structure
- name: Openapi Stateless Rule Structure
  property_count: 2
  slug: openapi-stateless-rule-structure
- name: Openapi Stateless Rules And Custom Actions Structure
  property_count: 2
  slug: openapi-stateless-rules-and-custom-actions-structure
- name: Openapi Stateless Rules Structure
  property_count: 0
  slug: openapi-stateless-rules-structure
- name: Openapi Status Message Structure
  property_count: 0
  slug: openapi-status-message-structure
- name: Openapi Status Reason Structure
  property_count: 0
  slug: openapi-status-reason-structure
- name: Openapi Stream Exception Policy Structure
  property_count: 0
  slug: openapi-stream-exception-policy-structure
- name: Openapi Subnet Mapping Structure
  property_count: 2
  slug: openapi-subnet-mapping-structure
- name: Openapi Subnet Mappings Structure
  property_count: 0
  slug: openapi-subnet-mappings-structure
- name: Openapi Sync State Config Structure
  property_count: 0
  slug: openapi-sync-state-config-structure
- name: Openapi Sync State Structure
  property_count: 2
  slug: openapi-sync-state-structure
- name: Openapi Sync States Structure
  property_count: 0
  slug: openapi-sync-states-structure
- name: Openapi Tag Key List Structure
  property_count: 0
  slug: openapi-tag-key-list-structure
- name: Openapi Tag Key Structure
  property_count: 0
  slug: openapi-tag-key-structure
- name: Openapi Tag List Structure
  property_count: 0
  slug: openapi-tag-list-structure
- name: Openapi Tag Resource Request Structure
  property_count: 2
  slug: openapi-tag-resource-request-structure
- name: Openapi Tag Resource Response Structure
  property_count: 0
  slug: openapi-tag-resource-response-structure
- name: Openapi Tag Structure
  property_count: 2
  slug: openapi-tag-structure
- name: Openapi Tag Value Structure
  property_count: 0
  slug: openapi-tag-value-structure
- name: Openapi Tags Pagination Max Results Structure
  property_count: 0
  slug: openapi-tags-pagination-max-results-structure
- name: Openapi Target Type Structure
  property_count: 0
  slug: openapi-target-type-structure
- name: Openapi Target Types Structure
  property_count: 0
  slug: openapi-target-types-structure
- name: Openapi Tcp Flag Field Structure
  property_count: 2
  slug: openapi-tcp-flag-field-structure
- name: Openapi Tcp Flag Structure
  property_count: 0
  slug: openapi-tcp-flag-structure
- name: Openapi Tcp Flags Structure
  property_count: 0
  slug: openapi-tcp-flags-structure
- name: Openapi Throttling Exception Structure
  property_count: 0
  slug: openapi-throttling-exception-structure
- name: Openapi Tls Certificate Data Structure
  property_count: 4
  slug: openapi-tls-certificate-data-structure
- name: Openapi Tls Inspection Configuration Metadata Structure
  property_count: 2
  slug: openapi-tls-inspection-configuration-metadata-structure
- name: Openapi Tls Inspection Configuration Response Structure
  property_count: 10
  slug: openapi-tls-inspection-configuration-response-structure
- name: Openapi Tls Inspection Configuration Structure
  property_count: 1
  slug: openapi-tls-inspection-configuration-structure
- name: Openapi Tls Inspection Configurations Structure
  property_count: 0
  slug: openapi-tls-inspection-configurations-structure
- name: Openapi Unsupported Operation Exception Structure
  property_count: 0
  slug: openapi-unsupported-operation-exception-structure
- name: Openapi Untag Resource Request Structure
  property_count: 2
  slug: openapi-untag-resource-request-structure
- name: Openapi Untag Resource Response Structure
  property_count: 0
  slug: openapi-untag-resource-response-structure
- name: Openapi Update Firewall Delete Protection Request Structure
  property_count: 4
  slug: openapi-update-firewall-delete-protection-request-structure
- name: Openapi Update Firewall Delete Protection Response Structure
  property_count: 4
  slug: openapi-update-firewall-delete-protection-response-structure
- name: Openapi Update Firewall Description Request Structure
  property_count: 4
  slug: openapi-update-firewall-description-request-structure
- name: Openapi Update Firewall Description Response Structure
  property_count: 4
  slug: openapi-update-firewall-description-response-structure
- name: Openapi Update Firewall Encryption Configuration Request Structure
  property_count: 4
  slug: openapi-update-firewall-encryption-configuration-request-structure
- name: Openapi Update Firewall Encryption Configuration Response Structure
  property_count: 4
  slug: openapi-update-firewall-encryption-configuration-response-structure
- name: Openapi Update Firewall Policy Change Protection Request Structure
  property_count: 4
  slug: openapi-update-firewall-policy-change-protection-request-structure
- name: Openapi Update Firewall Policy Change Protection Response Structure
  property_count: 4
  slug: openapi-update-firewall-policy-change-protection-response-structure
- name: Openapi Update Firewall Policy Request Structure
  property_count: 7
  slug: openapi-update-firewall-policy-request-structure
- name: Openapi Update Firewall Policy Response Structure
  property_count: 2
  slug: openapi-update-firewall-policy-response-structure
- name: Openapi Update Logging Configuration Request Structure
  property_count: 3
  slug: openapi-update-logging-configuration-request-structure
- name: Openapi Update Logging Configuration Response Structure
  property_count: 3
  slug: openapi-update-logging-configuration-response-structure
- name: Openapi Update Rule Group Request Structure
  property_count: 10
  slug: openapi-update-rule-group-request-structure
- name: Openapi Update Rule Group Response Structure
  property_count: 2
  slug: openapi-update-rule-group-response-structure
- name: Openapi Update Subnet Change Protection Request Structure
  property_count: 4
  slug: openapi-update-subnet-change-protection-request-structure
- name: Openapi Update Subnet Change Protection Response Structure
  property_count: 4
  slug: openapi-update-subnet-change-protection-response-structure
- name: Openapi Update Tls Inspection Configuration Request Structure
  property_count: 6
  slug: openapi-update-tls-inspection-configuration-request-structure
- name: Openapi Update Tls Inspection Configuration Response Structure
  property_count: 2
  slug: openapi-update-tls-inspection-configuration-response-structure
- name: Openapi Update Token Structure
  property_count: 0
  slug: openapi-update-token-structure
- name: Openapi Variable Definition List Structure
  property_count: 0
  slug: openapi-variable-definition-list-structure
- name: Openapi Variable Definition Structure
  property_count: 0
  slug: openapi-variable-definition-structure
- name: Openapi Vpc Id Structure
  property_count: 0
  slug: openapi-vpc-id-structure
- name: Openapi Vpc Ids Structure
  property_count: 0
  slug: openapi-vpc-ids-structure
jsonld:
- class_count: 120
  name: Amazon Network Firewall Context
  property_count: 156
  slug: amazon-network-firewall-context
- class_count: 170
  name: Amazon Network Firewall Openapi Context
  property_count: 147
  slug: amazon-network-firewall-openapi-context
layout: provider
modified: '2026-05-19'
name: Amazon Network Firewall
nav: Providers
network: true
overview: 'Amazon Network Firewall is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including AWS Network Firewall API, Network Firewall Network Firewall Transit Gateway Attachment API, Network Firewall Container Association API, and 7 more. Tagged areas include Amazon Web Services, Firewall, Intrusion Detection, Network Security, and VPC.


  The Amazon Network Firewall catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Network Firewall''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 54 more developer resources.'
plans:
- name: Amazon Network Firewall Plans Pricing
  plan_count: 6
  slug: amazon-network-firewall-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Amazon Network Firewall Rate Limits
  slug: amazon-network-firewall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Network Firewall — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-network-firewall-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Network Firewall API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: amazon-network-firewall-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Network Firewall API Rules
  rule_count: 26
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 15
  slug: amazon-network-firewall-spectral-rules
score:
  band: exemplar
  composite: 75.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.76
  coverage:
    artifact_dirs: 48
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 84.3
    developer_ergonomics: 75.0
    discoverability: 91.1
    operational_transparency: 35.7
  previous_composite: 75.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-network-firewall/amazon-network-firewall-2026-06-20T171749.png
security:
- kind: authentication
  name: Amazon Network Firewall Authentication
  slug: amazon-network-firewall-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Network Firewall Domain Security
  slug: amazon-network-firewall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Network Firewall Vulnerability Disclosure
  slug: amazon-network-firewall-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Network Firewall Trust Center
  slug: amazon-network-firewall-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: inspect-network-firewall
  slug: amazon-network-firewall-inspect-firewall
  url: https://artifacts.apis.io/amazon-network-firewall/skills/amazon-network-firewall-inspect-firewall.md
- name: update-network-firewall-rule-group
  slug: amazon-network-firewall-update-rule-group
  url: https://artifacts.apis.io/amazon-network-firewall/skills/amazon-network-firewall-update-rule-group.md
slug: amazon-network-firewall
tags:
- Amazon Web Services
- Firewall
- Intrusion Detection
- Network Security
- VPC
website: https://aws.amazon.com/network-firewall/
---
