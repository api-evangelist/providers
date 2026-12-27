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
    cli: half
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Amazon Global Accelerator Agentic Access
  operation_count: 62
  slug: amazon-global-accelerator-agentic-access
  summary_line: 62 operations · 49 acting
api_count: 3
apis:
- baseURL: https://globalaccelerator.amazonaws.com
  baseurl_source: declared
  description: The AWS Global Accelerator API from Amazon Global Accelerator — 49 operation(s) for aws global accelerator.
  name: Amazon Global Accelerator AWS Global Accelerator API
  phrasing_intents:
  - id: AddCustomRoutingEndpoints
    intent: Add VPC subnet endpoints to a custom routing accelerator
    question: How do I attach a VPC subnet to a custom routing accelerator?
  - id: RemoveCustomRoutingEndpoints
    intent: Remove endpoints from a custom routing accelerator
    question: How do I unassign a subnet from a custom routing accelerator?
  - id: AddEndpoints
    intent: Add endpoints to an endpoint group
    question: How do I add endpoints to an endpoint group?
  - id: RemoveEndpoints
    intent: Remove endpoints from a standard endpoint group
    question: How do I take load balancers or EC2 instances out of a standard accelerator's endpoint group?
  - id: AdvertiseByoipCidr
    intent: Advertise a BYOIP address range
    question: How do I start routing traffic to an address range I brought in with BYOIP?
  - id: AllowCustomRoutingTraffic
    intent: Allow traffic to destinations in a custom routing endpoint
    question: How do I let a custom routing accelerator send traffic to specific EC2 instances?
  - id: DenyCustomRoutingTraffic
    intent: Block traffic to destinations in a custom routing endpoint
    question: How do I stop a custom routing accelerator from sending traffic to certain EC2 instances?
  - id: DeprovisionByoipCidr
    intent: Release a BYOIP address range
    question: How do I release an address range I brought in with BYOIP?
  phrasing_ops: 49
  slug: amazon-global-accelerator-aws-global-accelerator-api
- baseURL: https://globalaccelerator.amazonaws.com
  baseurl_source: declared
  description: The Global Accelerator Cross Account Attachment API from Amazon Global Accelerator — 5 operation(s) for global accelerator cross account attachment.
  name: Amazon Global Accelerator Global Accelerator Cross Account Attachment API
  phrasing_intents:
  - id: CreateCrossAccountAttachment
    intent: Create a cross-account attachment
    question: How do I let another account work with my Global Accelerator resources?
  - id: DeleteCrossAccountAttachment
    intent: Delete a cross-account attachment
    question: How do I revoke another account's access to my resources?
  - id: DescribeCrossAccountAttachment
    intent: Describe a cross-account attachment
    question: Which principals and resources does an attachment include?
  - id: ListCrossAccountAttachments
    intent: List cross-account attachments
    question: What cross-account attachments have I created?
  - id: UpdateCrossAccountAttachment
    intent: Update a cross-account attachment
    question: How do I add a principal to an existing attachment?
  phrasing_ops: 5
  slug: amazon-global-accelerator-cross-account-attachment-api
- baseURL: https://globalaccelerator.amazonaws.com
  baseurl_source: declared
  description: The Global Accelerator Operations API from Amazon Global Accelerator — 2 operation(s) for global accelerator operations.
  name: Amazon Global Accelerator Global Accelerator Operations API
  phrasing_intents:
  - id: AdvertiseByoipCidr
    intent: Advertise a BYOIP address range
    question: How do I start routing traffic to my own IP address range through Global Accelerator?
  - id: AllowCustomRoutingTraffic
    intent: Allow custom routing traffic to EC2 instances
    question: How do I let custom routing traffic reach specific EC2 instances in a subnet?
  - id: DenyCustomRoutingTraffic
    intent: Deny traffic to a custom routing endpoint
    question: How do I block traffic to certain EC2 instance ports in a custom routing subnet?
  - id: DeprovisionByoipCidr
    intent: Release a BYOIP address range
    question: How do I release an IP address range I provisioned for BYOIP?
  - id: ProvisionByoipCidr
    intent: Provision a BYOIP address range
    question: How do I provision my own IP address range for use with Global Accelerator?
  - id: WithdrawByoipCidr
    intent: Stop advertising a BYOIP address range
    question: How do I stop advertising my own IP address range through Global Accelerator?
  - id: ListCrossAccountResourceAccounts
    intent: List accounts with cross-account resources
    question: Which AWS accounts have cross-account resources I can use with Global Accelerator?
  - id: ListCrossAccountResources
    intent: List cross-account resources
    question: What cross-account resources are available to me?
  phrasing_ops: 8
  slug: amazon-global-accelerator-operations-api
artifact_total: 638
collections:
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-addcustomroutingendpoints-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddEndpoints API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-addendpoints-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AdvertiseByoipCidr API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-advertisebyoipcidr-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AllowCustomRoutingTraffic API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-allowcustomroutingtraffic-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateAccelerator API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createaccelerator-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateCustomRoutingAccelerator API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createcustomroutingaccelerator-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateCustomRoutingEndpointGroup API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createcustomroutingendpointgroup-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateCustomRoutingListener API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createcustomroutinglistener-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateEndpointGroup API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createendpointgroup-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateListener API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createlistener-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteAccelerator API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deleteaccelerator-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteCustomRoutingAccelerator API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deletecustomroutingaccelerator-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteCustomRoutingEndpointGroup API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deletecustomroutingendpointgroup-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteCustomRoutingListener API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deletecustomroutinglistener-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteEndpointGroup API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deleteendpointgroup-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteListener API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deletelistener-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DenyCustomRoutingTraffic API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-denycustomroutingtraffic-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeprovisionByoipCidr API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deprovisionbyoipcidr-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeAccelerator API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describeaccelerator-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeAcceleratorAttributes API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describeacceleratorattributes-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeCustomRoutingAccelerator API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describecustomroutingaccelerator-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeCustomRoutingAcceleratorAttributes API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describecustomroutingacceleratorattributes-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeCustomRoutingEndpointGroup API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describecustomroutingendpointgroup-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeCustomRoutingListener API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describecustomroutinglistener-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeEndpointGroup API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describeendpointgroup-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeListener API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describelistener-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListAccelerators API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listaccelerators-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListByoipCidrs API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listbyoipcidrs-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingAccelerators API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutingaccelerators-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingEndpointGroups API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutingendpointgroups-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingListeners API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutinglisteners-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingPortMappings API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutingportmappings-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingPortMappingsByDestination API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutingportmappingsbydestination-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListEndpointGroups API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listendpointgroups-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListListeners API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listlisteners-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListTagsForResource API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listtagsforresource-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ProvisionByoipCidr API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-provisionbyoipcidr-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.RemoveCustomRoutingEndpoints API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-removecustomroutingendpoints-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.RemoveEndpoints API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-removeendpoints-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.TagResource API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-tagresource-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UntagResource API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-untagresource-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateAccelerator API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updateaccelerator-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateAcceleratorAttributes API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updateacceleratorattributes-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateCustomRoutingAccelerator API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updatecustomroutingaccelerator-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateCustomRoutingAcceleratorAttributes API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updatecustomroutingacceleratorattributes-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateCustomRoutingListener API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updatecustomroutinglistener-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateEndpointGroup API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updateendpointgroup-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateListener API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updatelistener-api
- collection_type: postman
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.WithdrawByoipCidr API'
  slug: postman-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-withdrawbyoipcidr-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-addcustomroutingendpoints-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddEndpoints API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-addendpoints-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AdvertiseByoipCidr API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-advertisebyoipcidr-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AllowCustomRoutingTraffic API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-allowcustomroutingtraffic-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateAccelerator API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createaccelerator-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateCustomRoutingAccelerator API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createcustomroutingaccelerator-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateCustomRoutingEndpointGroup API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createcustomroutingendpointgroup-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateCustomRoutingListener API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createcustomroutinglistener-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateEndpointGroup API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createendpointgroup-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.CreateListener API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-createlistener-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteAccelerator API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deleteaccelerator-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteCustomRoutingAccelerator API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deletecustomroutingaccelerator-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteCustomRoutingEndpointGroup API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deletecustomroutingendpointgroup-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteCustomRoutingListener API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deletecustomroutinglistener-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteEndpointGroup API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deleteendpointgroup-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeleteListener API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deletelistener-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DenyCustomRoutingTraffic API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-denycustomroutingtraffic-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DeprovisionByoipCidr API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-deprovisionbyoipcidr-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeAccelerator API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describeaccelerator-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeAcceleratorAttributes API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describeacceleratorattributes-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeCustomRoutingAccelerator API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describecustomroutingaccelerator-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeCustomRoutingAcceleratorAttributes API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describecustomroutingacceleratorattributes-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeCustomRoutingEndpointGroup API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describecustomroutingendpointgroup-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeCustomRoutingListener API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describecustomroutinglistener-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeEndpointGroup API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describeendpointgroup-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.DescribeListener API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-describelistener-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListAccelerators API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listaccelerators-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListByoipCidrs API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listbyoipcidrs-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingAccelerators API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutingaccelerators-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingEndpointGroups API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutingendpointgroups-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingListeners API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutinglisteners-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingPortMappings API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutingportmappings-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListCustomRoutingPortMappingsByDestination API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listcustomroutingportmappingsbydestination-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListEndpointGroups API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listendpointgroups-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListListeners API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listlisteners-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ListTagsForResource API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-listtagsforresource-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.ProvisionByoipCidr API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-provisionbyoipcidr-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.RemoveCustomRoutingEndpoints API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-removecustomroutingendpoints-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.RemoveEndpoints API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-removeendpoints-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.TagResource API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-tagresource-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UntagResource API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-untagresource-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateAccelerator API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updateaccelerator-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateAcceleratorAttributes API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updateacceleratorattributes-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateCustomRoutingAccelerator API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updatecustomroutingaccelerator-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateCustomRoutingAcceleratorAttributes API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updatecustomroutingacceleratorattributes-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateCustomRoutingListener API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updatecustomroutinglistener-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateEndpointGroup API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updateendpointgroup-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.UpdateListener API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-updatelistener-api
- collection_type: open
  name: 'AWS Global Accelerator #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.AddCustomRoutingEndpoints #X Amz Target=GlobalAccelerator V20180706.WithdrawByoipCidr API'
  slug: open-amazon-global-accelerator-x-amz-target-globalaccelerator-v20180706-withdrawbyoipcidr-api
- collection_type: open
  name: AWS Global Accelerator
  slug: open-amazon-global-accelerator
common:
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/rules/amazon-global-accelerator-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-global-accelerator-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/rules/amazon-global-accelerator-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-global-accelerator-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/rules/amazon-global-accelerator-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-global-accelerator-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/vocabulary/amazon-global-accelerator-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-global-accelerator-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/data-model/amazon-global-accelerator-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-global-accelerator-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-global-accelerator/cli/amazon-global-accelerator-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-global-accelerator-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/conventions/amazon-global-accelerator-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-global-accelerator-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/conventions/amazon-global-accelerator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-global-accelerator-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/lifecycle/amazon-global-accelerator-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-global-accelerator-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/errors/amazon-global-accelerator-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-global-accelerator-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/conformance/amazon-global-accelerator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-global-accelerator-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-global-accelerator/llms/amazon-global-accelerator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-global-accelerator-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-global-accelerator/well-known/amazon-global-accelerator-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-global-accelerator-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-global-accelerator/well-known/amazon-global-accelerator-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-global-accelerator-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-global-accelerator/hosts/amazon-global-accelerator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-global-accelerator-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-global-accelerator/vendors/amazon-global-accelerator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-global-accelerator-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: auth
  href: https://artifacts.apis.io/amazon-global-accelerator/security/amazon-global-accelerator-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-global-accelerator-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/amazon-global-accelerator/rate-limits/amazon-global-accelerator-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-global-accelerator-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-global-accelerator/finops/amazon-global-accelerator-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-global-accelerator-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/global-accelerator/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-global-accelerator/plans/amazon-global-accelerator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-global-accelerator-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/global-accelerator/
- group: other
  href: https://artifacts.apis.io/amazon-global-accelerator/capabilities/amazon-global-accelerator-capability-edges.yml
  title: Amazon Global Accelerator Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-global-accelerator-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-global-accelerator/overview
- group: agent
  href: https://artifacts.apis.io/amazon-global-accelerator/agentic-access/amazon-global-accelerator-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-global-accelerator-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-global-accelerator/security/amazon-global-accelerator-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-global-accelerator-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-global-accelerator/security/amazon-global-accelerator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-global-accelerator-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-global-accelerator/authentication/amazon-global-accelerator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-global-accelerator-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://console.aws.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/global-accelerator/latest/dg/getting-started.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/global-accelerator/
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
  url: https://console.aws.amazon.com/globalaccelerator
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/rules/amazon-global-accelerator-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-global-accelerator-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-global-accelerator/vocabulary/amazon-global-accelerator-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-global-accelerator-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-global-accelerator/terms/amazon-global-accelerator-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-global-accelerator-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-global-accelerator/privacy/amazon-global-accelerator-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-global-accelerator-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/amazon-global-accelerator/ai-preferences/amazon-global-accelerator-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-global-accelerator-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-global-accelerator/data-license/amazon-global-accelerator-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-global-accelerator-data-license.yml
created: '2024-01-15'
description: Amazon Global Accelerator is a networking service that improves the performance and availability of applications with local or global users. It provides static IP addresses that act as a fixed entry point to your applications and uses the AWS global network to optimize the path from users to applications, improving performance by up to 60%.
examples:
- key_count: 8
  name: Amazon Global Accelerator Example
  slug: amazon-global-accelerator-example
- key_count: 3
  name: Global Accelerator Accelerator Attributes Example
  slug: global-accelerator-accelerator-attributes-example
- key_count: 2
  name: Global Accelerator Accelerator Event Example
  slug: global-accelerator-accelerator-event-example
- key_count: 8
  name: Global Accelerator Accelerator Example
  slug: global-accelerator-accelerator-example
- key_count: 2
  name: Global Accelerator Add Custom Routing Endpoints Request Example
  slug: global-accelerator-add-custom-routing-endpoints-request-example
- key_count: 2
  name: Global Accelerator Add Custom Routing Endpoints Response Example
  slug: global-accelerator-add-custom-routing-endpoints-response-example
- key_count: 2
  name: Global Accelerator Add Endpoints Request Example
  slug: global-accelerator-add-endpoints-request-example
- key_count: 2
  name: Global Accelerator Add Endpoints Response Example
  slug: global-accelerator-add-endpoints-response-example
- key_count: 1
  name: Global Accelerator Advertise Byoip Cidr Request Example
  slug: global-accelerator-advertise-byoip-cidr-request-example
- key_count: 1
  name: Global Accelerator Advertise Byoip Cidr Response Example
  slug: global-accelerator-advertise-byoip-cidr-response-example
- key_count: 5
  name: Global Accelerator Allow Custom Routing Traffic Request Example
  slug: global-accelerator-allow-custom-routing-traffic-request-example
- key_count: 2
  name: Global Accelerator Byoip Cidr Event Example
  slug: global-accelerator-byoip-cidr-event-example
- key_count: 3
  name: Global Accelerator Byoip Cidr Example
  slug: global-accelerator-byoip-cidr-example
- key_count: 2
  name: Global Accelerator Cidr Authorization Context Example
  slug: global-accelerator-cidr-authorization-context-example
- key_count: 6
  name: Global Accelerator Create Accelerator Request Example
  slug: global-accelerator-create-accelerator-request-example
- key_count: 1
  name: Global Accelerator Create Accelerator Response Example
  slug: global-accelerator-create-accelerator-response-example
- key_count: 6
  name: Global Accelerator Create Custom Routing Accelerator Request Example
  slug: global-accelerator-create-custom-routing-accelerator-request-example
- key_count: 1
  name: Global Accelerator Create Custom Routing Accelerator Response Example
  slug: global-accelerator-create-custom-routing-accelerator-response-example
- key_count: 4
  name: Global Accelerator Create Custom Routing Endpoint Group Request Example
  slug: global-accelerator-create-custom-routing-endpoint-group-request-example
- key_count: 1
  name: Global Accelerator Create Custom Routing Endpoint Group Response Example
  slug: global-accelerator-create-custom-routing-endpoint-group-response-example
- key_count: 3
  name: Global Accelerator Create Custom Routing Listener Request Example
  slug: global-accelerator-create-custom-routing-listener-request-example
- key_count: 1
  name: Global Accelerator Create Custom Routing Listener Response Example
  slug: global-accelerator-create-custom-routing-listener-response-example
- key_count: 8
  name: Global Accelerator Create Endpoint Group Request Example
  slug: global-accelerator-create-endpoint-group-request-example
- key_count: 1
  name: Global Accelerator Create Endpoint Group Response Example
  slug: global-accelerator-create-endpoint-group-response-example
- key_count: 5
  name: Global Accelerator Create Listener Request Example
  slug: global-accelerator-create-listener-request-example
- key_count: 1
  name: Global Accelerator Create Listener Response Example
  slug: global-accelerator-create-listener-response-example
- key_count: 3
  name: Global Accelerator Custom Routing Accelerator Attributes Example
  slug: global-accelerator-custom-routing-accelerator-attributes-example
- key_count: 8
  name: Global Accelerator Custom Routing Accelerator Example
  slug: global-accelerator-custom-routing-accelerator-example
- key_count: 3
  name: Global Accelerator Custom Routing Destination Configuration Example
  slug: global-accelerator-custom-routing-destination-configuration-example
- key_count: 3
  name: Global Accelerator Custom Routing Destination Description Example
  slug: global-accelerator-custom-routing-destination-description-example
- key_count: 1
  name: Global Accelerator Custom Routing Endpoint Configuration Example
  slug: global-accelerator-custom-routing-endpoint-configuration-example
- key_count: 1
  name: Global Accelerator Custom Routing Endpoint Description Example
  slug: global-accelerator-custom-routing-endpoint-description-example
- key_count: 4
  name: Global Accelerator Custom Routing Endpoint Group Example
  slug: global-accelerator-custom-routing-endpoint-group-example
- key_count: 2
  name: Global Accelerator Custom Routing Listener Example
  slug: global-accelerator-custom-routing-listener-example
- key_count: 1
  name: Global Accelerator Delete Accelerator Request Example
  slug: global-accelerator-delete-accelerator-request-example
- key_count: 1
  name: Global Accelerator Delete Custom Routing Accelerator Request Example
  slug: global-accelerator-delete-custom-routing-accelerator-request-example
- key_count: 1
  name: Global Accelerator Delete Custom Routing Endpoint Group Request Example
  slug: global-accelerator-delete-custom-routing-endpoint-group-request-example
- key_count: 1
  name: Global Accelerator Delete Custom Routing Listener Request Example
  slug: global-accelerator-delete-custom-routing-listener-request-example
- key_count: 1
  name: Global Accelerator Delete Endpoint Group Request Example
  slug: global-accelerator-delete-endpoint-group-request-example
- key_count: 1
  name: Global Accelerator Delete Listener Request Example
  slug: global-accelerator-delete-listener-request-example
- key_count: 5
  name: Global Accelerator Deny Custom Routing Traffic Request Example
  slug: global-accelerator-deny-custom-routing-traffic-request-example
- key_count: 1
  name: Global Accelerator Deprovision Byoip Cidr Request Example
  slug: global-accelerator-deprovision-byoip-cidr-request-example
- key_count: 1
  name: Global Accelerator Deprovision Byoip Cidr Response Example
  slug: global-accelerator-deprovision-byoip-cidr-response-example
- key_count: 1
  name: Global Accelerator Describe Accelerator Attributes Request Example
  slug: global-accelerator-describe-accelerator-attributes-request-example
- key_count: 1
  name: Global Accelerator Describe Accelerator Attributes Response Example
  slug: global-accelerator-describe-accelerator-attributes-response-example
- key_count: 1
  name: Global Accelerator Describe Accelerator Request Example
  slug: global-accelerator-describe-accelerator-request-example
- key_count: 1
  name: Global Accelerator Describe Accelerator Response Example
  slug: global-accelerator-describe-accelerator-response-example
- key_count: 1
  name: Global Accelerator Describe Custom Routing Accelerator Attributes Request Example
  slug: global-accelerator-describe-custom-routing-accelerator-attributes-request-example
- key_count: 1
  name: Global Accelerator Describe Custom Routing Accelerator Attributes Response Example
  slug: global-accelerator-describe-custom-routing-accelerator-attributes-response-example
- key_count: 1
  name: Global Accelerator Describe Custom Routing Accelerator Request Example
  slug: global-accelerator-describe-custom-routing-accelerator-request-example
- key_count: 1
  name: Global Accelerator Describe Custom Routing Accelerator Response Example
  slug: global-accelerator-describe-custom-routing-accelerator-response-example
- key_count: 1
  name: Global Accelerator Describe Custom Routing Endpoint Group Request Example
  slug: global-accelerator-describe-custom-routing-endpoint-group-request-example
- key_count: 1
  name: Global Accelerator Describe Custom Routing Endpoint Group Response Example
  slug: global-accelerator-describe-custom-routing-endpoint-group-response-example
- key_count: 1
  name: Global Accelerator Describe Custom Routing Listener Request Example
  slug: global-accelerator-describe-custom-routing-listener-request-example
- key_count: 1
  name: Global Accelerator Describe Custom Routing Listener Response Example
  slug: global-accelerator-describe-custom-routing-listener-response-example
- key_count: 1
  name: Global Accelerator Describe Endpoint Group Request Example
  slug: global-accelerator-describe-endpoint-group-request-example
- key_count: 1
  name: Global Accelerator Describe Endpoint Group Response Example
  slug: global-accelerator-describe-endpoint-group-response-example
- key_count: 1
  name: Global Accelerator Describe Listener Request Example
  slug: global-accelerator-describe-listener-request-example
- key_count: 1
  name: Global Accelerator Describe Listener Response Example
  slug: global-accelerator-describe-listener-response-example
- key_count: 8
  name: Global Accelerator Destination Port Mapping Example
  slug: global-accelerator-destination-port-mapping-example
- key_count: 3
  name: Global Accelerator Endpoint Configuration Example
  slug: global-accelerator-endpoint-configuration-example
- key_count: 5
  name: Global Accelerator Endpoint Description Example
  slug: global-accelerator-endpoint-description-example
- key_count: 8
  name: Global Accelerator Endpoint Group Example
  slug: global-accelerator-endpoint-group-example
- key_count: 2
  name: Global Accelerator Endpoint Identifier Example
  slug: global-accelerator-endpoint-identifier-example
- key_count: 3
  name: Global Accelerator Ip Set Example
  slug: global-accelerator-ip-set-example
- key_count: 2
  name: Global Accelerator List Accelerators Request Example
  slug: global-accelerator-list-accelerators-request-example
- key_count: 2
  name: Global Accelerator List Accelerators Response Example
  slug: global-accelerator-list-accelerators-response-example
- key_count: 2
  name: Global Accelerator List Byoip Cidrs Request Example
  slug: global-accelerator-list-byoip-cidrs-request-example
- key_count: 2
  name: Global Accelerator List Byoip Cidrs Response Example
  slug: global-accelerator-list-byoip-cidrs-response-example
- key_count: 2
  name: Global Accelerator List Custom Routing Accelerators Request Example
  slug: global-accelerator-list-custom-routing-accelerators-request-example
- key_count: 2
  name: Global Accelerator List Custom Routing Accelerators Response Example
  slug: global-accelerator-list-custom-routing-accelerators-response-example
- key_count: 3
  name: Global Accelerator List Custom Routing Endpoint Groups Request Example
  slug: global-accelerator-list-custom-routing-endpoint-groups-request-example
- key_count: 2
  name: Global Accelerator List Custom Routing Endpoint Groups Response Example
  slug: global-accelerator-list-custom-routing-endpoint-groups-response-example
- key_count: 3
  name: Global Accelerator List Custom Routing Listeners Request Example
  slug: global-accelerator-list-custom-routing-listeners-request-example
- key_count: 2
  name: Global Accelerator List Custom Routing Listeners Response Example
  slug: global-accelerator-list-custom-routing-listeners-response-example
- key_count: 4
  name: Global Accelerator List Custom Routing Port Mappings By Destination Request Example
  slug: global-accelerator-list-custom-routing-port-mappings-by-destination-request-example
- key_count: 2
  name: Global Accelerator List Custom Routing Port Mappings By Destination Response Example
  slug: global-accelerator-list-custom-routing-port-mappings-by-destination-response-example
- key_count: 4
  name: Global Accelerator List Custom Routing Port Mappings Request Example
  slug: global-accelerator-list-custom-routing-port-mappings-request-example
- key_count: 2
  name: Global Accelerator List Custom Routing Port Mappings Response Example
  slug: global-accelerator-list-custom-routing-port-mappings-response-example
- key_count: 3
  name: Global Accelerator List Endpoint Groups Request Example
  slug: global-accelerator-list-endpoint-groups-request-example
- key_count: 2
  name: Global Accelerator List Endpoint Groups Response Example
  slug: global-accelerator-list-endpoint-groups-response-example
- key_count: 3
  name: Global Accelerator List Listeners Request Example
  slug: global-accelerator-list-listeners-request-example
- key_count: 2
  name: Global Accelerator List Listeners Response Example
  slug: global-accelerator-list-listeners-response-example
- key_count: 1
  name: Global Accelerator List Tags For Resource Request Example
  slug: global-accelerator-list-tags-for-resource-request-example
- key_count: 1
  name: Global Accelerator List Tags For Resource Response Example
  slug: global-accelerator-list-tags-for-resource-response-example
- key_count: 4
  name: Global Accelerator Listener Example
  slug: global-accelerator-listener-example
- key_count: 6
  name: Global Accelerator Port Mapping Example
  slug: global-accelerator-port-mapping-example
- key_count: 2
  name: Global Accelerator Port Override Example
  slug: global-accelerator-port-override-example
- key_count: 2
  name: Global Accelerator Port Range Example
  slug: global-accelerator-port-range-example
- key_count: 2
  name: Global Accelerator Provision Byoip Cidr Request Example
  slug: global-accelerator-provision-byoip-cidr-request-example
- key_count: 1
  name: Global Accelerator Provision Byoip Cidr Response Example
  slug: global-accelerator-provision-byoip-cidr-response-example
- key_count: 2
  name: Global Accelerator Remove Custom Routing Endpoints Request Example
  slug: global-accelerator-remove-custom-routing-endpoints-request-example
- key_count: 2
  name: Global Accelerator Remove Endpoints Request Example
  slug: global-accelerator-remove-endpoints-request-example
- key_count: 2
  name: Global Accelerator Socket Address Example
  slug: global-accelerator-socket-address-example
- key_count: 2
  name: Global Accelerator Tag Example
  slug: global-accelerator-tag-example
- key_count: 2
  name: Global Accelerator Tag Resource Request Example
  slug: global-accelerator-tag-resource-request-example
- key_count: 0
  name: Global Accelerator Tag Resource Response Example
  slug: global-accelerator-tag-resource-response-example
- key_count: 2
  name: Global Accelerator Untag Resource Request Example
  slug: global-accelerator-untag-resource-request-example
- key_count: 0
  name: Global Accelerator Untag Resource Response Example
  slug: global-accelerator-untag-resource-response-example
- key_count: 4
  name: Global Accelerator Update Accelerator Attributes Request Example
  slug: global-accelerator-update-accelerator-attributes-request-example
- key_count: 1
  name: Global Accelerator Update Accelerator Attributes Response Example
  slug: global-accelerator-update-accelerator-attributes-response-example
- key_count: 4
  name: Global Accelerator Update Accelerator Request Example
  slug: global-accelerator-update-accelerator-request-example
- key_count: 1
  name: Global Accelerator Update Accelerator Response Example
  slug: global-accelerator-update-accelerator-response-example
- key_count: 4
  name: Global Accelerator Update Custom Routing Accelerator Attributes Request Example
  slug: global-accelerator-update-custom-routing-accelerator-attributes-request-example
- key_count: 1
  name: Global Accelerator Update Custom Routing Accelerator Attributes Response Example
  slug: global-accelerator-update-custom-routing-accelerator-attributes-response-example
- key_count: 4
  name: Global Accelerator Update Custom Routing Accelerator Request Example
  slug: global-accelerator-update-custom-routing-accelerator-request-example
- key_count: 1
  name: Global Accelerator Update Custom Routing Accelerator Response Example
  slug: global-accelerator-update-custom-routing-accelerator-response-example
- key_count: 2
  name: Global Accelerator Update Custom Routing Listener Request Example
  slug: global-accelerator-update-custom-routing-listener-request-example
- key_count: 1
  name: Global Accelerator Update Custom Routing Listener Response Example
  slug: global-accelerator-update-custom-routing-listener-response-example
- key_count: 8
  name: Global Accelerator Update Endpoint Group Request Example
  slug: global-accelerator-update-endpoint-group-request-example
- key_count: 1
  name: Global Accelerator Update Endpoint Group Response Example
  slug: global-accelerator-update-endpoint-group-response-example
- key_count: 4
  name: Global Accelerator Update Listener Request Example
  slug: global-accelerator-update-listener-request-example
- key_count: 1
  name: Global Accelerator Update Listener Response Example
  slug: global-accelerator-update-listener-response-example
- key_count: 1
  name: Global Accelerator Withdraw Byoip Cidr Request Example
  slug: global-accelerator-withdraw-byoip-cidr-request-example
- key_count: 1
  name: Global Accelerator Withdraw Byoip Cidr Response Example
  slug: global-accelerator-withdraw-byoip-cidr-response-example
features:
- description: Provides two static IP addresses as fixed entry points to applications, simplifying DNS management and whitelisting.
  name: Static Anycast IP Addresses
- description: Routes user traffic through the AWS global network backbone for up to 60% performance improvement over public internet.
  name: AWS Global Network Routing
- description: Automatically routes traffic to the closest healthy endpoint based on geography, health, and routing policies.
  name: Intelligent Traffic Distribution
- description: Continuously monitors endpoint health and instantly reroutes traffic away from unhealthy endpoints.
  name: Health Checking
- description: Preserves the original client IP address for application endpoints that need it.
  name: Client IP Preservation
- description: Enables deterministic routing of connections to specific EC2 instances using port mappings.
  name: Custom Routing
finops:
- has_sources: true
  method: derived
  name: Amazon Global Accelerator Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-global-accelerator-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Route traffic to Application, Network, or Classic Load Balancers as endpoints.
  name: AWS Elastic Load Balancing
- description: Use EC2 instances directly as Global Accelerator endpoints.
  name: Amazon EC2
- description: Monitor accelerator metrics and set alarms for traffic and health status.
  name: Amazon CloudWatch
- description: Provision Global Accelerator resources using infrastructure templates.
  name: AWS CloudFormation
json_schemas:
- name: AdvertiseByoipCidrRequest
  property_count: 1
  slug: amazon-global-accelerator-advertise-byoip-cidr-request
- name: AllowCustomRoutingTrafficRequest
  property_count: 5
  slug: amazon-global-accelerator-allow-custom-routing-traffic-request
- name: CreateCrossAccountAttachmentRequest
  property_count: 5
  slug: amazon-global-accelerator-create-cross-account-attachment-request
- name: DeleteCrossAccountAttachmentRequest
  property_count: 1
  slug: amazon-global-accelerator-delete-cross-account-attachment-request
- name: DenyCustomRoutingTrafficRequest
  property_count: 5
  slug: amazon-global-accelerator-deny-custom-routing-traffic-request
- name: DescribeCrossAccountAttachmentRequest
  property_count: 1
  slug: amazon-global-accelerator-describe-cross-account-attachment-request
- name: ListCrossAccountAttachmentsRequest
  property_count: 2
  slug: amazon-global-accelerator-list-cross-account-attachments-request
- name: ListCrossAccountAttachmentsResponse
  property_count: 2
  slug: amazon-global-accelerator-list-cross-account-attachments-response
- name: ListCrossAccountResourcesRequest
  property_count: 4
  slug: amazon-global-accelerator-list-cross-account-resources-request
- name: ListCrossAccountResourcesResponse
  property_count: 2
  slug: amazon-global-accelerator-list-cross-account-resources-response
- name: ProvisionByoipCidrRequest
  property_count: 2
  slug: amazon-global-accelerator-provision-byoip-cidr-request
- name: Amazon Global Accelerator
  property_count: 9
  slug: amazon-global-accelerator
- name: UpdateCrossAccountAttachmentRequest
  property_count: 6
  slug: amazon-global-accelerator-update-cross-account-attachment-request
- name: AcceleratorAttributes
  property_count: 3
  slug: global-accelerator-accelerator-attributes
- name: AcceleratorEvent
  property_count: 2
  slug: global-accelerator-accelerator-event
- name: AcceleratorEvents
  property_count: 0
  slug: global-accelerator-accelerator-events
- name: AcceleratorNotDisabledException
  property_count: 0
  slug: global-accelerator-accelerator-not-disabled-exception
- name: AcceleratorNotFoundException
  property_count: 0
  slug: global-accelerator-accelerator-not-found-exception
- name: Accelerator
  property_count: 11
  slug: global-accelerator-accelerator
- name: AcceleratorStatus
  property_count: 0
  slug: global-accelerator-accelerator-status
- name: Accelerators
  property_count: 0
  slug: global-accelerator-accelerators
- name: AccessDeniedException
  property_count: 0
  slug: global-accelerator-access-denied-exception
- name: AddCustomRoutingEndpointsRequest
  property_count: 2
  slug: global-accelerator-add-custom-routing-endpoints-request
- name: AddCustomRoutingEndpointsResponse
  property_count: 2
  slug: global-accelerator-add-custom-routing-endpoints-response
- name: AddEndpointsRequest
  property_count: 2
  slug: global-accelerator-add-endpoints-request
- name: AddEndpointsResponse
  property_count: 2
  slug: global-accelerator-add-endpoints-response
- name: AdvertiseByoipCidrRequest
  property_count: 1
  slug: global-accelerator-advertise-byoip-cidr-request
- name: AdvertiseByoipCidrResponse
  property_count: 1
  slug: global-accelerator-advertise-byoip-cidr-response
- name: AllowCustomRoutingTrafficRequest
  property_count: 5
  slug: global-accelerator-allow-custom-routing-traffic-request
- name: AssociatedEndpointGroupFoundException
  property_count: 0
  slug: global-accelerator-associated-endpoint-group-found-exception
- name: AssociatedListenerFoundException
  property_count: 0
  slug: global-accelerator-associated-listener-found-exception
- name: ByoipCidrEvent
  property_count: 2
  slug: global-accelerator-byoip-cidr-event
- name: ByoipCidrEvents
  property_count: 0
  slug: global-accelerator-byoip-cidr-events
- name: ByoipCidrNotFoundException
  property_count: 0
  slug: global-accelerator-byoip-cidr-not-found-exception
- name: ByoipCidr
  property_count: 3
  slug: global-accelerator-byoip-cidr
- name: ByoipCidrState
  property_count: 0
  slug: global-accelerator-byoip-cidr-state
- name: ByoipCidrs
  property_count: 0
  slug: global-accelerator-byoip-cidrs
- name: CidrAuthorizationContext
  property_count: 2
  slug: global-accelerator-cidr-authorization-context
- name: ClientAffinity
  property_count: 0
  slug: global-accelerator-client-affinity
- name: ConflictException
  property_count: 0
  slug: global-accelerator-conflict-exception
- name: CreateAcceleratorRequest
  property_count: 6
  slug: global-accelerator-create-accelerator-request
- name: CreateAcceleratorResponse
  property_count: 1
  slug: global-accelerator-create-accelerator-response
- name: CreateCustomRoutingAcceleratorRequest
  property_count: 6
  slug: global-accelerator-create-custom-routing-accelerator-request
- name: CreateCustomRoutingAcceleratorResponse
  property_count: 1
  slug: global-accelerator-create-custom-routing-accelerator-response
- name: CreateCustomRoutingEndpointGroupRequest
  property_count: 4
  slug: global-accelerator-create-custom-routing-endpoint-group-request
- name: CreateCustomRoutingEndpointGroupResponse
  property_count: 1
  slug: global-accelerator-create-custom-routing-endpoint-group-response
- name: CreateCustomRoutingListenerRequest
  property_count: 3
  slug: global-accelerator-create-custom-routing-listener-request
- name: CreateCustomRoutingListenerResponse
  property_count: 1
  slug: global-accelerator-create-custom-routing-listener-response
- name: CreateEndpointGroupRequest
  property_count: 11
  slug: global-accelerator-create-endpoint-group-request
- name: CreateEndpointGroupResponse
  property_count: 1
  slug: global-accelerator-create-endpoint-group-response
- name: CreateListenerRequest
  property_count: 5
  slug: global-accelerator-create-listener-request
- name: CreateListenerResponse
  property_count: 1
  slug: global-accelerator-create-listener-response
- name: CustomRoutingAcceleratorAttributes
  property_count: 3
  slug: global-accelerator-custom-routing-accelerator-attributes
- name: CustomRoutingAccelerator
  property_count: 9
  slug: global-accelerator-custom-routing-accelerator
- name: CustomRoutingAcceleratorStatus
  property_count: 0
  slug: global-accelerator-custom-routing-accelerator-status
- name: CustomRoutingAccelerators
  property_count: 0
  slug: global-accelerator-custom-routing-accelerators
- name: CustomRoutingDestinationConfiguration
  property_count: 3
  slug: global-accelerator-custom-routing-destination-configuration
- name: CustomRoutingDestinationConfigurations
  property_count: 0
  slug: global-accelerator-custom-routing-destination-configurations
- name: CustomRoutingDestinationDescription
  property_count: 3
  slug: global-accelerator-custom-routing-destination-description
- name: CustomRoutingDestinationDescriptions
  property_count: 0
  slug: global-accelerator-custom-routing-destination-descriptions
- name: CustomRoutingDestinationTrafficState
  property_count: 0
  slug: global-accelerator-custom-routing-destination-traffic-state
- name: CustomRoutingEndpointConfiguration
  property_count: 1
  slug: global-accelerator-custom-routing-endpoint-configuration
- name: CustomRoutingEndpointConfigurations
  property_count: 0
  slug: global-accelerator-custom-routing-endpoint-configurations
- name: CustomRoutingEndpointDescription
  property_count: 1
  slug: global-accelerator-custom-routing-endpoint-description
- name: CustomRoutingEndpointDescriptions
  property_count: 0
  slug: global-accelerator-custom-routing-endpoint-descriptions
- name: CustomRoutingEndpointGroup
  property_count: 4
  slug: global-accelerator-custom-routing-endpoint-group
- name: CustomRoutingEndpointGroups
  property_count: 0
  slug: global-accelerator-custom-routing-endpoint-groups
- name: CustomRoutingListener
  property_count: 2
  slug: global-accelerator-custom-routing-listener
- name: CustomRoutingListeners
  property_count: 0
  slug: global-accelerator-custom-routing-listeners
- name: CustomRoutingProtocol
  property_count: 0
  slug: global-accelerator-custom-routing-protocol
- name: CustomRoutingProtocols
  property_count: 0
  slug: global-accelerator-custom-routing-protocols
- name: DeleteAcceleratorRequest
  property_count: 1
  slug: global-accelerator-delete-accelerator-request
- name: DeleteCustomRoutingAcceleratorRequest
  property_count: 1
  slug: global-accelerator-delete-custom-routing-accelerator-request
- name: DeleteCustomRoutingEndpointGroupRequest
  property_count: 1
  slug: global-accelerator-delete-custom-routing-endpoint-group-request
- name: DeleteCustomRoutingListenerRequest
  property_count: 1
  slug: global-accelerator-delete-custom-routing-listener-request
- name: DeleteEndpointGroupRequest
  property_count: 1
  slug: global-accelerator-delete-endpoint-group-request
- name: DeleteListenerRequest
  property_count: 1
  slug: global-accelerator-delete-listener-request
- name: DenyCustomRoutingTrafficRequest
  property_count: 5
  slug: global-accelerator-deny-custom-routing-traffic-request
- name: DeprovisionByoipCidrRequest
  property_count: 1
  slug: global-accelerator-deprovision-byoip-cidr-request
- name: DeprovisionByoipCidrResponse
  property_count: 1
  slug: global-accelerator-deprovision-byoip-cidr-response
- name: DescribeAcceleratorAttributesRequest
  property_count: 1
  slug: global-accelerator-describe-accelerator-attributes-request
- name: DescribeAcceleratorAttributesResponse
  property_count: 1
  slug: global-accelerator-describe-accelerator-attributes-response
- name: DescribeAcceleratorRequest
  property_count: 1
  slug: global-accelerator-describe-accelerator-request
- name: DescribeAcceleratorResponse
  property_count: 1
  slug: global-accelerator-describe-accelerator-response
- name: DescribeCustomRoutingAcceleratorAttributesRequest
  property_count: 1
  slug: global-accelerator-describe-custom-routing-accelerator-attributes-request
- name: DescribeCustomRoutingAcceleratorAttributesResponse
  property_count: 1
  slug: global-accelerator-describe-custom-routing-accelerator-attributes-response
- name: DescribeCustomRoutingAcceleratorRequest
  property_count: 1
  slug: global-accelerator-describe-custom-routing-accelerator-request
- name: DescribeCustomRoutingAcceleratorResponse
  property_count: 1
  slug: global-accelerator-describe-custom-routing-accelerator-response
- name: DescribeCustomRoutingEndpointGroupRequest
  property_count: 1
  slug: global-accelerator-describe-custom-routing-endpoint-group-request
- name: DescribeCustomRoutingEndpointGroupResponse
  property_count: 1
  slug: global-accelerator-describe-custom-routing-endpoint-group-response
- name: DescribeCustomRoutingListenerRequest
  property_count: 1
  slug: global-accelerator-describe-custom-routing-listener-request
- name: DescribeCustomRoutingListenerResponse
  property_count: 1
  slug: global-accelerator-describe-custom-routing-listener-response
- name: DescribeEndpointGroupRequest
  property_count: 1
  slug: global-accelerator-describe-endpoint-group-request
- name: DescribeEndpointGroupResponse
  property_count: 1
  slug: global-accelerator-describe-endpoint-group-response
- name: DescribeListenerRequest
  property_count: 1
  slug: global-accelerator-describe-listener-request
- name: DescribeListenerResponse
  property_count: 1
  slug: global-accelerator-describe-listener-response
- name: DestinationAddresses
  property_count: 0
  slug: global-accelerator-destination-addresses
- name: DestinationPortMapping
  property_count: 8
  slug: global-accelerator-destination-port-mapping
- name: DestinationPortMappings
  property_count: 0
  slug: global-accelerator-destination-port-mappings
- name: DestinationPorts
  property_count: 0
  slug: global-accelerator-destination-ports
- name: EndpointAlreadyExistsException
  property_count: 0
  slug: global-accelerator-endpoint-already-exists-exception
- name: EndpointConfiguration
  property_count: 3
  slug: global-accelerator-endpoint-configuration
- name: EndpointConfigurations
  property_count: 0
  slug: global-accelerator-endpoint-configurations
- name: EndpointDescription
  property_count: 5
  slug: global-accelerator-endpoint-description
- name: EndpointDescriptions
  property_count: 0
  slug: global-accelerator-endpoint-descriptions
- name: EndpointGroupAlreadyExistsException
  property_count: 0
  slug: global-accelerator-endpoint-group-already-exists-exception
- name: EndpointGroupNotFoundException
  property_count: 0
  slug: global-accelerator-endpoint-group-not-found-exception
- name: EndpointGroup
  property_count: 10
  slug: global-accelerator-endpoint-group
- name: EndpointGroups
  property_count: 0
  slug: global-accelerator-endpoint-groups
- name: EndpointIdentifier
  property_count: 2
  slug: global-accelerator-endpoint-identifier
- name: EndpointIdentifiers
  property_count: 0
  slug: global-accelerator-endpoint-identifiers
- name: EndpointIds
  property_count: 0
  slug: global-accelerator-endpoint-ids
- name: EndpointNotFoundException
  property_count: 0
  slug: global-accelerator-endpoint-not-found-exception
- name: EndpointWeight
  property_count: 0
  slug: global-accelerator-endpoint-weight
- name: GenericBoolean
  property_count: 0
  slug: global-accelerator-generic-boolean
- name: GenericString
  property_count: 0
  slug: global-accelerator-generic-string
- name: HealthCheckIntervalSeconds
  property_count: 0
  slug: global-accelerator-health-check-interval-seconds
- name: HealthCheckPath
  property_count: 0
  slug: global-accelerator-health-check-path
- name: HealthCheckPort
  property_count: 0
  slug: global-accelerator-health-check-port
- name: HealthCheckProtocol
  property_count: 0
  slug: global-accelerator-health-check-protocol
- name: HealthState
  property_count: 0
  slug: global-accelerator-health-state
- name: IdempotencyToken
  property_count: 0
  slug: global-accelerator-idempotency-token
- name: IncorrectCidrStateException
  property_count: 0
  slug: global-accelerator-incorrect-cidr-state-exception
- name: InternalServiceErrorException
  property_count: 0
  slug: global-accelerator-internal-service-error-exception
- name: InvalidArgumentException
  property_count: 0
  slug: global-accelerator-invalid-argument-exception
- name: InvalidNextTokenException
  property_count: 0
  slug: global-accelerator-invalid-next-token-exception
- name: InvalidPortRangeException
  property_count: 0
  slug: global-accelerator-invalid-port-range-exception
- name: IpAddressFamily
  property_count: 0
  slug: global-accelerator-ip-address-family
- name: IpAddress
  property_count: 0
  slug: global-accelerator-ip-address
- name: IpAddressType
  property_count: 0
  slug: global-accelerator-ip-address-type
- name: IpAddresses
  property_count: 0
  slug: global-accelerator-ip-addresses
- name: IpSet
  property_count: 3
  slug: global-accelerator-ip-set
- name: IpSets
  property_count: 0
  slug: global-accelerator-ip-sets
- name: LimitExceededException
  property_count: 0
  slug: global-accelerator-limit-exceeded-exception
- name: ListAcceleratorsRequest
  property_count: 2
  slug: global-accelerator-list-accelerators-request
- name: ListAcceleratorsResponse
  property_count: 2
  slug: global-accelerator-list-accelerators-response
- name: ListByoipCidrsRequest
  property_count: 2
  slug: global-accelerator-list-byoip-cidrs-request
- name: ListByoipCidrsResponse
  property_count: 2
  slug: global-accelerator-list-byoip-cidrs-response
- name: ListCustomRoutingAcceleratorsRequest
  property_count: 2
  slug: global-accelerator-list-custom-routing-accelerators-request
- name: ListCustomRoutingAcceleratorsResponse
  property_count: 2
  slug: global-accelerator-list-custom-routing-accelerators-response
- name: ListCustomRoutingEndpointGroupsRequest
  property_count: 3
  slug: global-accelerator-list-custom-routing-endpoint-groups-request
- name: ListCustomRoutingEndpointGroupsResponse
  property_count: 2
  slug: global-accelerator-list-custom-routing-endpoint-groups-response
- name: ListCustomRoutingListenersRequest
  property_count: 3
  slug: global-accelerator-list-custom-routing-listeners-request
- name: ListCustomRoutingListenersResponse
  property_count: 2
  slug: global-accelerator-list-custom-routing-listeners-response
- name: ListCustomRoutingPortMappingsByDestinationRequest
  property_count: 4
  slug: global-accelerator-list-custom-routing-port-mappings-by-destination-request
- name: ListCustomRoutingPortMappingsByDestinationResponse
  property_count: 2
  slug: global-accelerator-list-custom-routing-port-mappings-by-destination-response
- name: ListCustomRoutingPortMappingsRequest
  property_count: 4
  slug: global-accelerator-list-custom-routing-port-mappings-request
- name: ListCustomRoutingPortMappingsResponse
  property_count: 2
  slug: global-accelerator-list-custom-routing-port-mappings-response
- name: ListEndpointGroupsRequest
  property_count: 3
  slug: global-accelerator-list-endpoint-groups-request
- name: ListEndpointGroupsResponse
  property_count: 2
  slug: global-accelerator-list-endpoint-groups-response
- name: ListListenersRequest
  property_count: 3
  slug: global-accelerator-list-listeners-request
- name: ListListenersResponse
  property_count: 2
  slug: global-accelerator-list-listeners-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: global-accelerator-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: global-accelerator-list-tags-for-resource-response
- name: ListenerNotFoundException
  property_count: 0
  slug: global-accelerator-listener-not-found-exception
- name: Listener
  property_count: 4
  slug: global-accelerator-listener
- name: Listeners
  property_count: 0
  slug: global-accelerator-listeners
- name: MaxResults
  property_count: 0
  slug: global-accelerator-max-results
- name: PortMapping
  property_count: 6
  slug: global-accelerator-port-mapping
- name: PortMappingsMaxResults
  property_count: 0
  slug: global-accelerator-port-mappings-max-results
- name: PortMappings
  property_count: 0
  slug: global-accelerator-port-mappings
- name: PortNumber
  property_count: 0
  slug: global-accelerator-port-number
- name: PortOverride
  property_count: 2
  slug: global-accelerator-port-override
- name: PortOverrides
  property_count: 0
  slug: global-accelerator-port-overrides
- name: PortRange
  property_count: 2
  slug: global-accelerator-port-range
- name: PortRanges
  property_count: 0
  slug: global-accelerator-port-ranges
- name: Protocol
  property_count: 0
  slug: global-accelerator-protocol
- name: Protocols
  property_count: 0
  slug: global-accelerator-protocols
- name: ProvisionByoipCidrRequest
  property_count: 2
  slug: global-accelerator-provision-byoip-cidr-request
- name: ProvisionByoipCidrResponse
  property_count: 1
  slug: global-accelerator-provision-byoip-cidr-response
- name: RemoveCustomRoutingEndpointsRequest
  property_count: 2
  slug: global-accelerator-remove-custom-routing-endpoints-request
- name: RemoveEndpointsRequest
  property_count: 2
  slug: global-accelerator-remove-endpoints-request
- name: ResourceArn
  property_count: 0
  slug: global-accelerator-resource-arn
- name: SocketAddress
  property_count: 2
  slug: global-accelerator-socket-address
- name: SocketAddresses
  property_count: 0
  slug: global-accelerator-socket-addresses
- name: TagKey
  property_count: 0
  slug: global-accelerator-tag-key
- name: TagKeys
  property_count: 0
  slug: global-accelerator-tag-keys
- name: TagResourceRequest
  property_count: 2
  slug: global-accelerator-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: global-accelerator-tag-resource-response
- name: Tag
  property_count: 2
  slug: global-accelerator-tag
- name: TagValue
  property_count: 0
  slug: global-accelerator-tag-value
- name: Tags
  property_count: 0
  slug: global-accelerator-tags
- name: ThresholdCount
  property_count: 0
  slug: global-accelerator-threshold-count
- name: Timestamp
  property_count: 0
  slug: global-accelerator-timestamp
- name: TrafficDialPercentage
  property_count: 0
  slug: global-accelerator-traffic-dial-percentage
- name: TransactionInProgressException
  property_count: 0
  slug: global-accelerator-transaction-in-progress-exception
- name: UntagResourceRequest
  property_count: 2
  slug: global-accelerator-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: global-accelerator-untag-resource-response
- name: UpdateAcceleratorAttributesRequest
  property_count: 4
  slug: global-accelerator-update-accelerator-attributes-request
- name: UpdateAcceleratorAttributesResponse
  property_count: 1
  slug: global-accelerator-update-accelerator-attributes-response
- name: UpdateAcceleratorRequest
  property_count: 4
  slug: global-accelerator-update-accelerator-request
- name: UpdateAcceleratorResponse
  property_count: 1
  slug: global-accelerator-update-accelerator-response
- name: UpdateCustomRoutingAcceleratorAttributesRequest
  property_count: 4
  slug: global-accelerator-update-custom-routing-accelerator-attributes-request
- name: UpdateCustomRoutingAcceleratorAttributesResponse
  property_count: 1
  slug: global-accelerator-update-custom-routing-accelerator-attributes-response
- name: UpdateCustomRoutingAcceleratorRequest
  property_count: 4
  slug: global-accelerator-update-custom-routing-accelerator-request
- name: UpdateCustomRoutingAcceleratorResponse
  property_count: 1
  slug: global-accelerator-update-custom-routing-accelerator-response
- name: UpdateCustomRoutingListenerRequest
  property_count: 2
  slug: global-accelerator-update-custom-routing-listener-request
- name: UpdateCustomRoutingListenerResponse
  property_count: 1
  slug: global-accelerator-update-custom-routing-listener-response
- name: UpdateEndpointGroupRequest
  property_count: 9
  slug: global-accelerator-update-endpoint-group-request
- name: UpdateEndpointGroupResponse
  property_count: 1
  slug: global-accelerator-update-endpoint-group-response
- name: UpdateListenerRequest
  property_count: 4
  slug: global-accelerator-update-listener-request
- name: UpdateListenerResponse
  property_count: 1
  slug: global-accelerator-update-listener-response
- name: WithdrawByoipCidrRequest
  property_count: 1
  slug: global-accelerator-withdraw-byoip-cidr-request
- name: WithdrawByoipCidrResponse
  property_count: 1
  slug: global-accelerator-withdraw-byoip-cidr-response
json_structures:
- name: Amazon Global Accelerator Structure
  property_count: 9
  slug: amazon-global-accelerator-structure
- name: Global Accelerator Accelerator Attributes Structure
  property_count: 3
  slug: global-accelerator-accelerator-attributes-structure
- name: Global Accelerator Accelerator Event Structure
  property_count: 2
  slug: global-accelerator-accelerator-event-structure
- name: Global Accelerator Accelerator Events Structure
  property_count: 0
  slug: global-accelerator-accelerator-events-structure
- name: Global Accelerator Accelerator Not Disabled Exception Structure
  property_count: 0
  slug: global-accelerator-accelerator-not-disabled-exception-structure
- name: Global Accelerator Accelerator Not Found Exception Structure
  property_count: 0
  slug: global-accelerator-accelerator-not-found-exception-structure
- name: Global Accelerator Accelerator Status Structure
  property_count: 0
  slug: global-accelerator-accelerator-status-structure
- name: Global Accelerator Accelerator Structure
  property_count: 11
  slug: global-accelerator-accelerator-structure
- name: Global Accelerator Accelerators Structure
  property_count: 0
  slug: global-accelerator-accelerators-structure
- name: Global Accelerator Access Denied Exception Structure
  property_count: 0
  slug: global-accelerator-access-denied-exception-structure
- name: Global Accelerator Add Custom Routing Endpoints Request Structure
  property_count: 2
  slug: global-accelerator-add-custom-routing-endpoints-request-structure
- name: Global Accelerator Add Custom Routing Endpoints Response Structure
  property_count: 2
  slug: global-accelerator-add-custom-routing-endpoints-response-structure
- name: Global Accelerator Add Endpoints Request Structure
  property_count: 2
  slug: global-accelerator-add-endpoints-request-structure
- name: Global Accelerator Add Endpoints Response Structure
  property_count: 2
  slug: global-accelerator-add-endpoints-response-structure
- name: Global Accelerator Advertise Byoip Cidr Request Structure
  property_count: 1
  slug: global-accelerator-advertise-byoip-cidr-request-structure
- name: Global Accelerator Advertise Byoip Cidr Response Structure
  property_count: 1
  slug: global-accelerator-advertise-byoip-cidr-response-structure
- name: Global Accelerator Allow Custom Routing Traffic Request Structure
  property_count: 5
  slug: global-accelerator-allow-custom-routing-traffic-request-structure
- name: Global Accelerator Associated Endpoint Group Found Exception Structure
  property_count: 0
  slug: global-accelerator-associated-endpoint-group-found-exception-structure
- name: Global Accelerator Associated Listener Found Exception Structure
  property_count: 0
  slug: global-accelerator-associated-listener-found-exception-structure
- name: Global Accelerator Byoip Cidr Event Structure
  property_count: 2
  slug: global-accelerator-byoip-cidr-event-structure
- name: Global Accelerator Byoip Cidr Events Structure
  property_count: 0
  slug: global-accelerator-byoip-cidr-events-structure
- name: Global Accelerator Byoip Cidr Not Found Exception Structure
  property_count: 0
  slug: global-accelerator-byoip-cidr-not-found-exception-structure
- name: Global Accelerator Byoip Cidr State Structure
  property_count: 0
  slug: global-accelerator-byoip-cidr-state-structure
- name: Global Accelerator Byoip Cidr Structure
  property_count: 3
  slug: global-accelerator-byoip-cidr-structure
- name: Global Accelerator Byoip Cidrs Structure
  property_count: 0
  slug: global-accelerator-byoip-cidrs-structure
- name: Global Accelerator Cidr Authorization Context Structure
  property_count: 2
  slug: global-accelerator-cidr-authorization-context-structure
- name: Global Accelerator Client Affinity Structure
  property_count: 0
  slug: global-accelerator-client-affinity-structure
- name: Global Accelerator Conflict Exception Structure
  property_count: 0
  slug: global-accelerator-conflict-exception-structure
- name: Global Accelerator Create Accelerator Request Structure
  property_count: 6
  slug: global-accelerator-create-accelerator-request-structure
- name: Global Accelerator Create Accelerator Response Structure
  property_count: 1
  slug: global-accelerator-create-accelerator-response-structure
- name: Global Accelerator Create Custom Routing Accelerator Request Structure
  property_count: 6
  slug: global-accelerator-create-custom-routing-accelerator-request-structure
- name: Global Accelerator Create Custom Routing Accelerator Response Structure
  property_count: 1
  slug: global-accelerator-create-custom-routing-accelerator-response-structure
- name: Global Accelerator Create Custom Routing Endpoint Group Request Structure
  property_count: 4
  slug: global-accelerator-create-custom-routing-endpoint-group-request-structure
- name: Global Accelerator Create Custom Routing Endpoint Group Response Structure
  property_count: 1
  slug: global-accelerator-create-custom-routing-endpoint-group-response-structure
- name: Global Accelerator Create Custom Routing Listener Request Structure
  property_count: 3
  slug: global-accelerator-create-custom-routing-listener-request-structure
- name: Global Accelerator Create Custom Routing Listener Response Structure
  property_count: 1
  slug: global-accelerator-create-custom-routing-listener-response-structure
- name: Global Accelerator Create Endpoint Group Request Structure
  property_count: 11
  slug: global-accelerator-create-endpoint-group-request-structure
- name: Global Accelerator Create Endpoint Group Response Structure
  property_count: 1
  slug: global-accelerator-create-endpoint-group-response-structure
- name: Global Accelerator Create Listener Request Structure
  property_count: 5
  slug: global-accelerator-create-listener-request-structure
- name: Global Accelerator Create Listener Response Structure
  property_count: 1
  slug: global-accelerator-create-listener-response-structure
- name: Global Accelerator Custom Routing Accelerator Attributes Structure
  property_count: 3
  slug: global-accelerator-custom-routing-accelerator-attributes-structure
- name: Global Accelerator Custom Routing Accelerator Status Structure
  property_count: 0
  slug: global-accelerator-custom-routing-accelerator-status-structure
- name: Global Accelerator Custom Routing Accelerator Structure
  property_count: 9
  slug: global-accelerator-custom-routing-accelerator-structure
- name: Global Accelerator Custom Routing Accelerators Structure
  property_count: 0
  slug: global-accelerator-custom-routing-accelerators-structure
- name: Global Accelerator Custom Routing Destination Configuration Structure
  property_count: 3
  slug: global-accelerator-custom-routing-destination-configuration-structure
- name: Global Accelerator Custom Routing Destination Configurations Structure
  property_count: 0
  slug: global-accelerator-custom-routing-destination-configurations-structure
- name: Global Accelerator Custom Routing Destination Description Structure
  property_count: 3
  slug: global-accelerator-custom-routing-destination-description-structure
- name: Global Accelerator Custom Routing Destination Descriptions Structure
  property_count: 0
  slug: global-accelerator-custom-routing-destination-descriptions-structure
- name: Global Accelerator Custom Routing Destination Traffic State Structure
  property_count: 0
  slug: global-accelerator-custom-routing-destination-traffic-state-structure
- name: Global Accelerator Custom Routing Endpoint Configuration Structure
  property_count: 1
  slug: global-accelerator-custom-routing-endpoint-configuration-structure
- name: Global Accelerator Custom Routing Endpoint Configurations Structure
  property_count: 0
  slug: global-accelerator-custom-routing-endpoint-configurations-structure
- name: Global Accelerator Custom Routing Endpoint Description Structure
  property_count: 1
  slug: global-accelerator-custom-routing-endpoint-description-structure
- name: Global Accelerator Custom Routing Endpoint Descriptions Structure
  property_count: 0
  slug: global-accelerator-custom-routing-endpoint-descriptions-structure
- name: Global Accelerator Custom Routing Endpoint Group Structure
  property_count: 4
  slug: global-accelerator-custom-routing-endpoint-group-structure
- name: Global Accelerator Custom Routing Endpoint Groups Structure
  property_count: 0
  slug: global-accelerator-custom-routing-endpoint-groups-structure
- name: Global Accelerator Custom Routing Listener Structure
  property_count: 2
  slug: global-accelerator-custom-routing-listener-structure
- name: Global Accelerator Custom Routing Listeners Structure
  property_count: 0
  slug: global-accelerator-custom-routing-listeners-structure
- name: Global Accelerator Custom Routing Protocol Structure
  property_count: 0
  slug: global-accelerator-custom-routing-protocol-structure
- name: Global Accelerator Custom Routing Protocols Structure
  property_count: 0
  slug: global-accelerator-custom-routing-protocols-structure
- name: Global Accelerator Delete Accelerator Request Structure
  property_count: 1
  slug: global-accelerator-delete-accelerator-request-structure
- name: Global Accelerator Delete Custom Routing Accelerator Request Structure
  property_count: 1
  slug: global-accelerator-delete-custom-routing-accelerator-request-structure
- name: Global Accelerator Delete Custom Routing Endpoint Group Request Structure
  property_count: 1
  slug: global-accelerator-delete-custom-routing-endpoint-group-request-structure
- name: Global Accelerator Delete Custom Routing Listener Request Structure
  property_count: 1
  slug: global-accelerator-delete-custom-routing-listener-request-structure
- name: Global Accelerator Delete Endpoint Group Request Structure
  property_count: 1
  slug: global-accelerator-delete-endpoint-group-request-structure
- name: Global Accelerator Delete Listener Request Structure
  property_count: 1
  slug: global-accelerator-delete-listener-request-structure
- name: Global Accelerator Deny Custom Routing Traffic Request Structure
  property_count: 5
  slug: global-accelerator-deny-custom-routing-traffic-request-structure
- name: Global Accelerator Deprovision Byoip Cidr Request Structure
  property_count: 1
  slug: global-accelerator-deprovision-byoip-cidr-request-structure
- name: Global Accelerator Deprovision Byoip Cidr Response Structure
  property_count: 1
  slug: global-accelerator-deprovision-byoip-cidr-response-structure
- name: Global Accelerator Describe Accelerator Attributes Request Structure
  property_count: 1
  slug: global-accelerator-describe-accelerator-attributes-request-structure
- name: Global Accelerator Describe Accelerator Attributes Response Structure
  property_count: 1
  slug: global-accelerator-describe-accelerator-attributes-response-structure
- name: Global Accelerator Describe Accelerator Request Structure
  property_count: 1
  slug: global-accelerator-describe-accelerator-request-structure
- name: Global Accelerator Describe Accelerator Response Structure
  property_count: 1
  slug: global-accelerator-describe-accelerator-response-structure
- name: Global Accelerator Describe Custom Routing Accelerator Attributes Request Structure
  property_count: 1
  slug: global-accelerator-describe-custom-routing-accelerator-attributes-request-structure
- name: Global Accelerator Describe Custom Routing Accelerator Attributes Response Structure
  property_count: 1
  slug: global-accelerator-describe-custom-routing-accelerator-attributes-response-structure
- name: Global Accelerator Describe Custom Routing Accelerator Request Structure
  property_count: 1
  slug: global-accelerator-describe-custom-routing-accelerator-request-structure
- name: Global Accelerator Describe Custom Routing Accelerator Response Structure
  property_count: 1
  slug: global-accelerator-describe-custom-routing-accelerator-response-structure
- name: Global Accelerator Describe Custom Routing Endpoint Group Request Structure
  property_count: 1
  slug: global-accelerator-describe-custom-routing-endpoint-group-request-structure
- name: Global Accelerator Describe Custom Routing Endpoint Group Response Structure
  property_count: 1
  slug: global-accelerator-describe-custom-routing-endpoint-group-response-structure
- name: Global Accelerator Describe Custom Routing Listener Request Structure
  property_count: 1
  slug: global-accelerator-describe-custom-routing-listener-request-structure
- name: Global Accelerator Describe Custom Routing Listener Response Structure
  property_count: 1
  slug: global-accelerator-describe-custom-routing-listener-response-structure
- name: Global Accelerator Describe Endpoint Group Request Structure
  property_count: 1
  slug: global-accelerator-describe-endpoint-group-request-structure
- name: Global Accelerator Describe Endpoint Group Response Structure
  property_count: 1
  slug: global-accelerator-describe-endpoint-group-response-structure
- name: Global Accelerator Describe Listener Request Structure
  property_count: 1
  slug: global-accelerator-describe-listener-request-structure
- name: Global Accelerator Describe Listener Response Structure
  property_count: 1
  slug: global-accelerator-describe-listener-response-structure
- name: Global Accelerator Destination Addresses Structure
  property_count: 0
  slug: global-accelerator-destination-addresses-structure
- name: Global Accelerator Destination Port Mapping Structure
  property_count: 8
  slug: global-accelerator-destination-port-mapping-structure
- name: Global Accelerator Destination Port Mappings Structure
  property_count: 0
  slug: global-accelerator-destination-port-mappings-structure
- name: Global Accelerator Destination Ports Structure
  property_count: 0
  slug: global-accelerator-destination-ports-structure
- name: Global Accelerator Endpoint Already Exists Exception Structure
  property_count: 0
  slug: global-accelerator-endpoint-already-exists-exception-structure
- name: Global Accelerator Endpoint Configuration Structure
  property_count: 3
  slug: global-accelerator-endpoint-configuration-structure
- name: Global Accelerator Endpoint Configurations Structure
  property_count: 0
  slug: global-accelerator-endpoint-configurations-structure
- name: Global Accelerator Endpoint Description Structure
  property_count: 5
  slug: global-accelerator-endpoint-description-structure
- name: Global Accelerator Endpoint Descriptions Structure
  property_count: 0
  slug: global-accelerator-endpoint-descriptions-structure
- name: Global Accelerator Endpoint Group Already Exists Exception Structure
  property_count: 0
  slug: global-accelerator-endpoint-group-already-exists-exception-structure
- name: Global Accelerator Endpoint Group Not Found Exception Structure
  property_count: 0
  slug: global-accelerator-endpoint-group-not-found-exception-structure
- name: Global Accelerator Endpoint Group Structure
  property_count: 10
  slug: global-accelerator-endpoint-group-structure
- name: Global Accelerator Endpoint Groups Structure
  property_count: 0
  slug: global-accelerator-endpoint-groups-structure
- name: Global Accelerator Endpoint Identifier Structure
  property_count: 2
  slug: global-accelerator-endpoint-identifier-structure
- name: Global Accelerator Endpoint Identifiers Structure
  property_count: 0
  slug: global-accelerator-endpoint-identifiers-structure
- name: Global Accelerator Endpoint Ids Structure
  property_count: 0
  slug: global-accelerator-endpoint-ids-structure
- name: Global Accelerator Endpoint Not Found Exception Structure
  property_count: 0
  slug: global-accelerator-endpoint-not-found-exception-structure
- name: Global Accelerator Endpoint Weight Structure
  property_count: 0
  slug: global-accelerator-endpoint-weight-structure
- name: Global Accelerator Generic Boolean Structure
  property_count: 0
  slug: global-accelerator-generic-boolean-structure
- name: Global Accelerator Generic String Structure
  property_count: 0
  slug: global-accelerator-generic-string-structure
- name: Global Accelerator Health Check Interval Seconds Structure
  property_count: 0
  slug: global-accelerator-health-check-interval-seconds-structure
- name: Global Accelerator Health Check Path Structure
  property_count: 0
  slug: global-accelerator-health-check-path-structure
- name: Global Accelerator Health Check Port Structure
  property_count: 0
  slug: global-accelerator-health-check-port-structure
- name: Global Accelerator Health Check Protocol Structure
  property_count: 0
  slug: global-accelerator-health-check-protocol-structure
- name: Global Accelerator Health State Structure
  property_count: 0
  slug: global-accelerator-health-state-structure
- name: Global Accelerator Idempotency Token Structure
  property_count: 0
  slug: global-accelerator-idempotency-token-structure
- name: Global Accelerator Incorrect Cidr State Exception Structure
  property_count: 0
  slug: global-accelerator-incorrect-cidr-state-exception-structure
- name: Global Accelerator Internal Service Error Exception Structure
  property_count: 0
  slug: global-accelerator-internal-service-error-exception-structure
- name: Global Accelerator Invalid Argument Exception Structure
  property_count: 0
  slug: global-accelerator-invalid-argument-exception-structure
- name: Global Accelerator Invalid Next Token Exception Structure
  property_count: 0
  slug: global-accelerator-invalid-next-token-exception-structure
- name: Global Accelerator Invalid Port Range Exception Structure
  property_count: 0
  slug: global-accelerator-invalid-port-range-exception-structure
- name: Global Accelerator Ip Address Family Structure
  property_count: 0
  slug: global-accelerator-ip-address-family-structure
- name: Global Accelerator Ip Address Structure
  property_count: 0
  slug: global-accelerator-ip-address-structure
- name: Global Accelerator Ip Address Type Structure
  property_count: 0
  slug: global-accelerator-ip-address-type-structure
- name: Global Accelerator Ip Addresses Structure
  property_count: 0
  slug: global-accelerator-ip-addresses-structure
- name: Global Accelerator Ip Set Structure
  property_count: 3
  slug: global-accelerator-ip-set-structure
- name: Global Accelerator Ip Sets Structure
  property_count: 0
  slug: global-accelerator-ip-sets-structure
- name: Global Accelerator Limit Exceeded Exception Structure
  property_count: 0
  slug: global-accelerator-limit-exceeded-exception-structure
- name: Global Accelerator List Accelerators Request Structure
  property_count: 2
  slug: global-accelerator-list-accelerators-request-structure
- name: Global Accelerator List Accelerators Response Structure
  property_count: 2
  slug: global-accelerator-list-accelerators-response-structure
- name: Global Accelerator List Byoip Cidrs Request Structure
  property_count: 2
  slug: global-accelerator-list-byoip-cidrs-request-structure
- name: Global Accelerator List Byoip Cidrs Response Structure
  property_count: 2
  slug: global-accelerator-list-byoip-cidrs-response-structure
- name: Global Accelerator List Custom Routing Accelerators Request Structure
  property_count: 2
  slug: global-accelerator-list-custom-routing-accelerators-request-structure
- name: Global Accelerator List Custom Routing Accelerators Response Structure
  property_count: 2
  slug: global-accelerator-list-custom-routing-accelerators-response-structure
- name: Global Accelerator List Custom Routing Endpoint Groups Request Structure
  property_count: 3
  slug: global-accelerator-list-custom-routing-endpoint-groups-request-structure
- name: Global Accelerator List Custom Routing Endpoint Groups Response Structure
  property_count: 2
  slug: global-accelerator-list-custom-routing-endpoint-groups-response-structure
- name: Global Accelerator List Custom Routing Listeners Request Structure
  property_count: 3
  slug: global-accelerator-list-custom-routing-listeners-request-structure
- name: Global Accelerator List Custom Routing Listeners Response Structure
  property_count: 2
  slug: global-accelerator-list-custom-routing-listeners-response-structure
- name: Global Accelerator List Custom Routing Port Mappings By Destination Request Structure
  property_count: 4
  slug: global-accelerator-list-custom-routing-port-mappings-by-destination-request-structure
- name: Global Accelerator List Custom Routing Port Mappings By Destination Response Structure
  property_count: 2
  slug: global-accelerator-list-custom-routing-port-mappings-by-destination-response-structure
- name: Global Accelerator List Custom Routing Port Mappings Request Structure
  property_count: 4
  slug: global-accelerator-list-custom-routing-port-mappings-request-structure
- name: Global Accelerator List Custom Routing Port Mappings Response Structure
  property_count: 2
  slug: global-accelerator-list-custom-routing-port-mappings-response-structure
- name: Global Accelerator List Endpoint Groups Request Structure
  property_count: 3
  slug: global-accelerator-list-endpoint-groups-request-structure
- name: Global Accelerator List Endpoint Groups Response Structure
  property_count: 2
  slug: global-accelerator-list-endpoint-groups-response-structure
- name: Global Accelerator List Listeners Request Structure
  property_count: 3
  slug: global-accelerator-list-listeners-request-structure
- name: Global Accelerator List Listeners Response Structure
  property_count: 2
  slug: global-accelerator-list-listeners-response-structure
- name: Global Accelerator List Tags For Resource Request Structure
  property_count: 1
  slug: global-accelerator-list-tags-for-resource-request-structure
- name: Global Accelerator List Tags For Resource Response Structure
  property_count: 1
  slug: global-accelerator-list-tags-for-resource-response-structure
- name: Global Accelerator Listener Not Found Exception Structure
  property_count: 0
  slug: global-accelerator-listener-not-found-exception-structure
- name: Global Accelerator Listener Structure
  property_count: 4
  slug: global-accelerator-listener-structure
- name: Global Accelerator Listeners Structure
  property_count: 0
  slug: global-accelerator-listeners-structure
- name: Global Accelerator Max Results Structure
  property_count: 0
  slug: global-accelerator-max-results-structure
- name: Global Accelerator Port Mapping Structure
  property_count: 6
  slug: global-accelerator-port-mapping-structure
- name: Global Accelerator Port Mappings Max Results Structure
  property_count: 0
  slug: global-accelerator-port-mappings-max-results-structure
- name: Global Accelerator Port Mappings Structure
  property_count: 0
  slug: global-accelerator-port-mappings-structure
- name: Global Accelerator Port Number Structure
  property_count: 0
  slug: global-accelerator-port-number-structure
- name: Global Accelerator Port Override Structure
  property_count: 2
  slug: global-accelerator-port-override-structure
- name: Global Accelerator Port Overrides Structure
  property_count: 0
  slug: global-accelerator-port-overrides-structure
- name: Global Accelerator Port Range Structure
  property_count: 2
  slug: global-accelerator-port-range-structure
- name: Global Accelerator Port Ranges Structure
  property_count: 0
  slug: global-accelerator-port-ranges-structure
- name: Global Accelerator Protocol Structure
  property_count: 0
  slug: global-accelerator-protocol-structure
- name: Global Accelerator Protocols Structure
  property_count: 0
  slug: global-accelerator-protocols-structure
- name: Global Accelerator Provision Byoip Cidr Request Structure
  property_count: 2
  slug: global-accelerator-provision-byoip-cidr-request-structure
- name: Global Accelerator Provision Byoip Cidr Response Structure
  property_count: 1
  slug: global-accelerator-provision-byoip-cidr-response-structure
- name: Global Accelerator Remove Custom Routing Endpoints Request Structure
  property_count: 2
  slug: global-accelerator-remove-custom-routing-endpoints-request-structure
- name: Global Accelerator Remove Endpoints Request Structure
  property_count: 2
  slug: global-accelerator-remove-endpoints-request-structure
- name: Global Accelerator Resource Arn Structure
  property_count: 0
  slug: global-accelerator-resource-arn-structure
- name: Global Accelerator Socket Address Structure
  property_count: 2
  slug: global-accelerator-socket-address-structure
- name: Global Accelerator Socket Addresses Structure
  property_count: 0
  slug: global-accelerator-socket-addresses-structure
- name: Global Accelerator Tag Key Structure
  property_count: 0
  slug: global-accelerator-tag-key-structure
- name: Global Accelerator Tag Keys Structure
  property_count: 0
  slug: global-accelerator-tag-keys-structure
- name: Global Accelerator Tag Resource Request Structure
  property_count: 2
  slug: global-accelerator-tag-resource-request-structure
- name: Global Accelerator Tag Resource Response Structure
  property_count: 0
  slug: global-accelerator-tag-resource-response-structure
- name: Global Accelerator Tag Structure
  property_count: 2
  slug: global-accelerator-tag-structure
- name: Global Accelerator Tag Value Structure
  property_count: 0
  slug: global-accelerator-tag-value-structure
- name: Global Accelerator Tags Structure
  property_count: 0
  slug: global-accelerator-tags-structure
- name: Global Accelerator Threshold Count Structure
  property_count: 0
  slug: global-accelerator-threshold-count-structure
- name: Global Accelerator Timestamp Structure
  property_count: 0
  slug: global-accelerator-timestamp-structure
- name: Global Accelerator Traffic Dial Percentage Structure
  property_count: 0
  slug: global-accelerator-traffic-dial-percentage-structure
- name: Global Accelerator Transaction In Progress Exception Structure
  property_count: 0
  slug: global-accelerator-transaction-in-progress-exception-structure
- name: Global Accelerator Untag Resource Request Structure
  property_count: 2
  slug: global-accelerator-untag-resource-request-structure
- name: Global Accelerator Untag Resource Response Structure
  property_count: 0
  slug: global-accelerator-untag-resource-response-structure
- name: Global Accelerator Update Accelerator Attributes Request Structure
  property_count: 4
  slug: global-accelerator-update-accelerator-attributes-request-structure
- name: Global Accelerator Update Accelerator Attributes Response Structure
  property_count: 1
  slug: global-accelerator-update-accelerator-attributes-response-structure
- name: Global Accelerator Update Accelerator Request Structure
  property_count: 4
  slug: global-accelerator-update-accelerator-request-structure
- name: Global Accelerator Update Accelerator Response Structure
  property_count: 1
  slug: global-accelerator-update-accelerator-response-structure
- name: Global Accelerator Update Custom Routing Accelerator Attributes Request Structure
  property_count: 4
  slug: global-accelerator-update-custom-routing-accelerator-attributes-request-structure
- name: Global Accelerator Update Custom Routing Accelerator Attributes Response Structure
  property_count: 1
  slug: global-accelerator-update-custom-routing-accelerator-attributes-response-structure
- name: Global Accelerator Update Custom Routing Accelerator Request Structure
  property_count: 4
  slug: global-accelerator-update-custom-routing-accelerator-request-structure
- name: Global Accelerator Update Custom Routing Accelerator Response Structure
  property_count: 1
  slug: global-accelerator-update-custom-routing-accelerator-response-structure
- name: Global Accelerator Update Custom Routing Listener Request Structure
  property_count: 2
  slug: global-accelerator-update-custom-routing-listener-request-structure
- name: Global Accelerator Update Custom Routing Listener Response Structure
  property_count: 1
  slug: global-accelerator-update-custom-routing-listener-response-structure
- name: Global Accelerator Update Endpoint Group Request Structure
  property_count: 9
  slug: global-accelerator-update-endpoint-group-request-structure
- name: Global Accelerator Update Endpoint Group Response Structure
  property_count: 1
  slug: global-accelerator-update-endpoint-group-response-structure
- name: Global Accelerator Update Listener Request Structure
  property_count: 4
  slug: global-accelerator-update-listener-request-structure
- name: Global Accelerator Update Listener Response Structure
  property_count: 1
  slug: global-accelerator-update-listener-response-structure
- name: Global Accelerator Withdraw Byoip Cidr Request Structure
  property_count: 1
  slug: global-accelerator-withdraw-byoip-cidr-request-structure
- name: Global Accelerator Withdraw Byoip Cidr Response Structure
  property_count: 1
  slug: global-accelerator-withdraw-byoip-cidr-response-structure
jsonld:
- class_count: 0
  name: Amazon Global Accelerator Context
  property_count: 2
  slug: amazon-global-accelerator-context
layout: provider
modified: '2026-09-16'
name: Amazon Global Accelerator
nav: Providers
network: true
overview: 'Amazon Global Accelerator is listed with 3 APIs on the [APIs.io](https://apis.io/) network: AWS Global Accelerator API, Global Accelerator Cross Account Attachment API, and Global Accelerator Operations API. Tagged areas include Availability, Amazon Web Services, CDN, Global, and Load Balancing.


  The Amazon Global Accelerator catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Global Accelerator''s developer surface includes CLI, signup flow, pricing, authentication, developer portal, getting-started guide, documentation, and 43 more developer resources.'
plans:
- name: Amazon Global Accelerator Plans Pricing
  plan_count: 7
  slug: amazon-global-accelerator-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 13
  name: Amazon Global Accelerator Rate Limits
  slug: amazon-global-accelerator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Global Accelerator — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-global-accelerator-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon Global Accelerator API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: amazon-global-accelerator-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Amazon Global Accelerator API Rules
  rule_count: 20
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 11
  slug: amazon-global-accelerator-spectral-rules
score:
  band: exemplar
  composite: 75.3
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
    base: 72.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.35
  coverage:
    artifact_dirs: 45
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 77.0
    developer_ergonomics: 73.3
    discoverability: 91.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 75.3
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-global-accelerator/amazon-global-accelerator-2026-06-20T171653.png
security:
- kind: authentication
  name: Amazon Global Accelerator Authentication
  slug: amazon-global-accelerator-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Global Accelerator Domain Security
  slug: amazon-global-accelerator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Global Accelerator Vulnerability Disclosure
  slug: amazon-global-accelerator-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Global Accelerator Trust Center
  slug: amazon-global-accelerator-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-global-accelerator
tags:
- Availability
- Amazon Web Services
- CDN
- Global
- Load Balancing
- Networking
- Performance
use_cases:
- description: Improve latency and throughput for globally distributed users by routing through AWS edge locations.
  name: Global Application Performance
- description: Automatically failover traffic to healthy endpoints across regions without DNS changes.
  name: Multi-Region Failover
- description: Reduce latency for real-time gaming applications using the AWS global network.
  name: Gaming Applications
website: https://aws.amazon.com/global-accelerator/
---
