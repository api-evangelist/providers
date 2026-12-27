---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
- acting_count: 78
  human_in_the_loop: 1
  name: Amazon Direct Connect Agentic Access
  operation_count: 83
  slug: amazon-direct-connect-agentic-access
  summary_line: 83 operations · 78 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://directconnect.amazonaws.com
  baseurl_source: declared
  description: The AWS Direct Connect API from Amazon Direct Connect — 63 operation(s) for aws direct connect.
  name: Amazon Direct Connect AWS Direct Connect API
  phrasing_intents:
  - id: AcceptDirectConnectGatewayAssociationProposal
    intent: Accept a gateway association proposal
    question: How do I accept a proposal to attach my transit gateway to a Direct Connect gateway?
  - id: CreateDirectConnectGatewayAssociationProposal
    intent: Propose a gateway association
    question: How do I propose to attach a transit gateway to a Direct Connect gateway?
  - id: DeleteDirectConnectGatewayAssociationProposal
    intent: Delete a gateway association proposal
    question: How do I cancel a proposal to attach a transit gateway to a Direct Connect gateway?
  - id: DescribeDirectConnectGatewayAssociationProposals
    intent: Describe gateway association proposals
    question: Which proposals exist to attach a transit gateway to a Direct Connect gateway?
  - id: AllocateConnectionOnInterconnect
    intent: 'Deprecated: Create a hosted connection on an interconnect'
    question: How do I create a hosted connection on an interconnect for a partner customer?
  - id: AllocateHostedConnection
    intent: Create a hosted connection on an interconnect or LAG
    question: How do I create a hosted connection on an interconnect or link aggregation group?
  - id: AllocatePrivateVirtualInterface
    intent: Provision a private virtual interface
    question: How do I provision a private virtual interface for another account?
  - id: AllocatePublicVirtualInterface
    intent: Provision a public virtual interface
    question: How do I provision a public virtual interface for another account?
  phrasing_ops: 63
  slug: amazon-direct-connect-aws-direct-connect-api
- baseURL: https://directconnect.amazonaws.com
  baseurl_source: declared
  description: The Direct Connect Operations API from Amazon Direct Connect — 5 operation(s) for direct connect operations.
  name: Amazon Direct Connect Direct Connect Operations API
  phrasing_intents:
  - id: AllocateConnectionOnInterconnect
    intent: Create a hosted connection on an interconnect (deprecated)
    question: Can a Direct Connect partner still create a hosted connection on an interconnect with the older deprecated call?
  - id: AllocateHostedConnection
    intent: Create a hosted connection on an interconnect or LAG
    question: How does a Direct Connect partner provision a hosted connection on an interconnect or link aggregation group?
  - id: AllocatePrivateVirtualInterface
    intent: Provision a private virtual interface
    question: How do I provision a private virtual interface to be owned by another account?
  - id: AllocatePublicVirtualInterface
    intent: Provision a public virtual interface
    question: How does the owner of a connection provision a public virtual interface for another account?
  - id: AllocateTransitVirtualInterface
    intent: Provision a transit virtual interface
    question: How do I connect a transit gateway to my Direct Connect gateway?
  - id: ConfirmConnection
    intent: Confirm a hosted connection on an interconnect
    question: How does the owner confirm a hosted connection on an interconnect?
  - id: ConfirmCustomerAgreement
    intent: Confirm the customer agreement for a connection
    question: How do I confirm the terms of agreement when creating a connection?
  - id: ConfirmPrivateVirtualInterface
    intent: Accept ownership of a private virtual interface
    question: How does the owner of a private virtual interface accept it?
  phrasing_ops: 15
  slug: amazon-direct-connect-operations-api
- baseURL: https://directconnect.amazonaws.com
  baseurl_source: declared
  description: The Direct Connect Resiliency Group API from Amazon Direct Connect — 5 operation(s) for direct connect resiliency group.
  name: Amazon Direct Connect Direct Connect Resiliency Group API
  phrasing_intents:
  - id: CreateResiliencyGroup
    intent: Create a resiliency group
    question: How do I group Direct Connect connections together for a target resiliency model?
  - id: DeleteResiliencyGroup
    intent: Delete a resiliency group
    question: How do I remove a resiliency group I no longer need?
  - id: GetResiliencyGroup
    intent: Get a resiliency group
    question: What state is my resiliency group in right now?
  - id: ListResiliencyGroups
    intent: List resiliency groups
    question: Which resiliency groups do I own in this Region?
  - id: UpdateResiliencyGroup
    intent: Rename a resiliency group
    question: How do I rename an existing resiliency group?
  phrasing_ops: 5
  slug: amazon-direct-connect-resiliency-group-api
artifact_total: 226
collections:
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-acceptdirectconnectgatewayassociationproposal-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocateConnectionOnInterconnect API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-allocateconnectiononinterconnect-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocateHostedConnection API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-allocatehostedconnection-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocatePrivateVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-allocateprivatevirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocatePublicVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-allocatepublicvirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocateTransitVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-allocatetransitvirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AssociateConnectionWithLag API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-associateconnectionwithlag-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AssociateHostedConnection API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-associatehostedconnection-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AssociateMacSecKey API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-associatemacseckey-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AssociateVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-associatevirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmConnection API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-confirmconnection-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmCustomerAgreement API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-confirmcustomeragreement-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmPrivateVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-confirmprivatevirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmPublicVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-confirmpublicvirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmTransitVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-confirmtransitvirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateBGPPeer API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createbgppeer-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateConnection API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createconnection-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateDirectConnectGateway API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createdirectconnectgateway-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateDirectConnectGatewayAssociation API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createdirectconnectgatewayassociation-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateDirectConnectGatewayAssociationProposal API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createdirectconnectgatewayassociationproposal-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateInterconnect API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createinterconnect-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateLag API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createlag-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreatePrivateVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createprivatevirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreatePublicVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createpublicvirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateTransitVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-createtransitvirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteBGPPeer API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-deletebgppeer-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteConnection API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-deleteconnection-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteDirectConnectGateway API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-deletedirectconnectgateway-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteDirectConnectGatewayAssociation API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-deletedirectconnectgatewayassociation-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteDirectConnectGatewayAssociationProposal API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-deletedirectconnectgatewayassociationproposal-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteInterconnect API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-deleteinterconnect-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteLag API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-deletelag-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteVirtualInterface API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-deletevirtualinterface-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeConnectionLoa API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describeconnectionloa-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeConnections API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describeconnections-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeConnectionsOnInterconnect API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describeconnectionsoninterconnect-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeCustomerMetadata API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describecustomermetadata-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeDirectConnectGatewayAssociationProposals API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describedirectconnectgatewayassociationproposals-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeDirectConnectGatewayAssociations API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describedirectconnectgatewayassociations-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeDirectConnectGatewayAttachments API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describedirectconnectgatewayattachments-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeDirectConnectGateways API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describedirectconnectgateways-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeHostedConnections API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describehostedconnections-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeInterconnectLoa API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describeinterconnectloa-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeInterconnects API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describeinterconnects-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeLags API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describelags-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeLoa API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describeloa-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeLocations API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describelocations-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeRouterConfiguration API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describerouterconfiguration-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeTags API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describetags-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeVirtualGateways API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describevirtualgateways-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeVirtualInterfaces API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-describevirtualinterfaces-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DisassociateConnectionFromLag API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-disassociateconnectionfromlag-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DisassociateMacSecKey API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-disassociatemacseckey-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ListVirtualInterfaceTestHistory API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-listvirtualinterfacetesthistory-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.StartBgpFailoverTest API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-startbgpfailovertest-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.StopBgpFailoverTest API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-stopbgpfailovertest-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.TagResource API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-tagresource-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UntagResource API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-untagresource-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateConnection API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-updateconnection-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateDirectConnectGateway API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-updatedirectconnectgateway-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateDirectConnectGatewayAssociation API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-updatedirectconnectgatewayassociation-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateLag API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-updatelag-api
- collection_type: postman
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateVirtualInterfaceAttributes API'
  slug: postman-amazon-direct-connect-x-amz-target-overtureservice-updatevirtualinterfaceattributes-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-acceptdirectconnectgatewayassociationproposal-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocateConnectionOnInterconnect API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-allocateconnectiononinterconnect-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocateHostedConnection API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-allocatehostedconnection-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocatePrivateVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-allocateprivatevirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocatePublicVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-allocatepublicvirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AllocateTransitVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-allocatetransitvirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AssociateConnectionWithLag API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-associateconnectionwithlag-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AssociateHostedConnection API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-associatehostedconnection-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AssociateMacSecKey API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-associatemacseckey-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AssociateVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-associatevirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmConnection API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-confirmconnection-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmCustomerAgreement API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-confirmcustomeragreement-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmPrivateVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-confirmprivatevirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmPublicVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-confirmpublicvirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ConfirmTransitVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-confirmtransitvirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateBGPPeer API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createbgppeer-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateConnection API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createconnection-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateDirectConnectGateway API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createdirectconnectgateway-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateDirectConnectGatewayAssociation API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createdirectconnectgatewayassociation-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateDirectConnectGatewayAssociationProposal API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createdirectconnectgatewayassociationproposal-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateInterconnect API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createinterconnect-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateLag API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createlag-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreatePrivateVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createprivatevirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreatePublicVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createpublicvirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.CreateTransitVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-createtransitvirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteBGPPeer API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-deletebgppeer-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteConnection API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-deleteconnection-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteDirectConnectGateway API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-deletedirectconnectgateway-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteDirectConnectGatewayAssociation API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-deletedirectconnectgatewayassociation-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteDirectConnectGatewayAssociationProposal API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-deletedirectconnectgatewayassociationproposal-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteInterconnect API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-deleteinterconnect-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteLag API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-deletelag-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DeleteVirtualInterface API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-deletevirtualinterface-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeConnectionLoa API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describeconnectionloa-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeConnections API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describeconnections-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeConnectionsOnInterconnect API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describeconnectionsoninterconnect-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeCustomerMetadata API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describecustomermetadata-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeDirectConnectGatewayAssociationProposals API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describedirectconnectgatewayassociationproposals-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeDirectConnectGatewayAssociations API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describedirectconnectgatewayassociations-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeDirectConnectGatewayAttachments API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describedirectconnectgatewayattachments-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeDirectConnectGateways API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describedirectconnectgateways-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeHostedConnections API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describehostedconnections-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeInterconnectLoa API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describeinterconnectloa-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeInterconnects API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describeinterconnects-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeLags API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describelags-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeLoa API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describeloa-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeLocations API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describelocations-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeRouterConfiguration API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describerouterconfiguration-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeTags API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describetags-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeVirtualGateways API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describevirtualgateways-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DescribeVirtualInterfaces API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-describevirtualinterfaces-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DisassociateConnectionFromLag API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-disassociateconnectionfromlag-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.DisassociateMacSecKey API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-disassociatemacseckey-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.ListVirtualInterfaceTestHistory API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-listvirtualinterfacetesthistory-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.StartBgpFailoverTest API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-startbgpfailovertest-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.StopBgpFailoverTest API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-stopbgpfailovertest-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.TagResource API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-tagresource-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UntagResource API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-untagresource-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateConnection API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-updateconnection-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateDirectConnectGateway API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-updatedirectconnectgateway-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateDirectConnectGatewayAssociation API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-updatedirectconnectgatewayassociation-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateLag API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-updatelag-api
- collection_type: open
  name: 'AWS Direct Connect #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.AcceptDirectConnectGatewayAssociationProposal #X Amz Target=OvertureService.UpdateVirtualInterfaceAttributes API'
  slug: open-amazon-direct-connect-x-amz-target-overtureservice-updatevirtualinterfaceattributes-api
common:
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/rules/amazon-direct-connect-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-direct-connect-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/rules/amazon-direct-connect-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-direct-connect-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/rules/amazon-direct-connect-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-direct-connect-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/vocabulary/amazon-direct-connect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-direct-connect-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/data-model/amazon-direct-connect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-direct-connect-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-direct-connect/cli/amazon-direct-connect-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-direct-connect-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/conventions/amazon-direct-connect-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-direct-connect-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/conventions/amazon-direct-connect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-direct-connect-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  href: https://artifacts.apis.io/amazon-direct-connect/lifecycle/amazon-direct-connect-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-direct-connect-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/lifecycle/amazon-direct-connect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-direct-connect-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/errors/amazon-direct-connect-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-direct-connect-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/errors/amazon-direct-connect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-direct-connect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/conformance/amazon-direct-connect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-direct-connect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-direct-connect/llms/amazon-direct-connect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-direct-connect-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-direct-connect/well-known/amazon-direct-connect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-direct-connect-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-direct-connect/well-known/amazon-direct-connect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-direct-connect-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-direct-connect/hosts/amazon-direct-connect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-direct-connect-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-direct-connect/vendors/amazon-direct-connect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-direct-connect-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-direct-connect/packages/amazon-direct-connect-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-direct-connect-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-direct-connect/packages/amazon-direct-connect-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-direct-connect-packages.yml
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
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: operate
  href: https://artifacts.apis.io/amazon-direct-connect/rate-limits/amazon-direct-connect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-direct-connect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-direct-connect/finops/amazon-direct-connect-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-direct-connect-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/directconnect/pricing/pay-as-you-go/
- group: commercial
  href: https://artifacts.apis.io/amazon-direct-connect/plans/amazon-direct-connect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-direct-connect-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-direct-connect/capabilities/amazon-direct-connect-capability-edges.yml
  title: Amazon Direct Connect Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-direct-connect-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-direct-connect/overview
- group: agent
  href: https://artifacts.apis.io/amazon-direct-connect/agentic-access/amazon-direct-connect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-direct-connect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-direct-connect/security/amazon-direct-connect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-direct-connect-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-direct-connect/security/amazon-direct-connect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-direct-connect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-direct-connect/security/amazon-direct-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-direct-connect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-direct-connect/authentication/amazon-direct-connect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-direct-connect-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/directconnect/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/directconnect/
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
  url: https://aws.amazon.com/support/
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
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-direct-connect
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/rules/amazon-direct-connect-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-direct-connect-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-direct-connect/vocabulary/amazon-direct-connect-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-direct-connect-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-direct-connect/terms/amazon-direct-connect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-direct-connect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-direct-connect/privacy/amazon-direct-connect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-direct-connect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-direct-connect/compliance/amazon-direct-connect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-direct-connect-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-direct-connect/eligibility/amazon-direct-connect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-direct-connect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-direct-connect/ai-preferences/amazon-direct-connect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-direct-connect-ai-preferences.yml
created: '2024-01-15'
description: AWS Direct Connect links your internal network to an AWS Direct Connect location over a standard Ethernet fiber-optic cable. With this connection, you can create virtual interfaces directly to public AWS services or to Amazon VPC, bypassing internet service providers in your network path. An AWS Direct Connect location provides access to AWS in the region with which it is associated, providing reduced network costs, increased bandwidth throughput, and a more consistent network experience.
examples:
- key_count: 4
  name: Amazon Direct Connect Associated Gateway Example
  slug: amazon-direct-connect-associated-gateway-example
- key_count: 10
  name: Amazon Direct Connect Bgp Peer Example
  slug: amazon-direct-connect-bgp-peer-example
- key_count: 22
  name: Amazon Direct Connect Connection Example
  slug: amazon-direct-connect-connection-example
- key_count: 2
  name: Amazon Direct Connect Customer Agreement Example
  slug: amazon-direct-connect-customer-agreement-example
- key_count: 10
  name: Amazon Direct Connect Direct Connect Gateway Association Example
  slug: amazon-direct-connect-direct-connect-gateway-association-example
- key_count: 7
  name: Amazon Direct Connect Direct Connect Gateway Attachment Example
  slug: amazon-direct-connect-direct-connect-gateway-attachment-example
- key_count: 6
  name: Amazon Direct Connect Direct Connect Gateway Example
  slug: amazon-direct-connect-direct-connect-gateway-example
- key_count: 15
  name: Amazon Direct Connect Interconnect Example
  slug: amazon-direct-connect-interconnect-example
- key_count: 21
  name: Amazon Direct Connect Lag Example
  slug: amazon-direct-connect-lag-example
- key_count: 6
  name: Amazon Direct Connect Location Example
  slug: amazon-direct-connect-location-example
- key_count: 12
  name: Amazon Direct Connect New Private Virtual Interface Example
  slug: amazon-direct-connect-new-private-virtual-interface-example
- key_count: 9
  name: Amazon Direct Connect New Public Virtual Interface Example
  slug: amazon-direct-connect-new-public-virtual-interface-example
- key_count: 11
  name: Amazon Direct Connect New Transit Virtual Interface Example
  slug: amazon-direct-connect-new-transit-virtual-interface-example
- key_count: 2
  name: Amazon Direct Connect Resource Tag Example
  slug: amazon-direct-connect-resource-tag-example
- key_count: 1
  name: Amazon Direct Connect Route Filter Prefix Example
  slug: amazon-direct-connect-route-filter-prefix-example
- key_count: 2
  name: Amazon Direct Connect Tag Example
  slug: amazon-direct-connect-tag-example
- key_count: 2
  name: Amazon Direct Connect Virtual Gateway Example
  slug: amazon-direct-connect-virtual-gateway-example
- key_count: 26
  name: Amazon Direct Connect Virtual Interface Example
  slug: amazon-direct-connect-virtual-interface-example
- key_count: 8
  name: Amazon Direct Connect Virtual Interface Test History Example
  slug: amazon-direct-connect-virtual-interface-test-history-example
features:
- description: Provides dedicated private connectivity with consistent bandwidth from 50 Mbps to 100 Gbps directly to AWS data centers.
  name: Dedicated Physical Connections
- description: Create private virtual interfaces for direct access to Amazon VPC without traversing the public internet.
  name: Private Virtual Interfaces
- description: Create public virtual interfaces to access all AWS public services using private bandwidth.
  name: Public Virtual Interfaces
- description: Create transit virtual interfaces to connect to AWS Transit Gateway for centralized hub-and-spoke connectivity.
  name: Transit Virtual Interfaces
- description: Use gateways to connect to multiple VPCs across different regions through a single Direct Connect connection.
  name: Direct Connect Gateways
- description: Bundle multiple connections into a LAG to increase bandwidth and improve redundancy with active-active failover.
  name: Link Aggregation Groups
- description: Purchase sub-1G and 1G connections through Direct Connect partners for flexible capacity options.
  name: Hosted Connections
- description: Secure point-to-point Ethernet connections with 802.1AE MACsec encryption for data-in-transit security.
  name: MACsec Encryption
finops:
- has_sources: true
  method: derived
  name: Amazon Direct Connect Finops
  primary_unit: port hour
  service_category: ''
  slug: amazon-direct-connect-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Connect directly to private VPC subnets using private virtual interfaces without internet exposure.
  name: Amazon VPC
- description: Use transit virtual interfaces to connect multiple VPCs and VPNs through a single gateway hub.
  name: AWS Transit Gateway
- description: Purchase hosted connections and virtual interfaces through AWS Direct Connect delivery partners worldwide.
  name: AWS Direct Connect Partners
- description: Automate Direct Connect resource provisioning using CloudFormation templates for infrastructure as code.
  name: AWS CloudFormation
- description: Use Direct Connect for private DNS resolution between on-premises and AWS environments.
  name: Amazon Route 53 Resolver
json_schemas:
- name: AllocateConnectionOnInterconnectRequest
  property_count: 5
  slug: amazon-direct-connect-allocate-connection-on-interconnect-request
- name: AllocateHostedConnectionRequest
  property_count: 6
  slug: amazon-direct-connect-allocate-hosted-connection-request
- name: AssociatedGateway
  property_count: 4
  slug: amazon-direct-connect-associated-gateway
- name: BGPPeer
  property_count: 10
  slug: amazon-direct-connect-bgp-peer
- name: ConfirmPrivateVirtualInterfaceResponse
  property_count: 1
  slug: amazon-direct-connect-confirm-private-virtual-interface-response
- name: ConfirmPublicVirtualInterfaceResponse
  property_count: 1
  slug: amazon-direct-connect-confirm-public-virtual-interface-response
- name: Connection
  property_count: 22
  slug: amazon-direct-connect-connection
- name: CreateResiliencyGroupRequest
  property_count: 4
  slug: amazon-direct-connect-create-resiliency-group-request
- name: CustomerAgreement
  property_count: 2
  slug: amazon-direct-connect-customer-agreement
- name: DeleteResiliencyGroupRequest
  property_count: 1
  slug: amazon-direct-connect-delete-resiliency-group-request
- name: DirectConnectGatewayAssociation
  property_count: 10
  slug: amazon-direct-connect-direct-connect-gateway-association
- name: DirectConnectGatewayAttachment
  property_count: 7
  slug: amazon-direct-connect-direct-connect-gateway-attachment
- name: DirectConnectGateway
  property_count: 6
  slug: amazon-direct-connect-direct-connect-gateway
- name: GetResiliencyGroupRequest
  property_count: 1
  slug: amazon-direct-connect-get-resiliency-group-request
- name: Interconnect
  property_count: 15
  slug: amazon-direct-connect-interconnect
- name: Lag
  property_count: 21
  slug: amazon-direct-connect-lag
- name: ListResiliencyGroupsRequest
  property_count: 2
  slug: amazon-direct-connect-list-resiliency-groups-request
- name: ListResiliencyGroupsResult
  property_count: 2
  slug: amazon-direct-connect-list-resiliency-groups-result
- name: Location
  property_count: 6
  slug: amazon-direct-connect-location
- name: NewPrivateVirtualInterface
  property_count: 12
  slug: amazon-direct-connect-new-private-virtual-interface
- name: NewPublicVirtualInterface
  property_count: 9
  slug: amazon-direct-connect-new-public-virtual-interface
- name: NewTransitVirtualInterface
  property_count: 11
  slug: amazon-direct-connect-new-transit-virtual-interface
- name: ResourceTag
  property_count: 2
  slug: amazon-direct-connect-resource-tag
- name: RouteFilterPrefix
  property_count: 1
  slug: amazon-direct-connect-route-filter-prefix
- name: Tag
  property_count: 2
  slug: amazon-direct-connect-tag
- name: UpdateResiliencyGroupRequest
  property_count: 3
  slug: amazon-direct-connect-update-resiliency-group-request
- name: VirtualGateway
  property_count: 2
  slug: amazon-direct-connect-virtual-gateway
- name: VirtualInterface
  property_count: 26
  slug: amazon-direct-connect-virtual-interface
- name: VirtualInterfaceTestHistory
  property_count: 8
  slug: amazon-direct-connect-virtual-interface-test-history
json_structures:
- name: Amazon Direct Connect Associated Gateway Structure
  property_count: 4
  slug: amazon-direct-connect-associated-gateway-structure
- name: Amazon Direct Connect Bgp Peer Structure
  property_count: 10
  slug: amazon-direct-connect-bgp-peer-structure
- name: Amazon Direct Connect Connection Structure
  property_count: 22
  slug: amazon-direct-connect-connection-structure
- name: Amazon Direct Connect Customer Agreement Structure
  property_count: 2
  slug: amazon-direct-connect-customer-agreement-structure
- name: Amazon Direct Connect Direct Connect Gateway Association Structure
  property_count: 10
  slug: amazon-direct-connect-direct-connect-gateway-association-structure
- name: Amazon Direct Connect Direct Connect Gateway Attachment Structure
  property_count: 7
  slug: amazon-direct-connect-direct-connect-gateway-attachment-structure
- name: Amazon Direct Connect Direct Connect Gateway Structure
  property_count: 6
  slug: amazon-direct-connect-direct-connect-gateway-structure
- name: Amazon Direct Connect Interconnect Structure
  property_count: 15
  slug: amazon-direct-connect-interconnect-structure
- name: Amazon Direct Connect Lag Structure
  property_count: 21
  slug: amazon-direct-connect-lag-structure
- name: Amazon Direct Connect Location Structure
  property_count: 6
  slug: amazon-direct-connect-location-structure
- name: Amazon Direct Connect New Private Virtual Interface Structure
  property_count: 12
  slug: amazon-direct-connect-new-private-virtual-interface-structure
- name: Amazon Direct Connect New Public Virtual Interface Structure
  property_count: 9
  slug: amazon-direct-connect-new-public-virtual-interface-structure
- name: Amazon Direct Connect New Transit Virtual Interface Structure
  property_count: 11
  slug: amazon-direct-connect-new-transit-virtual-interface-structure
- name: Amazon Direct Connect Resource Tag Structure
  property_count: 2
  slug: amazon-direct-connect-resource-tag-structure
- name: Amazon Direct Connect Route Filter Prefix Structure
  property_count: 1
  slug: amazon-direct-connect-route-filter-prefix-structure
- name: Amazon Direct Connect Tag Structure
  property_count: 2
  slug: amazon-direct-connect-tag-structure
- name: Amazon Direct Connect Virtual Gateway Structure
  property_count: 2
  slug: amazon-direct-connect-virtual-gateway-structure
- name: Amazon Direct Connect Virtual Interface Structure
  property_count: 26
  slug: amazon-direct-connect-virtual-interface-structure
- name: Amazon Direct Connect Virtual Interface Test History Structure
  property_count: 8
  slug: amazon-direct-connect-virtual-interface-test-history-structure
jsonld:
- class_count: 19
  name: Amazon Direct Connect Context
  property_count: 85
  slug: amazon-direct-connect-context
layout: provider
modified: '2026-05-19'
name: Amazon Direct Connect
nav: Providers
network: true
overview: 'Amazon Direct Connect is listed with 3 APIs on the [APIs.io](https://apis.io/) network: AWS Direct Connect API, Direct Connect Operations API, and Direct Connect Resiliency Group API. Tagged areas include Amazon Web Services, Dedicated Connection, Direct Connect, Hybrid Cloud, and Networking.


  The Amazon Direct Connect catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Direct Connect''s developer surface includes sandbox, CLI, getting-started guide, pricing, authentication, developer portal, documentation, and 50 more developer resources.'
plans:
- name: Amazon Direct Connect Plans Pricing
  plan_count: 19
  slug: amazon-direct-connect-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 7
  name: Amazon Direct Connect Rate Limits
  slug: amazon-direct-connect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Direct Connect — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-direct-connect-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon Direct Connect API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: amazon-direct-connect-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon Direct Connect API Rules
  rule_count: 22
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 7
  slug: amazon-direct-connect-spectral-rules
score:
  band: exemplar
  composite: 80.0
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
    base: 77.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.96
  coverage:
    artifact_dirs: 46
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 76.3
    discoverability: 91.1
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 80.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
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
screenshot: https://apis.io/screenshots/amazon-direct-connect/amazon-direct-connect-2026-06-20T171629.png
security:
- kind: authentication
  name: Amazon Direct Connect Authentication
  slug: amazon-direct-connect-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Direct Connect Domain Security
  slug: amazon-direct-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Direct Connect Vulnerability Disclosure
  slug: amazon-direct-connect-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Direct Connect Trust Center
  slug: amazon-direct-connect-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-direct-connect
tags:
- Amazon Web Services
- Dedicated Connection
- Direct Connect
- Hybrid Cloud
- Networking
use_cases:
- description: Establish private, high-bandwidth connections between on-premises data centers and AWS for consistent hybrid workloads.
  name: Hybrid Cloud Connectivity
- description: Transfer large datasets to AWS efficiently using dedicated connections that offer higher throughput than internet-based transfers.
  name: Data Migration
- description: Run latency-sensitive applications that require consistent, predictable network performance to AWS services.
  name: Latency-Sensitive Applications
- description: Meet regulatory requirements that mandate private network connections rather than internet-based access to cloud resources.
  name: Compliance and Security
- description: Create reliable backup and DR connections to AWS for on-premises infrastructure with predictable bandwidth for replication.
  name: Backup and Disaster Recovery
website: https://aws.amazon.com/directconnect/
---
