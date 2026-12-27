---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 731
  human_in_the_loop: 42
  name: Amazon EC2 Agentic Access
  operation_count: 816
  slug: amazon-ec2-agentic-access
  summary_line: 816 operations · 731 acting · 42 human-in-the-loop
api_count: 124
apis:
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing Amazon Machine Images
  name: Amazon EC2 AMIs API
  phrasing_intents:
  - id: CreateImage
    intent: Create an AMI from an instance
    question: How do I create a custom AMI from a running EC2 instance?
  - id: DeregisterImage
    intent: Deregister an AMI
    question: How do I deregister an AMI so it can't launch new instances?
  - id: DescribeImages
    intent: List AMIs
    question: Which AMIs are available to me in this region?
  phrasing_ops: 3
  slug: amazon-ec2-amis-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Operations for allocating and managing static IP addresses
  name: Amazon EC2 Elastic IPs API
  phrasing_intents:
  - id: AllocateAddress
    intent: Allocate an Elastic IP address
    question: How do I get a public IPv4 address for my EC2 instance?
  - id: ReleaseAddress
    intent: Release an Elastic IP address
    question: How do I release an Elastic IP address back to the pool?
  - id: AssociateAddress
    intent: Associate an Elastic IP with an instance
    question: How do I attach an Elastic IP to an EC2 instance?
  phrasing_ops: 3
  slug: amazon-ec2-elastic-ips-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Operations for launching, managing, and terminating EC2 instances
  name: Amazon EC2 Instances API
  phrasing_intents:
  - id: DescribeInstances
    intent: Describe EC2 instances
    question: What is the state of my EC2 instances right now?
  - id: ImportInstance
    intent: Import a VM as an instance
    question: How do I import a virtual machine as an EC2 instance?
  - id: RunInstances
    intent: Launch EC2 instances
    question: How do I launch a new EC2 instance from an AMI?
  - id: StartInstances
    intent: Start stopped EC2 instances
    question: How do I restart an EC2 instance I stopped earlier?
  - id: StopInstances
    intent: Stop EC2 instances
    question: How do I stop an EC2 instance without hibernating it?
  - id: RebootInstances
    intent: Reboot EC2 instances
    question: How do I reboot an EC2 instance remotely?
  - id: TerminateInstances
    intent: Terminate EC2 instances
    question: How do I permanently delete EC2 instances?
  - id: DescribeInstanceStatus
    intent: Check EC2 instance status
    question: Are my EC2 instances passing their status checks?
  phrasing_ops: 8
  slug: amazon-ec2-instances-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Operations for managing reusable instance launch configurations
  name: Amazon EC2 Launch Templates API
  phrasing_intents:
  - id: CreateLaunchTemplate
    intent: Create a launch template
    question: How do I store instance launch parameters in a launch template?
  - id: DeleteLaunchTemplate
    intent: Delete a launch template
    question: How do I delete a launch template and all its versions?
  - id: DescribeLaunchTemplates
    intent: Describe launch templates
    question: What settings does each of my launch templates hold?
  - id: ModifyLaunchTemplate
    intent: Set a launch template's default version
    question: How do I make a specific version of a launch template the default?
  phrasing_ops: 4
  slug: amazon-ec2-launch-templates-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Operations for describing AWS regions and availability zones
  name: Amazon EC2 Regions API
  phrasing_intents:
  - id: DescribeRegions
    intent: List EC2 Regions
    question: Which AWS Regions are enabled for my account?
  - id: DescribeAvailabilityZones
    intent: List Availability Zones
    question: Which Availability Zones, Local Zones and Wavelength Zones are available?
  phrasing_ops: 2
  slug: amazon-ec2-regions-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Operations for managing security group rules and firewall settings
  name: Amazon EC2 Security Groups API
  phrasing_intents:
  - id: ApplySecurityGroupsToClientVpnTargetNetwork
    intent: Apply security groups to a Client VPN target network
    question: How do I put a Client VPN endpoint's target network into a security group?
  - id: CreateSecurityGroup
    intent: Create a security group
    question: How do I create a security group for my instances?
  - id: DeleteSecurityGroup
    intent: Delete a security group
    question: How do I delete a security group I no longer use?
  - id: DescribeSecurityGroups
    intent: Describe security groups
    question: What inbound and outbound rules does a security group have?
  - id: GetSecurityGroupsForVpc
    intent: List security groups usable in a VPC
    question: Which security groups can I attach to network interfaces in a VPC?
  - id: AuthorizeSecurityGroupIngress
    intent: Authorize inbound traffic to a security group
    question: How do I allow inbound traffic from a CIDR range into a security group?
  phrasing_ops: 6
  slug: amazon-ec2-security-groups-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Operations for requesting and managing Spot Instances
  name: Amazon EC2 Spot Instances API
  phrasing_intents:
  - id: RequestSpotInstances
    intent: Request Spot Instances
    question: How do I request Spot Instances with a maximum price per hour?
  - id: DescribeSpotInstanceRequests
    intent: Describe Spot Instance requests
    question: What is the status of my Spot Instance requests?
  phrasing_ops: 2
  slug: amazon-ec2-spot-instances-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: Operations for managing SSH key pairs used for instance access
  name: Amazon EC2 Keypairs API
  phrasing_intents:
  - id: CreateKeyPair
    intent: Create a key pair for EC2
    question: How do I generate a new SSH key pair for my EC2 instances?
  - id: DeleteKeyPair
    intent: Delete a key pair
    question: How do I remove an EC2 key pair I no longer use?
  - id: DescribeKeyPairs
    intent: List my EC2 key pairs
    question: Which SSH key pairs do I have registered in EC2?
  - id: ImportKeyPair
    intent: Import a public key as a key pair
    question: How do I import an existing public key so I can use it with EC2?
  phrasing_ops: 4
  slug: amazon-ec2-keypairs-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Address Transfer API from Amazon EC2 — 4 operation(s) for ec2 address transfer.
  name: Amazon EC2 Ec2 Address Transfer API
  phrasing_intents:
  - id: AcceptAddressTransfer
    intent: Accept an Elastic IP address transfer
    question: How does the recipient accept an Elastic IP address that was transferred to them?
  - id: DescribeAddressTransfers
    intent: Describe Elastic IP address transfers
    question: Which Elastic IP addresses are pending transfer to my account?
  - id: DisableAddressTransfer
    intent: Disable Elastic IP address transfer
    question: How do I stop an Elastic IP address from being transferred to another account?
  - id: EnableAddressTransfer
    intent: Enable Elastic IP address transfer
    question: How do I transfer an Elastic IP address to another AWS account?
  phrasing_ops: 4
  slug: amazon-ec2-address-transfer-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Allowed Images Setting API from Amazon EC2 — 3 operation(s) for ec2 allowed images setting.
  name: Amazon EC2 Ec2 Allowed Images Setting API
  phrasing_intents:
  - id: DisableAllowedImagesSettings
    intent: Disable Allowed AMIs restrictions
    question: Can I let users launch any public AMI again by turning off Allowed AMIs?
  - id: EnableAllowedImagesSettings
    intent: Enable Allowed AMIs in a region
    question: How do I restrict which AMIs users can launch in a region?
  - id: GetAllowedImagesSettings
    intent: Get Allowed AMIs state and criteria
    question: What AMI criteria are allowed in my account right now?
  phrasing_ops: 3
  slug: amazon-ec2-allowed-images-setting-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Application Status Check API from Amazon EC2 — 6 operation(s) for ec2 application status check.
  name: Amazon EC2 Ec2 Application Status Check API
  phrasing_intents:
  - id: AssociateApplicationStatusCheck
    intent: Associate an application status check with instances or tags
    question: How do I start health monitoring for instances that match a tag?
  - id: CreateApplicationStatusCheck
    intent: Create an application status check
    question: How do I monitor an application on my instances with a custom HTTP health check?
  - id: DeleteApplicationStatusCheck
    intent: Delete an application status check
    question: How do I remove an application status check I no longer need?
  - id: DescribeApplicationStatusChecks
    intent: Describe application status checks
    question: What protocol and port are my application status checks using?
  - id: DisassociateApplicationStatusCheck
    intent: Disassociate an application status check
    question: How do I stop health monitoring for instances using a custom application status check?
  - id: ModifyApplicationStatusCheck
    intent: Modify an existing application status check
    question: Can I change the path or port of an application status check?
  phrasing_ops: 6
  slug: amazon-ec2-application-status-check-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Aws Network Performance Metric Subscription API from Amazon EC2 — 3 operation(s) for ec2 aws network performance metric subscription.
  name: Amazon EC2 Ec2 Aws Network Performance Metric Subscription API
  phrasing_intents:
  - id: DescribeAwsNetworkPerformanceMetricSubscriptions
    intent: List Infrastructure Performance metric subscriptions
    question: Which source and destination regions are currently subscribed to Infrastructure Performance metrics?
  - id: DisableAwsNetworkPerformanceMetricSubscription
    intent: Disable Infrastructure Performance metric subscriptions
    question: How do I stop Infrastructure Performance metrics from being collected between two regions?
  - id: EnableAwsNetworkPerformanceMetricSubscription
    intent: Enable Infrastructure Performance metric subscriptions
    question: How do I start collecting Infrastructure Performance metrics between two regions?
  phrasing_ops: 3
  slug: amazon-ec2-aws-network-performance-metric-subscription-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Capacity Manager Data Export API from Amazon EC2 — 3 operation(s) for ec2 capacity manager data export.
  name: Amazon EC2 Ec2 Capacity Manager Data Export API
  phrasing_intents:
  - id: CreateCapacityManagerDataExport
    intent: Export EC2 Capacity Manager usage data
    question: How do I export EC2 Capacity Manager usage data to S3 on a schedule?
  - id: DeleteCapacityManagerDataExport
    intent: Delete a capacity data export
    question: How do I stop scheduled EC2 Capacity Manager data exports?
  - id: DescribeCapacityManagerDataExports
    intent: Describe capacity data exports
    question: Which EC2 Capacity Manager data exports are configured and what is their status?
  phrasing_ops: 3
  slug: amazon-ec2-capacity-manager-data-export-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Capacity Reservation API from Amazon EC2 — 5 operation(s) for ec2 capacity reservation.
  name: Amazon EC2 Ec2 Capacity Reservation API
  phrasing_intents:
  - id: CancelCapacityReservation
    intent: Cancel a Capacity Reservation
    question: How do I release reserved capacity by cancelling a Capacity Reservation?
  - id: CreateCapacityReservation
    intent: Reserve capacity for instances
    question: How do I reserve capacity for my EC2 instances in a specific Availability Zone?
  - id: CreateCapacityReservationBySplitting
    intent: Split a Capacity Reservation
    question: Can I split an existing Capacity Reservation into two smaller ones?
  - id: DescribeCapacityReservations
    intent: Describe Capacity Reservations
    question: Which Capacity Reservations do I have in my account?
  - id: ModifyCapacityReservation
    intent: Modify a Capacity Reservation
    question: Can I change the end date of an existing Capacity Reservation?
  phrasing_ops: 5
  slug: amazon-ec2-capacity-reservation-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Capacity Reservation Fleet API from Amazon EC2 — 4 operation(s) for ec2 capacity reservation fleet.
  name: Amazon EC2 Ec2 Capacity Reservation Fleet API
  phrasing_intents:
  - id: CancelCapacityReservationFleets
    intent: Cancel a Capacity Reservation Fleet
    question: How do I cancel a fleet of reserved capacity?
  - id: CreateCapacityReservationFleet
    intent: Create a Capacity Reservation Fleet
    question: Can I reserve capacity across several instance types in one fleet?
  - id: DescribeCapacityReservationFleets
    intent: Describe Capacity Reservation Fleets
    question: Which of my capacity reservation fleets are active?
  - id: ModifyCapacityReservationFleet
    intent: Modify a Capacity Reservation Fleet
    question: Can I change the end date of a fleet?
  phrasing_ops: 4
  slug: amazon-ec2-capacity-reservation-fleet-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Carrier Gateway API from Amazon EC2 — 3 operation(s) for ec2 carrier gateway.
  name: Amazon EC2 Ec2 Carrier Gateway API
  phrasing_intents:
  - id: CreateCarrierGateway
    intent: Create a carrier gateway
    question: How do I connect a Wavelength Zone VPC to a mobile network carrier gateway?
  - id: DeleteCarrierGateway
    intent: Delete a carrier gateway
    question: Can I remove a carrier gateway from my transit gateway?
  - id: DescribeCarrierGateways
    intent: Describe carrier gateways
    question: Which carrier gateways exist in my account?
  phrasing_ops: 3
  slug: amazon-ec2-carrier-gateway-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Client Vpn Endpoint API from Amazon EC2 — 4 operation(s) for ec2 client vpn endpoint.
  name: Amazon EC2 Ec2 Client Vpn Endpoint API
  phrasing_intents:
  - id: CreateClientVpnEndpoint
    intent: Create a Client VPN endpoint
    question: How do I set up a Client VPN endpoint for my VPC?
  - id: DeleteClientVpnEndpoint
    intent: Delete a Client VPN endpoint
    question: How do I remove a Client VPN endpoint I no longer need?
  - id: DescribeClientVpnEndpoints
    intent: Describe Client VPN endpoints
    question: Which Client VPN endpoints exist in my account?
  - id: ModifyClientVpnEndpoint
    intent: Modify a Client VPN endpoint
    question: How do I change the DNS servers on an existing Client VPN endpoint?
  phrasing_ops: 4
  slug: amazon-ec2-client-vpn-endpoint-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Client Vpn Endpoint Authorization Policy API from Amazon EC2 — 3 operation(s) for ec2 client vpn endpoint authorization policy.
  name: Amazon EC2 Ec2 Client Vpn Endpoint Authorization Policy API
  phrasing_intents:
  - id: DeleteClientVpnEndpointAuthorizationPolicy
    intent: Delete a Client VPN endpoint's authorization policy
    question: How do I remove the authorization policy from a Client VPN endpoint?
  - id: GetClientVpnEndpointAuthorizationPolicy
    intent: Get a Client VPN endpoint's authorization policy
    question: What authorization policy is attached to my Client VPN endpoint?
  - id: ModifyClientVpnEndpointAuthorizationPolicy
    intent: Set the authorization policy for a Client VPN endpoint
    question: How do I allow users to connect to my Client VPN endpoint?
  phrasing_ops: 3
  slug: amazon-ec2-client-vpn-endpoint-authorization-policy-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Client Vpn Route API from Amazon EC2 — 3 operation(s) for ec2 client vpn route.
  name: Amazon EC2 Ec2 Client Vpn Route API
  phrasing_intents:
  - id: CreateClientVpnRoute
    intent: Add a route to a Client VPN endpoint
    question: How do I route client VPN traffic to a VPC subnet?
  - id: DeleteClientVpnRoute
    intent: Delete a route from a Client VPN endpoint
    question: How do I remove a route I added to a Client VPN endpoint?
  - id: DescribeClientVpnRoutes
    intent: List routes on a Client VPN endpoint
    question: What routes are configured on my Client VPN endpoint?
  phrasing_ops: 3
  slug: amazon-ec2-client-vpn-route-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Client Vpn Target Network API from Amazon EC2 — 3 operation(s) for ec2 client vpn target network.
  name: Amazon EC2 Ec2 Client Vpn Target Network API
  phrasing_intents:
  - id: AssociateClientVpnTargetNetwork
    intent: Associate a subnet with a Client VPN endpoint
    question: How do I add a VPC subnet to a Client VPN endpoint?
  - id: DescribeClientVpnTargetNetworks
    intent: List target networks of a Client VPN endpoint
    question: Which subnets are associated with my Client VPN endpoint?
  - id: DisassociateClientVpnTargetNetwork
    intent: Remove a subnet from a Client VPN endpoint
    question: How do I remove a subnet from a Client VPN endpoint?
  phrasing_ops: 3
  slug: amazon-ec2-client-vpn-target-network-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Coip Pool API from Amazon EC2 — 3 operation(s) for ec2 coip pool.
  name: Amazon EC2 Ec2 Coip Pool API
  phrasing_intents:
  - id: CreateCoipPool
    intent: Create a customer-owned IP address pool
    question: How do I pool my own IP addresses for use in a local gateway route table?
  - id: DeleteCoipPool
    intent: Delete a customer-owned IP address pool
    question: How do I release a pool of customer-owned IP addresses?
  - id: DescribeCoipPools
    intent: Describe customer-owned IP address pools
    question: Which customer-owned IP pools do I have?
  phrasing_ops: 3
  slug: amazon-ec2-coip-pool-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Customer Gateway API from Amazon EC2 — 3 operation(s) for ec2 customer gateway.
  name: Amazon EC2 Ec2 Customer Gateway API
  phrasing_intents:
  - id: CreateCustomerGateway
    intent: Create a VPN customer gateway
    question: How do I register my on-premises VPN device with a customer gateway?
  - id: DeleteCustomerGateway
    intent: Delete a customer gateway
    question: How do I remove a customer gateway I no longer use?
  - id: DescribeCustomerGateways
    intent: Describe customer gateways
    question: What customer gateways do I have?
  phrasing_ops: 3
  slug: amazon-ec2-customer-gateway-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Declarative Policies Report API from Amazon EC2 — 3 operation(s) for ec2 declarative policies report.
  name: Amazon EC2 Ec2 Declarative Policies Report API
  phrasing_intents:
  - id: CancelDeclarativePoliciesReport
    intent: Cancel a declarative policies report
    question: How do I stop a declarative policies report that's still running?
  - id: DescribeDeclarativePoliciesReports
    intent: Describe declarative policies reports
    question: What status does each declarative policies account status report have?
  - id: StartDeclarativePoliciesReport
    intent: Generate a declarative policies account status report
    question: How do I generate an account status report for declarative policies?
  phrasing_ops: 3
  slug: amazon-ec2-declarative-policies-report-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Dhcp Option API from Amazon EC2 — 4 operation(s) for ec2 dhcp option.
  name: Amazon EC2 Ec2 Dhcp Option API
  phrasing_intents:
  - id: AssociateDhcpOptions
    intent: Associate DHCP options with a VPC
    question: How do I make my VPC use a custom DNS server by associating DHCP options?
  - id: CreateDhcpOptions
    intent: Create a custom DHCP options set
    question: How do I create a custom set of DHCP options with my own DNS servers?
  - id: DeleteDhcpOptions
    intent: Delete a DHCP options set
    question: How do I delete a DHCP options set I no longer use?
  - id: DescribeDhcpOptions
    intent: Describe DHCP options sets
    question: What DNS servers are my DHCP options sets configured with?
  phrasing_ops: 4
  slug: amazon-ec2-dhcp-option-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ebs Default Kms Key Id API from Amazon EC2 — 3 operation(s) for ec2 ebs default kms key id.
  name: Amazon EC2 Ec2 Ebs Default Kms Key Id API
  phrasing_intents:
  - id: GetEbsDefaultKmsKeyId
    intent: Get the default EBS encryption key
    question: Which KMS key is used to encrypt new EBS volumes by default?
  - id: ModifyEbsDefaultKmsKeyId
    intent: Change the default EBS KMS key
    question: How do I use my own KMS key to encrypt new EBS volumes?
  - id: ResetEbsDefaultKmsKeyId
    intent: Reset the default EBS encryption key
    question: Can I change the default KMS key for EBS encryption back to the AWS managed key?
  phrasing_ops: 3
  slug: amazon-ec2-ebs-default-kms-key-id-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ebs Encryption API from Amazon EC2 — 3 operation(s) for ec2 ebs encryption.
  name: Amazon EC2 Ec2 Ebs Encryption API
  phrasing_intents:
  - id: DisableEbsEncryptionByDefault
    intent: Disable default EBS encryption
    question: How do I stop EBS volumes from being encrypted by default?
  - id: EnableEbsEncryptionByDefault
    intent: Enable default EBS encryption
    question: How do I make all new EBS volumes encrypted by default?
  - id: GetEbsEncryptionByDefault
    intent: Check whether default EBS encryption is on
    question: Is EBS encryption by default enabled for my account?
  phrasing_ops: 3
  slug: amazon-ec2-ebs-encryption-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Egress Only Internet Gateway API from Amazon EC2 — 3 operation(s) for ec2 egress only internet gateway.
  name: Amazon EC2 Ec2 Egress Only Internet Gateway API
  phrasing_intents:
  - id: CreateEgressOnlyInternetGateway
    intent: Create an egress-only internet gateway
    question: How do I allow IPv6-only outbound traffic from a VPC?
  - id: DeleteEgressOnlyInternetGateway
    intent: Delete an egress-only internet gateway
    question: How do I remove an egress-only internet gateway?
  - id: DescribeEgressOnlyInternetGateways
    intent: Describe egress-only internet gateways
    question: Which egress-only internet gateways exist in my account?
  phrasing_ops: 3
  slug: amazon-ec2-egress-only-internet-gateway-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Fast Snapshot Restore API from Amazon EC2 — 3 operation(s) for ec2 fast snapshot restore.
  name: Amazon EC2 Ec2 Fast Snapshot Restore API
  phrasing_intents:
  - id: DescribeFastSnapshotRestores
    intent: Describe fast snapshot restore status
    question: Which snapshots have fast snapshot restore enabled in my account?
  - id: DisableFastSnapshotRestores
    intent: Disable fast snapshot restore for snapshots
    question: How do I turn off fast snapshot restore for a snapshot in an Availability Zone?
  - id: EnableFastSnapshotRestores
    intent: Enable fast snapshot restore for snapshots
    question: How do I turn on fast snapshot restore so I can launch volumes from a snapshot in seconds?
  phrasing_ops: 3
  slug: amazon-ec2-fast-snapshot-restore-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Fleet API from Amazon EC2 — 4 operation(s) for ec2 fleet.
  name: Amazon EC2 Ec2 Fleet API
  phrasing_intents:
  - id: CreateFleet
    intent: Create an EC2 Fleet
    question: How do I launch a mixed fleet of On-Demand and Spot instances?
  - id: DeleteFleets
    intent: Delete an EC2 Fleet
    question: How do I delete an EC2 Fleet and terminate its instances?
  - id: DescribeFleets
    intent: Describe EC2 Fleets
    question: What is the status of my EC2 Fleets?
  - id: ModifyFleet
    intent: Modify an EC2 Fleet
    question: How do I scale up an existing EC2 Fleet?
  phrasing_ops: 4
  slug: amazon-ec2-fleet-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Flow Log API from Amazon EC2 — 3 operation(s) for ec2 flow log.
  name: Amazon EC2 Ec2 Flow Log API
  phrasing_intents:
  - id: CreateFlowLogs
    intent: Create flow logs for VPC traffic
    question: How do I capture all IP traffic on a VPC or subnet with flow logs?
  - id: DeleteFlowLogs
    intent: Delete flow logs
    question: How do I stop and remove flow logs I no longer need?
  - id: DescribeFlowLogs
    intent: Describe flow logs
    question: Which flow logs are currently set up for my VPC?
  phrasing_ops: 3
  slug: amazon-ec2-flow-log-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Fpga Image API from Amazon EC2 — 3 operation(s) for ec2 fpga image.
  name: Amazon EC2 Ec2 Fpga Image API
  phrasing_intents:
  - id: CreateFpgaImage
    intent: Create an FPGA image from a design checkpoint
    question: How do I turn a design checkpoint into an FPGA image I can deploy?
  - id: DeleteFpgaImage
    intent: Delete an FPGA image
    question: How do I remove an FPGA image I no longer need?
  - id: DescribeFpgaImages
    intent: List FPGA images
    question: Which FPGA images are available to me?
  phrasing_ops: 3
  slug: amazon-ec2-fpga-image-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Fpga Image Attribute API from Amazon EC2 — 3 operation(s) for ec2 fpga image attribute.
  name: Amazon EC2 Ec2 Fpga Image Attribute API
  phrasing_intents:
  - id: DescribeFpgaImageAttribute
    intent: Describe an FPGA image attribute
    question: What is the load permission on an Amazon FPGA Image?
  - id: ModifyFpgaImageAttribute
    intent: Modify an FPGA image attribute
    question: How do I share an FPGA image with another account?
  - id: ResetFpgaImageAttribute
    intent: Reset an FPGA image attribute to default
    question: How do I remove load permission on an FPGA image?
  phrasing_ops: 3
  slug: amazon-ec2-fpga-image-attribute-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Image API from Amazon EC2 — 7 operation(s) for ec2 image.
  name: Amazon EC2 Ec2 Image API
  phrasing_intents:
  - id: CreateImage
    intent: Create an AMI from a running or stopped instance
    question: How do I create an Amazon Machine Image from an instance I own?
  - id: DeregisterImage
    intent: Deregister an AMI so it can't launch new instances
    question: How do I stop an AMI from launching new instances?
  - id: DescribeImages
    intent: List AMIs available to me
    question: Which AMIs are available to me, including public and shared ones?
  - id: DisableImage
    intent: Disable an AMI so it can't be launched or shared
    question: How do I stop an AMI from being launched by anyone?
  - id: EnableImage
    intent: Re-enable a disabled AMI
    question: How do I make a disabled AMI available for instance launches again?
  - id: ExportImage
    intent: Export an AMI to a VM file in S3
    question: How do I export an AMI as a VM file for import into another environment?
  - id: ImportImage
    intent: Import a VM image into an AMI
    question: How do I import a virtual machine image into EC2 as an AMI?
  - id: ListImagesInRecycleBin
    intent: List AMIs in the Recycle Bin
    question: What AMIs are currently in the EC2 Recycle Bin?
  phrasing_ops: 10
  slug: amazon-ec2-image-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Image Attribute API from Amazon EC2 — 3 operation(s) for ec2 image attribute.
  name: Amazon EC2 Ec2 Image Attribute API
  phrasing_intents:
  - id: DescribeImageAttribute
    intent: Describe an AMI attribute
    question: How do I see which users or groups can launch an AMI?
  - id: ModifyImageAttribute
    intent: Modify an AMI attribute
    question: How do I change the description of an AMI?
  - id: ResetImageAttribute
    intent: Reset an AMI attribute to default
    question: How do I clear the launch permission on an AMI?
  phrasing_ops: 3
  slug: amazon-ec2-image-attribute-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Image Usage Report API from Amazon EC2 — 3 operation(s) for ec2 image usage report.
  name: Amazon EC2 Ec2 Image Usage Report API
  phrasing_intents:
  - id: CreateImageUsageReport
    intent: Create an AMI usage report
    question: Which accounts are using my AMI across AWS?
  - id: DeleteImageUsageReport
    intent: Delete an AMI usage report
    question: How do I delete an AMI usage report?
  - id: DescribeImageUsageReports
    intent: Describe AMI usage reports
    question: What is the status of my AMI usage reports?
  phrasing_ops: 3
  slug: amazon-ec2-image-usage-report-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Instance Attribute API from Amazon EC2 — 3 operation(s) for ec2 instance attribute.
  name: Amazon EC2 Ec2 Instance Attribute API
  phrasing_intents:
  - id: DescribeInstanceAttribute
    intent: Get an instance attribute
    question: How do I check whether source/destination checking is on for an instance?
  - id: ModifyInstanceAttribute
    intent: Modify an instance attribute
    question: How do I change an instance's type or kernel?
  - id: ResetInstanceAttribute
    intent: Reset an instance attribute to default
    question: How do I reset source/destination checking on an instance back to its default?
  phrasing_ops: 3
  slug: amazon-ec2-instance-attribute-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Instance Connect Endpoint API from Amazon EC2 — 4 operation(s) for ec2 instance connect endpoint.
  name: Amazon EC2 Ec2 Instance Connect Endpoint API
  phrasing_intents:
  - id: CreateInstanceConnectEndpoint
    intent: Create an Instance Connect Endpoint
    question: How do I let users connect to my instances without a public IP address?
  - id: DeleteInstanceConnectEndpoint
    intent: Delete an Instance Connect Endpoint
    question: How do I remove an Instance Connect Endpoint I no longer need?
  - id: DescribeInstanceConnectEndpoints
    intent: Describe Instance Connect Endpoints
    question: Which EC2 Instance Connect Endpoints exist in my account?
  - id: ModifyInstanceConnectEndpoint
    intent: Modify an Instance Connect Endpoint
    question: How do I change the IP address type of an existing Instance Connect Endpoint?
  phrasing_ops: 4
  slug: amazon-ec2-instance-connect-endpoint-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Instance Event Notification Attribute API from Amazon EC2 — 3 operation(s) for ec2 instance event notification attribute.
  name: Amazon EC2 Ec2 Instance Event Notification Attribute API
  phrasing_intents:
  - id: DeregisterInstanceEventNotificationAttributes
    intent: Stop including tag keys in instance event notifications
    question: How do I stop scheduled event emails from including certain tag keys?
  - id: DescribeInstanceEventNotificationAttributes
    intent: List tag keys in scheduled event notifications
    question: Which tag keys are currently set to appear in scheduled event notifications for EC2 resources?
  - id: RegisterInstanceEventNotificationAttributes
    intent: Include tag keys in instance event notifications
    question: How do I get scheduled event emails to include specific tag keys?
  phrasing_ops: 3
  slug: amazon-ec2-instance-event-notification-attribute-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Instance Event Window API from Amazon EC2 — 6 operation(s) for ec2 instance event window.
  name: Amazon EC2 Ec2 Instance Event Window API
  phrasing_intents:
  - id: AssociateInstanceEventWindow
    intent: Associate targets with an instance event window
    question: How do I let scheduled events run during a specific time window?
  - id: CreateInstanceEventWindow
    intent: Create an instance event window
    question: How do I define a time window for scheduled events?
  - id: DeleteInstanceEventWindow
    intent: Delete an instance event window
    question: How do I remove an event window?
  - id: DescribeInstanceEventWindows
    intent: Describe instance event windows
    question: Which event windows exist and when do they run?
  - id: DisassociateInstanceEventWindow
    intent: Remove targets from an instance event window
    question: How do I stop scheduled events from running in a window?
  - id: ModifyInstanceEventWindow
    intent: Change an instance event window's schedule
    question: Can I change when an existing event window runs?
  phrasing_ops: 6
  slug: amazon-ec2-instance-event-window-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Internet Gateway API from Amazon EC2 — 5 operation(s) for ec2 internet gateway.
  name: Amazon EC2 Ec2 Internet Gateway API
  phrasing_intents:
  - id: AttachInternetGateway
    intent: Attach an internet gateway to a VPC
    question: How do I connect my VPC to the internet by attaching an internet gateway?
  - id: CreateInternetGateway
    intent: Create an internet gateway
    question: How do I create an internet gateway for a VPC?
  - id: DeleteInternetGateway
    intent: Delete an internet gateway
    question: How do I delete an internet gateway I no longer need?
  - id: DescribeInternetGateways
    intent: Describe internet gateways
    question: Which internet gateways do I have in my account?
  - id: DetachInternetGateway
    intent: Detach an internet gateway from a VPC
    question: How do I disconnect an internet gateway from a VPC?
  phrasing_ops: 5
  slug: amazon-ec2-internet-gateway-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam API from Amazon EC2 — 4 operation(s) for ec2 ipam.
  name: Amazon EC2 Ec2 Ipam API
  phrasing_intents:
  - id: CreateIpam
    intent: Create an IP address manager
    question: How do I set up IPAM to manage IP addresses across my organization?
  - id: DeleteIpam
    intent: Delete an IP address manager
    question: How do I delete an IPAM and all its monitored data?
  - id: DescribeIpams
    intent: Describe IP address managers
    question: Which IPAMs exist in my account?
  - id: ModifyIpam
    intent: Modify an IP address manager
    question: How do I change the description or operating Regions of an IPAM?
  phrasing_ops: 4
  slug: amazon-ec2-ipam-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Byoasn API from Amazon EC2 — 3 operation(s) for ec2 ipam byoasn.
  name: Amazon EC2 Ec2 Ipam Byoasn API
  phrasing_intents:
  - id: AssociateIpamByoasn
    intent: Associate an ASN with a BYOIP CIDR
    question: How do I advertise my own ASN through IPAM?
  - id: DescribeIpamByoasn
    intent: Describe BYOIP ASN associations
    question: Which ASNs are associated with my BYOIP CIDRs?
  - id: DisassociateIpamByoasn
    intent: Disassociate an ASN from a BYOIP CIDR
    question: How do I remove an ASN association from a BYOIP CIDR?
  phrasing_ops: 3
  slug: amazon-ec2-ipam-byoasn-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam External Resource Verification Token API from Amazon EC2 — 3 operation(s) for ec2 ipam external resource verification token.
  name: Amazon EC2 Ec2 Ipam External Resource Verification Token API
  phrasing_intents:
  - id: CreateIpamExternalResourceVerificationToken
    intent: Create a token to verify external IP ownership
    question: How do I prove I control an external IP address range before bringing it into IPAM?
  - id: DeleteIpamExternalResourceVerificationToken
    intent: Delete an external resource verification token
    question: How do I revoke a verification token I no longer need?
  - id: DescribeIpamExternalResourceVerificationTokens
    intent: Describe EC2 IPAM external resource verification tokens
    question: How do I check whether a verification token exists for my external resource?
  phrasing_ops: 3
  slug: amazon-ec2-ipam-external-resource-verification-token-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Internet Registry Association API from Amazon EC2 — 4 operation(s) for ec2 ipam internet registry association.
  name: Amazon EC2 Ec2 Ipam Internet Registry Association API
  phrasing_intents:
  - id: CreateIpamInternetRegistryAssociation
    intent: Associate an IPAM with a Regional Internet Registry
    question: How do I link my IPAM to a Regional Internet Registry for RPKI?
  - id: DeleteIpamInternetRegistryAssociation
    intent: Delete an IPAM internet registry association
    question: How do I remove an IPAM's association with a Regional Internet Registry?
  - id: DescribeIpamInternetRegistryAssociations
    intent: Describe IPAM internet registry associations
    question: Which IPAMs are associated with a Regional Internet Registry?
  - id: EnableIpamInternetRegistryAssociation
    intent: Enable RPKI on an internet registry association
    question: How do I turn on Resource Public Key Infrastructure for an RIR association?
  phrasing_ops: 4
  slug: amazon-ec2-ipam-internet-registry-association-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Policy API from Amazon EC2 — 5 operation(s) for ec2 ipam policy.
  name: Amazon EC2 Ec2 Ipam Policy API
  phrasing_intents:
  - id: CreateIpamPolicy
    intent: Create an IPAM policy
    question: How do I create a policy that maps services to IPAM pools?
  - id: DeleteIpamPolicy
    intent: Delete an IPAM policy
    question: How do I delete an IPAM policy?
  - id: DescribeIpamPolicies
    intent: Describe IPAM policies
    question: Which IPAM policies are configured?
  - id: DisableIpamPolicy
    intent: Disable an IPAM policy
    question: How do I stop an IPAM policy from applying to an organization target?
  - id: EnableIpamPolicy
    intent: Enable an IPAM policy
    question: How do I turn an IPAM policy back on for an account?
  phrasing_ops: 5
  slug: amazon-ec2-ipam-policy-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Pool Allocation API from Amazon EC2 — 3 operation(s) for ec2 ipam pool allocation.
  name: Amazon EC2 Ec2 Ipam Pool Allocation API
  phrasing_intents:
  - id: DescribeIpamPoolAllocations
    intent: Describe IPAM pool allocations
    question: Which CIDR allocations are owned by my account in an IPAM pool?
  - id: GetIpamPoolAllocations
    intent: List all CIDR allocations in an IPAM pool
    question: What CIDR ranges have been allocated in an IPAM pool?
  - id: ModifyIpamPoolAllocation
    intent: Change the description of an IPAM pool allocation
    question: How do I change the description on an IPAM pool allocation?
  phrasing_ops: 3
  slug: amazon-ec2-ipam-pool-allocation-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Pool API from Amazon EC2 — 4 operation(s) for ec2 ipam pool.
  name: Amazon EC2 Ec2 Ipam Pool API
  phrasing_intents:
  - id: CreateIpamPool
    intent: Create an IPAM pool
    question: How do I create a pool of IPv4 addresses for IPAM?
  - id: DeleteIpamPool
    intent: Delete an IPAM pool
    question: How do I delete an IPAM pool that still has allocations?
  - id: DescribeIpamPools
    intent: Describe IPAM pools
    question: What are the CIDR ranges and allocations of my IPAM pools?
  - id: ModifyIpamPool
    intent: Modify an IPAM pool
    question: How do I change the default netmask length of an IPAM pool?
  phrasing_ops: 4
  slug: amazon-ec2-ipam-pool-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Prefix List Resolver API from Amazon EC2 — 4 operation(s) for ec2 ipam prefix list resolver.
  name: Amazon EC2 Ec2 Ipam Prefix List Resolver API
  phrasing_intents:
  - id: CreateIpamPrefixListResolver
    intent: Create an IPAM prefix list resolver
    question: How do I automate prefix list updates by syncing IPAM CIDRs with my prefix lists?
  - id: DeleteIpamPrefixListResolver
    intent: Delete an IPAM prefix list resolver
    question: How do I remove an IPAM prefix list resolver?
  - id: DescribeIpamPrefixListResolvers
    intent: Describe IPAM prefix list resolvers
    question: What CIDR selection rules does my IPAM prefix list resolver use?
  - id: ModifyIpamPrefixListResolver
    intent: Modify an IPAM prefix list resolver
    question: How do I change the CIDR selection rules on an existing resolver?
  phrasing_ops: 4
  slug: amazon-ec2-ipam-prefix-list-resolver-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Prefix List Resolver Target API from Amazon EC2 — 4 operation(s) for ec2 ipam prefix list resolver target.
  name: Amazon EC2 Ec2 Ipam Prefix List Resolver Target API
  phrasing_intents:
  - id: CreateIpamPrefixListResolverTarget
    intent: Create a prefix list resolver target
    question: How do I get an IPAM prefix list resolver to sync CIDRs into my prefix list?
  - id: DeleteIpamPrefixListResolverTarget
    intent: Delete a prefix list resolver target
    question: How do I stop a resolver from syncing into a prefix list?
  - id: DescribeIpamPrefixListResolverTargets
    intent: Describe prefix list resolver targets
    question: Which prefix list resolver targets exist in my account?
  - id: ModifyIpamPrefixListResolverTarget
    intent: Change a prefix list resolver target
    question: Can I pin a resolver target to a specific prefix list version?
  phrasing_ops: 4
  slug: amazon-ec2-ipam-prefix-list-resolver-target-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Resource Discovery API from Amazon EC2 — 6 operation(s) for ec2 ipam resource discovery.
  name: Amazon EC2 Ec2 Ipam Resource Discovery API
  phrasing_intents:
  - id: AssociateIpamResourceDiscovery
    intent: Associate a resource discovery with IPAM
    question: How do I let IPAM monitor resources in a new region?
  - id: CreateIpamResourceDiscovery
    intent: Create an IPAM resource discovery
    question: How do I enable IPAM to manage resources owned by my account?
  - id: DeleteIpamResourceDiscovery
    intent: Delete an IPAM resource discovery
    question: How do I stop IPAM from discovering resources in a region?
  - id: DescribeIpamResourceDiscoveries
    intent: List IPAM resource discoveries
    question: Which resource discoveries does my IPAM have?
  - id: DisassociateIpamResourceDiscovery
    intent: Disassociate a resource discovery from IPAM
    question: How do I detach a resource discovery from IPAM?
  - id: ModifyIpamResourceDiscovery
    intent: Modify an IPAM resource discovery
    question: How do I add a region to an existing resource discovery?
  phrasing_ops: 6
  slug: amazon-ec2-ipam-resource-discovery-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Routing Policy Registration API from Amazon EC2 — 5 operation(s) for ec2 ipam routing policy registration.
  name: Amazon EC2 Ec2 Ipam Routing Policy Registration API
  phrasing_intents:
  - id: BatchModifyIpamRoutingPolicyRegistrations
    intent: Apply batch changes to ROA registrations
    question: Can I create, update or delete several Route Origin Authorizations in one call?
  - id: CreateIpamRoutingPolicyRegistration
    intent: Create a ROA registration for a CIDR
    question: How do I publish a Route Origin Authorization for a prefix and its ASNs?
  - id: DeleteIpamRoutingPolicyRegistration
    intent: Delete a ROA registration
    question: How do I remove a Route Origin Authorization for a CIDR?
  - id: GetIpamRoutingPolicyRegistrations
    intent: List ROA registrations for an association
    question: Which Route Origin Authorizations have been created or are pending for an internet registry association?
  - id: ModifyIpamRoutingPolicyRegistration
    intent: Update a ROA registration
    question: How do I change the ASNs or maximum prefix length of an existing ROA?
  phrasing_ops: 5
  slug: amazon-ec2-ipam-routing-policy-registration-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Ipam Scope API from Amazon EC2 — 4 operation(s) for ec2 ipam scope.
  name: Amazon EC2 Ec2 Ipam Scope API
  phrasing_intents:
  - id: CreateIpamScope
    intent: Create an IPAM scope
    question: How do I create a new scope in IPAM to organize my IPv4 and IPv6 address space?
  - id: DeleteIpamScope
    intent: Delete an IPAM scope
    question: How do I delete a custom scope from IPAM?
  - id: DescribeIpamScopes
    intent: Describe IPAM scopes
    question: What scopes exist in my IPAM?
  - id: ModifyIpamScope
    intent: Modify an IPAM scope
    question: How do I change the description of an existing scope?
  phrasing_ops: 4
  slug: amazon-ec2-ipam-scope-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Launch Template Version API from Amazon EC2 — 3 operation(s) for ec2 launch template version.
  name: Amazon EC2 Ec2 Launch Template Version API
  phrasing_intents:
  - id: CreateLaunchTemplateVersion
    intent: Create a version of a launch template
    question: How do I add a new version to a launch template with different settings?
  - id: DeleteLaunchTemplateVersions
    intent: Delete launch template versions
    question: How do I remove old versions of a launch template?
  - id: DescribeLaunchTemplateVersions
    intent: Describe launch template versions
    question: What settings does each version of my launch template have?
  phrasing_ops: 3
  slug: amazon-ec2-launch-template-version-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Local Gateway Route API from Amazon EC2 — 4 operation(s) for ec2 local gateway route.
  name: Amazon EC2 Ec2 Local Gateway Route API
  phrasing_intents:
  - id: CreateLocalGatewayRoute
    intent: Add a static route to a local gateway route table
    question: How do I route traffic to a local gateway virtual interface group?
  - id: DeleteLocalGatewayRoute
    intent: Delete a static route from a local gateway route table
    question: How do I remove a static route from a local gateway route table?
  - id: ModifyLocalGatewayRoute
    intent: Change a static route in a local gateway route table
    question: How do I change the target of an existing local gateway route?
  - id: SearchLocalGatewayRoutes
    intent: Search routes in a local gateway route table
    question: Which static routes are in my local gateway route table?
  phrasing_ops: 4
  slug: amazon-ec2-local-gateway-route-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Local Gateway Route Table API from Amazon EC2 — 3 operation(s) for ec2 local gateway route table.
  name: Amazon EC2 Ec2 Local Gateway Route Table API
  phrasing_intents:
  - id: CreateLocalGatewayRouteTable
    intent: Create a local gateway route table
    question: How do I create a route table for a local gateway?
  - id: DeleteLocalGatewayRouteTable
    intent: Delete a local gateway route table
    question: How do I delete a local gateway route table?
  - id: DescribeLocalGatewayRouteTables
    intent: Describe local gateway route tables
    question: What are the route tables for my local gateways?
  phrasing_ops: 3
  slug: amazon-ec2-local-gateway-route-table-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Local Gateway Route Table Virtual Interface Group Association API from Amazon EC2 — 3 operation(s) for ec2 local gateway route table virtual interface group association.
  name: Amazon EC2 Ec2 Local Gateway Route Table Virtual Interface Group Association API
  phrasing_intents:
  - id: CreateLocalGatewayRouteTableVirtualInterfaceGroupAssociation
    intent: Associate a virtual interface group with a route table
    question: How do I attach a virtual interface group to a local gateway route table?
  - id: DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociation
    intent: Remove a virtual interface group from a route table
    question: How do I detach a virtual interface group from a route table?
  - id: DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations
    intent: Describe route table to virtual interface group associations
    question: Which virtual interface groups are attached to my local gateway route tables?
  phrasing_ops: 3
  slug: amazon-ec2-local-gateway-route-table-virtual-interface-group-association-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Local Gateway Route Table Vpc Association API from Amazon EC2 — 3 operation(s) for ec2 local gateway route table vpc association.
  name: Amazon EC2 Ec2 Local Gateway Route Table Vpc Association API
  phrasing_intents:
  - id: CreateLocalGatewayRouteTableVpcAssociation
    intent: Associate a VPC with a local gateway route table
    question: How do I route VPC traffic through a local gateway?
  - id: DeleteLocalGatewayRouteTableVpcAssociation
    intent: Remove a VPC from a local gateway route table
    question: How do I detach a VPC from a local gateway route table?
  - id: DescribeLocalGatewayRouteTableVpcAssociations
    intent: Describe local gateway route table to VPC associations
    question: Which VPCs are attached to my local gateway route tables?
  phrasing_ops: 3
  slug: amazon-ec2-local-gateway-route-table-vpc-association-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Local Gateway Virtual Interface API from Amazon EC2 — 3 operation(s) for ec2 local gateway virtual interface.
  name: Amazon EC2 Ec2 Local Gateway Virtual Interface API
  phrasing_intents:
  - id: CreateLocalGatewayVirtualInterface
    intent: Create a local gateway virtual interface
    question: How do I attach a virtual interface to a local gateway on an Outpost?
  - id: DeleteLocalGatewayVirtualInterface
    intent: Delete a local gateway virtual interface
    question: How do I detach a virtual interface from a local gateway?
  - id: DescribeLocalGatewayVirtualInterfaces
    intent: Describe local gateway virtual interfaces
    question: Which virtual interfaces are attached to my local gateway?
  phrasing_ops: 3
  slug: amazon-ec2-local-gateway-virtual-interface-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Local Gateway Virtual Interface Group API from Amazon EC2 — 3 operation(s) for ec2 local gateway virtual interface group.
  name: Amazon EC2 Ec2 Local Gateway Virtual Interface Group API
  phrasing_intents:
  - id: CreateLocalGatewayVirtualInterfaceGroup
    intent: Create a local gateway virtual interface group
    question: How do I group virtual interfaces on a local gateway?
  - id: DeleteLocalGatewayVirtualInterfaceGroup
    intent: Delete a local gateway virtual interface group
    question: How do I remove a virtual interface group from a local gateway?
  - id: DescribeLocalGatewayVirtualInterfaceGroups
    intent: Describe local gateway virtual interface groups
    question: Which virtual interface groups exist on my local gateways?
  phrasing_ops: 3
  slug: amazon-ec2-local-gateway-virtual-interface-group-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Managed Prefix List API from Amazon EC2 — 4 operation(s) for ec2 managed prefix list.
  name: Amazon EC2 Ec2 Managed Prefix List API
  phrasing_intents:
  - id: CreateManagedPrefixList
    intent: Create a managed prefix list
    question: How do I create a managed prefix list for CIDR entries?
  - id: DeleteManagedPrefixList
    intent: Delete a managed prefix list
    question: How do I delete a managed prefix list?
  - id: DescribeManagedPrefixLists
    intent: Describe managed prefix lists
    question: Which managed prefix lists do I have?
  - id: ModifyManagedPrefixList
    intent: Modify a managed prefix list
    question: How do I add entries to an existing managed prefix list?
  phrasing_ops: 4
  slug: amazon-ec2-managed-prefix-list-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Nat Gateway API from Amazon EC2 — 3 operation(s) for ec2 nat gateway.
  name: Amazon EC2 Ec2 Nat Gateway API
  phrasing_intents:
  - id: CreateNatGateway
    intent: Create a NAT gateway in a subnet
    question: How do I let instances in a private subnet reach the internet?
  - id: DeleteNatGateway
    intent: Delete a NAT gateway
    question: How do I remove a NAT gateway from my subnet?
  - id: DescribeNatGateways
    intent: Describe NAT gateways
    question: Which NAT gateways exist in my VPC?
  phrasing_ops: 3
  slug: amazon-ec2-nat-gateway-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Network Acl API from Amazon EC2 — 3 operation(s) for ec2 network acl.
  name: Amazon EC2 Ec2 Network Acl API
  phrasing_intents:
  - id: CreateNetworkAcl
    intent: Create a network ACL in a VPC
    question: How do I add a new network ACL as an extra layer of security on top of security groups in my VPC?
  - id: DeleteNetworkAcl
    intent: Delete a network ACL
    question: Can I delete a network ACL that is still associated with a subnet?
  - id: DescribeNetworkAcls
    intent: Describe network ACLs
    question: What are the rules and associations of my VPC network ACLs?
  phrasing_ops: 3
  slug: amazon-ec2-network-acl-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Network Insights Access Scope API from Amazon EC2 — 3 operation(s) for ec2 network insights access scope.
  name: Amazon EC2 Ec2 Network Insights Access Scope API
  phrasing_intents:
  - id: CreateNetworkInsightsAccessScope
    intent: Create a Network Access Analyzer scope
    question: How do I define which network paths Network Access Analyzer inspects?
  - id: DeleteNetworkInsightsAccessScope
    intent: Delete a Network Access Analyzer scope
    question: How do I remove a Network Access Analyzer scope?
  - id: DescribeNetworkInsightsAccessScopes
    intent: Describe Network Access Analyzer scopes
    question: Which Network Access Analyzer scopes exist in my account?
  phrasing_ops: 3
  slug: amazon-ec2-network-insights-access-scope-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Network Insights Path API from Amazon EC2 — 3 operation(s) for ec2 network insights path.
  name: Amazon EC2 Ec2 Network Insights Path API
  phrasing_intents:
  - id: CreateNetworkInsightsPath
    intent: Create a path for reachability analysis
    question: How do I test whether two VPC resources can reach each other?
  - id: DeleteNetworkInsightsPath
    intent: Delete a reachability path
    question: How do I remove a path I no longer analyze?
  - id: DescribeNetworkInsightsPaths
    intent: Describe reachability paths
    question: Which reachability paths have I created?
  phrasing_ops: 3
  slug: amazon-ec2-network-insights-path-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Network Interface API from Amazon EC2 — 5 operation(s) for ec2 network interface.
  name: Amazon EC2 Ec2 Network Interface API
  phrasing_intents:
  - id: AttachNetworkInterface
    intent: Attach a network interface to an instance
    question: How do I attach an additional network interface to an EC2 instance?
  - id: CreateNetworkInterface
    intent: Create a network interface in a subnet
    question: How do I create a network interface in a subnet with a primary private IP address?
  - id: DeleteNetworkInterface
    intent: Delete a network interface
    question: How do I delete a network interface I no longer need?
  - id: DescribeNetworkInterfaces
    intent: Describe Amazon EC2 network interfaces
    question: What IP addresses and subnets are my elastic network interfaces on?
  - id: DetachNetworkInterface
    intent: Detach an elastic network interface
    question: How do I detach a network interface from an instance?
  phrasing_ops: 5
  slug: amazon-ec2-network-interface-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Network Interface Attribute API from Amazon EC2 — 3 operation(s) for ec2 network interface attribute.
  name: Amazon EC2 Ec2 Network Interface Attribute API
  phrasing_intents:
  - id: DescribeNetworkInterfaceAttribute
    intent: Describe a network interface attribute
    question: How do I see which security groups a network interface belongs to?
  - id: ModifyNetworkInterfaceAttribute
    intent: Modify a network interface attribute
    question: How do I attach security groups to an existing network interface?
  - id: ResetNetworkInterfaceAttribute
    intent: Reset a network interface attribute
    question: How do I reset source/destination checking on a network interface?
  phrasing_ops: 3
  slug: amazon-ec2-network-interface-attribute-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Network Interface Permission API from Amazon EC2 — 3 operation(s) for ec2 network interface permission.
  name: Amazon EC2 Ec2 Network Interface Permission API
  phrasing_intents:
  - id: CreateNetworkInterfacePermission
    intent: Grant an account permission to attach my network interface
    question: How do I let another AWS account attach my Elastic Network Interface to their instance?
  - id: DeleteNetworkInterfacePermission
    intent: Revoke a network interface permission
    question: How do I stop another account from attaching a network interface?
  - id: DescribeNetworkInterfacePermissions
    intent: List permissions on network interfaces
    question: Who has permission to attach my network interfaces?
  phrasing_ops: 3
  slug: amazon-ec2-network-interface-permission-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Operations API from Amazon EC2 — 352 operation(s) for ec2 operations.
  name: Amazon EC2 Ec2 Operations API
  slug: amazon-ec2-operations-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Placement Group API from Amazon EC2 — 3 operation(s) for ec2 placement group.
  name: Amazon EC2 Ec2 Placement Group API
  phrasing_intents:
  - id: CreatePlacementGroup
    intent: Create a placement group
    question: How do I group instances together in a single Availability Zone for low latency?
  - id: DeletePlacementGroup
    intent: Delete a placement group
    question: How do I remove a placement group I no longer need?
  - id: DescribePlacementGroups
    intent: Describe placement groups
    question: Which placement groups exist for my account?
  phrasing_ops: 3
  slug: amazon-ec2-placement-group-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Public Ipv4 Pool API from Amazon EC2 — 3 operation(s) for ec2 public ipv4 pool.
  name: Amazon EC2 Ec2 Public Ipv4 Pool API
  phrasing_intents:
  - id: CreatePublicIpv4Pool
    intent: Create a public IPv4 pool
    question: How do I create a public IPv4 pool for bringing my own CIDRs into IPAM?
  - id: DeletePublicIpv4Pool
    intent: Delete a public IPv4 pool
    question: How do I delete a public IPv4 pool I no longer need?
  - id: DescribePublicIpv4Pools
    intent: Describe public IPv4 pools
    question: Which public IPv4 pools do I own?
  phrasing_ops: 3
  slug: amazon-ec2-public-ipv4-pool-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Reserved Instances Listing API from Amazon EC2 — 3 operation(s) for ec2 reserved instances listing.
  name: Amazon EC2 Ec2 Reserved Instances Listing API
  phrasing_intents:
  - id: CancelReservedInstancesListing
    intent: Cancel a Reserved Instance listing
    question: How do I stop selling a Standard Reserved Instance I listed in the marketplace?
  - id: CreateReservedInstancesListing
    intent: List a Standard Reserved Instance for sale
    question: How do I sell my Standard Reserved Instance capacity in the marketplace?
  - id: DescribeReservedInstancesListings
    intent: List my Reserved Instance listings
    question: What Reserved Instance listings have I created?
  phrasing_ops: 3
  slug: amazon-ec2-reserved-instances-listing-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Route Server API from Amazon EC2 — 6 operation(s) for ec2 route server.
  name: Amazon EC2 Ec2 Route Server API
  phrasing_intents:
  - id: AssociateRouteServer
    intent: Associate a route server with a VPC
    question: How do I connect a route server to a VPC so it can exchange BGP routes?
  - id: CreateRouteServer
    intent: Create a route server
    question: Can I create a route server to manage dynamic routing in my VPC?
  - id: DeleteRouteServer
    intent: Delete a route server
    question: How do I remove a route server I no longer need?
  - id: DescribeRouteServers
    intent: Describe route servers
    question: What is the state of my route servers?
  - id: DisassociateRouteServer
    intent: Disassociate a route server from a VPC
    question: How do I disconnect a route server from a VPC?
  - id: ModifyRouteServer
    intent: Modify a route server's settings
    question: How do I change whether a route server persists routes after BGP sessions end?
  phrasing_ops: 6
  slug: amazon-ec2-route-server-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Route Server Endpoint API from Amazon EC2 — 3 operation(s) for ec2 route server endpoint.
  name: Amazon EC2 Ec2 Route Server Endpoint API
  phrasing_intents:
  - id: CreateRouteServerEndpoint
    intent: Create a route server endpoint
    question: How do I create a route server endpoint in a subnet?
  - id: DeleteRouteServerEndpoint
    intent: Delete a route server endpoint
    question: How do I remove a route server endpoint from a subnet?
  - id: DescribeRouteServerEndpoints
    intent: Describe route server endpoints
    question: Which route server endpoints exist in my VPC?
  phrasing_ops: 3
  slug: amazon-ec2-route-server-endpoint-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Route Server Peer API from Amazon EC2 — 3 operation(s) for ec2 route server peer.
  name: Amazon EC2 Ec2 Route Server Peer API
  phrasing_intents:
  - id: CreateRouteServerPeer
    intent: Create a route server peer
    question: How do I peer a firewall appliance with a VPC Route Server endpoint?
  - id: DeleteRouteServerPeer
    intent: Delete a route server peer
    question: How do I remove a BGP peer from a route server?
  - id: DescribeRouteServerPeers
    intent: Describe route server peers
    question: Which peers are connected to my route server endpoints?
  phrasing_ops: 3
  slug: amazon-ec2-route-server-peer-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Route Server Propagation API from Amazon EC2 — 3 operation(s) for ec2 route server propagation.
  name: Amazon EC2 Ec2 Route Server Propagation API
  phrasing_intents:
  - id: DisableRouteServerPropagation
    intent: Stop a route server from propagating routes
    question: How do I stop a route server from pushing its routes into a route table?
  - id: EnableRouteServerPropagation
    intent: Start a route server propagating routes
    question: How do I get a route server to push its routes into a route table?
  - id: GetRouteServerPropagations
    intent: Get route server propagation settings
    question: Which route tables is a route server currently propagating routes into?
  phrasing_ops: 3
  slug: amazon-ec2-route-server-propagation-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Route Table API from Amazon EC2 — 5 operation(s) for ec2 route table.
  name: Amazon EC2 Ec2 Route Table API
  phrasing_intents:
  - id: AssociateRouteTable
    intent: Associate a subnet or gateway with a route table
    question: How do I route subnet traffic through a custom route table?
  - id: CreateRouteTable
    intent: Create a route table in a VPC
    question: How do I create a new route table for a VPC?
  - id: DeleteRouteTable
    intent: Delete a route table
    question: How do I delete a custom route table in a VPC?
  - id: DescribeRouteTables
    intent: Describe route tables
    question: What routes are in my route tables?
  - id: DisassociateRouteTable
    intent: Disassociate a subnet or gateway from a route table
    question: How do I stop a subnet from using a route table's routes?
  phrasing_ops: 5
  slug: amazon-ec2-route-table-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Secondary Network API from Amazon EC2 — 3 operation(s) for ec2 secondary network.
  name: Amazon EC2 Ec2 Secondary Network API
  phrasing_intents:
  - id: CreateSecondaryNetwork
    intent: Create a secondary network
    question: How do I create a secondary network with a specific IPv4 CIDR block?
  - id: DeleteSecondaryNetwork
    intent: Delete a secondary network
    question: How do I delete a secondary network?
  - id: DescribeSecondaryNetworks
    intent: Describe secondary networks
    question: Which secondary networks exist in my account?
  phrasing_ops: 3
  slug: amazon-ec2-secondary-network-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Secondary Subnet API from Amazon EC2 — 3 operation(s) for ec2 secondary subnet.
  name: Amazon EC2 Ec2 Secondary Subnet API
  phrasing_intents:
  - id: CreateSecondarySubnet
    intent: Create a secondary subnet
    question: How do I add a secondary subnet to a secondary network?
  - id: DeleteSecondarySubnet
    intent: Delete a secondary subnet
    question: How do I remove a secondary subnet from a secondary network?
  - id: DescribeSecondarySubnets
    intent: Describe secondary subnets
    question: What are the CIDR blocks of my secondary subnets?
  phrasing_ops: 3
  slug: amazon-ec2-secondary-subnet-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Snapshot API from Amazon EC2 — 7 operation(s) for ec2 snapshot.
  name: Amazon EC2 Ec2 Snapshot API
  phrasing_intents:
  - id: CreateSnapshot
    intent: Create a snapshot of an EBS volume
    question: How do I back up an EBS volume by taking a snapshot?
  - id: CreateSnapshots
    intent: Create crash-consistent snapshots of an instance's volumes
    question: How do I snapshot all EBS volumes of an EC2 instance in one call?
  - id: DeleteSnapshot
    intent: Delete an EBS snapshot
    question: How do I delete an EBS snapshot I no longer need?
  - id: DescribeSnapshots
    intent: List and filter EBS snapshots
    question: Which EBS snapshots are available to my account?
  - id: ImportSnapshot
    intent: Import a disk image as an EBS snapshot
    question: How do I import a disk image into an EBS snapshot?
  - id: ListSnapshotsInRecycleBin
    intent: List snapshots in the Recycle Bin
    question: Which snapshots are currently in the Recycle Bin?
  - id: RestoreSnapshotFromRecycleBin
    intent: Restore a snapshot from the Recycle Bin
    question: How do I bring a snapshot back from the Recycle Bin?
  phrasing_ops: 7
  slug: amazon-ec2-snapshot-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Snapshot Attribute API from Amazon EC2 — 3 operation(s) for ec2 snapshot attribute.
  name: Amazon EC2 Ec2 Snapshot Attribute API
  phrasing_intents:
  - id: DescribeSnapshotAttribute
    intent: Describe a snapshot's attribute
    question: What permissions are set on a snapshot?
  - id: ModifySnapshotAttribute
    intent: Change who can create volumes from a snapshot
    question: How do I let another account create an EBS volume from my snapshot?
  - id: ResetSnapshotAttribute
    intent: Reset a snapshot's permissions
    question: How do I clear all create-volume permissions on a snapshot?
  phrasing_ops: 3
  slug: amazon-ec2-snapshot-attribute-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Spot Datafeed Subscription API from Amazon EC2 — 3 operation(s) for ec2 spot datafeed subscription.
  name: Amazon EC2 Ec2 Spot Datafeed Subscription API
  phrasing_intents:
  - id: CreateSpotDatafeedSubscription
    intent: Create a Spot Instance data feed
    question: How do I get Spot Instance usage logs sent to an S3 bucket?
  - id: DeleteSpotDatafeedSubscription
    intent: Delete the Spot data feed subscription
    question: How do I stop EC2 from sending Spot instance data feed notifications to my bucket?
  - id: DescribeSpotDatafeedSubscription
    intent: Describe the Spot data feed subscription
    question: Which S3 bucket receives my Spot instance data feed?
  phrasing_ops: 3
  slug: amazon-ec2-spot-datafeed-subscription-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Spot Fleet Request API from Amazon EC2 — 3 operation(s) for ec2 spot fleet request.
  name: Amazon EC2 Ec2 Spot Fleet Request API
  phrasing_intents:
  - id: CancelSpotFleetRequests
    intent: Cancel Spot Fleet requests
    question: How do I stop a Spot Fleet from launching more instances?
  - id: DescribeSpotFleetRequests
    intent: Describe Spot Fleet requests
    question: What is the status of my Spot Fleet requests?
  - id: ModifySpotFleetRequest
    intent: Modify a Spot Fleet request
    question: How do I scale up a Spot Fleet request?
  phrasing_ops: 3
  slug: amazon-ec2-spot-fleet-request-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Subnet API from Amazon EC2 — 3 operation(s) for ec2 subnet.
  name: Amazon EC2 Ec2 Subnet API
  phrasing_intents:
  - id: CreateSubnet
    intent: Create a subnet in a VPC
    question: How do I create a subnet in a VPC with a specific CIDR block?
  - id: DeleteSubnet
    intent: Delete a subnet
    question: How do I delete a subnet I no longer need?
  - id: DescribeSubnets
    intent: Describe subnets
    question: Which subnets exist in my VPC?
  phrasing_ops: 3
  slug: amazon-ec2-subnet-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Subnet Cidr Reservation API from Amazon EC2 — 3 operation(s) for ec2 subnet cidr reservation.
  name: Amazon EC2 Ec2 Subnet Cidr Reservation API
  phrasing_intents:
  - id: CreateSubnetCidrReservation
    intent: Reserve a CIDR block for a subnet
    question: How do I reserve an IPv6 prefix for a subnet?
  - id: DeleteSubnetCidrReservation
    intent: Delete a subnet CIDR reservation
    question: Can I release the CIDR block a subnet reserved?
  - id: GetSubnetCidrReservations
    intent: List CIDR reservations for a subnet
    question: Which CIDR blocks are reserved in a subnet?
  phrasing_ops: 3
  slug: amazon-ec2-subnet-cidr-reservation-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Tag API from Amazon EC2 — 3 operation(s) for ec2 tag.
  name: Amazon EC2 Ec2 Tag API
  phrasing_intents:
  - id: CreateTags
    intent: Tag EC2 resources
    question: How do I tag my EC2 instances and other resources?
  - id: DeleteTags
    intent: Remove tags from EC2 resources
    question: How do I remove tags from my EC2 resources?
  - id: DescribeTags
    intent: Describe EC2 resource tags
    question: What tags are attached to my EC2 instances?
  phrasing_ops: 3
  slug: amazon-ec2-tag-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Traffic Mirror Filter API from Amazon EC2 — 3 operation(s) for ec2 traffic mirror filter.
  name: Amazon EC2 Ec2 Traffic Mirror Filter API
  phrasing_intents:
  - id: CreateTrafficMirrorFilter
    intent: Create a Traffic Mirror filter
    question: How do I create a Traffic Mirror filter to mirror traffic?
  - id: DeleteTrafficMirrorFilter
    intent: Delete a Traffic Mirror filter
    question: How do I delete a Traffic Mirror filter?
  - id: DescribeTrafficMirrorFilters
    intent: Describe Traffic Mirror filters
    question: What rules are in my Traffic Mirror filters?
  phrasing_ops: 3
  slug: amazon-ec2-traffic-mirror-filter-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Traffic Mirror Filter Rule API from Amazon EC2 — 4 operation(s) for ec2 traffic mirror filter rule.
  name: Amazon EC2 Ec2 Traffic Mirror Filter Rule API
  phrasing_intents:
  - id: CreateTrafficMirrorFilterRule
    intent: Create a Traffic Mirror filter rule
    question: How do I mirror traffic from certain source and destination CIDR blocks?
  - id: DeleteTrafficMirrorFilterRule
    intent: Delete a Traffic Mirror filter rule
    question: How do I stop mirroring traffic by removing a Traffic Mirror rule?
  - id: DescribeTrafficMirrorFilterRules
    intent: List Traffic Mirror filter rules
    question: Which Traffic Mirror rules are defined on a filter?
  - id: ModifyTrafficMirrorFilterRule
    intent: Modify a Traffic Mirror filter rule
    question: How do I change the action or port range of an existing Traffic Mirror rule?
  phrasing_ops: 4
  slug: amazon-ec2-traffic-mirror-filter-rule-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Traffic Mirror Session API from Amazon EC2 — 4 operation(s) for ec2 traffic mirror session.
  name: Amazon EC2 Ec2 Traffic Mirror Session API
  phrasing_intents:
  - id: CreateTrafficMirrorSession
    intent: Create a Traffic Mirror session
    question: How do I mirror traffic from a network interface to a target?
  - id: DeleteTrafficMirrorSession
    intent: Delete a Traffic Mirror session
    question: How do I stop mirroring traffic by deleting a session?
  - id: DescribeTrafficMirrorSessions
    intent: Describe Traffic Mirror sessions
    question: Which Traffic Mirror sessions are running in my account?
  - id: ModifyTrafficMirrorSession
    intent: Modify a Traffic Mirror session
    question: How do I change the target or filter of an existing mirror session?
  phrasing_ops: 4
  slug: amazon-ec2-traffic-mirror-session-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Traffic Mirror Target API from Amazon EC2 — 3 operation(s) for ec2 traffic mirror target.
  name: Amazon EC2 Ec2 Traffic Mirror Target API
  phrasing_intents:
  - id: CreateTrafficMirrorTarget
    intent: Create a Traffic Mirror target
    question: How do I create a target for a Traffic Mirror session?
  - id: DeleteTrafficMirrorTarget
    intent: Delete a Traffic Mirror target
    question: How do I delete a Traffic Mirror target?
  - id: DescribeTrafficMirrorTargets
    intent: List Traffic Mirror targets
    question: Which Traffic Mirror targets exist in my account?
  phrasing_ops: 3
  slug: amazon-ec2-traffic-mirror-target-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway API from Amazon EC2 — 4 operation(s) for ec2 transit gateway.
  name: Amazon EC2 Ec2 Transit Gateway API
  phrasing_intents:
  - id: CreateTransitGateway
    intent: Create a transit gateway
    question: How do I create a transit gateway to connect VPCs and on-premises networks?
  - id: DeleteTransitGateway
    intent: Delete a transit gateway
    question: How do I delete a transit gateway I no longer need?
  - id: DescribeTransitGateways
    intent: Describe transit gateways
    question: What are the details of my transit gateways?
  - id: ModifyTransitGateway
    intent: Modify a transit gateway's settings
    question: How do I change the description of an existing transit gateway?
  phrasing_ops: 4
  slug: amazon-ec2-transit-gateway-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Client Vpn Attachment API from Amazon EC2 — 3 operation(s) for ec2 transit gateway client vpn attachment.
  name: Amazon EC2 Ec2 Transit Gateway Client Vpn Attachment API
  phrasing_intents:
  - id: AcceptTransitGatewayClientVpnAttachment
    intent: Accept a Client VPN attachment to a Transit Gateway
    question: How does a Transit Gateway owner accept a Client VPN attachment request?
  - id: DeleteTransitGatewayClientVpnAttachment
    intent: Delete a Client VPN attachment from a Transit Gateway
    question: How do I remove a Client VPN endpoint's attachment to a Transit Gateway?
  - id: RejectTransitGatewayClientVpnAttachment
    intent: Reject a Client VPN attachment to a Transit Gateway
    question: How does a Transit Gateway owner reject a Client VPN attachment request?
  phrasing_ops: 3
  slug: amazon-ec2-transit-gateway-client-vpn-attachment-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Connect API from Amazon EC2 — 3 operation(s) for ec2 transit gateway connect.
  name: Amazon EC2 Ec2 Transit Gateway Connect API
  phrasing_intents:
  - id: CreateTransitGatewayConnect
    intent: Create a GRE-based Connect attachment
    question: How do I connect an appliance to a transit gateway over GRE?
  - id: DeleteTransitGatewayConnect
    intent: Delete a Connect attachment
    question: How do I remove a GRE tunnel attachment from a transit gateway?
  - id: DescribeTransitGatewayConnects
    intent: Describe Connect attachments
    question: What is the state of my GRE Connect attachments?
  phrasing_ops: 3
  slug: amazon-ec2-transit-gateway-connect-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Connect Peer API from Amazon EC2 — 3 operation(s) for ec2 transit gateway connect peer.
  name: Amazon EC2 Ec2 Transit Gateway Connect Peer API
  phrasing_intents:
  - id: CreateTransitGatewayConnectPeer
    intent: Create a Transit Gateway Connect peer
    question: How do I peer a customer appliance with a transit gateway over Connect?
  - id: DeleteTransitGatewayConnectPeer
    intent: Delete a transit gateway Connect peer
    question: How do I delete an AWS Transit Gateway Connect peer?
  - id: DescribeTransitGatewayConnectPeers
    intent: Describe Transit Gateway Connect peers
    question: Which AWS Transit Gateway Connect peers exist for my transit gateway?
  phrasing_ops: 3
  slug: amazon-ec2-transit-gateway-connect-peer-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Metering Policy API from Amazon EC2 — 4 operation(s) for ec2 transit gateway metering policy.
  name: Amazon EC2 Ec2 Transit Gateway Metering Policy API
  phrasing_intents:
  - id: CreateTransitGatewayMeteringPolicy
    intent: Create a transit gateway metering policy
    question: How do I start metering network traffic on a transit gateway?
  - id: DeleteTransitGatewayMeteringPolicy
    intent: Delete a transit gateway metering policy
    question: How do I stop metering on a transit gateway?
  - id: DescribeTransitGatewayMeteringPolicies
    intent: Describe transit gateway metering policies
    question: Which transit gateways have metering enabled and how is it configured?
  - id: ModifyTransitGatewayMeteringPolicy
    intent: Modify a transit gateway metering policy
    question: How do I add middlebox attachments to an existing metering policy?
  phrasing_ops: 4
  slug: amazon-ec2-transit-gateway-metering-policy-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Metering Policy Entry API from Amazon EC2 — 3 operation(s) for ec2 transit gateway metering policy entry.
  name: Amazon EC2 Ec2 Transit Gateway Metering Policy Entry API
  phrasing_intents:
  - id: CreateTransitGatewayMeteringPolicyEntry
    intent: Add a traffic measurement rule to a transit gateway policy
    question: How do I meter traffic from a specific source attachment on a transit gateway?
  - id: DeleteTransitGatewayMeteringPolicyEntry
    intent: Remove a transit gateway metering policy entry
    question: How do I remove a rule from a transit gateway metering policy?
  - id: GetTransitGatewayMeteringPolicyEntries
    intent: List a transit gateway metering policy's entries
    question: What rules are in my transit gateway metering policy?
  phrasing_ops: 3
  slug: amazon-ec2-transit-gateway-metering-policy-entry-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Multicast Domain API from Amazon EC2 — 5 operation(s) for ec2 transit gateway multicast domain.
  name: Amazon EC2 Ec2 Transit Gateway Multicast Domain API
  phrasing_intents:
  - id: AssociateTransitGatewayMulticastDomain
    intent: Associate subnets and attachments with a multicast domain
    question: How do I add subnets and attachments to a transit gateway multicast domain?
  - id: CreateTransitGatewayMulticastDomain
    intent: Create a multicast domain on a transit gateway
    question: How do I enable multicast routing on a transit gateway?
  - id: DeleteTransitGatewayMulticastDomain
    intent: Delete a multicast domain
    question: How do I remove a multicast domain I no longer need?
  - id: DescribeTransitGatewayMulticastDomains
    intent: Describe transit gateway multicast domains
    question: Which multicast domains exist on my transit gateways?
  - id: DisassociateTransitGatewayMulticastDomain
    intent: Disassociate subnets from a multicast domain
    question: How do I remove subnets from a multicast domain?
  phrasing_ops: 5
  slug: amazon-ec2-transit-gateway-multicast-domain-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Multicast Domain Association API from Amazon EC2 — 3 operation(s) for ec2 transit gateway multicast domain association.
  name: Amazon EC2 Ec2 Transit Gateway Multicast Domain Association API
  phrasing_intents:
  - id: AcceptTransitGatewayMulticastDomainAssociations
    intent: Accept subnet associations with a multicast domain
    question: How do I accept a cross-account subnet association request for a transit gateway multicast domain?
  - id: GetTransitGatewayMulticastDomainAssociations
    intent: List associations for a multicast domain
    question: Which subnets are associated with a transit gateway multicast domain?
  - id: RejectTransitGatewayMulticastDomainAssociations
    intent: Reject subnet associations with a multicast domain
    question: How do I decline a cross-account subnet association request for a multicast domain?
  phrasing_ops: 3
  slug: amazon-ec2-transit-gateway-multicast-domain-association-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Peering Attachment API from Amazon EC2 — 5 operation(s) for ec2 transit gateway peering attachment.
  name: Amazon EC2 Ec2 Transit Gateway Peering Attachment API
  phrasing_intents:
  - id: AcceptTransitGatewayPeeringAttachment
    intent: Accept a transit gateway peering request
    question: How do I accept a transit gateway peering attachment request from another account?
  - id: CreateTransitGatewayPeeringAttachment
    intent: Request a transit gateway peering attachment
    question: How do I peer my transit gateway with another account's transit gateway?
  - id: DeleteTransitGatewayPeeringAttachment
    intent: Delete a transit gateway peering attachment
    question: How do I delete a transit gateway peering attachment?
  - id: DescribeTransitGatewayPeeringAttachments
    intent: List transit gateway peering attachments
    question: Which transit gateway peering attachments do I have?
  - id: RejectTransitGatewayPeeringAttachment
    intent: Reject a transit gateway peering request
    question: How do I decline a transit gateway peering attachment request?
  phrasing_ops: 5
  slug: amazon-ec2-transit-gateway-peering-attachment-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Policy Table API from Amazon EC2 — 5 operation(s) for ec2 transit gateway policy table.
  name: Amazon EC2 Ec2 Transit Gateway Policy Table API
  phrasing_intents:
  - id: AssociateTransitGatewayPolicyTable
    intent: Associate an attachment with a policy table
    question: How do I apply a transit gateway policy table to an attachment?
  - id: CreateTransitGatewayPolicyTable
    intent: Create a transit gateway policy table
    question: How do I create a policy table for a transit gateway?
  - id: DeleteTransitGatewayPolicyTable
    intent: Delete a transit gateway policy table
    question: How do I delete a transit gateway policy table?
  - id: DescribeTransitGatewayPolicyTables
    intent: Describe transit gateway policy tables
    question: Which policy tables exist on my transit gateway?
  - id: DisassociateTransitGatewayPolicyTable
    intent: Remove an attachment from a policy table
    question: How do I detach a policy table from an attachment?
  phrasing_ops: 5
  slug: amazon-ec2-transit-gateway-policy-table-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Policy Table Entry API from Amazon EC2 — 4 operation(s) for ec2 transit gateway policy table entry.
  name: Amazon EC2 Ec2 Transit Gateway Policy Table Entry API
  phrasing_intents:
  - id: CreateTransitGatewayPolicyTableEntry
    intent: Add a policy rule to a transit gateway policy table
    question: How do I route traffic matching a prefix to a specific route table through a transit gateway?
  - id: DeleteTransitGatewayPolicyTableEntry
    intent: Delete a transit gateway policy table entry
    question: How do I remove a policy rule from a transit gateway policy table?
  - id: GetTransitGatewayPolicyTableEntries
    intent: List transit gateway policy table entries
    question: Which route tables does each transit gateway policy table entry point to?
  - id: ModifyTransitGatewayPolicyTableEntry
    intent: Change a transit gateway policy table entry
    question: How do I change the target route table of an existing transit gateway policy table entry?
  phrasing_ops: 4
  slug: amazon-ec2-transit-gateway-policy-table-entry-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Prefix List Reference API from Amazon EC2 — 4 operation(s) for ec2 transit gateway prefix list reference.
  name: Amazon EC2 Ec2 Transit Gateway Prefix List Reference API
  phrasing_intents:
  - id: CreateTransitGatewayPrefixListReference
    intent: Add a prefix list route to a transit gateway route table
    question: How do I send traffic matching a prefix list to a transit gateway attachment?
  - id: DeleteTransitGatewayPrefixListReference
    intent: Remove a prefix list route in a transit gateway route table
    question: How do I stop a prefix list from routing in a transit gateway route table?
  - id: GetTransitGatewayPrefixListReferences
    intent: List prefix list routes in a transit gateway route table
    question: Which prefix lists are referenced in my transit gateway route table?
  - id: ModifyTransitGatewayPrefixListReference
    intent: Change a prefix list route in a transit gateway route table
    question: How do I change which attachment a prefix list route points to?
  phrasing_ops: 4
  slug: amazon-ec2-transit-gateway-prefix-list-reference-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Route API from Amazon EC2 — 4 operation(s) for ec2 transit gateway route.
  name: Amazon EC2 Ec2 Transit Gateway Route API
  phrasing_intents:
  - id: CreateTransitGatewayRoute
    intent: Add a static route to a transit gateway route table
    question: How do I route traffic from a VPC attachment to a CIDR range through a transit gateway?
  - id: DeleteTransitGatewayRoute
    intent: Remove a static route from a transit gateway route table
    question: How do I stop routing traffic to a CIDR range through my transit gateway?
  - id: ExportTransitGatewayRoutes
    intent: Export transit gateway routes to S3
    question: How do I save all the routes in a transit gateway route table to an S3 bucket?
  - id: SearchTransitGatewayRoutes
    intent: Search transit gateway route table routes
    question: Which attachments are routing traffic to a given CIDR in my transit gateway?
  phrasing_ops: 4
  slug: amazon-ec2-transit-gateway-route-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Route Table Announcement API from Amazon EC2 — 3 operation(s) for ec2 transit gateway route table announcement.
  name: Amazon EC2 Ec2 Transit Gateway Route Table Announcement API
  phrasing_intents:
  - id: CreateTransitGatewayRouteTableAnnouncement
    intent: Advertise a transit gateway route table
    question: How do I advertise a new transit gateway route table to peering attachments?
  - id: DeleteTransitGatewayRouteTableAnnouncement
    intent: Announce a deleted transit gateway route table
    question: How do I tell transit gateways that a route table is being deleted?
  - id: DescribeTransitGatewayRouteTableAnnouncements
    intent: Describe transit gateway route table announcements
    question: Which transit gateway route table announcements exist?
  phrasing_ops: 3
  slug: amazon-ec2-transit-gateway-route-table-announcement-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Route Table API from Amazon EC2 — 5 operation(s) for ec2 transit gateway route table.
  name: Amazon EC2 Ec2 Transit Gateway Route Table API
  phrasing_intents:
  - id: AssociateTransitGatewayRouteTable
    intent: Associate an attachment with a route table
    question: How do I attach a transit gateway attachment to a route table?
  - id: CreateTransitGatewayRouteTable
    intent: Create a transit gateway route table
    question: How do I create a route table for a transit gateway?
  - id: DeleteTransitGatewayRouteTable
    intent: Delete a transit gateway route table
    question: How do I delete a transit gateway route table?
  - id: DescribeTransitGatewayRouteTables
    intent: Describe transit gateway route tables
    question: Which route tables exist for my transit gateway?
  - id: DisassociateTransitGatewayRouteTable
    intent: Disassociate an attachment from a route table
    question: How do I detach a transit gateway attachment from its route table?
  phrasing_ops: 5
  slug: amazon-ec2-transit-gateway-route-table-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Route Table Propagation API from Amazon EC2 — 3 operation(s) for ec2 transit gateway route table propagation.
  name: Amazon EC2 Ec2 Transit Gateway Route Table Propagation API
  phrasing_intents:
  - id: DisableTransitGatewayRouteTablePropagation
    intent: Stop an attachment from propagating routes
    question: How do I stop a transit gateway attachment from propagating routes to a propagation route table?
  - id: EnableTransitGatewayRouteTablePropagation
    intent: Enable route propagation to a transit gateway route table
    question: Can I make an attachment announce routes to a propagation route table?
  - id: GetTransitGatewayRouteTablePropagations
    intent: List route table propagations
    question: Which attachments are currently propagating routes to my transit gateway propagation route table?
  phrasing_ops: 3
  slug: amazon-ec2-transit-gateway-route-table-propagation-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Transit Gateway Vpc Attachment API from Amazon EC2 — 6 operation(s) for ec2 transit gateway vpc attachment.
  name: Amazon EC2 Ec2 Transit Gateway Vpc Attachment API
  phrasing_intents:
  - id: AcceptTransitGatewayVpcAttachment
    intent: Accept a pending VPC attachment to a transit gateway
    question: How do I accept a VPC attachment request that is still pending?
  - id: CreateTransitGatewayVpcAttachment
    intent: Attach a VPC to a transit gateway
    question: How do I attach an existing VPC to a transit gateway?
  - id: DeleteTransitGatewayVpcAttachment
    intent: Detach a VPC from a transit gateway
    question: How do I detach a VPC from a transit gateway?
  - id: DescribeTransitGatewayVpcAttachments
    intent: Describe VPC attachments to transit gateways
    question: Which VPCs are attached to my transit gateways?
  - id: ModifyTransitGatewayVpcAttachment
    intent: Add or remove subnets on a VPC attachment
    question: How do I add subnets to an existing VPC attachment?
  - id: RejectTransitGatewayVpcAttachment
    intent: Reject a pending VPC attachment request
    question: How do I reject a VPC attachment request that is still pending?
  phrasing_ops: 6
  slug: amazon-ec2-transit-gateway-vpc-attachment-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Verified Access Endpoint API from Amazon EC2 — 4 operation(s) for ec2 verified access endpoint.
  name: Amazon EC2 Ec2 Verified Access Endpoint API
  phrasing_intents:
  - id: CreateVerifiedAccessEndpoint
    intent: Create a Verified Access endpoint
    question: How do I create a Verified Access endpoint for my application?
  - id: DeleteVerifiedAccessEndpoint
    intent: Delete a Verified Access endpoint
    question: Can I delete a Verified Access endpoint for my Verified Access group?
  - id: DescribeVerifiedAccessEndpoints
    intent: Describe Verified Access endpoints
    question: What is the configuration of my Verified Access endpoints?
  - id: ModifyVerifiedAccessEndpoint
    intent: Modify a Verified Access endpoint
    question: How do I change the load balancer settings on a Verified Access endpoint?
  phrasing_ops: 4
  slug: amazon-ec2-verified-access-endpoint-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Verified Access Group API from Amazon EC2 — 4 operation(s) for ec2 verified access group.
  name: Amazon EC2 Ec2 Verified Access Group API
  phrasing_intents:
  - id: CreateVerifiedAccessGroup
    intent: Create a Verified Access group
    question: How do I group Verified Access instances behind a common Verified Access policy?
  - id: DeleteVerifiedAccessGroup
    intent: Delete a Verified Access group
    question: How do I remove a Verified Access group?
  - id: DescribeVerifiedAccessGroups
    intent: Describe Verified Access groups
    question: Which Verified Access groups exist for an instance?
  - id: ModifyVerifiedAccessGroup
    intent: Modify a Verified Access group
    question: How do I change the description of an existing Verified Access group?
  phrasing_ops: 4
  slug: amazon-ec2-verified-access-group-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Verified Access Instance API from Amazon EC2 — 4 operation(s) for ec2 verified access instance.
  name: Amazon EC2 Ec2 Verified Access Instance API
  phrasing_intents:
  - id: CreateVerifiedAccessInstance
    intent: Create a Verified Access instance
    question: How do I set up Verified Access for my application?
  - id: DeleteVerifiedAccessInstance
    intent: Delete a Verified Access instance
    question: How do I remove a Verified Access instance?
  - id: DescribeVerifiedAccessInstances
    intent: Describe Verified Access instances
    question: What is the CIDR endpoint subdomain of my Verified Access instances?
  - id: ModifyVerifiedAccessInstance
    intent: Modify a Verified Access instance
    question: How do I change the description of a Verified Access instance?
  phrasing_ops: 4
  slug: amazon-ec2-verified-access-instance-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Verified Access Trust Provider API from Amazon EC2 — 6 operation(s) for ec2 verified access trust provider.
  name: Amazon EC2 Ec2 Verified Access Trust Provider API
  phrasing_intents:
  - id: AttachVerifiedAccessTrustProvider
    intent: Attach a trust provider to a Verified Access instance
    question: How do I attach a Verified Access trust provider to an instance?
  - id: CreateVerifiedAccessTrustProvider
    intent: Create a Verified Access trust provider
    question: How do I create a trust provider for Verified Access?
  - id: DeleteVerifiedAccessTrustProvider
    intent: Delete a Verified Access trust provider
    question: How do I delete a Verified Access trust provider?
  - id: DescribeVerifiedAccessTrustProviders
    intent: Describe Verified Access trust providers
    question: Which trust providers are configured for Verified Access?
  - id: DetachVerifiedAccessTrustProvider
    intent: Detach a trust provider from a Verified Access instance
    question: How do I detach a trust provider from a Verified Access instance?
  - id: ModifyVerifiedAccessTrustProvider
    intent: Modify a Verified Access trust provider
    question: How do I change the OIDC or device settings of a trust provider?
  phrasing_ops: 6
  slug: amazon-ec2-verified-access-trust-provider-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Volume API from Amazon EC2 — 9 operation(s) for ec2 volume.
  name: Amazon EC2 Ec2 Volume API
  phrasing_intents:
  - id: AttachVolume
    intent: Attach an EBS volume to an instance
    question: How do I attach an EBS volume to a running or stopped EC2 instance?
  - id: CreateVolume
    intent: Create an EBS volume
    question: How do I create a new EBS volume in a specific Availability Zone?
  - id: DeleteVolume
    intent: Delete an EBS volume
    question: How do I delete an EBS volume that is no longer attached to any instance?
  - id: DescribeVolumes
    intent: Describe EBS volumes
    question: What state are my EBS volumes in, and which ones are attached?
  - id: DetachVolume
    intent: Detach an EBS volume from an instance
    question: How do I detach an EBS volume from an instance?
  - id: ImportVolume
    intent: Import a VM disk as an EBS volume
    question: How do I import a VM disk image as an EBS volume?
  - id: ListVolumesInRecycleBin
    intent: List volumes in the EBS recycle bin
    question: Which EBS volumes are currently in the recycle bin?
  - id: ModifyVolume
    intent: Resize or change an EBS volume
    question: How do I resize an EBS volume without stopping the instance?
  phrasing_ops: 9
  slug: amazon-ec2-volume-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc API from Amazon EC2 — 3 operation(s) for ec2 vpc.
  name: Amazon EC2 Ec2 Vpc API
  phrasing_intents:
  - id: CreateVpc
    intent: Create a VPC
    question: How do I create a VPC with a specific IPv4 CIDR block?
  - id: DeleteVpc
    intent: Delete a VPC
    question: How do I delete a VPC I no longer need?
  - id: DescribeVpcs
    intent: Describe VPCs
    question: Which VPCs exist in my account?
  phrasing_ops: 3
  slug: amazon-ec2-vpc-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc Block Public Access Exclusion API from Amazon EC2 — 4 operation(s) for ec2 vpc block public access exclusion.
  name: Amazon EC2 Ec2 Vpc Block Public Access Exclusion API
  phrasing_intents:
  - id: CreateVpcBlockPublicAccessExclusion
    intent: Create a VPC public access exclusion
    question: How do I allow public access to a VPC or subnet while block public access is on for the account?
  - id: DeleteVpcBlockPublicAccessExclusion
    intent: Delete a VPC public access exclusion
    question: How do I remove a VPC public access exclusion?
  - id: DescribeVpcBlockPublicAccessExclusions
    intent: List VPC public access exclusions
    question: Which VPCs and subnets have public access exclusions?
  - id: ModifyVpcBlockPublicAccessExclusion
    intent: Change a VPC public access exclusion's mode
    question: How do I change an existing BPA exclusion to bidirectional traffic?
  phrasing_ops: 4
  slug: amazon-ec2-vpc-block-public-access-exclusion-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc Classic Link API from Amazon EC2 — 3 operation(s) for ec2 vpc classic link.
  name: Amazon EC2 Ec2 Vpc Classic Link API
  phrasing_intents:
  - id: DescribeVpcClassicLink
    intent: Check ClassicLink status of VPCs
    question: Is ClassicLink enabled on my VPCs?
  - id: DisableVpcClassicLink
    intent: Disable ClassicLink on a VPC
    question: How do I stop a VPC from linking to EC2-Classic?
  - id: EnableVpcClassicLink
    intent: Enable ClassicLink on a VPC
    question: How do I link EC2-Classic instances to a VPC?
  phrasing_ops: 3
  slug: amazon-ec2-vpc-classic-link-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc Classic Link Dns Support API from Amazon EC2 — 3 operation(s) for ec2 vpc classic link dns support.
  name: Amazon EC2 Ec2 Vpc Classic Link Dns Support API
  phrasing_intents:
  - id: DescribeVpcClassicLinkDnsSupport
    intent: Describe ClassicLink DNS support for VPCs
    question: Is ClassicLink DNS support enabled for my VPCs?
  - id: DisableVpcClassicLinkDnsSupport
    intent: Disable ClassicLink DNS support for a VPC
    question: How do I turn off DNS resolution between EC2-Classic and a linked VPC?
  - id: EnableVpcClassicLinkDnsSupport
    intent: Enable ClassicLink DNS support for a VPC
    question: How do I let EC2-Classic instances resolve DNS hostnames in a linked VPC?
  phrasing_ops: 3
  slug: amazon-ec2-vpc-classic-link-dns-support-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc Encryption Control API from Amazon EC2 — 4 operation(s) for ec2 vpc encryption control.
  name: Amazon EC2 Ec2 Vpc Encryption Control API
  phrasing_intents:
  - id: CreateVpcEncryptionControl
    intent: Enable encryption for a VPC
    question: How do I make all traffic inside a VPC encrypted?
  - id: DeleteVpcEncryptionControl
    intent: Remove a VPC encryption control
    question: How do I stop enforcing encryption on a VPC?
  - id: DescribeVpcEncryptionControls
    intent: Describe VPC encryption controls
    question: Which VPCs have encryption controls configured?
  - id: ModifyVpcEncryptionControl
    intent: Modify a VPC encryption control
    question: How do I change the encryption mode of an existing VPC Encryption Control?
  phrasing_ops: 4
  slug: amazon-ec2-vpc-encryption-control-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc Endpoint API from Amazon EC2 — 4 operation(s) for ec2 vpc endpoint.
  name: Amazon EC2 Ec2 Vpc Endpoint API
  phrasing_intents:
  - id: CreateVpcEndpoint
    intent: Create a VPC endpoint
    question: How do I create a VPC endpoint so my instances can privately access an endpoint service?
  - id: DeleteVpcEndpoints
    intent: Delete VPC endpoints
    question: How do I remove VPC endpoints I no longer need?
  - id: DescribeVpcEndpoints
    intent: Describe VPC endpoints
    question: What are the details of my VPC endpoints?
  - id: ModifyVpcEndpoint
    intent: Modify a VPC endpoint
    question: How do I change the policy on an existing VPC endpoint?
  phrasing_ops: 4
  slug: amazon-ec2-vpc-endpoint-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc Endpoint Connection API from Amazon EC2 — 3 operation(s) for ec2 vpc endpoint connection.
  name: Amazon EC2 Ec2 Vpc Endpoint Connection API
  phrasing_intents:
  - id: AcceptVpcEndpointConnections
    intent: Accept pending VPC endpoint connections
    question: How do I accept a requester's connection to my VPC endpoint service?
  - id: DescribeVpcEndpointConnections
    intent: List VPC endpoint connections
    question: Which VPC endpoint connections exist to my VPC endpoint services?
  - id: RejectVpcEndpointConnections
    intent: Reject VPC endpoint connection requests
    question: How do I turn down a requester's connection to my VPC endpoint service?
  phrasing_ops: 3
  slug: amazon-ec2-vpc-endpoint-connection-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc Endpoint Connection Notification API from Amazon EC2 — 4 operation(s) for ec2 vpc endpoint connection notification.
  name: Amazon EC2 Ec2 Vpc Endpoint Connection Notification API
  phrasing_intents:
  - id: CreateVpcEndpointConnectionNotification
    intent: Notify on VPC endpoint connection events
    question: How do I get SNS notifications when a VPC endpoint is connected or rejected?
  - id: DeleteVpcEndpointConnectionNotifications
    intent: Delete VPC endpoint connection notifications
    question: How do I stop getting notifications for VPC endpoint connections?
  - id: DescribeVpcEndpointConnectionNotifications
    intent: Describe VPC endpoint connection notifications
    question: Which SNS topic receives VPC endpoint connection notifications?
  - id: ModifyVpcEndpointConnectionNotification
    intent: Change a VPC endpoint connection notification
    question: Can I change the SNS topic an existing endpoint connection notification sends to?
  phrasing_ops: 4
  slug: amazon-ec2-vpc-endpoint-connection-notification-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc Endpoint Service Configuration API from Amazon EC2 — 4 operation(s) for ec2 vpc endpoint service configuration.
  name: Amazon EC2 Ec2 Vpc Endpoint Service Configuration API
  phrasing_intents:
  - id: CreateVpcEndpointServiceConfiguration
    intent: Create a VPC endpoint service
    question: How do I let other accounts connect to my service over a VPC endpoint?
  - id: DeleteVpcEndpointServiceConfigurations
    intent: Delete VPC endpoint service configurations
    question: How do I remove endpoint service configurations I no longer offer?
  - id: DescribeVpcEndpointServiceConfigurations
    intent: Describe VPC endpoint service configurations
    question: Which VPC endpoint services have I configured?
  - id: ModifyVpcEndpointServiceConfiguration
    intent: Modify a VPC endpoint service configuration
    question: How do I change the private DNS name of an endpoint service?
  phrasing_ops: 4
  slug: amazon-ec2-vpc-endpoint-service-configuration-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpc Peering Connection API from Amazon EC2 — 5 operation(s) for ec2 vpc peering connection.
  name: Amazon EC2 Ec2 Vpc Peering Connection API
  phrasing_intents:
  - id: AcceptVpcPeeringConnection
    intent: Accept a VPC peering connection
    question: How do I accept a VPC peering connection request?
  - id: CreateVpcPeeringConnection
    intent: Request a VPC peering connection
    question: How do I peer two VPCs across different AWS accounts?
  - id: DeleteVpcPeeringConnection
    intent: Delete a VPC peering connection
    question: How do I delete a VPC peering connection?
  - id: DescribeVpcPeeringConnections
    intent: List VPC peering connections
    question: Which VPC peering connections do I have?
  - id: RejectVpcPeeringConnection
    intent: Reject a VPC peering connection request
    question: How do I turn down a VPC peering request?
  phrasing_ops: 5
  slug: amazon-ec2-vpc-peering-connection-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpn Concentrator API from Amazon EC2 — 3 operation(s) for ec2 vpn concentrator.
  name: Amazon EC2 Ec2 Vpn Concentrator API
  phrasing_intents:
  - id: CreateVpnConcentrator
    intent: Create a VPN concentrator for transit gateway VPNs
    question: How do I aggregate many VPN connections into one concentrator for a transit gateway?
  - id: DeleteVpnConcentrator
    intent: Delete a VPN concentrator
    question: How do I remove a VPN concentrator I no longer need?
  - id: DescribeVpnConcentrators
    intent: Describe VPN concentrators
    question: Which VPN concentrators do I have for my transit gateway VPNs?
  phrasing_ops: 3
  slug: amazon-ec2-vpn-concentrator-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpn Connection API from Amazon EC2 — 4 operation(s) for ec2 vpn connection.
  name: Amazon EC2 Ec2 Vpn Connection API
  phrasing_intents:
  - id: CreateVpnConnection
    intent: Create a Site-to-Site VPN connection
    question: How do I connect a customer gateway to a virtual private gateway with a Site-to-Site VPN?
  - id: DeleteVpnConnection
    intent: Delete a VPN connection
    question: How do I tear down a Site-to-Site VPN connection?
  - id: DescribeVpnConnections
    intent: Describe VPN connections
    question: What are the details of my Site-to-Site VPN connections?
  - id: ModifyVpnConnection
    intent: Change a VPN connection's customer or target gateway
    question: How do I migrate an existing Site-to-Site VPN connection to a new target gateway?
  phrasing_ops: 4
  slug: amazon-ec2-vpn-connection-api
- baseURL: https://ec2.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Vpn Gateway API from Amazon EC2 — 5 operation(s) for ec2 vpn gateway.
  name: Amazon EC2 Ec2 Vpn Gateway API
  phrasing_intents:
  - id: AttachVpnGateway
    intent: Attach a VPN gateway to a VPC
    question: How do I attach a virtual private gateway to a VPC?
  - id: CreateVpnGateway
    intent: Create a virtual private gateway
    question: How do I create a virtual private gateway before my VPC?
  - id: DeleteVpnGateway
    intent: Delete a virtual private gateway
    question: How do I delete a virtual private gateway I no longer need?
  - id: DescribeVpnGateways
    intent: Describe virtual private gateways
    question: What state are my virtual private gateways in?
  - id: DetachVpnGateway
    intent: Detach a VPN gateway from a VPC
    question: How do I detach a virtual private gateway from a VPC?
  phrasing_ops: 5
  slug: amazon-ec2-vpn-gateway-api
arazzos:
- description: Allocate a VPC Elastic IP, confirm the instance is running, then associate the address.
  name: Amazon EC2 Allocate and Associate Elastic IP
  slug: amazon-ec2-allocate-and-associate-eip-workflow
- description: Describe a security group, then describe instances filtered by that group.
  name: Amazon EC2 Audit Security Group Usage
  slug: amazon-ec2-audit-security-group-usage-workflow
- description: Launch an instance, poll until running, allocate an Elastic IP, then associate it.
  name: Amazon EC2 Bind Elastic IP to a New Instance
  slug: amazon-ec2-bind-eip-to-new-instance-workflow
- description: Create an AMI from a source instance, confirm it, then launch a clone from that AMI.
  name: Amazon EC2 Clone an Instance via Image
  slug: amazon-ec2-clone-instance-via-image-workflow
- description: Terminate an instance, wait until terminated, then delete its security group.
  name: Amazon EC2 Deprovision a Secured Instance
  slug: amazon-ec2-deprovision-secured-instance-workflow
- description: Confirm an AMI exists, deregister it, then verify it is gone.
  name: Amazon EC2 Deregister an AMI After Confirmation
  slug: amazon-ec2-deregister-image-and-cleanup-workflow
- description: Look up a security group by name and add a scoped inbound rule to it.
  name: Amazon EC2 Harden an Existing Security Group
  slug: amazon-ec2-harden-existing-security-group-workflow
- description: Launch an instance, then poll DescribeInstances until it reaches the running state.
  name: Amazon EC2 Launch and Await Running
  slug: amazon-ec2-launch-and-await-running-workflow
- description: Create a security group, open SSH ingress, create a key pair, and launch an instance.
  name: Amazon EC2 Launch a Secured Instance
  slug: amazon-ec2-launch-secured-instance-workflow
- description: Describe instances, page through with NextToken, then image the first instance found.
  name: Amazon EC2 Inventory Instances Then Image First
  slug: amazon-ec2-paginate-instances-then-tag-image-workflow
- description: Describe regions and availability zones, then launch an instance in a chosen zone.
  name: Amazon EC2 Place an Instance in an Availability Zone
  slug: amazon-ec2-place-instance-in-zone-workflow
- description: Create a key pair, confirm it via describe, then launch an instance using it.
  name: Amazon EC2 Prepare Key and Launch
  slug: amazon-ec2-prepare-key-and-launch-workflow
- description: Create a launch template, confirm it, then launch an instance referencing the template parameters.
  name: Amazon EC2 Create a Launch Template and Boot From It
  slug: amazon-ec2-rebuild-image-from-launch-template-workflow
- description: Terminate an instance, wait until terminated, then release its Elastic IP.
  name: Amazon EC2 Release Elastic IP on Terminate
  slug: amazon-ec2-release-eip-on-terminate-workflow
- description: Request Spot Instances, then poll the Spot request until it is fulfilled.
  name: Amazon EC2 Request Spot Instances and Track
  slug: amazon-ec2-request-spot-and-track-workflow
- description: Reboot an instance and poll its status until checks report passed.
  name: Amazon EC2 Restart and Verify Instance
  slug: amazon-ec2-restart-and-verify-instance-workflow
- description: Verify a key pair exists, create its replacement, then delete the old key pair.
  name: Amazon EC2 Rotate Key Pair
  slug: amazon-ec2-rotate-key-pair-workflow
- description: Stop an instance, wait until stopped, then create an AMI from it.
  name: Amazon EC2 Stop and Create Image
  slug: amazon-ec2-stop-and-create-image-workflow
- description: Stop an instance, wait until stopped, then start it again and confirm running.
  name: Amazon EC2 Stop and Start Instance Cycle
  slug: amazon-ec2-stop-start-instance-cycle-workflow
artifact_total: 442
collections:
- collection_type: postman
  name: Amazon EC2 API
  slug: postman-amazon-ec2
- collection_type: open
  name: Amazon EC2 AMIs API
  slug: open-amazon-ec2-amis-api
- collection_type: open
  name: Amazon EC2 AMIs Elastic IPs API
  slug: open-amazon-ec2-elastic-ips-api
- collection_type: open
  name: Amazon EC2 AMIs Instances API
  slug: open-amazon-ec2-instances-api
- collection_type: open
  name: Amazon EC2 AMIs Key Pairs API
  slug: open-amazon-ec2-key-pairs-api
- collection_type: open
  name: Amazon EC2 AMIs Launch Templates API
  slug: open-amazon-ec2-launch-templates-api
- collection_type: open
  name: Amazon EC2 AMIs Regions API
  slug: open-amazon-ec2-regions-api
- collection_type: open
  name: Amazon EC2 AMIs Security Groups API
  slug: open-amazon-ec2-security-groups-api
- collection_type: open
  name: Amazon EC2 AMIs Spot Instances API
  slug: open-amazon-ec2-spot-instances-api
- collection_type: open
  name: Amazon EC2 API
  slug: open-amazon-ec2
common:
- group: design
  href: https://artifacts.apis.io/amazon-ec2/rules/amazon-ec2-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ec2-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/rules/amazon-ec2-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ec2-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/rules/amazon-ec2-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ec2-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/vocabulary/amazon-ec2-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ec2-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/data-model/amazon-ec2-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-ec2-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-ec2/cli/amazon-ec2-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-ec2-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/conventions/amazon-ec2-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-ec2-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/conventions/amazon-ec2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-ec2-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/errors/amazon-ec2-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ec2-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/errors/amazon-ec2-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ec2-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/conformance/amazon-ec2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-ec2-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ec2/llms/amazon-ec2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-ec2-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ec2/mcp/amazon-ec2-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-ec2-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2/well-known/amazon-ec2-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ec2-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ec2/well-known/amazon-ec2-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ec2-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ec2/well-known/amazon-ec2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-ec2-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2/hosts/amazon-ec2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-ec2-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-ec2/integrations/amazon-ec2-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-ec2-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2/vendors/amazon-ec2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-ec2-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-ec2/packages/amazon-ec2-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-ec2-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2/plans/amazon-ec2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-ec2-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-ec2/rate-limits/amazon-ec2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-ec2-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2/finops/amazon-ec2-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-ec2-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2/capabilities/amazon-ec2-capability-edges.yml
  title: Amazon EC2 Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-ec2-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/ec2/
- group: agent
  href: https://artifacts.apis.io/amazon-ec2/agentic-access/amazon-ec2-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-ec2-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2/security/amazon-ec2-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-ec2-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2/security/amazon-ec2-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-ec2-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2/security/amazon-ec2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-ec2-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2/authentication/amazon-ec2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-ec2-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-ec2/overview
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-allocate-and-associate-eip-workflow.yml
  title: Amazon EC2 Allocate and Associate Elastic IP
  type: Arazzo
  url: arazzo/amazon-ec2-allocate-and-associate-eip-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-audit-security-group-usage-workflow.yml
  title: Amazon EC2 Audit Security Group Usage
  type: Arazzo
  url: arazzo/amazon-ec2-audit-security-group-usage-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-bind-eip-to-new-instance-workflow.yml
  title: Amazon EC2 Bind Elastic IP to a New Instance
  type: Arazzo
  url: arazzo/amazon-ec2-bind-eip-to-new-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-clone-instance-via-image-workflow.yml
  title: Amazon EC2 Clone an Instance via Image
  type: Arazzo
  url: arazzo/amazon-ec2-clone-instance-via-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-deprovision-secured-instance-workflow.yml
  title: Amazon EC2 Deprovision a Secured Instance
  type: Arazzo
  url: arazzo/amazon-ec2-deprovision-secured-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-deregister-image-and-cleanup-workflow.yml
  title: Amazon EC2 Deregister an AMI After Confirmation
  type: Arazzo
  url: arazzo/amazon-ec2-deregister-image-and-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-harden-existing-security-group-workflow.yml
  title: Amazon EC2 Harden an Existing Security Group
  type: Arazzo
  url: arazzo/amazon-ec2-harden-existing-security-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-launch-and-await-running-workflow.yml
  title: Amazon EC2 Launch and Await Running
  type: Arazzo
  url: arazzo/amazon-ec2-launch-and-await-running-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-launch-secured-instance-workflow.yml
  title: Amazon EC2 Launch a Secured Instance
  type: Arazzo
  url: arazzo/amazon-ec2-launch-secured-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-paginate-instances-then-tag-image-workflow.yml
  title: Amazon EC2 Inventory Instances Then Image First
  type: Arazzo
  url: arazzo/amazon-ec2-paginate-instances-then-tag-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-place-instance-in-zone-workflow.yml
  title: Amazon EC2 Place an Instance in an Availability Zone
  type: Arazzo
  url: arazzo/amazon-ec2-place-instance-in-zone-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-prepare-key-and-launch-workflow.yml
  title: Amazon EC2 Prepare Key and Launch
  type: Arazzo
  url: arazzo/amazon-ec2-prepare-key-and-launch-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-rebuild-image-from-launch-template-workflow.yml
  title: Amazon EC2 Create a Launch Template and Boot From It
  type: Arazzo
  url: arazzo/amazon-ec2-rebuild-image-from-launch-template-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-release-eip-on-terminate-workflow.yml
  title: Amazon EC2 Release Elastic IP on Terminate
  type: Arazzo
  url: arazzo/amazon-ec2-release-eip-on-terminate-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-request-spot-and-track-workflow.yml
  title: Amazon EC2 Request Spot Instances and Track
  type: Arazzo
  url: arazzo/amazon-ec2-request-spot-and-track-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-restart-and-verify-instance-workflow.yml
  title: Amazon EC2 Restart and Verify Instance
  type: Arazzo
  url: arazzo/amazon-ec2-restart-and-verify-instance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-rotate-key-pair-workflow.yml
  title: Amazon EC2 Rotate Key Pair
  type: Arazzo
  url: arazzo/amazon-ec2-rotate-key-pair-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-stop-and-create-image-workflow.yml
  title: Amazon EC2 Stop and Create Image
  type: Arazzo
  url: arazzo/amazon-ec2-stop-and-create-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/arazzo/amazon-ec2-stop-start-instance-cycle-workflow.yml
  title: Amazon EC2 Stop and Start Instance Cycle
  type: Arazzo
  url: arazzo/amazon-ec2-stop-start-instance-cycle-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/ec2/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/ec2/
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
  url: https://aws.amazon.com/blogs/compute/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/ec2/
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
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-ec2
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security.html
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-ec2/rules/amazon-ec2-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-ec2-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2/vocabulary/amazon-ec2-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ec2-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2/terms/amazon-ec2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-ec2-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2/privacy/amazon-ec2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-ec2-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2/compliance/amazon-ec2-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-ec2-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2/eligibility/amazon-ec2-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-ec2-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-ec2/ai-preferences/amazon-ec2-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-ec2-ai-preferences.yml
created: '2024-01-15'
description: Amazon Elastic Compute Cloud (EC2) provides resizable compute capacity in the cloud, allowing you to launch virtual server instances, manage networking, and configure storage with complete control over your computing resources.
examples:
- key_count: 4
  name: Amazon EC2 Instance Example
  slug: amazon-ec2-instance-example
- key_count: 1
  name: Ec2 Openapi Create Image Response Example
  slug: ec2-openapi-create-image-response-example
- key_count: 2
  name: Ec2 Openapi Describe Instances Response Example
  slug: ec2-openapi-describe-instances-response-example
- key_count: 3
  name: Ec2 Openapi Instance Example
  slug: ec2-openapi-instance-example
- key_count: 3
  name: Ec2 Openapi Run Instances Response Example
  slug: ec2-openapi-run-instances-response-example
- key_count: 2
  name: Ec2 Openapi Tag Example
  slug: ec2-openapi-tag-example
features:
- description: Over 750 instance types optimized for compute, memory, storage, GPU, and inferencing workloads.
  name: Diverse Instance Types
- description: Pre-configured OS images for Windows, Linux, and macOS with custom and marketplace options.
  name: Amazon Machine Images
- description: Static IPv4 addresses that can be quickly remapped to different instances for fault tolerance.
  name: Elastic IPs
- description: Virtual firewalls to control inbound and outbound traffic to EC2 instances.
  name: Security Groups
- description: Access spare EC2 capacity at up to 90% discount over On-Demand prices for flexible workloads.
  name: Spot Instances
- description: Control instance placement for low-latency cluster networking or high-availability distribution.
  name: Placement Groups
- description: Version-controlled configurations for launching EC2 instances with consistent settings.
  name: Launch Templates
- description: Next-generation virtualization infrastructure delivering near bare-metal performance and security.
  name: Nitro System
finops:
- has_sources: true
  method: derived
  name: Amazon EC2 Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-ec2-finops
  template: true
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Launch EC2 instances in logically isolated virtual networks with full networking control.
  name: Amazon VPC
- description: Distribute incoming traffic across multiple EC2 instances for high availability.
  name: Elastic Load Balancing
- description: Connect EC2 instances to managed relational database services within the same VPC.
  name: Amazon RDS
- description: Automatically scale EC2 fleets based on demand metrics and scheduling policies.
  name: AWS Auto Scaling
- description: Manage, patch, and operate EC2 instances at scale without SSH access.
  name: AWS Systems Manager
json_schemas:
- name: AcceptAddressTransferRequest
  property_count: 3
  slug: amazon-ec2-accept-address-transfer-request
- name: AcceptAddressTransferResult
  property_count: 1
  slug: amazon-ec2-accept-address-transfer-result
- name: AssociateApplicationStatusCheckRequest
  property_count: 5
  slug: amazon-ec2-associate-application-status-check-request
- name: AssociateClientVpnTargetNetworkRequest
  property_count: 6
  slug: amazon-ec2-associate-client-vpn-target-network-request
- name: AssociateClientVpnTargetNetworkResult
  property_count: 2
  slug: amazon-ec2-associate-client-vpn-target-network-result
- name: AssociateDhcpOptionsRequest
  property_count: 3
  slug: amazon-ec2-associate-dhcp-options-request
- name: AssociateInstanceEventWindowRequest
  property_count: 3
  slug: amazon-ec2-associate-instance-event-window-request
- name: AssociateIpamByoasnRequest
  property_count: 3
  slug: amazon-ec2-associate-ipam-byoasn-request
- name: AssociateIpamByoasnResult
  property_count: 1
  slug: amazon-ec2-associate-ipam-byoasn-result
- name: AssociateIpamResourceDiscoveryRequest
  property_count: 5
  slug: amazon-ec2-associate-ipam-resource-discovery-request
- name: AttachInternetGatewayRequest
  property_count: 3
  slug: amazon-ec2-attach-internet-gateway-request
- name: CancelCapacityReservationFleetsRequest
  property_count: 2
  slug: amazon-ec2-cancel-capacity-reservation-fleets-request
- name: CancelCapacityReservationFleetsResult
  property_count: 2
  slug: amazon-ec2-cancel-capacity-reservation-fleets-result
- name: CancelCapacityReservationRequest
  property_count: 4
  slug: amazon-ec2-cancel-capacity-reservation-request
- name: CancelDeclarativePoliciesReportRequest
  property_count: 2
  slug: amazon-ec2-cancel-declarative-policies-report-request
- name: CancelDeclarativePoliciesReportResult
  property_count: 1
  slug: amazon-ec2-cancel-declarative-policies-report-result
- name: CreateApplicationStatusCheckRequest
  property_count: 17
  slug: amazon-ec2-create-application-status-check-request
- name: CreateCapacityManagerDataExportRequest
  property_count: 7
  slug: amazon-ec2-create-capacity-manager-data-export-request
- name: CreateCapacityManagerDataExportResult
  property_count: 1
  slug: amazon-ec2-create-capacity-manager-data-export-result
- name: CreateCapacityReservationBySplittingRequest
  property_count: 5
  slug: amazon-ec2-create-capacity-reservation-by-splitting-request
- name: CreateCapacityReservationFleetRequest
  property_count: 12
  slug: amazon-ec2-create-capacity-reservation-fleet-request
- name: CreateCapacityReservationFleetResult
  property_count: 11
  slug: amazon-ec2-create-capacity-reservation-fleet-result
- name: CreateCapacityReservationRequest
  property_count: 19
  slug: amazon-ec2-create-capacity-reservation-request
- name: CreateCarrierGatewayRequest
  property_count: 4
  slug: amazon-ec2-create-carrier-gateway-request
- name: CreateCarrierGatewayResult
  property_count: 1
  slug: amazon-ec2-create-carrier-gateway-result
- name: CreateClientVpnEndpointRequest
  property_count: 24
  slug: amazon-ec2-create-client-vpn-endpoint-request
- name: CreateClientVpnEndpointResult
  property_count: 3
  slug: amazon-ec2-create-client-vpn-endpoint-result
- name: CreateClientVpnRouteRequest
  property_count: 6
  slug: amazon-ec2-create-client-vpn-route-request
- name: CreateClientVpnRouteResult
  property_count: 1
  slug: amazon-ec2-create-client-vpn-route-result
- name: CreateCoipPoolRequest
  property_count: 3
  slug: amazon-ec2-create-coip-pool-request
- name: CreateCoipPoolResult
  property_count: 1
  slug: amazon-ec2-create-coip-pool-result
- name: CreateCustomerGatewayRequest
  property_count: 9
  slug: amazon-ec2-create-customer-gateway-request
- name: CreateCustomerGatewayResult
  property_count: 1
  slug: amazon-ec2-create-customer-gateway-result
- name: CreateDhcpOptionsRequest
  property_count: 3
  slug: amazon-ec2-create-dhcp-options-request
- name: CreateDhcpOptionsResult
  property_count: 1
  slug: amazon-ec2-create-dhcp-options-result
- name: CreateEgressOnlyInternetGatewayRequest
  property_count: 4
  slug: amazon-ec2-create-egress-only-internet-gateway-request
- name: CreateEgressOnlyInternetGatewayResult
  property_count: 2
  slug: amazon-ec2-create-egress-only-internet-gateway-result
- name: CreateFleetRequest
  property_count: 15
  slug: amazon-ec2-create-fleet-request
- name: CreateFlowLogsRequest
  property_count: 15
  slug: amazon-ec2-create-flow-logs-request
- name: CreateFlowLogsResult
  property_count: 3
  slug: amazon-ec2-create-flow-logs-result
- name: CreateFpgaImageRequest
  property_count: 7
  slug: amazon-ec2-create-fpga-image-request
- name: CreateFpgaImageResult
  property_count: 2
  slug: amazon-ec2-create-fpga-image-result
- name: CreateImageRequest
  property_count: 9
  slug: amazon-ec2-create-image-request
- name: CreateImageUsageReportRequest
  property_count: 6
  slug: amazon-ec2-create-image-usage-report-request
- name: CreateImageUsageReportResult
  property_count: 1
  slug: amazon-ec2-create-image-usage-report-result
- name: CreateInstanceConnectEndpointRequest
  property_count: 7
  slug: amazon-ec2-create-instance-connect-endpoint-request
- name: CreateInstanceConnectEndpointResult
  property_count: 2
  slug: amazon-ec2-create-instance-connect-endpoint-result
- name: CreateInstanceEventWindowRequest
  property_count: 5
  slug: amazon-ec2-create-instance-event-window-request
- name: CreateInternetGatewayRequest
  property_count: 2
  slug: amazon-ec2-create-internet-gateway-request
- name: CreateIpamExternalResourceVerificationTokenRequest
  property_count: 4
  slug: amazon-ec2-create-ipam-external-resource-verification-token-request
- name: CreateIpamExternalResourceVerificationTokenResult
  property_count: 1
  slug: amazon-ec2-create-ipam-external-resource-verification-token-result
- name: CreateIpamInternetRegistryAssociationRequest
  property_count: 7
  slug: amazon-ec2-create-ipam-internet-registry-association-request
- name: CreateIpamInternetRegistryAssociationResult
  property_count: 1
  slug: amazon-ec2-create-ipam-internet-registry-association-result
- name: CreateIpamPolicyRequest
  property_count: 4
  slug: amazon-ec2-create-ipam-policy-request
- name: CreateIpamPoolRequest
  property_count: 17
  slug: amazon-ec2-create-ipam-pool-request
- name: CreateIpamPoolResult
  property_count: 1
  slug: amazon-ec2-create-ipam-pool-result
- name: CreateIpamPrefixListResolverRequest
  property_count: 7
  slug: amazon-ec2-create-ipam-prefix-list-resolver-request
- name: CreateIpamPrefixListResolverResult
  property_count: 1
  slug: amazon-ec2-create-ipam-prefix-list-resolver-result
- name: CreateIpamPrefixListResolverTargetRequest
  property_count: 8
  slug: amazon-ec2-create-ipam-prefix-list-resolver-target-request
- name: CreateIpamPrefixListResolverTargetResult
  property_count: 1
  slug: amazon-ec2-create-ipam-prefix-list-resolver-target-result
- name: CreateIpamRequest
  property_count: 8
  slug: amazon-ec2-create-ipam-request
- name: CreateIpamResourceDiscoveryRequest
  property_count: 5
  slug: amazon-ec2-create-ipam-resource-discovery-request
- name: CreateIpamResult
  property_count: 1
  slug: amazon-ec2-create-ipam-result
- name: DeleteApplicationStatusCheckRequest
  property_count: 3
  slug: amazon-ec2-delete-application-status-check-request
- name: DeleteCapacityManagerDataExportRequest
  property_count: 2
  slug: amazon-ec2-delete-capacity-manager-data-export-request
- name: DeleteCapacityManagerDataExportResult
  property_count: 1
  slug: amazon-ec2-delete-capacity-manager-data-export-result
- name: DeleteCarrierGatewayRequest
  property_count: 2
  slug: amazon-ec2-delete-carrier-gateway-request
- name: DeleteCarrierGatewayResult
  property_count: 1
  slug: amazon-ec2-delete-carrier-gateway-result
- name: DeleteClientVpnEndpointAuthorizationPolicyRequest
  property_count: 2
  slug: amazon-ec2-delete-client-vpn-endpoint-authorization-policy-request
- name: DeleteClientVpnEndpointAuthorizationPolicyResult
  property_count: 1
  slug: amazon-ec2-delete-client-vpn-endpoint-authorization-policy-result
- name: DeleteClientVpnEndpointRequest
  property_count: 2
  slug: amazon-ec2-delete-client-vpn-endpoint-request
- name: DeleteClientVpnRouteRequest
  property_count: 4
  slug: amazon-ec2-delete-client-vpn-route-request
- name: DeleteClientVpnRouteResult
  property_count: 1
  slug: amazon-ec2-delete-client-vpn-route-result
- name: DeleteCoipPoolRequest
  property_count: 2
  slug: amazon-ec2-delete-coip-pool-request
- name: DeleteCoipPoolResult
  property_count: 1
  slug: amazon-ec2-delete-coip-pool-result
- name: DeleteCustomerGatewayRequest
  property_count: 2
  slug: amazon-ec2-delete-customer-gateway-request
- name: DeleteDhcpOptionsRequest
  property_count: 2
  slug: amazon-ec2-delete-dhcp-options-request
- name: DeleteEgressOnlyInternetGatewayRequest
  property_count: 2
  slug: amazon-ec2-delete-egress-only-internet-gateway-request
- name: DeleteEgressOnlyInternetGatewayResult
  property_count: 1
  slug: amazon-ec2-delete-egress-only-internet-gateway-result
- name: DeleteFlowLogsRequest
  property_count: 2
  slug: amazon-ec2-delete-flow-logs-request
- name: DeleteFlowLogsResult
  property_count: 1
  slug: amazon-ec2-delete-flow-logs-result
- name: DeleteFpgaImageRequest
  property_count: 2
  slug: amazon-ec2-delete-fpga-image-request
- name: DeleteFpgaImageResult
  property_count: 1
  slug: amazon-ec2-delete-fpga-image-result
- name: DeleteImageUsageReportRequest
  property_count: 2
  slug: amazon-ec2-delete-image-usage-report-request
- name: DeleteImageUsageReportResult
  property_count: 1
  slug: amazon-ec2-delete-image-usage-report-result
- name: DeleteInstanceConnectEndpointRequest
  property_count: 2
  slug: amazon-ec2-delete-instance-connect-endpoint-request
- name: DeleteInstanceEventWindowRequest
  property_count: 3
  slug: amazon-ec2-delete-instance-event-window-request
- name: DeleteIpamExternalResourceVerificationTokenRequest
  property_count: 2
  slug: amazon-ec2-delete-ipam-external-resource-verification-token-request
- name: DeleteIpamExternalResourceVerificationTokenResult
  property_count: 1
  slug: amazon-ec2-delete-ipam-external-resource-verification-token-result
- name: DeleteIpamInternetRegistryAssociationRequest
  property_count: 2
  slug: amazon-ec2-delete-ipam-internet-registry-association-request
- name: DeleteIpamPolicyRequest
  property_count: 2
  slug: amazon-ec2-delete-ipam-policy-request
- name: DeleteIpamPoolRequest
  property_count: 3
  slug: amazon-ec2-delete-ipam-pool-request
- name: DeleteIpamPrefixListResolverRequest
  property_count: 2
  slug: amazon-ec2-delete-ipam-prefix-list-resolver-request
- name: DeleteIpamPrefixListResolverTargetRequest
  property_count: 2
  slug: amazon-ec2-delete-ipam-prefix-list-resolver-target-request
- name: DeleteIpamRequest
  property_count: 3
  slug: amazon-ec2-delete-ipam-request
- name: DeleteIpamResourceDiscoveryRequest
  property_count: 2
  slug: amazon-ec2-delete-ipam-resource-discovery-request
- name: DeregisterInstanceEventNotificationAttributesRequest
  property_count: 2
  slug: amazon-ec2-deregister-instance-event-notification-attributes-request
- name: DeregisterInstanceEventNotificationAttributesResult
  property_count: 1
  slug: amazon-ec2-deregister-instance-event-notification-attributes-result
- name: DescribeAddressTransfersRequest
  property_count: 4
  slug: amazon-ec2-describe-address-transfers-request
- name: DescribeAddressTransfersResult
  property_count: 2
  slug: amazon-ec2-describe-address-transfers-result
- name: DescribeApplicationStatusChecksRequest
  property_count: 6
  slug: amazon-ec2-describe-application-status-checks-request
- name: DescribeAwsNetworkPerformanceMetricSubscriptionsRequest
  property_count: 4
  slug: amazon-ec2-describe-aws-network-performance-metric-subscriptions-request
- name: DescribeAwsNetworkPerformanceMetricSubscriptionsResult
  property_count: 2
  slug: amazon-ec2-describe-aws-network-performance-metric-subscriptions-result
- name: DescribeCapacityManagerDataExportsRequest
  property_count: 5
  slug: amazon-ec2-describe-capacity-manager-data-exports-request
- name: DescribeCapacityManagerDataExportsResult
  property_count: 2
  slug: amazon-ec2-describe-capacity-manager-data-exports-result
- name: DescribeCapacityReservationFleetsRequest
  property_count: 5
  slug: amazon-ec2-describe-capacity-reservation-fleets-request
- name: DescribeCapacityReservationsRequest
  property_count: 5
  slug: amazon-ec2-describe-capacity-reservations-request
- name: DescribeCarrierGatewaysRequest
  property_count: 5
  slug: amazon-ec2-describe-carrier-gateways-request
- name: DescribeCarrierGatewaysResult
  property_count: 2
  slug: amazon-ec2-describe-carrier-gateways-result
- name: DescribeClientVpnEndpointsRequest
  property_count: 5
  slug: amazon-ec2-describe-client-vpn-endpoints-request
- name: DescribeClientVpnEndpointsResult
  property_count: 2
  slug: amazon-ec2-describe-client-vpn-endpoints-result
- name: DescribeClientVpnRoutesRequest
  property_count: 5
  slug: amazon-ec2-describe-client-vpn-routes-request
- name: DescribeClientVpnRoutesResult
  property_count: 2
  slug: amazon-ec2-describe-client-vpn-routes-result
- name: DescribeClientVpnTargetNetworksRequest
  property_count: 6
  slug: amazon-ec2-describe-client-vpn-target-networks-request
- name: DescribeClientVpnTargetNetworksResult
  property_count: 2
  slug: amazon-ec2-describe-client-vpn-target-networks-result
- name: DescribeCoipPoolsRequest
  property_count: 5
  slug: amazon-ec2-describe-coip-pools-request
- name: DescribeCoipPoolsResult
  property_count: 2
  slug: amazon-ec2-describe-coip-pools-result
- name: DescribeCustomerGatewaysRequest
  property_count: 3
  slug: amazon-ec2-describe-customer-gateways-request
- name: DescribeCustomerGatewaysResult
  property_count: 1
  slug: amazon-ec2-describe-customer-gateways-result
- name: DescribeDeclarativePoliciesReportsRequest
  property_count: 4
  slug: amazon-ec2-describe-declarative-policies-reports-request
- name: DescribeDeclarativePoliciesReportsResult
  property_count: 2
  slug: amazon-ec2-describe-declarative-policies-reports-result
- name: DescribeDhcpOptionsRequest
  property_count: 5
  slug: amazon-ec2-describe-dhcp-options-request
- name: DescribeDhcpOptionsResult
  property_count: 2
  slug: amazon-ec2-describe-dhcp-options-result
- name: DescribeEgressOnlyInternetGatewaysRequest
  property_count: 5
  slug: amazon-ec2-describe-egress-only-internet-gateways-request
- name: DescribeEgressOnlyInternetGatewaysResult
  property_count: 2
  slug: amazon-ec2-describe-egress-only-internet-gateways-result
- name: DescribeFastSnapshotRestoresRequest
  property_count: 4
  slug: amazon-ec2-describe-fast-snapshot-restores-request
- name: DescribeFastSnapshotRestoresResult
  property_count: 2
  slug: amazon-ec2-describe-fast-snapshot-restores-result
- name: DescribeFlowLogsRequest
  property_count: 5
  slug: amazon-ec2-describe-flow-logs-request
- name: DescribeFlowLogsResult
  property_count: 2
  slug: amazon-ec2-describe-flow-logs-result
- name: DescribeFpgaImageAttributeRequest
  property_count: 3
  slug: amazon-ec2-describe-fpga-image-attribute-request
- name: DescribeFpgaImageAttributeResult
  property_count: 1
  slug: amazon-ec2-describe-fpga-image-attribute-result
- name: DescribeFpgaImagesRequest
  property_count: 6
  slug: amazon-ec2-describe-fpga-images-request
- name: DescribeFpgaImagesResult
  property_count: 2
  slug: amazon-ec2-describe-fpga-images-result
- name: DescribeImageAttributeRequest
  property_count: 3
  slug: amazon-ec2-describe-image-attribute-request
- name: DescribeImageUsageReportsRequest
  property_count: 6
  slug: amazon-ec2-describe-image-usage-reports-request
- name: DescribeImageUsageReportsResult
  property_count: 2
  slug: amazon-ec2-describe-image-usage-reports-result
- name: DescribeImagesRequest
  property_count: 9
  slug: amazon-ec2-describe-images-request
- name: DescribeInstanceAttributeRequest
  property_count: 3
  slug: amazon-ec2-describe-instance-attribute-request
- name: DescribeInstanceConnectEndpointsRequest
  property_count: 5
  slug: amazon-ec2-describe-instance-connect-endpoints-request
- name: DescribeInstanceConnectEndpointsResult
  property_count: 2
  slug: amazon-ec2-describe-instance-connect-endpoints-result
- name: DescribeInstanceEventNotificationAttributesRequest
  property_count: 1
  slug: amazon-ec2-describe-instance-event-notification-attributes-request
- name: DescribeInstanceEventNotificationAttributesResult
  property_count: 1
  slug: amazon-ec2-describe-instance-event-notification-attributes-result
- name: DescribeInstanceEventWindowsRequest
  property_count: 5
  slug: amazon-ec2-describe-instance-event-windows-request
- name: DescribeInternetGatewaysRequest
  property_count: 5
  slug: amazon-ec2-describe-internet-gateways-request
- name: DescribeIpamByoasnRequest
  property_count: 3
  slug: amazon-ec2-describe-ipam-byoasn-request
- name: DescribeIpamByoasnResult
  property_count: 2
  slug: amazon-ec2-describe-ipam-byoasn-result
- name: DescribeIpamExternalResourceVerificationTokensRequest
  property_count: 5
  slug: amazon-ec2-describe-ipam-external-resource-verification-tokens-request
- name: DescribeIpamExternalResourceVerificationTokensResult
  property_count: 2
  slug: amazon-ec2-describe-ipam-external-resource-verification-tokens-result
- name: DescribeIpamInternetRegistryAssociationsRequest
  property_count: 5
  slug: amazon-ec2-describe-ipam-internet-registry-associations-request
- name: DescribeIpamInternetRegistryAssociationsResult
  property_count: 2
  slug: amazon-ec2-describe-ipam-internet-registry-associations-result
- name: DescribeIpamPoliciesRequest
  property_count: 5
  slug: amazon-ec2-describe-ipam-policies-request
- name: DescribeIpamPoliciesResult
  property_count: 2
  slug: amazon-ec2-describe-ipam-policies-result
- name: DescribeIpamPoolAllocationsRequest
  property_count: 5
  slug: amazon-ec2-describe-ipam-pool-allocations-request
- name: DescribeIpamPoolAllocationsResult
  property_count: 2
  slug: amazon-ec2-describe-ipam-pool-allocations-result
- name: DescribeIpamPoolsRequest
  property_count: 5
  slug: amazon-ec2-describe-ipam-pools-request
- name: DescribeIpamPoolsResult
  property_count: 2
  slug: amazon-ec2-describe-ipam-pools-result
- name: DescribeIpamPrefixListResolverTargetsRequest
  property_count: 6
  slug: amazon-ec2-describe-ipam-prefix-list-resolver-targets-request
- name: DescribeIpamPrefixListResolverTargetsResult
  property_count: 2
  slug: amazon-ec2-describe-ipam-prefix-list-resolver-targets-result
- name: DescribeIpamPrefixListResolversRequest
  property_count: 5
  slug: amazon-ec2-describe-ipam-prefix-list-resolvers-request
- name: DescribeIpamPrefixListResolversResult
  property_count: 2
  slug: amazon-ec2-describe-ipam-prefix-list-resolvers-result
- name: DescribeIpamResourceDiscoveriesRequest
  property_count: 5
  slug: amazon-ec2-describe-ipam-resource-discoveries-request
- name: DescribeIpamsRequest
  property_count: 5
  slug: amazon-ec2-describe-ipams-request
- name: DescribeIpamsResult
  property_count: 2
  slug: amazon-ec2-describe-ipams-result
- name: DetachInternetGatewayRequest
  property_count: 3
  slug: amazon-ec2-detach-internet-gateway-request
- name: DisableAddressTransferRequest
  property_count: 2
  slug: amazon-ec2-disable-address-transfer-request
- name: DisableAllowedImagesSettingsRequest
  property_count: 1
  slug: amazon-ec2-disable-allowed-images-settings-request
- name: DisableAllowedImagesSettingsResult
  property_count: 1
  slug: amazon-ec2-disable-allowed-images-settings-result
- name: DisableAwsNetworkPerformanceMetricSubscriptionRequest
  property_count: 5
  slug: amazon-ec2-disable-aws-network-performance-metric-subscription-request
- name: DisableAwsNetworkPerformanceMetricSubscriptionResult
  property_count: 1
  slug: amazon-ec2-disable-aws-network-performance-metric-subscription-result
- name: DisableEbsEncryptionByDefaultRequest
  property_count: 1
  slug: amazon-ec2-disable-ebs-encryption-by-default-request
- name: DisableEbsEncryptionByDefaultResult
  property_count: 1
  slug: amazon-ec2-disable-ebs-encryption-by-default-result
- name: DisableFastSnapshotRestoresRequest
  property_count: 4
  slug: amazon-ec2-disable-fast-snapshot-restores-request
- name: DisableFastSnapshotRestoresResult
  property_count: 2
  slug: amazon-ec2-disable-fast-snapshot-restores-result
- name: DisableIpamPolicyRequest
  property_count: 3
  slug: amazon-ec2-disable-ipam-policy-request
- name: DisassociateApplicationStatusCheckRequest
  property_count: 5
  slug: amazon-ec2-disassociate-application-status-check-request
- name: DisassociateClientVpnTargetNetworkRequest
  property_count: 3
  slug: amazon-ec2-disassociate-client-vpn-target-network-request
- name: DisassociateClientVpnTargetNetworkResult
  property_count: 2
  slug: amazon-ec2-disassociate-client-vpn-target-network-result
- name: DisassociateInstanceEventWindowRequest
  property_count: 3
  slug: amazon-ec2-disassociate-instance-event-window-request
- name: DisassociateIpamByoasnRequest
  property_count: 3
  slug: amazon-ec2-disassociate-ipam-byoasn-request
- name: DisassociateIpamByoasnResult
  property_count: 1
  slug: amazon-ec2-disassociate-ipam-byoasn-result
- name: DisassociateIpamResourceDiscoveryRequest
  property_count: 2
  slug: amazon-ec2-disassociate-ipam-resource-discovery-request
- name: EnableAddressTransferRequest
  property_count: 3
  slug: amazon-ec2-enable-address-transfer-request
- name: EnableAllowedImagesSettingsRequest
  property_count: 2
  slug: amazon-ec2-enable-allowed-images-settings-request
- name: EnableAllowedImagesSettingsResult
  property_count: 1
  slug: amazon-ec2-enable-allowed-images-settings-result
- name: EnableAwsNetworkPerformanceMetricSubscriptionRequest
  property_count: 5
  slug: amazon-ec2-enable-aws-network-performance-metric-subscription-request
- name: EnableAwsNetworkPerformanceMetricSubscriptionResult
  property_count: 1
  slug: amazon-ec2-enable-aws-network-performance-metric-subscription-result
- name: EnableEbsEncryptionByDefaultRequest
  property_count: 1
  slug: amazon-ec2-enable-ebs-encryption-by-default-request
- name: EnableEbsEncryptionByDefaultResult
  property_count: 1
  slug: amazon-ec2-enable-ebs-encryption-by-default-result
- name: EnableFastSnapshotRestoresRequest
  property_count: 4
  slug: amazon-ec2-enable-fast-snapshot-restores-request
- name: EnableFastSnapshotRestoresResult
  property_count: 2
  slug: amazon-ec2-enable-fast-snapshot-restores-result
- name: EnableIpamInternetRegistryAssociationRequest
  property_count: 8
  slug: amazon-ec2-enable-ipam-internet-registry-association-request
- name: EnableIpamPolicyRequest
  property_count: 3
  slug: amazon-ec2-enable-ipam-policy-request
- name: ExportImageRequest
  property_count: 8
  slug: amazon-ec2-export-image-request
- name: GetAllowedImagesSettingsRequest
  property_count: 1
  slug: amazon-ec2-get-allowed-images-settings-request
- name: GetAllowedImagesSettingsResult
  property_count: 3
  slug: amazon-ec2-get-allowed-images-settings-result
- name: GetClientVpnEndpointAuthorizationPolicyRequest
  property_count: 2
  slug: amazon-ec2-get-client-vpn-endpoint-authorization-policy-request
- name: GetClientVpnEndpointAuthorizationPolicyResult
  property_count: 5
  slug: amazon-ec2-get-client-vpn-endpoint-authorization-policy-result
- name: GetEbsDefaultKmsKeyIdRequest
  property_count: 1
  slug: amazon-ec2-get-ebs-default-kms-key-id-request
- name: GetEbsDefaultKmsKeyIdResult
  property_count: 1
  slug: amazon-ec2-get-ebs-default-kms-key-id-result
- name: GetEbsEncryptionByDefaultRequest
  property_count: 1
  slug: amazon-ec2-get-ebs-encryption-by-default-request
- name: GetEbsEncryptionByDefaultResult
  property_count: 2
  slug: amazon-ec2-get-ebs-encryption-by-default-result
- name: GetIpamPoolAllocationsRequest
  property_count: 6
  slug: amazon-ec2-get-ipam-pool-allocations-request
- name: GetIpamPoolAllocationsResult
  property_count: 2
  slug: amazon-ec2-get-ipam-pool-allocations-result
- name: ImageAttribute
  property_count: 14
  slug: amazon-ec2-image-attribute
- name: ImportImageRequest
  property_count: 16
  slug: amazon-ec2-import-image-request
- name: ImportImageResult
  property_count: 16
  slug: amazon-ec2-import-image-result
- name: InstanceAttribute
  property_count: 17
  slug: amazon-ec2-instance-attribute
- name: Amazon EC2 Instance
  property_count: 21
  slug: amazon-ec2-instance
- name: ModifyApplicationStatusCheckRequest
  property_count: 17
  slug: amazon-ec2-modify-application-status-check-request
- name: ModifyCapacityReservationFleetRequest
  property_count: 5
  slug: amazon-ec2-modify-capacity-reservation-fleet-request
- name: ModifyCapacityReservationRequest
  property_count: 11
  slug: amazon-ec2-modify-capacity-reservation-request
- name: ModifyCapacityReservationResult
  property_count: 3
  slug: amazon-ec2-modify-capacity-reservation-result
- name: ModifyClientVpnEndpointAuthorizationPolicyRequest
  property_count: 6
  slug: amazon-ec2-modify-client-vpn-endpoint-authorization-policy-request
- name: ModifyClientVpnEndpointAuthorizationPolicyResult
  property_count: 1
  slug: amazon-ec2-modify-client-vpn-endpoint-authorization-policy-result
- name: ModifyClientVpnEndpointRequest
  property_count: 18
  slug: amazon-ec2-modify-client-vpn-endpoint-request
- name: ModifyEbsDefaultKmsKeyIdRequest
  property_count: 2
  slug: amazon-ec2-modify-ebs-default-kms-key-id-request
- name: ModifyEbsDefaultKmsKeyIdResult
  property_count: 1
  slug: amazon-ec2-modify-ebs-default-kms-key-id-result
- name: ModifyFpgaImageAttributeRequest
  property_count: 10
  slug: amazon-ec2-modify-fpga-image-attribute-request
- name: ModifyFpgaImageAttributeResult
  property_count: 1
  slug: amazon-ec2-modify-fpga-image-attribute-result
- name: ModifyImageAttributeRequest
  property_count: 13
  slug: amazon-ec2-modify-image-attribute-request
- name: ModifyInstanceAttributeRequest
  property_count: 18
  slug: amazon-ec2-modify-instance-attribute-request
- name: ModifyInstanceConnectEndpointRequest
  property_count: 5
  slug: amazon-ec2-modify-instance-connect-endpoint-request
- name: ModifyInstanceEventWindowRequest
  property_count: 5
  slug: amazon-ec2-modify-instance-event-window-request
- name: ModifyIpamPoolAllocationRequest
  property_count: 3
  slug: amazon-ec2-modify-ipam-pool-allocation-request
- name: ModifyIpamPoolAllocationResult
  property_count: 1
  slug: amazon-ec2-modify-ipam-pool-allocation-result
- name: ModifyIpamPoolRequest
  property_count: 10
  slug: amazon-ec2-modify-ipam-pool-request
- name: ModifyIpamPrefixListResolverRequest
  property_count: 4
  slug: amazon-ec2-modify-ipam-prefix-list-resolver-request
- name: ModifyIpamPrefixListResolverTargetRequest
  property_count: 5
  slug: amazon-ec2-modify-ipam-prefix-list-resolver-target-request
- name: ModifyIpamRequest
  property_count: 8
  slug: amazon-ec2-modify-ipam-request
- name: ModifyIpamResourceDiscoveryRequest
  property_count: 7
  slug: amazon-ec2-modify-ipam-resource-discovery-request
- name: RegisterImageRequest
  property_count: 18
  slug: amazon-ec2-register-image-request
- name: RegisterInstanceEventNotificationAttributesRequest
  property_count: 2
  slug: amazon-ec2-register-instance-event-notification-attributes-request
- name: RegisterInstanceEventNotificationAttributesResult
  property_count: 1
  slug: amazon-ec2-register-instance-event-notification-attributes-result
- name: ResetEbsDefaultKmsKeyIdRequest
  property_count: 1
  slug: amazon-ec2-reset-ebs-default-kms-key-id-request
- name: ResetEbsDefaultKmsKeyIdResult
  property_count: 1
  slug: amazon-ec2-reset-ebs-default-kms-key-id-result
- name: ResetFpgaImageAttributeRequest
  property_count: 3
  slug: amazon-ec2-reset-fpga-image-attribute-request
- name: ResetFpgaImageAttributeResult
  property_count: 1
  slug: amazon-ec2-reset-fpga-image-attribute-result
- name: ResetImageAttributeRequest
  property_count: 3
  slug: amazon-ec2-reset-image-attribute-request
- name: ResetInstanceAttributeRequest
  property_count: 3
  slug: amazon-ec2-reset-instance-attribute-request
- name: StartDeclarativePoliciesReportRequest
  property_count: 5
  slug: amazon-ec2-start-declarative-policies-report-request
- name: StartDeclarativePoliciesReportResult
  property_count: 1
  slug: amazon-ec2-start-declarative-policies-report-result
- name: CreateImageResponse
  property_count: 1
  slug: ec2-openapi-create-image-response
- name: DescribeInstancesResponse
  property_count: 2
  slug: ec2-openapi-describe-instances-response
- name: Instance
  property_count: 16
  slug: ec2-openapi-instance
- name: RunInstancesResponse
  property_count: 3
  slug: ec2-openapi-run-instances-response
- name: Tag
  property_count: 2
  slug: ec2-openapi-tag
json_structures:
- name: Amazon EC2 Instance Structure
  property_count: 21
  slug: amazon-ec2-instance-structure
- name: Ec2 Openapi Create Image Response Structure
  property_count: 1
  slug: ec2-openapi-create-image-response-structure
- name: Ec2 Openapi Describe Instances Response Structure
  property_count: 2
  slug: ec2-openapi-describe-instances-response-structure
- name: Ec2 Openapi Instance Structure
  property_count: 16
  slug: ec2-openapi-instance-structure
- name: Ec2 Openapi Run Instances Response Structure
  property_count: 3
  slug: ec2-openapi-run-instances-response-structure
- name: Ec2 Openapi Tag Structure
  property_count: 2
  slug: ec2-openapi-tag-structure
jsonld:
- class_count: 6
  name: Amazon Ec2 Context
  property_count: 35
  slug: amazon-ec2-context
layout: provider
mcp_servers:
- description: Remote MCP server at aws-mcp.us-east-1.api.aws; 5 tools listed.
  name: AWS MCP Server (covers Amazon EC2)
  slug: aws-mcp-server-covers-amazon-ec2
modified: '2026-09-16'
name: Amazon EC2
nav: Providers
network: true
overview: 'Amazon EC2 is listed with 124 APIs on the [APIs.io](https://apis.io/) network, including AMIs API, Elastic IPs API, Instances API, and 121 more. Tagged areas include Amazon Web Services, Cloud Computing, Compute, Infrastructure-as-a-Service, and Infrastructure.


  The Amazon EC2 catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon EC2''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 71 more developer resources.'
plans:
- name: Amazon EC2 Plans Pricing
  plan_count: 0
  slug: amazon-ec2-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 6
  name: Amazon EC2 Rate Limits
  slug: amazon-ec2-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon EC2 — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: amazon-ec2-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon EC2 API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: amazon-ec2-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Amazon EC2 API Rules
  rule_count: 34
  severity_counts:
    error: 11
    hint: 0
    info: 5
    warn: 18
  slug: amazon-ec2-spectral-rules
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 70.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.68
  coverage:
    artifact_dirs: 46
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 82.2
    developer_ergonomics: 80.2
    discoverability: 91.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 124
    mcp: first-party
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-ec2/amazon-ec2-2026-06-20T171637.png
security:
- kind: authentication
  name: Amazon EC2 Authentication
  slug: amazon-ec2-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon EC2 Domain Security
  slug: amazon-ec2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon EC2 Vulnerability Disclosure
  slug: amazon-ec2-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon EC2 Trust Center
  slug: amazon-ec2-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-ec2
tags:
- Amazon Web Services
- Cloud Computing
- Compute
- Infrastructure-as-a-Service
- Infrastructure
- Virtual Machines
use_cases:
- description: Deploy scalable web applications and APIs with full control over the compute environment.
  name: Web Application Hosting
- description: GPU-accelerated instances for deep learning model training and inference workloads.
  name: Machine Learning Training
- description: Cluster networking instances for computational fluid dynamics, genomics, and financial modeling.
  name: High-Performance Computing
- description: Certified instances for SAP HANA, SAP S/4HANA, and other enterprise database applications.
  name: SAP and Enterprise Workloads
- description: Flexible on-demand compute for CI/CD pipelines, dev environments, and test automation.
  name: Development and Testing
website: https://aws.amazon.com/ec2/
---
