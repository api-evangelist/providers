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
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Amazon VPC Lattice Agentic Access
  operation_count: 73
  slug: amazon-vpc-lattice-agentic-access
  summary_line: 73 operations · 43 acting
api_count: 73
apis:
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The BatchUpdateRule API from Amazon VPC Lattice — 1 operation(s) for batchupdaterule.
  name: Amazon VPC Lattice BatchUpdateRule API
  phrasing_intents:
  - id: BatchUpdateRule
    intent: Update listener rules in a batch
    question: How do I change the priority of several listener rules at once?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-batchupdaterule-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateAccessLogSubscription API from Amazon VPC Lattice — 1 operation(s) for createaccesslogsubscription.
  name: Amazon VPC Lattice CreateAccessLogSubscription API
  phrasing_intents:
  - id: CreateAccessLogSubscription
    intent: Send VPC Lattice access logs to a destination
    question: How do I send VPC Lattice access logs to CloudWatch, S3 or Kinesis?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createaccesslogsubscription-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateListener API from Amazon VPC Lattice — 1 operation(s) for createlistener.
  name: Amazon VPC Lattice CreateListener API
  phrasing_intents:
  - id: CreateListener
    intent: Create a listener on a VPC Lattice service
    question: How do I add a listener so my VPC Lattice service accepts traffic?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createlistener-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateResourceConfiguration API from Amazon VPC Lattice — 1 operation(s) for createresourceconfiguration.
  name: Amazon VPC Lattice CreateResourceConfiguration API
  phrasing_intents:
  - id: CreateResourceConfiguration
    intent: Create a VPC Lattice resource configuration
    question: How do I define a single resource or group of resources in VPC Lattice?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createresourceconfiguration-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateResourceGateway API from Amazon VPC Lattice — 1 operation(s) for createresourcegateway.
  name: Amazon VPC Lattice CreateResourceGateway API
  phrasing_intents:
  - id: CreateResourceGateway
    intent: Create a VPC Lattice resource gateway
    question: How do I create a gateway so my application can be reached across Availability Zones?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createresourcegateway-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateRule API from Amazon VPC Lattice — 1 operation(s) for createrule.
  name: Amazon VPC Lattice CreateRule API
  phrasing_intents:
  - id: CreateRule
    intent: Create a listener rule
    question: How do I add a new rule to a VPC Lattice listener?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createrule-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateService API from Amazon VPC Lattice — 1 operation(s) for createservice.
  name: Amazon VPC Lattice CreateService API
  phrasing_intents:
  - id: CreateService
    intent: Create a VPC Lattice service
    question: How do I create a service to expose my application in VPC Lattice?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createservice-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateServiceNetwork API from Amazon VPC Lattice — 1 operation(s) for createservicenetwork.
  name: Amazon VPC Lattice CreateServiceNetwork API
  phrasing_intents:
  - id: CreateServiceNetwork
    intent: Create a service network
    question: How do I create a logical boundary for a collection of services?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createservicenetwork-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateServiceNetworkResourceAssociation API from Amazon VPC Lattice — 1 operation(s) for createservicenetworkresourceassociation.
  name: Amazon VPC Lattice CreateServiceNetworkResourceAssociation API
  phrasing_intents:
  - id: CreateServiceNetworkResourceAssociation
    intent: Associate a resource with a service network
    question: How do I allow a service network to route traffic to my resource configuration?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createservicenetworkresourceassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateServiceNetworkServiceAssociation API from Amazon VPC Lattice — 1 operation(s) for createservicenetworkserviceassociation.
  name: Amazon VPC Lattice CreateServiceNetworkServiceAssociation API
  phrasing_intents:
  - id: CreateServiceNetworkServiceAssociation
    intent: Associate a service with a service network
    question: How do I connect a service to a service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createservicenetworkserviceassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateServiceNetworkVpcAssociation API from Amazon VPC Lattice — 1 operation(s) for createservicenetworkvpcassociation.
  name: Amazon VPC Lattice CreateServiceNetworkVpcAssociation API
  phrasing_intents:
  - id: CreateServiceNetworkVpcAssociation
    intent: Associate a VPC with a service network
    question: How do I let my VPC resources talk to services in a service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createservicenetworkvpcassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The CreateTargetGroup API from Amazon VPC Lattice — 1 operation(s) for createtargetgroup.
  name: Amazon VPC Lattice CreateTargetGroup API
  phrasing_intents:
  - id: CreateTargetGroup
    intent: Create a target group
    question: How do I create a target group for my VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-createtargetgroup-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteAccessLogSubscription API from Amazon VPC Lattice — 1 operation(s) for deleteaccesslogsubscription.
  name: Amazon VPC Lattice DeleteAccessLogSubscription API
  phrasing_intents:
  - id: DeleteAccessLogSubscription
    intent: Delete an access log subscription
    question: How do I stop VPC Lattice from sending access logs to my destination?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteaccesslogsubscription-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteAuthPolicy API from Amazon VPC Lattice — 1 operation(s) for deleteauthpolicy.
  name: Amazon VPC Lattice DeleteAuthPolicy API
  phrasing_intents:
  - id: DeleteAuthPolicy
    intent: Delete an auth policy from a resource
    question: How do I remove an auth policy from a VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteauthpolicy-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteDomainVerification API from Amazon VPC Lattice — 1 operation(s) for deletedomainverification.
  name: Amazon VPC Lattice DeleteDomainVerification API
  phrasing_intents:
  - id: DeleteDomainVerification
    intent: Delete a domain verification
    question: How do I remove a domain verification from VPC Lattice?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deletedomainverification-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteListener API from Amazon VPC Lattice — 1 operation(s) for deletelistener.
  name: Amazon VPC Lattice DeleteListener API
  phrasing_intents:
  - id: DeleteListener
    intent: Delete a listener from a service
    question: How do I remove a listener from a VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deletelistener-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteResourceConfiguration API from Amazon VPC Lattice — 1 operation(s) for deleteresourceconfiguration.
  name: Amazon VPC Lattice DeleteResourceConfiguration API
  phrasing_intents:
  - id: DeleteResourceConfiguration
    intent: Delete a VPC Lattice resource configuration
    question: How do I remove a VPC Lattice resource configuration?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteresourceconfiguration-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteResourceEndpointAssociation API from Amazon VPC Lattice — 1 operation(s) for deleteresourceendpointassociation.
  name: Amazon VPC Lattice DeleteResourceEndpointAssociation API
  phrasing_intents:
  - id: DeleteResourceEndpointAssociation
    intent: Disassociate a resource from a VPC endpoint
    question: How do I disconnect a resource from its VPC Lattice endpoint?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteresourceendpointassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteResourceGateway API from Amazon VPC Lattice — 1 operation(s) for deleteresourcegateway.
  name: Amazon VPC Lattice DeleteResourceGateway API
  phrasing_intents:
  - id: DeleteResourceGateway
    intent: Delete a VPC Lattice resource gateway
    question: How do I delete a VPC Lattice resource gateway?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteresourcegateway-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteResourcePolicy API from Amazon VPC Lattice — 1 operation(s) for deleteresourcepolicy.
  name: Amazon VPC Lattice DeleteResourcePolicy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a resource policy
    question: How do I remove a resource policy from a VPC Lattice resource?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteresourcepolicy-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteRule API from Amazon VPC Lattice — 1 operation(s) for deleterule.
  name: Amazon VPC Lattice DeleteRule API
  phrasing_intents:
  - id: DeleteRule
    intent: Delete a listener rule
    question: How do I remove an additional rule from a VPC Lattice listener?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleterule-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteServiceNetwork API from Amazon VPC Lattice — 1 operation(s) for deleteservicenetwork.
  name: Amazon VPC Lattice DeleteServiceNetwork API
  phrasing_intents:
  - id: DeleteServiceNetwork
    intent: Delete a service network
    question: Can I delete a service network that still has services or VPCs attached?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteservicenetwork-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteServiceNetworkResourceAssociation API from Amazon VPC Lattice — 1 operation(s) for deleteservicenetworkresourceassociation.
  name: Amazon VPC Lattice DeleteServiceNetworkResourceAssociation API
  phrasing_intents:
  - id: DeleteServiceNetworkResourceAssociation
    intent: Delete a service network to resource association
    question: How do I disassociate a service network from a resource configuration?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteservicenetworkresourceassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteServiceNetworkServiceAssociation API from Amazon VPC Lattice — 1 operation(s) for deleteservicenetworkserviceassociation.
  name: Amazon VPC Lattice DeleteServiceNetworkServiceAssociation API
  phrasing_intents:
  - id: DeleteServiceNetworkServiceAssociation
    intent: Delete a service network association
    question: How do I remove a service from a service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteservicenetworkserviceassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteServiceNetworkVpcAssociation API from Amazon VPC Lattice — 1 operation(s) for deleteservicenetworkvpcassociation.
  name: Amazon VPC Lattice DeleteServiceNetworkVpcAssociation API
  phrasing_intents:
  - id: DeleteServiceNetworkVpcAssociation
    intent: Disassociate a VPC from a service network
    question: How do I remove a VPC from a service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deleteservicenetworkvpcassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeleteTargetGroup API from Amazon VPC Lattice — 1 operation(s) for deletetargetgroup.
  name: Amazon VPC Lattice DeleteTargetGroup API
  phrasing_intents:
  - id: DeleteTargetGroup
    intent: Delete a VPC Lattice target group
    question: Can I delete a target group that is still in use by a listener rule?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deletetargetgroup-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The DeregisterTargets API from Amazon VPC Lattice — 1 operation(s) for deregistertargets.
  name: Amazon VPC Lattice DeregisterTargets API
  phrasing_intents:
  - id: DeregisterTargets
    intent: Deregister targets from a target group
    question: How do I take targets out of a VPC Lattice target group?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-deregistertargets-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetAccessLogSubscription API from Amazon VPC Lattice — 1 operation(s) for getaccesslogsubscription.
  name: Amazon VPC Lattice GetAccessLogSubscription API
  phrasing_intents:
  - id: GetAccessLogSubscription
    intent: Get an access log subscription
    question: How do I see which VPCs a given access log subscription is sending logs to?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getaccesslogsubscription-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetAuthPolicy API from Amazon VPC Lattice — 1 operation(s) for getauthpolicy.
  name: Amazon VPC Lattice GetAuthPolicy API
  phrasing_intents:
  - id: GetAuthPolicy
    intent: Get a service's auth policy
    question: What auth policy is attached to a VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getauthpolicy-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetDomainVerification API from Amazon VPC Lattice — 1 operation(s) for getdomainverification.
  name: Amazon VPC Lattice GetDomainVerification API
  phrasing_intents:
  - id: GetDomainVerification
    intent: Get a domain verification
    question: How do I check whether a domain has been verified for VPC Lattice?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getdomainverification-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetListener API from Amazon VPC Lattice — 1 operation(s) for getlistener.
  name: Amazon VPC Lattice GetListener API
  phrasing_intents:
  - id: GetListener
    intent: Get a listener on a VPC Lattice service
    question: How do I look up one listener on a VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getlistener-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetResourceConfiguration API from Amazon VPC Lattice — 1 operation(s) for getresourceconfiguration.
  name: Amazon VPC Lattice GetResourceConfiguration API
  phrasing_intents:
  - id: GetResourceConfiguration
    intent: Get a resource configuration
    question: What does a given resource configuration contain?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getresourceconfiguration-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetResourceGateway API from Amazon VPC Lattice — 1 operation(s) for getresourcegateway.
  name: Amazon VPC Lattice GetResourceGateway API
  phrasing_intents:
  - id: GetResourceGateway
    intent: Get a VPC Lattice resource gateway
    question: How do I look up a VPC Lattice resource gateway by ID?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getresourcegateway-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetResourcePolicy API from Amazon VPC Lattice — 1 operation(s) for getresourcepolicy.
  name: Amazon VPC Lattice GetResourcePolicy API
  phrasing_intents:
  - id: GetResourcePolicy
    intent: Get a shared resource's policy
    question: Who owns the IAM policy on a shared service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getresourcepolicy-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetRule API from Amazon VPC Lattice — 1 operation(s) for getrule.
  name: Amazon VPC Lattice GetRule API
  phrasing_intents:
  - id: GetRule
    intent: Get a listener rule
    question: What does a listener rule on my VPC Lattice listener do?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getrule-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetService API from Amazon VPC Lattice — 1 operation(s) for getservice.
  name: Amazon VPC Lattice GetService API
  phrasing_intents:
  - id: GetService
    intent: Get a VPC Lattice service
    question: What is the status of a VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getservice-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetServiceNetwork API from Amazon VPC Lattice — 1 operation(s) for getservicenetwork.
  name: Amazon VPC Lattice GetServiceNetwork API
  phrasing_intents:
  - id: GetServiceNetwork
    intent: Get a service network
    question: What is the status of a service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getservicenetwork-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetServiceNetworkResourceAssociation API from Amazon VPC Lattice — 1 operation(s) for getservicenetworkresourceassociation.
  name: Amazon VPC Lattice GetServiceNetworkResourceAssociation API
  phrasing_intents:
  - id: GetServiceNetworkResourceAssociation
    intent: Get a service network to resource association
    question: How do I look up the association between a service network and a resource configuration?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getservicenetworkresourceassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetServiceNetworkServiceAssociation API from Amazon VPC Lattice — 1 operation(s) for getservicenetworkserviceassociation.
  name: Amazon VPC Lattice GetServiceNetworkServiceAssociation API
  phrasing_intents:
  - id: GetServiceNetworkServiceAssociation
    intent: Get a service network service association
    question: Which service network is a given service associated with?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getservicenetworkserviceassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetServiceNetworkVpcAssociation API from Amazon VPC Lattice — 1 operation(s) for getservicenetworkvpcassociation.
  name: Amazon VPC Lattice GetServiceNetworkVpcAssociation API
  phrasing_intents:
  - id: GetServiceNetworkVpcAssociation
    intent: Get a service network to VPC association
    question: What is the status of my association between a service network and a VPC?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-getservicenetworkvpcassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The GetTargetGroup API from Amazon VPC Lattice — 1 operation(s) for gettargetgroup.
  name: Amazon VPC Lattice GetTargetGroup API
  phrasing_intents:
  - id: GetTargetGroup
    intent: Get a VPC Lattice target group
    question: How do I look up a target group by its ID or ARN?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-gettargetgroup-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListAccessLogSubscriptions API from Amazon VPC Lattice — 1 operation(s) for listaccesslogsubscriptions.
  name: Amazon VPC Lattice ListAccessLogSubscriptions API
  phrasing_intents:
  - id: ListAccessLogSubscriptions
    intent: List access log subscriptions
    question: Which services are subscribed to access logging for my service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listaccesslogsubscriptions-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListDomainVerifications API from Amazon VPC Lattice — 1 operation(s) for listdomainverifications.
  name: Amazon VPC Lattice ListDomainVerifications API
  phrasing_intents:
  - id: ListDomainVerifications
    intent: List domain verifications
    question: Which domains have been verified for my VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listdomainverifications-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListListeners API from Amazon VPC Lattice — 1 operation(s) for listlisteners.
  name: Amazon VPC Lattice ListListeners API
  phrasing_intents:
  - id: ListListeners
    intent: List listeners on a VPC Lattice service
    question: Which listeners are attached to my VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listlisteners-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListResourceConfigurations API from Amazon VPC Lattice — 1 operation(s) for listresourceconfigurations.
  name: Amazon VPC Lattice ListResourceConfigurations API
  phrasing_intents:
  - id: ListResourceConfigurations
    intent: List VPC Lattice resource configurations
    question: Which VPC Lattice resource configurations does my account own or share?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listresourceconfigurations-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListResourceEndpointAssociations API from Amazon VPC Lattice — 1 operation(s) for listresourceendpointassociations.
  name: Amazon VPC Lattice ListResourceEndpointAssociations API
  phrasing_intents:
  - id: ListResourceEndpointAssociations
    intent: List associations for a VPC endpoint
    question: Which VPC endpoint associations are linked to my VPC endpoint?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listresourceendpointassociations-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListResourceGateways API from Amazon VPC Lattice — 1 operation(s) for listresourcegateways.
  name: Amazon VPC Lattice ListResourceGateways API
  phrasing_intents:
  - id: ListResourceGateways
    intent: List resource gateways
    question: Which resource gateways do I own or have been shared with me?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listresourcegateways-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListServiceNetworkResourceAssociations API from Amazon VPC Lattice — 1 operation(s) for listservicenetworkresourceassociations.
  name: Amazon VPC Lattice ListServiceNetworkResourceAssociations API
  phrasing_intents:
  - id: ListServiceNetworkResourceAssociations
    intent: List associations between a service network and resources
    question: Which resources are associated with my service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listservicenetworkresourceassociations-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListServiceNetworks API from Amazon VPC Lattice — 1 operation(s) for listservicenetworks.
  name: Amazon VPC Lattice ListServiceNetworks API
  phrasing_intents:
  - id: ListServiceNetworks
    intent: List service networks
    question: Which service networks does my account own or have shared with it?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listservicenetworks-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListServiceNetworkServiceAssociations API from Amazon VPC Lattice — 1 operation(s) for listservicenetworkserviceassociations.
  name: Amazon VPC Lattice ListServiceNetworkServiceAssociations API
  phrasing_intents:
  - id: ListServiceNetworkServiceAssociations
    intent: List service network associations
    question: Which services are associated with a service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listservicenetworkserviceassociations-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListServiceNetworkVpcAssociations API from Amazon VPC Lattice — 1 operation(s) for listservicenetworkvpcassociations.
  name: Amazon VPC Lattice ListServiceNetworkVpcAssociations API
  phrasing_intents:
  - id: ListServiceNetworkVpcAssociations
    intent: List VPC associations of a service network
    question: Which VPCs are associated with a service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listservicenetworkvpcassociations-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListServiceNetworkVpcEndpointAssociations API from Amazon VPC Lattice — 1 operation(s) for listservicenetworkvpcendpointassociations.
  name: Amazon VPC Lattice ListServiceNetworkVpcEndpointAssociations API
  phrasing_intents:
  - id: ListServiceNetworkVpcEndpointAssociations
    intent: List VPC endpoint associations on a service network
    question: Which VPC endpoints are associated with my service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listservicenetworkvpcendpointassociations-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The ListTargetGroups API from Amazon VPC Lattice — 1 operation(s) for listtargetgroups.
  name: Amazon VPC Lattice ListTargetGroups API
  phrasing_intents:
  - id: ListTargetGroups
    intent: List VPC Lattice target groups
    question: Which target groups are set up in my VPC Lattice?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-listtargetgroups-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The PutAuthPolicy API from Amazon VPC Lattice — 1 operation(s) for putauthpolicy.
  name: Amazon VPC Lattice PutAuthPolicy API
  phrasing_intents:
  - id: PutAuthPolicy
    intent: Set an auth policy on a service network or service
    question: How do I attach an auth policy to a VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-putauthpolicy-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The PutResourcePolicy API from Amazon VPC Lattice — 1 operation(s) for putresourcepolicy.
  name: Amazon VPC Lattice PutResourcePolicy API
  phrasing_intents:
  - id: PutResourcePolicy
    intent: Attach a resource policy to a service or network
    question: How do I share a service or service network with another account using a resource policy?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-putresourcepolicy-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The RegisterTargets API from Amazon VPC Lattice — 1 operation(s) for registertargets.
  name: Amazon VPC Lattice RegisterTargets API
  phrasing_intents:
  - id: RegisterTargets
    intent: Register targets with a target group
    question: How do I register EC2 instances or Lambda functions with a VPC Lattice target group?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-registertargets-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The StartDomainVerification API from Amazon VPC Lattice — 1 operation(s) for startdomainverification.
  name: Amazon VPC Lattice StartDomainVerification API
  phrasing_intents:
  - id: StartDomainVerification
    intent: Start verifying a custom domain
    question: How do I prove I own a custom domain name for VPC Lattice?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-startdomainverification-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The UpdateAccessLogSubscription API from Amazon VPC Lattice — 1 operation(s) for updateaccesslogsubscription.
  name: Amazon VPC Lattice UpdateAccessLogSubscription API
  phrasing_intents:
  - id: UpdateAccessLogSubscription
    intent: Change where VPC Lattice access logs are sent
    question: Can I point my VPC Lattice access logs at a different destination?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-updateaccesslogsubscription-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The UpdateListener API from Amazon VPC Lattice — 1 operation(s) for updatelistener.
  name: Amazon VPC Lattice UpdateListener API
  phrasing_intents:
  - id: UpdateListener
    intent: Update a VPC Lattice listener
    question: How do I change the default action of a listener on my VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-updatelistener-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The UpdateResourceConfiguration API from Amazon VPC Lattice — 1 operation(s) for updateresourceconfiguration.
  name: Amazon VPC Lattice UpdateResourceConfiguration API
  phrasing_intents:
  - id: UpdateResourceConfiguration
    intent: Update a VPC Lattice resource configuration
    question: How do I change the port ranges on a VPC Lattice resource configuration?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-updateresourceconfiguration-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The UpdateResourceGateway API from Amazon VPC Lattice — 1 operation(s) for updateresourcegateway.
  name: Amazon VPC Lattice UpdateResourceGateway API
  phrasing_intents:
  - id: UpdateResourceGateway
    intent: Update a resource gateway's security groups
    question: How do I change the security groups on a VPC Lattice resource gateway?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-updateresourcegateway-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The UpdateRule API from Amazon VPC Lattice — 1 operation(s) for updaterule.
  name: Amazon VPC Lattice UpdateRule API
  phrasing_intents:
  - id: UpdateRule
    intent: Update a listener rule
    question: How do I change the priority of a listener rule?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-updaterule-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The UpdateServiceNetwork API from Amazon VPC Lattice — 1 operation(s) for updateservicenetwork.
  name: Amazon VPC Lattice UpdateServiceNetwork API
  phrasing_intents:
  - id: UpdateServiceNetwork
    intent: Update a service network's authentication type
    question: How do I change the IAM policy type on a service network?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-updateservicenetwork-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The UpdateServiceNetworkVpcAssociation API from Amazon VPC Lattice — 1 operation(s) for updateservicenetworkvpcassociation.
  name: Amazon VPC Lattice UpdateServiceNetworkVpcAssociation API
  phrasing_intents:
  - id: UpdateServiceNetworkVpcAssociation
    intent: Update a service network VPC association
    question: Can I change the security groups on a service network VPC association?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-updateservicenetworkvpcassociation-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The UpdateTargetGroup API from Amazon VPC Lattice — 1 operation(s) for updatetargetgroup.
  name: Amazon VPC Lattice UpdateTargetGroup API
  phrasing_intents:
  - id: UpdateTargetGroup
    intent: Update a VPC Lattice target group
    question: How do I change the health check settings of a target group?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-updatetargetgroup-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The Delete Service API from Amazon VPC Lattice — 1 operation(s) for delete service.
  name: Amazon VPC Lattice Delete Service API
  phrasing_intents:
  - id: DeleteService
    intent: Delete a VPC Lattice service
    question: How do I delete a VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-delete-service-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The List Rules API from Amazon VPC Lattice — 1 operation(s) for list rules.
  name: Amazon VPC Lattice List Rules API
  phrasing_intents:
  - id: ListRules
    intent: List a listener's rules
    question: What rules does a listener use to route traffic?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-list-rules-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The List Services API from Amazon VPC Lattice — 1 operation(s) for list services.
  name: Amazon VPC Lattice List Services API
  phrasing_intents:
  - id: ListServices
    intent: List VPC Lattice services
    question: Which VPC Lattice services are owned or shared with my account?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-list-services-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The List Tags For Resource API from Amazon VPC Lattice — 1 operation(s) for list tags for resource.
  name: Amazon VPC Lattice List Tags For Resource API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a VPC Lattice resource
    question: Which tags are attached to a VPC Lattice service or target group?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-list-tags-for-resource-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The List Targets API from Amazon VPC Lattice — 1 operation(s) for list targets.
  name: Amazon VPC Lattice List Targets API
  phrasing_intents:
  - id: ListTargets
    intent: List targets in a target group
    question: Which targets are registered in a VPC Lattice target group?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-list-targets-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The Tag Resource API from Amazon VPC Lattice — 1 operation(s) for tag resource.
  name: Amazon VPC Lattice Tag Resource API
  phrasing_intents:
  - id: TagResource
    intent: Tag a VPC Lattice resource
    question: How do I tag a VPC Lattice service or target group?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-tag-resource-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The Untag Resource API from Amazon VPC Lattice — 1 operation(s) for untag resource.
  name: Amazon VPC Lattice Untag Resource API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag from a VPC Lattice service or target group?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-untag-resource-api
- baseURL: https://vpc-lattice.amazonaws.com
  baseurl_source: declared
  description: The Update Service API from Amazon VPC Lattice — 1 operation(s) for update service.
  name: Amazon VPC Lattice Update Service API
  phrasing_intents:
  - id: UpdateService
    intent: Update a VPC Lattice service
    question: How do I change the idle timeout of a VPC Lattice service?
  phrasing_ops: 1
  slug: amazon-vpc-lattice-update-service-api
artifact_total: 310
collections:
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule API
  slug: open-amazon-vpc-lattice-batchupdaterule-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateAccessLogSubscription API
  slug: open-amazon-vpc-lattice-createaccesslogsubscription-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateListener API
  slug: open-amazon-vpc-lattice-createlistener-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateResourceConfiguration API
  slug: open-amazon-vpc-lattice-createresourceconfiguration-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateResourceGateway API
  slug: open-amazon-vpc-lattice-createresourcegateway-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateRule API
  slug: open-amazon-vpc-lattice-createrule-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateService API
  slug: open-amazon-vpc-lattice-createservice-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateServiceNetwork API
  slug: open-amazon-vpc-lattice-createservicenetwork-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateServiceNetworkResourceAssociation API
  slug: open-amazon-vpc-lattice-createservicenetworkresourceassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateServiceNetworkServiceAssociation API
  slug: open-amazon-vpc-lattice-createservicenetworkserviceassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateServiceNetworkVpcAssociation API
  slug: open-amazon-vpc-lattice-createservicenetworkvpcassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule CreateTargetGroup API
  slug: open-amazon-vpc-lattice-createtargetgroup-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteAccessLogSubscription API
  slug: open-amazon-vpc-lattice-deleteaccesslogsubscription-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteAuthPolicy API
  slug: open-amazon-vpc-lattice-deleteauthpolicy-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteDomainVerification API
  slug: open-amazon-vpc-lattice-deletedomainverification-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteListener API
  slug: open-amazon-vpc-lattice-deletelistener-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteResourceConfiguration API
  slug: open-amazon-vpc-lattice-deleteresourceconfiguration-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteResourceEndpointAssociation API
  slug: open-amazon-vpc-lattice-deleteresourceendpointassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteResourceGateway API
  slug: open-amazon-vpc-lattice-deleteresourcegateway-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteResourcePolicy API
  slug: open-amazon-vpc-lattice-deleteresourcepolicy-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteRule API
  slug: open-amazon-vpc-lattice-deleterule-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteService API
  slug: open-amazon-vpc-lattice-deleteservice-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteServiceNetwork API
  slug: open-amazon-vpc-lattice-deleteservicenetwork-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteServiceNetworkResourceAssociation API
  slug: open-amazon-vpc-lattice-deleteservicenetworkresourceassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteServiceNetworkServiceAssociation API
  slug: open-amazon-vpc-lattice-deleteservicenetworkserviceassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteServiceNetworkVpcAssociation API
  slug: open-amazon-vpc-lattice-deleteservicenetworkvpcassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeleteTargetGroup API
  slug: open-amazon-vpc-lattice-deletetargetgroup-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule DeregisterTargets API
  slug: open-amazon-vpc-lattice-deregistertargets-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetAccessLogSubscription API
  slug: open-amazon-vpc-lattice-getaccesslogsubscription-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetAuthPolicy API
  slug: open-amazon-vpc-lattice-getauthpolicy-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetDomainVerification API
  slug: open-amazon-vpc-lattice-getdomainverification-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetListener API
  slug: open-amazon-vpc-lattice-getlistener-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetResourceConfiguration API
  slug: open-amazon-vpc-lattice-getresourceconfiguration-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetResourceGateway API
  slug: open-amazon-vpc-lattice-getresourcegateway-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetResourcePolicy API
  slug: open-amazon-vpc-lattice-getresourcepolicy-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetRule API
  slug: open-amazon-vpc-lattice-getrule-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetService API
  slug: open-amazon-vpc-lattice-getservice-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetServiceNetwork API
  slug: open-amazon-vpc-lattice-getservicenetwork-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetServiceNetworkResourceAssociation API
  slug: open-amazon-vpc-lattice-getservicenetworkresourceassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetServiceNetworkServiceAssociation API
  slug: open-amazon-vpc-lattice-getservicenetworkserviceassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetServiceNetworkVpcAssociation API
  slug: open-amazon-vpc-lattice-getservicenetworkvpcassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule GetTargetGroup API
  slug: open-amazon-vpc-lattice-gettargetgroup-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListAccessLogSubscriptions API
  slug: open-amazon-vpc-lattice-listaccesslogsubscriptions-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListDomainVerifications API
  slug: open-amazon-vpc-lattice-listdomainverifications-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListListeners API
  slug: open-amazon-vpc-lattice-listlisteners-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListResourceConfigurations API
  slug: open-amazon-vpc-lattice-listresourceconfigurations-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListResourceEndpointAssociations API
  slug: open-amazon-vpc-lattice-listresourceendpointassociations-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListResourceGateways API
  slug: open-amazon-vpc-lattice-listresourcegateways-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListRules API
  slug: open-amazon-vpc-lattice-listrules-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListServiceNetworkResourceAssociations API
  slug: open-amazon-vpc-lattice-listservicenetworkresourceassociations-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListServiceNetworks API
  slug: open-amazon-vpc-lattice-listservicenetworks-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListServiceNetworkServiceAssociations API
  slug: open-amazon-vpc-lattice-listservicenetworkserviceassociations-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListServiceNetworkVpcAssociations API
  slug: open-amazon-vpc-lattice-listservicenetworkvpcassociations-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListServiceNetworkVpcEndpointAssociations API
  slug: open-amazon-vpc-lattice-listservicenetworkvpcendpointassociations-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListServices API
  slug: open-amazon-vpc-lattice-listservices-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListTagsForResource API
  slug: open-amazon-vpc-lattice-listtagsforresource-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListTargetGroups API
  slug: open-amazon-vpc-lattice-listtargetgroups-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule ListTargets API
  slug: open-amazon-vpc-lattice-listtargets-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule PutAuthPolicy API
  slug: open-amazon-vpc-lattice-putauthpolicy-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule PutResourcePolicy API
  slug: open-amazon-vpc-lattice-putresourcepolicy-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule RegisterTargets API
  slug: open-amazon-vpc-lattice-registertargets-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule StartDomainVerification API
  slug: open-amazon-vpc-lattice-startdomainverification-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule TagResource API
  slug: open-amazon-vpc-lattice-tagresource-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UntagResource API
  slug: open-amazon-vpc-lattice-untagresource-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UpdateAccessLogSubscription API
  slug: open-amazon-vpc-lattice-updateaccesslogsubscription-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UpdateListener API
  slug: open-amazon-vpc-lattice-updatelistener-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UpdateResourceConfiguration API
  slug: open-amazon-vpc-lattice-updateresourceconfiguration-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UpdateResourceGateway API
  slug: open-amazon-vpc-lattice-updateresourcegateway-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UpdateRule API
  slug: open-amazon-vpc-lattice-updaterule-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UpdateService API
  slug: open-amazon-vpc-lattice-updateservice-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UpdateServiceNetwork API
  slug: open-amazon-vpc-lattice-updateservicenetwork-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UpdateServiceNetworkVpcAssociation API
  slug: open-amazon-vpc-lattice-updateservicenetworkvpcassociation-api
- collection_type: open
  name: Amazon VPC Lattice BatchUpdateRule UpdateTargetGroup API
  slug: open-amazon-vpc-lattice-updatetargetgroup-api
- collection_type: open
  name: Amazon VPC Lattice
  slug: open-amazon-vpc-lattice
common:
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/rules/amazon-vpc-lattice-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-vpc-lattice-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/rules/amazon-vpc-lattice-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-vpc-lattice-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/json-ld/amazon-vpc-lattice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-vpc-lattice-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/vocabulary/amazon-vpc-lattice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-vpc-lattice-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/data-model/amazon-vpc-lattice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-vpc-lattice-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-vpc-lattice/cli/amazon-vpc-lattice-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-vpc-lattice-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-vpc-lattice/changelog/amazon-vpc-lattice-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-vpc-lattice-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/conventions/amazon-vpc-lattice-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-vpc-lattice-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/conventions/amazon-vpc-lattice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-vpc-lattice-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/lifecycle/amazon-vpc-lattice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-vpc-lattice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/errors/amazon-vpc-lattice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-vpc-lattice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-vpc-lattice/conformance/amazon-vpc-lattice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-vpc-lattice-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-vpc-lattice/llms/amazon-vpc-lattice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-vpc-lattice-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-vpc-lattice/mcp/amazon-vpc-lattice-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-vpc-lattice-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-vpc-lattice/well-known/amazon-vpc-lattice-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-vpc-lattice-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-vpc-lattice/well-known/amazon-vpc-lattice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-vpc-lattice-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpc-lattice/hosts/amazon-vpc-lattice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-vpc-lattice-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpc-lattice/vendors/amazon-vpc-lattice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-vpc-lattice-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-vpc-lattice/packages/amazon-vpc-lattice-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-vpc-lattice-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-vpc-lattice/packages/amazon-vpc-lattice-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-vpc-lattice-packages.yml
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
- group: auth
  href: https://artifacts.apis.io/amazon-vpc-lattice/authentication/amazon-vpc-lattice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-vpc-lattice-authentication.yml
- group: operate
  href: https://artifacts.apis.io/amazon-vpc-lattice/rate-limits/amazon-vpc-lattice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-vpc-lattice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-vpc-lattice/finops/amazon-vpc-lattice-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-vpc-lattice-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/vpc/lattice/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-vpc-lattice/plans/amazon-vpc-lattice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-vpc-lattice-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpc-lattice/capabilities/amazon-vpc-lattice-capability-edges.yml
  title: Amazon VPC Lattice Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-vpc-lattice-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-vpc-lattice/agentic-access/amazon-vpc-lattice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-vpc-lattice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-vpc-lattice/security/amazon-vpc-lattice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-vpc-lattice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-vpc-lattice/security/amazon-vpc-lattice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-vpc-lattice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-vpc-lattice/security/amazon-vpc-lattice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-vpc-lattice-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/vpc/lattice/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/vpc-lattice/latest/ug/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/vpc/home#VpcLattice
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
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-vpc-lattice/terms/amazon-vpc-lattice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-vpc-lattice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpc-lattice/privacy/amazon-vpc-lattice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-vpc-lattice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpc-lattice/compliance/amazon-vpc-lattice-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-vpc-lattice-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-vpc-lattice/eligibility/amazon-vpc-lattice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-vpc-lattice-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-vpc-lattice/ai-preferences/amazon-vpc-lattice-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-vpc-lattice-ai-preferences.yml
created: '2026-03-16'
description: Amazon VPC Lattice is an application networking service that consistently connects, monitors, and secures communications between your services, helping you to improve productivity so that your developers can focus on building features that matter to your business. It simplifies service-to-service connectivity and security across VPCs and accounts.
examples:
- key_count: 2
  name: Amazon VPC Lattice Example
  slug: amazon-vpc-lattice-example
features:
- description: Automate operational tasks with Amazon VPC Lattice.
  name: Automation
- description: Programmatic access to Amazon VPC Lattice resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon VPC Lattice Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-vpc-lattice-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-vpc-lattice.png
json_schemas:
- name: BatchUpdateRuleRequest
  property_count: 3
  slug: amazon-vpc-lattice-batch-update-rule-request
- name: BatchUpdateRuleResponse
  property_count: 2
  slug: amazon-vpc-lattice-batch-update-rule-response
- name: CreateAccessLogSubscriptionRequest
  property_count: 5
  slug: amazon-vpc-lattice-create-access-log-subscription-request
- name: CreateAccessLogSubscriptionResponse
  property_count: 6
  slug: amazon-vpc-lattice-create-access-log-subscription-response
- name: CreateListenerRequest
  property_count: 7
  slug: amazon-vpc-lattice-create-listener-request
- name: CreateListenerResponse
  property_count: 8
  slug: amazon-vpc-lattice-create-listener-response
- name: CreateResourceConfigurationRequest
  property_count: 13
  slug: amazon-vpc-lattice-create-resource-configuration-request
- name: CreateResourceConfigurationResponse
  property_count: 17
  slug: amazon-vpc-lattice-create-resource-configuration-response
- name: CreateResourceGatewayRequest
  property_count: 9
  slug: amazon-vpc-lattice-create-resource-gateway-request
- name: CreateResourceGatewayResponse
  property_count: 10
  slug: amazon-vpc-lattice-create-resource-gateway-response
- name: CreateRuleRequest
  property_count: 8
  slug: amazon-vpc-lattice-create-rule-request
- name: CreateRuleResponse
  property_count: 6
  slug: amazon-vpc-lattice-create-rule-response
- name: CreateServiceNetworkRequest
  property_count: 5
  slug: amazon-vpc-lattice-create-service-network-request
- name: CreateServiceNetworkResourceAssociationRequest
  property_count: 5
  slug: amazon-vpc-lattice-create-service-network-resource-association-request
- name: CreateServiceNetworkResourceAssociationResponse
  property_count: 5
  slug: amazon-vpc-lattice-create-service-network-resource-association-response
- name: CreateServiceNetworkResponse
  property_count: 5
  slug: amazon-vpc-lattice-create-service-network-response
- name: CreateServiceNetworkServiceAssociationRequest
  property_count: 4
  slug: amazon-vpc-lattice-create-service-network-service-association-request
- name: CreateServiceNetworkServiceAssociationResponse
  property_count: 6
  slug: amazon-vpc-lattice-create-service-network-service-association-response
- name: CreateServiceNetworkVpcAssociationRequest
  property_count: 7
  slug: amazon-vpc-lattice-create-service-network-vpc-association-request
- name: CreateServiceNetworkVpcAssociationResponse
  property_count: 7
  slug: amazon-vpc-lattice-create-service-network-vpc-association-response
- name: CreateServiceRequest
  property_count: 7
  slug: amazon-vpc-lattice-create-service-request
- name: CreateServiceResponse
  property_count: 9
  slug: amazon-vpc-lattice-create-service-response
- name: CreateTargetGroupRequest
  property_count: 5
  slug: amazon-vpc-lattice-create-target-group-request
- name: CreateTargetGroupResponse
  property_count: 6
  slug: amazon-vpc-lattice-create-target-group-response
- name: DeleteAccessLogSubscriptionRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-access-log-subscription-request
- name: DeleteAccessLogSubscriptionResponse
  property_count: 0
  slug: amazon-vpc-lattice-delete-access-log-subscription-response
- name: DeleteAuthPolicyRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-auth-policy-request
- name: DeleteAuthPolicyResponse
  property_count: 0
  slug: amazon-vpc-lattice-delete-auth-policy-response
- name: DeleteDomainVerificationRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-domain-verification-request
- name: DeleteDomainVerificationResponse
  property_count: 0
  slug: amazon-vpc-lattice-delete-domain-verification-response
- name: DeleteListenerRequest
  property_count: 2
  slug: amazon-vpc-lattice-delete-listener-request
- name: DeleteListenerResponse
  property_count: 0
  slug: amazon-vpc-lattice-delete-listener-response
- name: DeleteResourceConfigurationRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-resource-configuration-request
- name: DeleteResourceConfigurationResponse
  property_count: 0
  slug: amazon-vpc-lattice-delete-resource-configuration-response
- name: DeleteResourceEndpointAssociationRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-resource-endpoint-association-request
- name: DeleteResourceEndpointAssociationResponse
  property_count: 5
  slug: amazon-vpc-lattice-delete-resource-endpoint-association-response
- name: DeleteResourceGatewayRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-resource-gateway-request
- name: DeleteResourceGatewayResponse
  property_count: 4
  slug: amazon-vpc-lattice-delete-resource-gateway-response
- name: DeleteResourcePolicyRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 0
  slug: amazon-vpc-lattice-delete-resource-policy-response
- name: DeleteRuleRequest
  property_count: 3
  slug: amazon-vpc-lattice-delete-rule-request
- name: DeleteRuleResponse
  property_count: 0
  slug: amazon-vpc-lattice-delete-rule-response
- name: DeleteServiceNetworkRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-service-network-request
- name: DeleteServiceNetworkResourceAssociationRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-service-network-resource-association-request
- name: DeleteServiceNetworkResourceAssociationResponse
  property_count: 3
  slug: amazon-vpc-lattice-delete-service-network-resource-association-response
- name: DeleteServiceNetworkResponse
  property_count: 0
  slug: amazon-vpc-lattice-delete-service-network-response
- name: DeleteServiceNetworkServiceAssociationRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-service-network-service-association-request
- name: DeleteServiceNetworkServiceAssociationResponse
  property_count: 3
  slug: amazon-vpc-lattice-delete-service-network-service-association-response
- name: DeleteServiceNetworkVpcAssociationRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-service-network-vpc-association-request
- name: DeleteServiceNetworkVpcAssociationResponse
  property_count: 3
  slug: amazon-vpc-lattice-delete-service-network-vpc-association-response
- name: DeleteServiceRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-service-request
- name: DeleteServiceResponse
  property_count: 4
  slug: amazon-vpc-lattice-delete-service-response
- name: DeleteTargetGroupRequest
  property_count: 1
  slug: amazon-vpc-lattice-delete-target-group-request
- name: DeleteTargetGroupResponse
  property_count: 3
  slug: amazon-vpc-lattice-delete-target-group-response
- name: DeregisterTargetsRequest
  property_count: 2
  slug: amazon-vpc-lattice-deregister-targets-request
- name: DeregisterTargetsResponse
  property_count: 2
  slug: amazon-vpc-lattice-deregister-targets-response
- name: GetAccessLogSubscriptionRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-access-log-subscription-request
- name: GetAccessLogSubscriptionResponse
  property_count: 8
  slug: amazon-vpc-lattice-get-access-log-subscription-response
- name: GetAuthPolicyRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-auth-policy-request
- name: GetAuthPolicyResponse
  property_count: 4
  slug: amazon-vpc-lattice-get-auth-policy-response
- name: GetDomainVerificationRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-domain-verification-request
- name: GetDomainVerificationResponse
  property_count: 8
  slug: amazon-vpc-lattice-get-domain-verification-response
- name: GetListenerRequest
  property_count: 2
  slug: amazon-vpc-lattice-get-listener-request
- name: GetListenerResponse
  property_count: 10
  slug: amazon-vpc-lattice-get-listener-response
- name: GetResourceConfigurationRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-resource-configuration-request
- name: GetResourceConfigurationResponse
  property_count: 20
  slug: amazon-vpc-lattice-get-resource-configuration-response
- name: GetResourceGatewayRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-resource-gateway-request
- name: GetResourceGatewayResponse
  property_count: 14
  slug: amazon-vpc-lattice-get-resource-gateway-response
- name: GetResourcePolicyRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-resource-policy-request
- name: GetResourcePolicyResponse
  property_count: 1
  slug: amazon-vpc-lattice-get-resource-policy-response
- name: GetRuleRequest
  property_count: 3
  slug: amazon-vpc-lattice-get-rule-request
- name: GetRuleResponse
  property_count: 9
  slug: amazon-vpc-lattice-get-rule-response
- name: GetServiceNetworkRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-service-network-request
- name: GetServiceNetworkResourceAssociationRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-service-network-resource-association-request
- name: GetServiceNetworkResourceAssociationResponse
  property_count: 19
  slug: amazon-vpc-lattice-get-service-network-resource-association-response
- name: GetServiceNetworkResponse
  property_count: 9
  slug: amazon-vpc-lattice-get-service-network-response
- name: GetServiceNetworkServiceAssociationRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-service-network-service-association-request
- name: GetServiceNetworkServiceAssociationResponse
  property_count: 15
  slug: amazon-vpc-lattice-get-service-network-service-association-response
- name: GetServiceNetworkVpcAssociationRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-service-network-vpc-association-request
- name: GetServiceNetworkVpcAssociationResponse
  property_count: 15
  slug: amazon-vpc-lattice-get-service-network-vpc-association-response
- name: GetServiceRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-service-request
- name: GetServiceResponse
  property_count: 13
  slug: amazon-vpc-lattice-get-service-response
- name: GetTargetGroupRequest
  property_count: 1
  slug: amazon-vpc-lattice-get-target-group-request
- name: GetTargetGroupResponse
  property_count: 11
  slug: amazon-vpc-lattice-get-target-group-response
- name: ListAccessLogSubscriptionsRequest
  property_count: 3
  slug: amazon-vpc-lattice-list-access-log-subscriptions-request
- name: ListAccessLogSubscriptionsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-access-log-subscriptions-response
- name: ListDomainVerificationsRequest
  property_count: 2
  slug: amazon-vpc-lattice-list-domain-verifications-request
- name: ListDomainVerificationsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-domain-verifications-response
- name: ListListenersRequest
  property_count: 3
  slug: amazon-vpc-lattice-list-listeners-request
- name: ListListenersResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-listeners-response
- name: ListResourceConfigurationsRequest
  property_count: 5
  slug: amazon-vpc-lattice-list-resource-configurations-request
- name: ListResourceConfigurationsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-resource-configurations-response
- name: ListResourceEndpointAssociationsRequest
  property_count: 6
  slug: amazon-vpc-lattice-list-resource-endpoint-associations-request
- name: ListResourceEndpointAssociationsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-resource-endpoint-associations-response
- name: ListResourceGatewaysRequest
  property_count: 2
  slug: amazon-vpc-lattice-list-resource-gateways-request
- name: ListResourceGatewaysResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-resource-gateways-response
- name: ListRulesRequest
  property_count: 4
  slug: amazon-vpc-lattice-list-rules-request
- name: ListRulesResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-rules-response
- name: ListServiceNetworkResourceAssociationsRequest
  property_count: 5
  slug: amazon-vpc-lattice-list-service-network-resource-associations-request
- name: ListServiceNetworkResourceAssociationsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-service-network-resource-associations-response
- name: ListServiceNetworkServiceAssociationsRequest
  property_count: 4
  slug: amazon-vpc-lattice-list-service-network-service-associations-request
- name: ListServiceNetworkServiceAssociationsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-service-network-service-associations-response
- name: ListServiceNetworkVpcAssociationsRequest
  property_count: 4
  slug: amazon-vpc-lattice-list-service-network-vpc-associations-request
- name: ListServiceNetworkVpcAssociationsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-service-network-vpc-associations-response
- name: ListServiceNetworkVpcEndpointAssociationsRequest
  property_count: 3
  slug: amazon-vpc-lattice-list-service-network-vpc-endpoint-associations-request
- name: ListServiceNetworkVpcEndpointAssociationsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-service-network-vpc-endpoint-associations-response
- name: ListServiceNetworksRequest
  property_count: 2
  slug: amazon-vpc-lattice-list-service-networks-request
- name: ListServiceNetworksResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-service-networks-response
- name: ListServicesRequest
  property_count: 2
  slug: amazon-vpc-lattice-list-services-request
- name: ListServicesResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-services-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-vpc-lattice-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-vpc-lattice-list-tags-for-resource-response
- name: ListTargetGroupsRequest
  property_count: 4
  slug: amazon-vpc-lattice-list-target-groups-request
- name: ListTargetGroupsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-target-groups-response
- name: ListTargetsRequest
  property_count: 4
  slug: amazon-vpc-lattice-list-targets-request
- name: ListTargetsResponse
  property_count: 2
  slug: amazon-vpc-lattice-list-targets-response
- name: PutAuthPolicyRequest
  property_count: 2
  slug: amazon-vpc-lattice-put-auth-policy-request
- name: PutAuthPolicyResponse
  property_count: 2
  slug: amazon-vpc-lattice-put-auth-policy-response
- name: PutResourcePolicyRequest
  property_count: 2
  slug: amazon-vpc-lattice-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 0
  slug: amazon-vpc-lattice-put-resource-policy-response
- name: RegisterTargetsRequest
  property_count: 2
  slug: amazon-vpc-lattice-register-targets-request
- name: RegisterTargetsResponse
  property_count: 2
  slug: amazon-vpc-lattice-register-targets-response
- name: StartDomainVerificationRequest
  property_count: 3
  slug: amazon-vpc-lattice-start-domain-verification-request
- name: StartDomainVerificationResponse
  property_count: 5
  slug: amazon-vpc-lattice-start-domain-verification-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-vpc-lattice-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-vpc-lattice-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-vpc-lattice-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-vpc-lattice-untag-resource-response
- name: UpdateAccessLogSubscriptionRequest
  property_count: 2
  slug: amazon-vpc-lattice-update-access-log-subscription-request
- name: UpdateAccessLogSubscriptionResponse
  property_count: 5
  slug: amazon-vpc-lattice-update-access-log-subscription-response
- name: UpdateListenerRequest
  property_count: 3
  slug: amazon-vpc-lattice-update-listener-request
- name: UpdateListenerResponse
  property_count: 8
  slug: amazon-vpc-lattice-update-listener-response
- name: UpdateResourceConfigurationRequest
  property_count: 4
  slug: amazon-vpc-lattice-update-resource-configuration-request
- name: UpdateResourceConfigurationResponse
  property_count: 11
  slug: amazon-vpc-lattice-update-resource-configuration-response
- name: UpdateResourceGatewayRequest
  property_count: 2
  slug: amazon-vpc-lattice-update-resource-gateway-request
- name: UpdateResourceGatewayResponse
  property_count: 8
  slug: amazon-vpc-lattice-update-resource-gateway-response
- name: UpdateRuleRequest
  property_count: 6
  slug: amazon-vpc-lattice-update-rule-request
- name: UpdateRuleResponse
  property_count: 7
  slug: amazon-vpc-lattice-update-rule-response
- name: UpdateServiceNetworkRequest
  property_count: 2
  slug: amazon-vpc-lattice-update-service-network-request
- name: UpdateServiceNetworkResponse
  property_count: 4
  slug: amazon-vpc-lattice-update-service-network-response
- name: UpdateServiceNetworkVpcAssociationRequest
  property_count: 4
  slug: amazon-vpc-lattice-update-service-network-vpc-association-request
- name: UpdateServiceNetworkVpcAssociationResponse
  property_count: 7
  slug: amazon-vpc-lattice-update-service-network-vpc-association-response
- name: UpdateServiceRequest
  property_count: 4
  slug: amazon-vpc-lattice-update-service-request
- name: UpdateServiceResponse
  property_count: 7
  slug: amazon-vpc-lattice-update-service-response
- name: UpdateTargetGroupRequest
  property_count: 2
  slug: amazon-vpc-lattice-update-target-group-request
- name: UpdateTargetGroupResponse
  property_count: 6
  slug: amazon-vpc-lattice-update-target-group-response
jsonld:
- class_count: 0
  name: Amazon Vpc Lattice Context
  property_count: 0
  slug: amazon-vpc-lattice-context
layout: provider
mcp_servers:
- description: MCP server; 2 tools listed.
  name: Amazon VPC Lattice MCP
  slug: amazon-vpc-lattice-mcp
modified: '2026-05-19'
name: Amazon VPC Lattice
nav: Providers
network: true
overview: 'Amazon VPC Lattice is listed with 73 APIs on the [APIs.io](https://apis.io/) network, including BatchUpdateRule API, CreateAccessLogSubscription API, CreateListener API, and 70 more. Tagged areas include Amazon Web Services, Microservices, Service Mesh, and Service Networking.


  The Amazon VPC Lattice catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Amazon VPC Lattice''s developer surface includes CLI, changelog, getting-started guide, authentication, pricing, developer portal, documentation, and 44 more developer resources.'
plans:
- name: Amazon VPC Lattice Plans Pricing
  plan_count: 7
  slug: amazon-vpc-lattice-plans-pricing
- name: Amazon VPC Lattice Price Estimates
  plan_count: 0
  slug: amazon-vpc-lattice-price-estimates
random_paper: 7
rate_limits:
- limit_count: 1
  name: Amazon VPC Lattice Rate Limits
  slug: amazon-vpc-lattice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon VPC Lattice API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 5
  slug: amazon-vpc-lattice-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Amazon VPC Lattice API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: amazon-vpc-lattice-spectral-rules
score:
  band: exemplar
  composite: 77.5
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
    base: 74.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.49
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.0
    catalog_earned_first_party: 20.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 80.7
    developer_ergonomics: 76.7
    discoverability: 80.0
    operational_transparency: 61.9
  previous_composite: 77.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 73
    mcp: first-party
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
screenshot: https://apis.io/screenshots/amazon-vpc-lattice/amazon-vpc-lattice-2026-06-20T171847.png
security:
- kind: authentication
  name: Amazon VPC Lattice Authentication
  slug: amazon-vpc-lattice-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon VPC Lattice Domain Security
  slug: amazon-vpc-lattice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon VPC Lattice Vulnerability Disclosure
  slug: amazon-vpc-lattice-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon VPC Lattice Trust Center
  slug: amazon-vpc-lattice-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-vpc-lattice
tags:
- Amazon Web Services
- Microservices
- Service Mesh
- Service Networking
use_cases:
- description: Use Amazon VPC Lattice to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/vpc/lattice/
---
