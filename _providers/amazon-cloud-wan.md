---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: Amazon Cloud WAN Agentic Access
  operation_count: 97
  slug: amazon-cloud-wan-agentic-access
  summary_line: 97 operations · 58 acting
api_count: 18
apis:
- description: API for building and managing global wide area networks, connecting branch offices, data centers, and VPCs with centralized control, monitoring, and network policy automation.
  name: Amazon Cloud WAN API
  slug: amazon-cloud-wan-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Cloud WAN core networks
  name: Amazon Cloud WAN Core Networks API
  phrasing_intents:
  - id: CreateCoreNetwork
    intent: Create a core network
    question: How do I create a core network for my global network?
  - id: ListCoreNetworks
    intent: List core networks
    question: Which core networks do I have in Network Manager?
  - id: DeleteCoreNetwork
    intent: Delete a core network
    question: How do I delete a core network?
  - id: GetCoreNetwork
    intent: Get a core network's live policy
    question: What does the LIVE policy of a core network look like?
  - id: UpdateCoreNetwork
    intent: Update a core network's description
    question: Can I change the description of a core network?
  - id: DeleteCoreNetworkPrefixListAssociation
    intent: Remove a prefix list from a core network
    question: How do I disassociate a prefix list from a core network?
  phrasing_ops: 6
  slug: amazon-cloud-wan-core-networks-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Connect Peer Associations API from Amazon Cloud WAN — 2 operation(s) for cloud wan connect peer associations.
  name: Amazon Cloud WAN Cloud Wan Connect Peer Associations API
  phrasing_intents:
  - id: AssociateConnectPeer
    intent: Associate a Connect peer with a device
    question: How do I attach a core network Connect peer to a device?
  - id: GetConnectPeerAssociations
    intent: List core network Connect peer associations
    question: Which devices and links are my core network Connect peers associated with?
  - id: DisassociateConnectPeer
    intent: Disassociate a Connect peer from a device and link
    question: How do I stop a core network Connect peer from being associated with a device and link?
  phrasing_ops: 3
  slug: amazon-cloud-wan-connect-peer-associations-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Connect Peers API from Amazon Cloud WAN — 2 operation(s) for cloud wan connect peers.
  name: Amazon Cloud WAN Cloud Wan Connect Peers API
  phrasing_intents:
  - id: CreateConnectPeer
    intent: Create a core network Connect peer
    question: How do I connect an appliance to a core network over GRE?
  - id: ListConnectPeers
    intent: List core network Connect peers
    question: Which core network Connect peers are configured?
  - id: DeleteConnectPeer
    intent: Delete a core network Connect peer
    question: How do I remove a Connect peer from a core network?
  - id: GetConnectPeer
    intent: Get a core network Connect peer
    question: What address and BGP settings does a Connect peer have?
  phrasing_ops: 4
  slug: amazon-cloud-wan-connect-peers-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Connections API from Amazon Cloud WAN — 2 operation(s) for cloud wan connections.
  name: Amazon Cloud WAN Cloud Wan Connections API
  phrasing_intents:
  - id: CreateConnection
    intent: Create a connection between two devices
    question: How do I connect two devices in my global network?
  - id: GetConnections
    intent: List connections in a global network
    question: Which connections exist between devices in my global network?
  - id: DeleteConnection
    intent: Delete a connection in a global network
    question: How do I remove a site-to-site connection from a global network?
  - id: UpdateConnection
    intent: Update a connection's link
    question: How do I change which link a connection uses?
  phrasing_ops: 4
  slug: amazon-cloud-wan-connections-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Customer Gateway Associations API from Amazon Cloud WAN — 2 operation(s) for cloud wan customer gateway associations.
  name: Amazon Cloud WAN Cloud Wan Customer Gateway Associations API
  phrasing_intents:
  - id: AssociateCustomerGateway
    intent: Associate a customer gateway with a device
    question: How do I associate a customer gateway with a device in a global network?
  - id: GetCustomerGatewayAssociations
    intent: List customer gateway associations
    question: Which customer gateways are associated with devices and links in my global network?
  - id: DisassociateCustomerGateway
    intent: Disassociate a customer gateway from a device
    question: How do I detach a customer gateway from a device and its link?
  phrasing_ops: 3
  slug: amazon-cloud-wan-customer-gateway-associations-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Devices API from Amazon Cloud WAN — 2 operation(s) for cloud wan devices.
  name: Amazon Cloud WAN Cloud Wan Devices API
  phrasing_intents:
  - id: CreateDevice
    intent: Add a device to a global network
    question: How do I add a router or switch to a Network Manager global network?
  - id: GetDevices
    intent: List devices in a global network
    question: Which devices are in my AWS Network Manager global network?
  - id: DeleteDevice
    intent: Delete a device from a global network
    question: How do I remove a device from a global network?
  - id: UpdateDevice
    intent: Update a device's details
    question: Can I change a device's type or model after it's created?
  phrasing_ops: 4
  slug: amazon-cloud-wan-devices-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Direct Connect Gateway Attachments API from Amazon Cloud WAN — 2 operation(s) for cloud wan direct connect gateway attachments.
  name: Amazon Cloud WAN Cloud Wan Direct Connect Gateway Attachments API
  phrasing_intents:
  - id: CreateDirectConnectGatewayAttachment
    intent: Attach a Direct Connect gateway to a core network
    question: How do I attach a Direct Connect gateway to a core network?
  - id: GetDirectConnectGatewayAttachment
    intent: Get a Direct Connect gateway attachment
    question: What edge locations is a Direct Connect gateway attachment associated with?
  - id: UpdateDirectConnectGatewayAttachment
    intent: Update edge locations on a Direct Connect attachment
    question: Can I change which edge locations a Direct Connect gateway attachment connects to?
  phrasing_ops: 3
  slug: amazon-cloud-wan-direct-connect-gateway-attachments-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Global Networks API from Amazon Cloud WAN — 2 operation(s) for cloud wan global networks.
  name: Amazon Cloud WAN Cloud Wan Global Networks API
  phrasing_intents:
  - id: CreateGlobalNetwork
    intent: Create a global network
    question: How do I create a global network for my network manager?
  - id: DescribeGlobalNetworks
    intent: List global networks
    question: Which global networks exist in my AWS account?
  - id: DeleteGlobalNetwork
    intent: Delete a global network
    question: How do I delete a global network?
  - id: UpdateGlobalNetwork
    intent: Update a global network
    question: Can I change the description of an existing global network?
  phrasing_ops: 4
  slug: amazon-cloud-wan-global-networks-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Link Associations API from Amazon Cloud WAN — 1 operation(s) for cloud wan link associations.
  name: Amazon Cloud WAN Cloud Wan Link Associations API
  phrasing_intents:
  - id: AssociateLink
    intent: Associate a link with a device
    question: How do I attach a link to a device in a site?
  - id: DisassociateLink
    intent: Remove a link from a device
    question: How do I detach a link from a device?
  - id: GetLinkAssociations
    intent: List link associations for a device or link
    question: Which links are associated with a particular device in my global network?
  phrasing_ops: 3
  slug: amazon-cloud-wan-link-associations-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Links API from Amazon Cloud WAN — 2 operation(s) for cloud wan links.
  name: Amazon Cloud WAN Cloud Wan Links API
  phrasing_intents:
  - id: CreateLink
    intent: Create a link at a site
    question: How do I add a new link to a site in Network Manager?
  - id: GetLinks
    intent: List links in a global network
    question: Which links exist in my AWS Network Manager global network?
  - id: DeleteLink
    intent: Delete a link from a global network
    question: How do I remove a link from a global network?
  - id: UpdateLink
    intent: Update an existing link
    question: Can I change the bandwidth of an existing link?
  phrasing_ops: 4
  slug: amazon-cloud-wan-links-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Operations API from Amazon Cloud WAN — 38 operation(s) for cloud wan operations.
  name: Amazon Cloud WAN Cloud Wan Operations API
  phrasing_intents:
  - id: AcceptAttachment
    intent: Accept a pending core network attachment
    question: How do I accept a pending attachment request on a core network?
  - id: CreateConnectAttachment
    intent: Create a GRE-based Connect attachment
    question: How do I connect an appliance to a core network over GRE?
  - id: GetConnectAttachment
    intent: Get a core network Connect attachment
    question: What state is a Connect attachment in?
  - id: CreateCoreNetworkPrefixListAssociation
    intent: Associate a prefix list with a core network
    question: How do I route core network traffic to a prefix list?
  - id: ListCoreNetworkPrefixListAssociations
    intent: List prefix list associations on a core network
    question: Which prefix lists are associated with my core network?
  - id: CreateSiteToSiteVpnAttachment
    intent: Create a site-to-site VPN attachment
    question: How do I attach a site-to-site VPN connection to a core network?
  - id: GetSiteToSiteVpnAttachment
    intent: Get a site-to-site VPN attachment
    question: What is the status of a site-to-site VPN attachment?
  - id: CreateTransitGatewayPeering
    intent: Create a transit gateway peering connection
    question: How do I peer a transit gateway with a core network?
  phrasing_ops: 40
  slug: amazon-cloud-wan-operations-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Resource Policy API from Amazon Cloud WAN — 1 operation(s) for cloud wan resource policy.
  name: Amazon Cloud WAN Cloud Wan Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a resource policy
    question: How do I revoke access granted by a resource policy?
  - id: GetResourcePolicy
    intent: Get a resource policy
    question: What principals does a resource policy grant access to?
  - id: PutResourcePolicy
    intent: Create or update a resource policy
    question: How do I share a Cloud WAN site with another account using a resource policy?
  phrasing_ops: 3
  slug: amazon-cloud-wan-resource-policy-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Sites API from Amazon Cloud WAN — 2 operation(s) for cloud wan sites.
  name: Amazon Cloud WAN Cloud Wan Sites API
  phrasing_intents:
  - id: CreateSite
    intent: Create a site in a global network
    question: How do I add a new site to a global network?
  - id: GetSites
    intent: List sites in a global network
    question: Which sites exist in my global network?
  - id: DeleteSite
    intent: Delete a site from a global network
    question: How do I remove a site from a global network?
  - id: UpdateSite
    intent: Update a site's description or location
    question: How do I change the description of an existing site?
  phrasing_ops: 4
  slug: amazon-cloud-wan-sites-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Tags API from Amazon Cloud WAN — 1 operation(s) for cloud wan tags.
  name: Amazon Cloud WAN Cloud Wan Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Network Manager resource
    question: Which tags are applied to my Network Manager site or link?
  - id: TagResource
    intent: Tag a Network Manager resource
    question: How do I tag a Cloud WAN site with a department tag?
  - id: UntagResource
    intent: Remove tags from a Network Manager resource
    question: How do I remove a tag key from a Cloud WAN site?
  phrasing_ops: 3
  slug: amazon-cloud-wan-tags-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Transit Gateway Connect Peer Associations API from Amazon Cloud WAN — 2 operation(s) for cloud wan transit gateway connect peer associations.
  name: Amazon Cloud WAN Cloud Wan Transit Gateway Connect Peer Associations API
  phrasing_intents:
  - id: AssociateTransitGatewayConnectPeer
    intent: Associate a Connect peer with a device
    question: How do I attach a transit gateway Connect peer to a device in Network Manager?
  - id: GetTransitGatewayConnectPeerAssociations
    intent: List transit gateway Connect peer associations
    question: Which transit gateway Connect peers are associated with my devices in a global network?
  - id: DisassociateTransitGatewayConnectPeer
    intent: Disassociate a Connect peer from a device
    question: How do I detach a transit gateway Connect peer from its device?
  phrasing_ops: 3
  slug: amazon-cloud-wan-transit-gateway-connect-peer-associations-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Transit Gateway Registrations API from Amazon Cloud WAN — 2 operation(s) for cloud wan transit gateway registrations.
  name: Amazon Cloud WAN Cloud Wan Transit Gateway Registrations API
  phrasing_intents:
  - id: DeregisterTransitGateway
    intent: Deregister a transit gateway from a global network
    question: How do I stop tracking a transit gateway in Network Manager?
  - id: GetTransitGatewayRegistrations
    intent: List transit gateway registrations in a global network
    question: Which transit gateways are registered in my global network?
  - id: RegisterTransitGateway
    intent: Register a transit gateway in a global network
    question: How do I add a transit gateway to a global network?
  phrasing_ops: 3
  slug: amazon-cloud-wan-transit-gateway-registrations-api
- baseURL: https://networkmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloud Wan Vpc Attachments API from Amazon Cloud WAN — 2 operation(s) for cloud wan vpc attachments.
  name: Amazon Cloud WAN Cloud Wan Vpc Attachments API
  phrasing_intents:
  - id: CreateVpcAttachment
    intent: Attach a VPC to a core network
    question: How do I connect a VPC to a core network through an edge location?
  - id: GetVpcAttachment
    intent: Get a VPC attachment
    question: What subnets and routing policy does a VPC attachment use?
  - id: UpdateVpcAttachment
    intent: Update a VPC attachment
    question: Can I add more subnets to an existing VPC attachment?
  phrasing_ops: 3
  slug: amazon-cloud-wan-vpc-attachments-api
artifact_total: 163
collections:
- collection_type: open
  name: Amazon Cloud WAN Core Networks API
  slug: open-amazon-cloud-wan-core-networks-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-cloud-wan/finops/amazon-cloud-wan-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-cloud-wan-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-cloud-wan/rate-limits/amazon-cloud-wan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-cloud-wan-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-wan/rules/amazon-cloud-wan-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloud-wan-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-wan/rules/amazon-cloud-wan-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloud-wan-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-wan/rules/amazon-cloud-wan-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloud-wan-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-wan/json-ld/amazon-cloud-wan-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-cloud-wan-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-cloud-wan/vocabulary/amazon-cloud-wan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloud-wan-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-wan/data-model/amazon-cloud-wan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-cloud-wan-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloud-wan/cli/amazon-cloud-wan-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-cloud-wan-cli.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/general/latest/gr/aws-sdk-lifecycle.html
- group: other
  href: https://artifacts.apis.io/amazon-cloud-wan/hosts/amazon-cloud-wan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-cloud-wan-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloud-wan/vendors/amazon-cloud-wan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-cloud-wan-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloud-wan/packages/amazon-cloud-wan-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-cloud-wan-packages.yml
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
  url: https://docs.aws.amazon.com/network-manager/latest/cloudwan/cloudwan-getting-started.html
- group: commercial
  href: https://artifacts.apis.io/amazon-cloud-wan/plans/amazon-cloud-wan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-cloud-wan-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-cloud-wan/overview
- group: agent
  href: https://artifacts.apis.io/amazon-cloud-wan/agentic-access/amazon-cloud-wan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-cloud-wan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-wan/security/amazon-cloud-wan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-cloud-wan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-wan/security/amazon-cloud-wan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-cloud-wan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-wan/security/amazon-cloud-wan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-cloud-wan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-wan/authentication/amazon-cloud-wan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-cloud-wan-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cloud-wan/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/network-manager/latest/cloudwan/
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
  url: https://aws.amazon.com/blogs/networking-and-content-delivery/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/networkmanager/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-cloud-wan
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-cloud-wan/rules/amazon-cloud-wan-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-cloud-wan-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloud-wan/vocabulary/amazon-cloud-wan-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloud-wan-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/amazon-cloud-wan/packages/amazon-cloud-wan-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-cloud-wan-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloud-wan/well-known/amazon-cloud-wan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-cloud-wan-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloud-wan/well-known/amazon-cloud-wan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-cloud-wan-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-cloud-wan/llms/amazon-cloud-wan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-cloud-wan-llms.txt
- group: commercial
  href: https://artifacts.apis.io/amazon-cloud-wan/terms/amazon-cloud-wan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-cloud-wan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloud-wan/privacy/amazon-cloud-wan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-cloud-wan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloud-wan/compliance/amazon-cloud-wan-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-cloud-wan-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloud-wan/eligibility/amazon-cloud-wan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-cloud-wan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-cloud-wan/ai-preferences/amazon-cloud-wan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-cloud-wan-ai-preferences.yml
created: '2026-03-16'
description: Amazon Cloud WAN is a managed wide area networking service that simplifies building, managing, and monitoring global WANs by connecting branch offices, data centers, and Amazon VPCs through a central dashboard with network policy automation and unified monitoring.
examples:
- key_count: 6
  name: Cloud Wan Core Network Example
  slug: cloud-wan-core-network-example
- key_count: 3
  name: Cloud Wan Create Core Network Request Example
  slug: cloud-wan-create-core-network-request-example
- key_count: 1
  name: Cloud Wan Create Core Network Response Example
  slug: cloud-wan-create-core-network-response-example
- key_count: 1
  name: Cloud Wan Delete Core Network Response Example
  slug: cloud-wan-delete-core-network-response-example
- key_count: 1
  name: Cloud Wan Get Core Network Response Example
  slug: cloud-wan-get-core-network-response-example
- key_count: 2
  name: Cloud Wan List Core Networks Response Example
  slug: cloud-wan-list-core-networks-response-example
features:
- description: Build and manage global wide area networks through a single centralized dashboard.
  name: Centralized WAN Management
- description: Automate management and security tasks across your entire WAN infrastructure.
  name: Network Policy Automation
- description: Monitor on-premises and AWS network health and performance from one view.
  name: Unified Monitoring
- description: Isolate sensitive traffic from standard data flows with segmentation policies.
  name: Network Segmentation
- description: Connect branch offices, data centers, and VPCs with minimal configuration globally.
  name: Global Connectivity
finops:
- has_sources: true
  method: derived
  name: Amazon Cloud WAN Finops
  primary_unit: attachment per hour
  service_category: ''
  slug: amazon-cloud-wan-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-cloud-wan.png
integrations:
- description: Connect VPCs and on-premises networks through Transit Gateway attachments.
  name: AWS Transit Gateway
- description: Dedicated network connections from on-premises to AWS.
  name: AWS Direct Connect
- description: Connect VPCs across regions into the global WAN.
  name: Amazon VPC
- description: Control access to Cloud WAN resources with IAM policies.
  name: AWS IAM
json_schemas:
- name: AssociateConnectPeerRequest
  property_count: 4
  slug: amazon-cloud-wan-associate-connect-peer-request
- name: AssociateConnectPeerResponse
  property_count: 1
  slug: amazon-cloud-wan-associate-connect-peer-response
- name: AssociateCustomerGatewayRequest
  property_count: 4
  slug: amazon-cloud-wan-associate-customer-gateway-request
- name: AssociateCustomerGatewayResponse
  property_count: 1
  slug: amazon-cloud-wan-associate-customer-gateway-response
- name: AssociateLinkRequest
  property_count: 3
  slug: amazon-cloud-wan-associate-link-request
- name: AssociateLinkResponse
  property_count: 1
  slug: amazon-cloud-wan-associate-link-response
- name: AssociateTransitGatewayConnectPeerRequest
  property_count: 4
  slug: amazon-cloud-wan-associate-transit-gateway-connect-peer-request
- name: AssociateTransitGatewayConnectPeerResponse
  property_count: 1
  slug: amazon-cloud-wan-associate-transit-gateway-connect-peer-response
- name: CreateConnectAttachmentRequest
  property_count: 9
  slug: amazon-cloud-wan-create-connect-attachment-request
- name: CreateConnectPeerRequest
  property_count: 8
  slug: amazon-cloud-wan-create-connect-peer-request
- name: CreateConnectPeerResponse
  property_count: 1
  slug: amazon-cloud-wan-create-connect-peer-response
- name: CreateConnectionRequest
  property_count: 7
  slug: amazon-cloud-wan-create-connection-request
- name: CreateConnectionResponse
  property_count: 1
  slug: amazon-cloud-wan-create-connection-response
- name: CreateCoreNetworkRequest
  property_count: 5
  slug: amazon-cloud-wan-create-core-network-request
- name: CreateDeviceRequest
  property_count: 10
  slug: amazon-cloud-wan-create-device-request
- name: CreateDeviceResponse
  property_count: 1
  slug: amazon-cloud-wan-create-device-response
- name: CreateDirectConnectGatewayAttachmentRequest
  property_count: 9
  slug: amazon-cloud-wan-create-direct-connect-gateway-attachment-request
- name: CreateDirectConnectGatewayAttachmentResponse
  property_count: 1
  slug: amazon-cloud-wan-create-direct-connect-gateway-attachment-response
- name: CreateGlobalNetworkRequest
  property_count: 2
  slug: amazon-cloud-wan-create-global-network-request
- name: CreateGlobalNetworkResponse
  property_count: 1
  slug: amazon-cloud-wan-create-global-network-response
- name: CreateLinkRequest
  property_count: 7
  slug: amazon-cloud-wan-create-link-request
- name: CreateLinkResponse
  property_count: 1
  slug: amazon-cloud-wan-create-link-response
- name: CreateSiteRequest
  property_count: 4
  slug: amazon-cloud-wan-create-site-request
- name: CreateSiteResponse
  property_count: 1
  slug: amazon-cloud-wan-create-site-response
- name: CreateSiteToSiteVpnAttachmentRequest
  property_count: 8
  slug: amazon-cloud-wan-create-site-to-site-vpn-attachment-request
- name: CreateVpcAttachmentRequest
  property_count: 9
  slug: amazon-cloud-wan-create-vpc-attachment-request
- name: CreateVpcAttachmentResponse
  property_count: 1
  slug: amazon-cloud-wan-create-vpc-attachment-response
- name: DeleteConnectPeerRequest
  property_count: 1
  slug: amazon-cloud-wan-delete-connect-peer-request
- name: DeleteConnectionRequest
  property_count: 2
  slug: amazon-cloud-wan-delete-connection-request
- name: DeleteCoreNetworkPrefixListAssociationRequest
  property_count: 2
  slug: amazon-cloud-wan-delete-core-network-prefix-list-association-request
- name: DeleteCoreNetworkPrefixListAssociationResponse
  property_count: 2
  slug: amazon-cloud-wan-delete-core-network-prefix-list-association-response
- name: DeleteDeviceRequest
  property_count: 2
  slug: amazon-cloud-wan-delete-device-request
- name: DeleteGlobalNetworkRequest
  property_count: 1
  slug: amazon-cloud-wan-delete-global-network-request
- name: DeleteLinkRequest
  property_count: 2
  slug: amazon-cloud-wan-delete-link-request
- name: DeleteResourcePolicyRequest
  property_count: 1
  slug: amazon-cloud-wan-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 0
  slug: amazon-cloud-wan-delete-resource-policy-response
- name: DeleteSiteRequest
  property_count: 2
  slug: amazon-cloud-wan-delete-site-request
- name: DeregisterTransitGatewayRequest
  property_count: 2
  slug: amazon-cloud-wan-deregister-transit-gateway-request
- name: DeregisterTransitGatewayResponse
  property_count: 1
  slug: amazon-cloud-wan-deregister-transit-gateway-response
- name: DescribeGlobalNetworksRequest
  property_count: 3
  slug: amazon-cloud-wan-describe-global-networks-request
- name: DescribeGlobalNetworksResponse
  property_count: 2
  slug: amazon-cloud-wan-describe-global-networks-response
- name: DisassociateConnectPeerRequest
  property_count: 2
  slug: amazon-cloud-wan-disassociate-connect-peer-request
- name: DisassociateConnectPeerResponse
  property_count: 1
  slug: amazon-cloud-wan-disassociate-connect-peer-response
- name: DisassociateCustomerGatewayRequest
  property_count: 2
  slug: amazon-cloud-wan-disassociate-customer-gateway-request
- name: DisassociateCustomerGatewayResponse
  property_count: 1
  slug: amazon-cloud-wan-disassociate-customer-gateway-response
- name: DisassociateLinkRequest
  property_count: 3
  slug: amazon-cloud-wan-disassociate-link-request
- name: DisassociateLinkResponse
  property_count: 1
  slug: amazon-cloud-wan-disassociate-link-response
- name: DisassociateTransitGatewayConnectPeerRequest
  property_count: 2
  slug: amazon-cloud-wan-disassociate-transit-gateway-connect-peer-request
- name: DisassociateTransitGatewayConnectPeerResponse
  property_count: 1
  slug: amazon-cloud-wan-disassociate-transit-gateway-connect-peer-response
- name: GetConnectPeerAssociationsRequest
  property_count: 4
  slug: amazon-cloud-wan-get-connect-peer-associations-request
- name: GetConnectPeerAssociationsResponse
  property_count: 2
  slug: amazon-cloud-wan-get-connect-peer-associations-response
- name: GetConnectPeerRequest
  property_count: 1
  slug: amazon-cloud-wan-get-connect-peer-request
- name: GetConnectionsRequest
  property_count: 5
  slug: amazon-cloud-wan-get-connections-request
- name: GetConnectionsResponse
  property_count: 2
  slug: amazon-cloud-wan-get-connections-response
- name: GetCustomerGatewayAssociationsRequest
  property_count: 4
  slug: amazon-cloud-wan-get-customer-gateway-associations-request
- name: GetCustomerGatewayAssociationsResponse
  property_count: 2
  slug: amazon-cloud-wan-get-customer-gateway-associations-response
- name: GetDevicesRequest
  property_count: 5
  slug: amazon-cloud-wan-get-devices-request
- name: GetDevicesResponse
  property_count: 2
  slug: amazon-cloud-wan-get-devices-response
- name: GetDirectConnectGatewayAttachmentRequest
  property_count: 1
  slug: amazon-cloud-wan-get-direct-connect-gateway-attachment-request
- name: GetDirectConnectGatewayAttachmentResponse
  property_count: 1
  slug: amazon-cloud-wan-get-direct-connect-gateway-attachment-response
- name: GetLinkAssociationsRequest
  property_count: 5
  slug: amazon-cloud-wan-get-link-associations-request
- name: GetLinkAssociationsResponse
  property_count: 2
  slug: amazon-cloud-wan-get-link-associations-response
- name: GetLinksRequest
  property_count: 7
  slug: amazon-cloud-wan-get-links-request
- name: GetLinksResponse
  property_count: 2
  slug: amazon-cloud-wan-get-links-response
- name: GetNetworkRoutesRequest
  property_count: 12
  slug: amazon-cloud-wan-get-network-routes-request
- name: GetResourcePolicyRequest
  property_count: 1
  slug: amazon-cloud-wan-get-resource-policy-request
- name: GetResourcePolicyResponse
  property_count: 1
  slug: amazon-cloud-wan-get-resource-policy-response
- name: GetSitesRequest
  property_count: 4
  slug: amazon-cloud-wan-get-sites-request
- name: GetSitesResponse
  property_count: 2
  slug: amazon-cloud-wan-get-sites-response
- name: GetTransitGatewayConnectPeerAssociationsRequest
  property_count: 4
  slug: amazon-cloud-wan-get-transit-gateway-connect-peer-associations-request
- name: GetTransitGatewayConnectPeerAssociationsResponse
  property_count: 2
  slug: amazon-cloud-wan-get-transit-gateway-connect-peer-associations-response
- name: GetTransitGatewayRegistrationsRequest
  property_count: 4
  slug: amazon-cloud-wan-get-transit-gateway-registrations-request
- name: GetTransitGatewayRegistrationsResponse
  property_count: 2
  slug: amazon-cloud-wan-get-transit-gateway-registrations-response
- name: GetVpcAttachmentRequest
  property_count: 1
  slug: amazon-cloud-wan-get-vpc-attachment-request
- name: GetVpcAttachmentResponse
  property_count: 1
  slug: amazon-cloud-wan-get-vpc-attachment-response
- name: ListAttachmentNatConfigurationsRequest
  property_count: 5
  slug: amazon-cloud-wan-list-attachment-nat-configurations-request
- name: ListConnectPeersRequest
  property_count: 4
  slug: amazon-cloud-wan-list-connect-peers-request
- name: ListConnectPeersResponse
  property_count: 2
  slug: amazon-cloud-wan-list-connect-peers-response
- name: ListCoreNetworkRoutingInformationRequest
  property_count: 14
  slug: amazon-cloud-wan-list-core-network-routing-information-request
- name: ListCoreNetworksRequest
  property_count: 2
  slug: amazon-cloud-wan-list-core-networks-request
- name: ListCoreNetworksResponse
  property_count: 2
  slug: amazon-cloud-wan-list-core-networks-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-cloud-wan-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-cloud-wan-list-tags-for-resource-response
- name: PutResourcePolicyRequest
  property_count: 2
  slug: amazon-cloud-wan-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 0
  slug: amazon-cloud-wan-put-resource-policy-response
- name: RegisterTransitGatewayRequest
  property_count: 2
  slug: amazon-cloud-wan-register-transit-gateway-request
- name: RegisterTransitGatewayResponse
  property_count: 1
  slug: amazon-cloud-wan-register-transit-gateway-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-cloud-wan-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-cloud-wan-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-cloud-wan-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-cloud-wan-untag-resource-response
- name: UpdateAttachmentNatConfigurationRequest
  property_count: 5
  slug: amazon-cloud-wan-update-attachment-nat-configuration-request
- name: UpdateConnectionRequest
  property_count: 5
  slug: amazon-cloud-wan-update-connection-request
- name: UpdateCoreNetworkRequest
  property_count: 2
  slug: amazon-cloud-wan-update-core-network-request
- name: UpdateDeviceRequest
  property_count: 10
  slug: amazon-cloud-wan-update-device-request
- name: UpdateDirectConnectGatewayAttachmentRequest
  property_count: 2
  slug: amazon-cloud-wan-update-direct-connect-gateway-attachment-request
- name: UpdateDirectConnectGatewayAttachmentResponse
  property_count: 1
  slug: amazon-cloud-wan-update-direct-connect-gateway-attachment-response
- name: UpdateGlobalNetworkRequest
  property_count: 2
  slug: amazon-cloud-wan-update-global-network-request
- name: UpdateLinkRequest
  property_count: 6
  slug: amazon-cloud-wan-update-link-request
- name: UpdateSiteRequest
  property_count: 4
  slug: amazon-cloud-wan-update-site-request
- name: UpdateVpcAttachmentRequest
  property_count: 4
  slug: amazon-cloud-wan-update-vpc-attachment-request
- name: UpdateVpcAttachmentResponse
  property_count: 1
  slug: amazon-cloud-wan-update-vpc-attachment-response
- name: CoreNetwork
  property_count: 6
  slug: cloud-wan-core-network
- name: CreateCoreNetworkRequest
  property_count: 3
  slug: cloud-wan-create-core-network-request
- name: CreateCoreNetworkResponse
  property_count: 1
  slug: cloud-wan-create-core-network-response
- name: DeleteCoreNetworkResponse
  property_count: 1
  slug: cloud-wan-delete-core-network-response
- name: GetCoreNetworkResponse
  property_count: 1
  slug: cloud-wan-get-core-network-response
- name: ListCoreNetworksResponse
  property_count: 2
  slug: cloud-wan-list-core-networks-response
json_structures:
- name: Cloud Wan Core Network Structure
  property_count: 6
  slug: cloud-wan-core-network-structure
- name: Cloud Wan Create Core Network Request Structure
  property_count: 3
  slug: cloud-wan-create-core-network-request-structure
- name: Cloud Wan Create Core Network Response Structure
  property_count: 1
  slug: cloud-wan-create-core-network-response-structure
- name: Cloud Wan Delete Core Network Response Structure
  property_count: 1
  slug: cloud-wan-delete-core-network-response-structure
- name: Cloud Wan Get Core Network Response Structure
  property_count: 1
  slug: cloud-wan-get-core-network-response-structure
- name: Cloud Wan List Core Networks Response Structure
  property_count: 2
  slug: cloud-wan-list-core-networks-response-structure
jsonld:
- class_count: 7
  name: Amazon Cloud Wan Context
  property_count: 9
  slug: amazon-cloud-wan-context
layout: provider
modified: '2026-06-20'
name: Amazon Cloud WAN
nav: Providers
network: true
overview: 'Amazon Cloud WAN is listed with 18 APIs on the [APIs.io](https://apis.io/) network, including Core Networks API, Cloud Wan Connect Peer Associations API, Cloud Wan Connect Peers API, and 15 more. Tagged areas include Amazon Web Services, Cloud WAN, Networking, Wide Area Network, and SD-WAN.


  The Amazon Cloud WAN catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Cloud WAN''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 42 more developer resources.'
plans:
- name: Amazon Cloud WAN Plans Pricing
  plan_count: 5
  slug: amazon-cloud-wan-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 35
  name: Amazon Cloud WAN Rate Limits
  slug: amazon-cloud-wan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Cloud WAN — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-cloud-wan-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon Cloud WAN API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 4
  slug: amazon-cloud-wan-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Cloud WAN API Rules
  rule_count: 23
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 10
  slug: amazon-cloud-wan-spectral-rules
score:
  band: exemplar
  composite: 78.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 76.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.45
  coverage:
    artifact_dirs: 43
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 81.0
    developer_ergonomics: 80.2
    discoverability: 80.4
    operational_transparency: 64.3
  previous_composite: 78.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-cloud-wan/amazon-cloud-wan-2026-07-25T195941.png
security:
- kind: authentication
  name: Amazon Cloud WAN Authentication
  slug: amazon-cloud-wan-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Cloud WAN Domain Security
  slug: amazon-cloud-wan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Cloud WAN Vulnerability Disclosure
  slug: amazon-cloud-wan-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Cloud WAN Trust Center
  slug: amazon-cloud-wan-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-cloud-wan
tags:
- Amazon Web Services
- Cloud WAN
- Networking
- Wide Area Network
- SD-WAN
use_cases:
- description: Build globally distributed corporate WANs using AWS infrastructure.
  name: Global Enterprise WAN
- description: Extend on-premises corporate WANs into AWS cloud environments seamlessly.
  name: Hybrid Network Extension
- description: Centralize network configuration, monitoring, and automation across all locations.
  name: Network Centralization
website: https://aws.amazon.com/cloud-wan/
---
