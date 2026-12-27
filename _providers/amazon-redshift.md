---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 124
  human_in_the_loop: 7
  name: Amazon Redshift Agentic Access
  operation_count: 248
  slug: amazon-redshift-agentic-access
  summary_line: 248 operations · 124 acting · 7 human-in-the-loop
api_count: 35
apis:
- description: The Amazon Redshift Serverless API for managing serverless data warehouse workgroups, namespaces, and capacity without provisioning clusters.
  name: Amazon Redshift Serverless API
  slug: amazon-redshift-serverless-api
- baseURL: https://redshift.amazonaws.com
  baseurl_source: declared
  description: List databases, schemas, and tables in a Redshift data warehouse
  name: Amazon Redshift Metadata API
  phrasing_intents:
  - id: DescribeTable
    intent: Describe a table's columns
    question: What columns does a table have in my Redshift cluster?
  - id: ListTables
    intent: List tables in a database
    question: Which tables exist in my Redshift database?
  - id: ListDatabases
    intent: List databases in a cluster
    question: What databases are available in my Redshift cluster?
  - id: ListSchemas
    intent: List schemas in a database
    question: Which schemas are in my Redshift database?
  phrasing_ops: 4
  slug: amazon-redshift-metadata-api
- baseURL: https://redshift.amazonaws.com
  baseurl_source: declared
  description: Retrieve results from completed SQL statement executions
  name: Amazon Redshift Result Retrieval API
  phrasing_intents:
  - id: GetStatementResult
    intent: Fetch cached results of a SQL statement
    question: How do I get the JSON result of a SQL statement I ran in Redshift Data API?
  phrasing_ops: 1
  slug: amazon-redshift-result-retrieval-api
- baseURL: https://redshift.amazonaws.com
  baseurl_source: declared
  description: Execute SQL statements against Amazon Redshift clusters or serverless workgroups
  name: Amazon Redshift Statement Execution API
  phrasing_intents:
  - id: BatchExecuteStatement
    intent: Run several SQL statements at once
    question: How do I run a batch of SQL statements in a single transaction?
  - id: ExecuteStatement
    intent: Run one SQL statement
    question: How do I run a single SQL statement against a Redshift cluster?
  phrasing_ops: 2
  slug: amazon-redshift-statement-execution-api
- baseURL: https://redshift.amazonaws.com
  baseurl_source: declared
  description: Describe, list, and cancel SQL statement executions
  name: Amazon Redshift Statement Management API
  phrasing_intents:
  - id: CancelStatement
    intent: Cancel a running query
    question: How do I stop a long-running query in Redshift?
  - id: DescribeStatement
    intent: Describe a SQL statement run
    question: What status did a specific query return?
  - id: ListStatements
    intent: List SQL statements run on a cluster or workgroup
    question: Which queries have run on my cluster?
  phrasing_ops: 3
  slug: amazon-redshift-statement-management-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Authentication Profile API from Amazon Redshift — 4 operation(s) for redshift authentication profile.
  name: Amazon Redshift Redshift Authentication Profile API
  phrasing_intents:
  - id: CreateAuthenticationProfile
    intent: Create an authentication profile
    question: How do I create a new authentication profile for my Redshift clusters?
  - id: DeleteAuthenticationProfile
    intent: Delete an authentication profile
    question: How do I delete an authentication profile I no longer use?
  - id: DescribeAuthenticationProfiles
    intent: Describe an authentication profile
    question: What does a given authentication profile contain?
  - id: ModifyAuthenticationProfile
    intent: Replace an authentication profile's content
    question: How do I change the content of an existing authentication profile?
  phrasing_ops: 4
  slug: amazon-redshift-authentication-profile-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Cluster API from Amazon Redshift — 4 operation(s) for redshift cluster.
  name: Amazon Redshift Redshift Cluster API
  phrasing_intents:
  - id: CreateCluster
    intent: Create a Redshift cluster
    question: How do I provision a new Redshift cluster with a master user and password?
  - id: DeleteCluster
    intent: Delete a Redshift cluster
    question: How do I delete a Redshift cluster without keeping a final snapshot?
  - id: DescribeClusters
    intent: Describe Redshift clusters
    question: What are the properties of my provisioned Redshift clusters?
  - id: ModifyCluster
    intent: Modify a Redshift cluster
    question: How do I resize a Redshift cluster by changing its node type and number of nodes?
  phrasing_ops: 4
  slug: amazon-redshift-cluster-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Cluster Parameter Group API from Amazon Redshift — 5 operation(s) for redshift cluster parameter group.
  name: Amazon Redshift Redshift Cluster Parameter Group API
  phrasing_intents:
  - id: CreateClusterParameterGroup
    intent: Create a cluster parameter group
    question: How do I create a parameter group for my Redshift clusters?
  - id: DeleteClusterParameterGroup
    intent: Delete a cluster parameter group
    question: How do I delete a parameter group I no longer use?
  - id: DescribeClusterParameterGroups
    intent: List cluster parameter groups
    question: Which parameter groups exist in my account?
  - id: ModifyClusterParameterGroup
    intent: Change parameters in a group
    question: How do I change the value of a parameter in a parameter group?
  - id: ResetClusterParameterGroup
    intent: Reset a parameter group to defaults
    question: How do I reset a parameter group back to its default values?
  phrasing_ops: 5
  slug: amazon-redshift-cluster-parameter-group-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Cluster Security Group API from Amazon Redshift — 3 operation(s) for redshift cluster security group.
  name: Amazon Redshift Redshift Cluster Security Group API
  phrasing_intents:
  - id: CreateClusterSecurityGroup
    intent: Create a cluster security group
    question: How do I allow access to my non-VPC Redshift clusters by creating a security group?
  - id: DeleteClusterSecurityGroup
    intent: Delete a cluster security group
    question: How do I remove a security group that no cluster uses?
  - id: DescribeClusterSecurityGroups
    intent: Describe cluster security groups
    question: What IP ranges and EC2 security groups are allowed in my cluster security groups?
  phrasing_ops: 3
  slug: amazon-redshift-cluster-security-group-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Cluster Snapshot API from Amazon Redshift — 6 operation(s) for redshift cluster snapshot.
  name: Amazon Redshift Redshift Cluster Snapshot API
  phrasing_intents:
  - id: BatchDeleteClusterSnapshots
    intent: Delete several cluster snapshots at once
    question: Can I delete a batch of cluster snapshots in one call?
  - id: BatchModifyClusterSnapshots
    intent: Change settings on many snapshots
    question: Can I change the retention period of several snapshots together?
  - id: CreateClusterSnapshot
    intent: Take a manual snapshot of a cluster
    question: How do I back up a cluster with a manual snapshot?
  - id: DeleteClusterSnapshot
    intent: Delete a manual cluster snapshot
    question: How do I remove a manual snapshot I no longer need?
  - id: DescribeClusterSnapshots
    intent: List cluster snapshots
    question: Which snapshots exist for my clusters?
  - id: ModifyClusterSnapshot
    intent: Change a snapshot's retention period
    question: Can I keep a manual snapshot longer by changing its retention period?
  phrasing_ops: 6
  slug: amazon-redshift-cluster-snapshot-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Cluster Subnet Group API from Amazon Redshift — 4 operation(s) for redshift cluster subnet group.
  name: Amazon Redshift Redshift Cluster Subnet Group API
  phrasing_intents:
  - id: CreateClusterSubnetGroup
    intent: Create a cluster subnet group
    question: How do I create a subnet group for my Redshift clusters?
  - id: DeleteClusterSubnetGroup
    intent: Delete a cluster subnet group
    question: How do I delete a subnet group I no longer use?
  - id: DescribeClusterSubnetGroups
    intent: Describe cluster subnet groups
    question: What subnets are in each of my cluster subnet groups?
  - id: ModifyClusterSubnetGroup
    intent: Replace the subnets in a subnet group
    question: How do I change which subnets a cluster subnet group uses?
  phrasing_ops: 4
  slug: amazon-redshift-cluster-subnet-group-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Custom Domain Association API from Amazon Redshift — 9 operation(s) for redshift custom domain association.
  name: Amazon Redshift Redshift Custom Domain Association API
  phrasing_intents:
  - id: CreateCustomDomainAssociation
    intent: Associate a custom domain with a provisioned cluster
    question: How do I give my provisioned Redshift cluster a custom domain name?
  - id: DeleteCustomDomainAssociation
    intent: Remove a custom domain from a provisioned cluster
    question: How do I stop using a custom domain on a provisioned cluster?
  - id: DescribeCustomDomainAssociations
    intent: Look up a custom domain association
    question: How do I get the custom domain association for a certificate?
  - id: ModifyCustomDomainAssociation
    intent: Change a custom domain on a provisioned cluster
    question: How do I point an existing custom domain at a different provisioned cluster?
  - id: CreateCustomDomainAssociation
    intent: Associate a custom domain with a Serverless workgroup
    question: How do I give my Redshift Serverless workgroup a custom domain name?
  - id: DeleteCustomDomainAssociation
    intent: Remove a custom domain from a Serverless workgroup
    question: How do I stop using a custom domain on a Redshift Serverless workgroup?
  - id: GetCustomDomainAssociation
    intent: Get a custom domain association on a Serverless workgroup
    question: Which certificate is a given custom domain using on my Serverless workgroup?
  - id: ListCustomDomainAssociations
    intent: List custom domain associations
    question: Which custom domain associations exist for a serverless workgroup?
  phrasing_ops: 9
  slug: amazon-redshift-custom-domain-association-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Data Share API from Amazon Redshift — 4 operation(s) for redshift data share.
  name: Amazon Redshift Redshift Data Share API
  phrasing_intents:
  - id: DescribeDataShares
    intent: Describe a data share
    question: What is the status of a data share I produce or consume?
  - id: DescribeDataSharesForConsumer
    intent: List data shares I consume
    question: Which data shares am I consuming?
  - id: DescribeDataSharesForProducer
    intent: List data shares I produce
    question: Which data shares have I produced?
  - id: RejectDataShare
    intent: Reject a data share as a consumer
    question: How do I stop consuming a data share I was offered?
  phrasing_ops: 4
  slug: amazon-redshift-data-share-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Endpoint Access API from Amazon Redshift — 10 operation(s) for redshift endpoint access.
  name: Amazon Redshift Redshift Endpoint Access API
  phrasing_intents:
  - id: CreateEndpointAccess
    intent: Create a Redshift-managed VPC endpoint
    question: How do I let another account access my Redshift cluster over a VPC endpoint?
  - id: DeleteEndpointAccess
    intent: Delete a Redshift-managed VPC endpoint
    question: How do I remove a VPC endpoint from my Amazon Redshift cluster?
  - id: DescribeEndpointAccess
    intent: Describe a Redshift-managed VPC endpoint
    question: What are the details of a Redshift-managed VPC endpoint, like its status and VPC?
  - id: ModifyEndpointAccess
    intent: Modify a Redshift-managed VPC endpoint
    question: How do I change the security groups on an existing Redshift-managed VPC endpoint?
  - id: RevokeEndpointAccess
    intent: Revoke access to a cluster
    question: How do I stop an account from accessing my Redshift cluster?
  - id: CreateEndpointAccess
    intent: Create a Redshift Serverless VPC endpoint
    question: How do I create a VPC endpoint for a Redshift Serverless workgroup?
  - id: DeleteEndpointAccess
    intent: Delete a Serverless VPC endpoint
    question: Can I delete a VPC endpoint in an Amazon Redshift Serverless namespace?
  - id: GetEndpointAccess
    intent: Get information about a VPC endpoint
    question: What details, like the name, are returned for a VPC endpoint on my cluster?
  phrasing_ops: 10
  slug: amazon-redshift-endpoint-access-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Event Subscription API from Amazon Redshift — 4 operation(s) for redshift event subscription.
  name: Amazon Redshift Redshift Event Subscription API
  phrasing_intents:
  - id: CreateEventSubscription
    intent: Subscribe SNS to Redshift events
    question: How do I get SNS notifications when my Redshift clusters change?
  - id: DeleteEventSubscription
    intent: Delete an event subscription
    question: How do I stop SNS notifications for a Redshift event subscription?
  - id: DescribeEventSubscriptions
    intent: List event subscriptions
    question: Which SNS event subscriptions exist for my Redshift account?
  - id: ModifyEventSubscription
    intent: Change an event subscription
    question: How do I change the SNS topic an event subscription sends to?
  phrasing_ops: 4
  slug: amazon-redshift-event-subscription-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Hsm Client Certificate API from Amazon Redshift — 3 operation(s) for redshift hsm client certificate.
  name: Amazon Redshift Redshift Hsm Client Certificate API
  phrasing_intents:
  - id: CreateHsmClientCertificate
    intent: Create an HSM client certificate
    question: How do I get a Redshift cluster to connect to my hardware security module?
  - id: DeleteHsmClientCertificate
    intent: Delete an HSM client certificate
    question: How do I remove an HSM client certificate?
  - id: DescribeHsmClientCertificates
    intent: List HSM client certificates
    question: Which HSM client certificates do I own?
  phrasing_ops: 3
  slug: amazon-redshift-hsm-client-certificate-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Hsm Configuration API from Amazon Redshift — 3 operation(s) for redshift hsm configuration.
  name: Amazon Redshift Redshift Hsm Configuration API
  phrasing_intents:
  - id: CreateHsmConfiguration
    intent: Create an HSM configuration for encryption keys
    question: How do I store Redshift cluster encryption keys in a hardware security module?
  - id: DeleteHsmConfiguration
    intent: Delete an HSM configuration
    question: How do I remove an HSM configuration I no longer use?
  - id: DescribeHsmConfigurations
    intent: Describe HSM configurations
    question: Which HSM configurations exist for my account?
  phrasing_ops: 3
  slug: amazon-redshift-hsm-configuration-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Integration API from Amazon Redshift — 4 operation(s) for redshift integration.
  name: Amazon Redshift Redshift Integration API
  phrasing_intents:
  - id: CreateIntegration
    intent: Create a zero-ETL or S3 event integration
    question: How do I set up zero-ETL replication from a database to Redshift?
  - id: DeleteIntegration
    intent: Delete a Redshift integration
    question: How do I remove a zero-ETL integration I no longer need?
  - id: DescribeIntegrations
    intent: Describe Redshift integrations
    question: What integrations are set up between my databases and Redshift?
  - id: ModifyIntegration
    intent: Rename or redescribe a Redshift integration
    question: How do I rename an existing zero-ETL integration?
  phrasing_ops: 4
  slug: amazon-redshift-integration-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Namespace API from Amazon Redshift — 7 operation(s) for redshift namespace.
  name: Amazon Redshift Redshift Namespace API
  phrasing_intents:
  - id: DeregisterNamespace
    intent: Deregister a namespace from the Data Catalog
    question: How do I remove a Redshift cluster namespace from the Data Catalog?
  - id: RegisterNamespace
    intent: Register a namespace in the Data Catalog
    question: How do I register a namespace so consumers can see it?
  - id: CreateNamespace
    intent: Create a Redshift Serverless namespace
    question: How do I create a new serverless namespace with an admin user?
  - id: GetNamespace
    intent: Get a Redshift Serverless namespace
    question: What are the settings of a serverless namespace?
  - id: UpdateNamespace
    intent: Update a Redshift Serverless namespace
    question: How do I rotate the admin password of a namespace?
  - id: DeleteNamespace
    intent: Delete a Redshift Serverless namespace
    question: How do I delete a serverless namespace?
  - id: ListNamespaces
    intent: List Redshift Serverless namespaces
    question: Which serverless namespaces exist in my account?
  phrasing_ops: 7
  slug: amazon-redshift-namespace-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Operations API from Amazon Redshift — 73 operation(s) for redshift operations.
  name: Amazon Redshift Redshift Operations API
  phrasing_intents:
  - id: AuthorizeClusterSecurityGroupIngress
    intent: Allow IP or EC2 group access to a cluster
    question: How do I let an IP range connect to my Redshift cluster?
  - id: AuthorizeDataShare
    intent: Share a data share with a consumer
    question: How do I share a data share with another account?
  - id: AuthorizeEndpointAccess
    intent: Grant access to a cluster's endpoint
    question: How do I let another account access my cluster's endpoint?
  - id: AuthorizeSnapshotAccess
    intent: Let another account restore a snapshot
    question: How do I let someone else restore one of my snapshots?
  - id: CopyClusterSnapshot
    intent: Copy an automated snapshot to a manual one
    question: How do I keep an automated snapshot beyond its retention period?
  - id: DeauthorizeDataShare
    intent: Stop sharing a data share
    question: How do I revoke a datashare I authorized?
  - id: FailoverPrimaryCompute
    intent: Fail over a Multi-AZ cluster's primary compute
    question: How do I move a Multi-AZ cluster's primary compute to another AZ?
  - id: PauseCluster
    intent: Pause a cluster
    question: How do I pause a cluster to save money?
  phrasing_ops: 73
  slug: amazon-redshift-operations-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Partner API from Amazon Redshift — 3 operation(s) for redshift partner.
  name: Amazon Redshift Redshift Partner API
  phrasing_intents:
  - id: AddPartner
    intent: Authorize a partner to push data to a cluster
    question: How do I let a partner push status updates into my Redshift cluster?
  - id: DeletePartner
    intent: Remove a partner integration from a cluster
    question: How do I stop a partner from pushing data into my cluster?
  - id: DescribePartners
    intent: List partner integrations on a cluster
    question: Which partners are integrated with my Redshift cluster?
  phrasing_ops: 3
  slug: amazon-redshift-partner-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Qev2 Idc Application API from Amazon Redshift — 4 operation(s) for redshift qev2 idc application.
  name: Amazon Redshift Redshift Qev2 Idc Application API
  phrasing_intents:
  - id: CreateQev2IdcApplication
    intent: Create a Query Editor (QEV2) IAM Identity Center app
    question: How do I register Query Editor for IAM Identity Center?
  - id: DeleteQev2IdcApplication
    intent: Delete a Query Editor (QEV2) IAM Identity Center app
    question: How do I remove a QEV2 app from Identity Center?
  - id: DescribeQev2IdcApplications
    intent: List Query Editor (QEV2) IAM Identity Center apps
    question: Which Query Editor (QEV2) applications are integrated with IAM Identity Center?
  - id: ModifyQev2IdcApplication
    intent: Rename a Query Editor (QEV2) IAM Identity Center app
    question: How do I change the display name of a QEV2 app?
  phrasing_ops: 4
  slug: amazon-redshift-qev2-idc-application-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Redshift Idc Application API from Amazon Redshift — 4 operation(s) for redshift redshift idc application.
  name: Amazon Redshift Redshift Redshift Idc Application API
  phrasing_intents:
  - id: CreateRedshiftIdcApplication
    intent: Create a Redshift app in IAM Identity Center
    question: How do I register a Redshift application with IAM Identity Center?
  - id: DeleteRedshiftIdcApplication
    intent: Delete a Redshift app in IAM Identity Center
    question: How do I remove a Redshift application from Identity Center?
  - id: DescribeRedshiftIdcApplications
    intent: List Redshift apps in IAM Identity Center
    question: Which Redshift applications are registered in Identity Center?
  - id: ModifyRedshiftIdcApplication
    intent: Update a Redshift app in IAM Identity Center
    question: How do I change the IAM role a Redshift app uses in Identity Center?
  phrasing_ops: 4
  slug: amazon-redshift-redshift-idc-application-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Reservation API from Amazon Redshift — 3 operation(s) for redshift reservation.
  name: Amazon Redshift Redshift Reservation API
  phrasing_intents:
  - id: CreateReservation
    intent: Reserve Redshift Processing Units
    question: How do I commit to a year of Redshift Processing Units at a discount?
  - id: GetReservation
    intent: Get a Redshift Serverless reservation
    question: What are the details of one Redshift Serverless reservation?
  - id: ListReservations
    intent: List Redshift Serverless reservations
    question: Which Redshift Serverless reservations do I have?
  phrasing_ops: 3
  slug: amazon-redshift-reservation-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Resource Policy API from Amazon Redshift — 6 operation(s) for redshift resource policy.
  name: Amazon Redshift Redshift Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a resource policy by ARN
    question: How do I remove a resource policy from a Redshift cluster using its ARN?
  - id: GetResourcePolicy
    intent: Get a resource policy by ARN
    question: What resource policy is attached to a given Redshift resource ARN?
  - id: PutResourcePolicy
    intent: Set a resource policy by ARN
    question: How do I attach a resource policy to a Redshift cluster by ARN?
  - id: DeleteResourcePolicy
    intent: Delete a resource policy by X-Amz-Target
    question: How do I delete a resource policy using the X-Amz-Target header?
  - id: GetResourcePolicy
    intent: Get a resource policy by X-Amz-Target
    question: What resource policy is attached to a resource when I call it with X-Amz-Target?
  - id: PutResourcePolicy
    intent: Set a resource policy by X-Amz-Target
    question: How do I attach a resource policy to a Redshift cluster using the X-Amz-Target header?
  phrasing_ops: 6
  slug: amazon-redshift-resource-policy-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Scheduled Action API from Amazon Redshift — 9 operation(s) for redshift scheduled action.
  name: Amazon Redshift Redshift Scheduled Action API
  phrasing_intents:
  - id: CreateScheduledAction
    intent: Create a scheduled action (legacy)
    question: How do I schedule a ResizeCluster call to run automatically?
  - id: DeleteScheduledAction
    intent: Delete a scheduled action (legacy)
    question: How do I stop a scheduled action from running?
  - id: DescribeScheduledActions
    intent: Describe scheduled actions (legacy)
    question: What does a particular legacy scheduled action do?
  - id: ModifyScheduledAction
    intent: Modify a scheduled action (legacy)
    question: How do I change the schedule of an existing legacy scheduled action?
  - id: CreateScheduledAction
    intent: Create a scheduled action (Serverless)
    question: How do I schedule a snapshot to run automatically in a Serverless namespace?
  - id: DeleteScheduledAction
    intent: Delete a Redshift scheduled action
    question: How do I permanently delete a Redshift scheduled action?
  - id: GetScheduledAction
    intent: Get a scheduled action (Serverless)
    question: What does a particular Serverless scheduled action do?
  - id: ListScheduledActions
    intent: List scheduled actions (Serverless)
    question: Which scheduled actions exist in a Serverless namespace?
  phrasing_ops: 9
  slug: amazon-redshift-scheduled-action-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Snapshot API from Amazon Redshift — 5 operation(s) for redshift snapshot.
  name: Amazon Redshift Redshift Snapshot API
  phrasing_intents:
  - id: CreateSnapshot
    intent: Create a snapshot of a namespace
    question: How do I take a snapshot of all databases in a Redshift Serverless namespace?
  - id: DeleteSnapshot
    intent: Delete a snapshot
    question: How do I delete a snapshot I no longer need?
  - id: GetSnapshot
    intent: Get a snapshot's details
    question: What is the status and size of a specific snapshot?
  - id: ListSnapshots
    intent: List snapshots
    question: Which snapshots exist in my namespace?
  - id: UpdateSnapshot
    intent: Change a snapshot's retention period
    question: How do I extend how long a snapshot is kept?
  phrasing_ops: 5
  slug: amazon-redshift-snapshot-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Snapshot Copy Configuration API from Amazon Redshift — 4 operation(s) for redshift snapshot copy configuration.
  name: Amazon Redshift Redshift Snapshot Copy Configuration API
  phrasing_intents:
  - id: CreateSnapshotCopyConfiguration
    intent: Copy snapshots to another region
    question: How do I copy snapshots from one Redshift cluster to another region?
  - id: DeleteSnapshotCopyConfiguration
    intent: Delete a snapshot copy configuration
    question: How do I stop copying snapshots to a destination region?
  - id: ListSnapshotCopyConfigurations
    intent: List snapshot copy configurations
    question: Which snapshot copy configurations exist for a namespace?
  - id: UpdateSnapshotCopyConfiguration
    intent: Change a snapshot copy retention period
    question: How do I change how long copied snapshots are kept?
  phrasing_ops: 4
  slug: amazon-redshift-snapshot-copy-configuration-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Snapshot Copy Grant API from Amazon Redshift — 3 operation(s) for redshift snapshot copy grant.
  name: Amazon Redshift Redshift Snapshot Copy Grant API
  phrasing_intents:
  - id: CreateSnapshotCopyGrant
    intent: Grant a KMS key for cross-region snapshot copy
    question: How do I let Redshift copy encrypted snapshots to another region?
  - id: DeleteSnapshotCopyGrant
    intent: Delete a snapshot copy grant
    question: How do I revoke a snapshot copy grant?
  - id: DescribeSnapshotCopyGrants
    intent: List snapshot copy grants
    question: Which snapshot copy grants exist in my account?
  phrasing_ops: 3
  slug: amazon-redshift-snapshot-copy-grant-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Snapshot Schedule API from Amazon Redshift — 4 operation(s) for redshift snapshot schedule.
  name: Amazon Redshift Redshift Snapshot Schedule API
  phrasing_intents:
  - id: CreateSnapshotSchedule
    intent: Create a snapshot schedule
    question: Can I create a schedule to override a cluster's default snapshot settings?
  - id: DeleteSnapshotSchedule
    intent: Delete a snapshot schedule
    question: How do I remove a snapshot schedule I no longer use?
  - id: DescribeSnapshotSchedules
    intent: List snapshot schedules
    question: Which snapshot schedules exist in my account?
  - id: ModifySnapshotSchedule
    intent: Change a snapshot schedule
    question: How do I change the schedule definitions of an existing snapshot schedule?
  phrasing_ops: 4
  slug: amazon-redshift-snapshot-schedule-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Table API from Amazon Redshift — 3 operation(s) for redshift table.
  name: Amazon Redshift Redshift Table API
  phrasing_intents:
  - id: RestoreTableFromClusterSnapshot
    intent: Restore a table from a cluster snapshot
    question: How do I bring a table back from a cluster snapshot into my Redshift cluster?
  - id: DescribeTable
    intent: Describe a table's metadata
    question: What columns does a particular table have in my Redshift cluster?
  - id: ListTables
    intent: List tables in a database
    question: Which tables exist in my Redshift database?
  - id: RestoreTableFromRecoveryPoint
    intent: Restore a table from a recovery point
    question: How do I restore a table from a recovery point on a serverless workgroup?
  - id: RestoreTableFromSnapshot
    intent: Restore a table from a snapshot
    question: How do I restore a table from a snapshot into a workgroup?
  phrasing_ops: 5
  slug: amazon-redshift-table-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Table Restore Status API from Amazon Redshift — 3 operation(s) for redshift table restore status.
  name: Amazon Redshift Redshift Table Restore Status API
  phrasing_intents:
  - id: DescribeTableRestoreStatus
    intent: List table restore requests
    question: Which table restore requests have I made on a cluster?
  - id: GetTableRestoreStatus
    intent: Get one table restore status
    question: What is the status of a single table restore request?
  - id: ListTableRestoreStatus
    intent: List table restore statuses across a namespace or workgroup
    question: Can I list table restore statuses for a workgroup?
  phrasing_ops: 3
  slug: amazon-redshift-table-restore-status-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Tag API from Amazon Redshift — 4 operation(s) for redshift tag.
  name: Amazon Redshift Redshift Tag API
  phrasing_intents:
  - id: CreateTags
    intent: Add tags to a Redshift cluster
    question: How do I tag a Redshift cluster for cost allocation?
  - id: DeleteTags
    intent: Remove tags from a Redshift cluster
    question: How do I remove a tag from a Redshift cluster?
  - id: DescribeTags
    intent: List tags on a Redshift resource
    question: Which tags are on a particular Redshift cluster?
  - id: ListTagsForResource
    intent: List tags on a Redshift resource
    question: What tags are assigned to a Redshift cluster?
  phrasing_ops: 4
  slug: amazon-redshift-tag-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Usage Limit API from Amazon Redshift — 9 operation(s) for redshift usage limit.
  name: Amazon Redshift Redshift Usage Limit API
  phrasing_intents:
  - id: CreateUsageLimit
    intent: Create a usage limit on a provisioned cluster
    question: How do I cap how much a provisioned cluster spends on a feature like spectrum?
  - id: DeleteUsageLimit
    intent: Delete a usage limit on a provisioned cluster
    question: How do I remove a usage limit I set on a provisioned cluster?
  - id: DescribeUsageLimits
    intent: List usage limits on a provisioned cluster
    question: What usage limits are set on my provisioned cluster?
  - id: ModifyUsageLimit
    intent: Change an existing provisioned cluster usage limit
    question: How do I raise the amount of an existing provisioned cluster limit?
  - id: CreateUsageLimit
    intent: Create a usage limit on a Serverless resource
    question: How do I cap how much a Serverless workgroup spends on a usage type?
  - id: DeleteUsageLimit
    intent: Delete a usage limit on a Serverless resource
    question: How do I remove a usage limit from a Serverless workgroup?
  - id: GetUsageLimit
    intent: Get one usage limit on a Serverless resource
    question: What are the details of a single Serverless usage limit?
  - id: ListUsageLimits
    intent: List usage limits on a Serverless resource
    question: What usage limits are set on my Serverless workgroup?
  phrasing_ops: 9
  slug: amazon-redshift-usage-limit-api
- baseURL: https://redshift-serverless.amazonaws.com
  baseurl_source: declared
  description: The Redshift Workgroup API from Amazon Redshift — 5 operation(s) for redshift workgroup.
  name: Amazon Redshift Redshift Workgroup API
  phrasing_intents:
  - id: CreateWorkgroup
    intent: Create a Redshift Serverless workgroup
    question: How do I create a serverless workgroup in Redshift?
  - id: GetWorkgroup
    intent: Get a Redshift Serverless workgroup
    question: What are the settings of a specific serverless workgroup?
  - id: UpdateWorkgroup
    intent: Update a Redshift Serverless workgroup
    question: How do I change the base capacity of an existing workgroup?
  - id: DeleteWorkgroup
    intent: Delete a Redshift Serverless workgroup
    question: How do I delete a serverless workgroup?
  - id: ListWorkgroups
    intent: List Redshift Serverless workgroups
    question: Which serverless workgroups exist in my namespace?
  phrasing_ops: 5
  slug: amazon-redshift-workgroup-api
artifact_total: 345
collections:
- collection_type: postman
  name: Amazon Redshift Data Metadata API
  slug: postman-amazon-redshift-metadata-api
- collection_type: postman
  name: Amazon Redshift Data Metadata Result Retrieval API
  slug: postman-amazon-redshift-result-retrieval-api
- collection_type: postman
  name: Amazon Redshift Data Metadata Statement Execution API
  slug: postman-amazon-redshift-statement-execution-api
- collection_type: postman
  name: Amazon Redshift Data Metadata Statement Management API
  slug: postman-amazon-redshift-statement-management-api
- collection_type: open
  name: Amazon Redshift Data API
  slug: open-amazon-redshift-data-api
- collection_type: open
  name: Amazon Redshift Data Metadata API
  slug: open-amazon-redshift-metadata-api
- collection_type: open
  name: Amazon Redshift Data Metadata Result Retrieval API
  slug: open-amazon-redshift-result-retrieval-api
- collection_type: open
  name: Amazon Redshift Data Metadata Statement Execution API
  slug: open-amazon-redshift-statement-execution-api
- collection_type: open
  name: Amazon Redshift Data Metadata Statement Management API
  slug: open-amazon-redshift-statement-management-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-redshift/conventions/amazon-redshift-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-redshift-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-redshift/rules/amazon-redshift-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-redshift-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-redshift/rules/amazon-redshift-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-redshift-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-redshift/rules/amazon-redshift-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-redshift-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-redshift/json-ld/amazon-redshift-data-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-redshift-data-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-redshift/json-ld/amazon-redshift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-redshift-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-redshift/vocabulary/amazon-redshift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-redshift-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-redshift/data-model/amazon-redshift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-redshift-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-redshift/cli/amazon-redshift-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-redshift-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-redshift/conventions/amazon-redshift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-redshift-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-redshift/errors/amazon-redshift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-redshift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-redshift/conformance/amazon-redshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-redshift-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-redshift/llms/amazon-redshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-redshift-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-redshift/mcp/amazon-redshift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-redshift-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-redshift/well-known/amazon-redshift-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-redshift-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-redshift/well-known/amazon-redshift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-redshift-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-redshift/hosts/amazon-redshift-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-redshift-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-redshift/integrations/amazon-redshift-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-redshift-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-redshift/vendors/amazon-redshift-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-redshift-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-redshift/packages/amazon-redshift-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-redshift-packages.yml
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
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://aws.amazon.com/about-aws/whats-new/2026/08/amazon-redshift-supports-apache-iceberg-v3/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: other
  href: https://artifacts.apis.io/amazon-redshift/capabilities/amazon-redshift-capability-edges.yml
  title: Amazon Redshift Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-redshift-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/amazon-redshift/rate-limits/amazon-redshift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-redshift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-redshift/finops/amazon-redshift-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-redshift-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-redshift/plans/amazon-redshift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-redshift-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/redshift/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-redshift/overview
- group: agent
  href: https://artifacts.apis.io/amazon-redshift/agentic-access/amazon-redshift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-redshift-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-redshift/security/amazon-redshift-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-redshift-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-redshift/security/amazon-redshift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-redshift-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-redshift/security/amazon-redshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-redshift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-redshift/authentication/amazon-redshift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-redshift-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/big-data/category/database/amazon-redshift/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/redshift/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/redshift/getting-started/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/redshift/faqs/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/redshift/pricing/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/redshift/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-redshift/terms/amazon-redshift-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-redshift-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-redshift/compliance/amazon-redshift-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-redshift-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-redshift/eligibility/amazon-redshift-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-redshift-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-redshift/ai-preferences/amazon-redshift-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-redshift-ai-preferences.yml
created: '2024-01-01'
description: Amazon Redshift is a fast, fully managed cloud data warehouse from AWS that makes it simple and cost-effective to analyze all your data using standard SQL and existing BI tools. It exposes three APIs - the provisioned Redshift cluster API, the Redshift Data API for running SQL over HTTPS, and Redshift Serverless for workgroups and namespaces.
examples:
- key_count: 1
  name: Amazon Redshift Data Active Statements Exceeded Exception Example
  slug: amazon-redshift-data-active-statements-exceeded-exception-example
- key_count: 9
  name: Amazon Redshift Data Batch Execute Statement Request Example
  slug: amazon-redshift-data-batch-execute-statement-request-example
- key_count: 7
  name: Amazon Redshift Data Batch Execute Statement Response Example
  slug: amazon-redshift-data-batch-execute-statement-response-example
- key_count: 1
  name: Amazon Redshift Data Cancel Statement Request Example
  slug: amazon-redshift-data-cancel-statement-request-example
- key_count: 1
  name: Amazon Redshift Data Cancel Statement Response Example
  slug: amazon-redshift-data-cancel-statement-response-example
- key_count: 13
  name: Amazon Redshift Data Column Metadata Example
  slug: amazon-redshift-data-column-metadata-example
- key_count: 1
  name: Amazon Redshift Data Describe Statement Request Example
  slug: amazon-redshift-data-describe-statement-request-example
- key_count: 19
  name: Amazon Redshift Data Describe Statement Response Example
  slug: amazon-redshift-data-describe-statement-response-example
- key_count: 9
  name: Amazon Redshift Data Describe Table Request Example
  slug: amazon-redshift-data-describe-table-request-example
- key_count: 3
  name: Amazon Redshift Data Describe Table Response Example
  slug: amazon-redshift-data-describe-table-response-example
- key_count: 10
  name: Amazon Redshift Data Execute Statement Request Example
  slug: amazon-redshift-data-execute-statement-request-example
- key_count: 7
  name: Amazon Redshift Data Execute Statement Response Example
  slug: amazon-redshift-data-execute-statement-response-example
- key_count: 6
  name: Amazon Redshift Data Field Example
  slug: amazon-redshift-data-field-example
- key_count: 2
  name: Amazon Redshift Data Get Statement Result Request Example
  slug: amazon-redshift-data-get-statement-result-request-example
- key_count: 4
  name: Amazon Redshift Data Get Statement Result Response Example
  slug: amazon-redshift-data-get-statement-result-response-example
- key_count: 1
  name: Amazon Redshift Data Internal Server Exception Example
  slug: amazon-redshift-data-internal-server-exception-example
- key_count: 7
  name: Amazon Redshift Data List Databases Request Example
  slug: amazon-redshift-data-list-databases-request-example
- key_count: 2
  name: Amazon Redshift Data List Databases Response Example
  slug: amazon-redshift-data-list-databases-response-example
- key_count: 8
  name: Amazon Redshift Data List Schemas Request Example
  slug: amazon-redshift-data-list-schemas-request-example
- key_count: 2
  name: Amazon Redshift Data List Schemas Response Example
  slug: amazon-redshift-data-list-schemas-response-example
- key_count: 5
  name: Amazon Redshift Data List Statements Request Example
  slug: amazon-redshift-data-list-statements-request-example
- key_count: 2
  name: Amazon Redshift Data List Statements Response Example
  slug: amazon-redshift-data-list-statements-response-example
- key_count: 9
  name: Amazon Redshift Data List Tables Request Example
  slug: amazon-redshift-data-list-tables-request-example
- key_count: 2
  name: Amazon Redshift Data List Tables Response Example
  slug: amazon-redshift-data-list-tables-response-example
- key_count: 2
  name: Amazon Redshift Data Resource Not Found Exception Example
  slug: amazon-redshift-data-resource-not-found-exception-example
- key_count: 2
  name: Amazon Redshift Data Sql Parameter Example
  slug: amazon-redshift-data-sql-parameter-example
- key_count: 12
  name: Amazon Redshift Data Statement Data Example
  slug: amazon-redshift-data-statement-data-example
- key_count: 11
  name: Amazon Redshift Data Sub Statement Data Example
  slug: amazon-redshift-data-sub-statement-data-example
- key_count: 3
  name: Amazon Redshift Data Table Member Example
  slug: amazon-redshift-data-table-member-example
- key_count: 1
  name: Amazon Redshift Data Validation Exception Example
  slug: amazon-redshift-data-validation-exception-example
features:
- description: Distributed query execution across multiple nodes for petabyte-scale analytics with sub-second response times.
  name: Massively Parallel Processing
- description: Auto-scaling compute capacity without cluster provisioning, paying only for compute used during queries.
  name: Serverless Data Warehouse
- description: Run SQL statements without managing database connections using IAM-based authentication and asynchronous execution.
  name: Data API
- description: Query data across Amazon RDS, Aurora, and S3 data lakes without moving data using federated query capabilities.
  name: Federated Query
- description: Build, train, and deploy ML models directly in Redshift using SQL with Amazon SageMaker integration.
  name: Machine Learning Integration
- description: Automatically add transient capacity to handle bursts of concurrent queries without performance degradation.
  name: Concurrency Scaling
finops:
- has_sources: true
  method: derived
  name: Amazon Redshift Finops
  primary_unit: million cells
  service_category: ''
  slug: amazon-redshift-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Load data from and query data in S3 using COPY commands, Redshift Spectrum, and data lake integration.
  name: Amazon S3
- description: Automated ETL job orchestration and data catalog integration for data warehouse loading.
  name: AWS Glue
- description: Connect QuickSight directly to Redshift for serverless BI dashboards and visualizations.
  name: Amazon QuickSight
- description: Trigger Lambda functions from Redshift Data API results for event-driven data processing workflows.
  name: AWS Lambda
- description: Provision and manage Redshift clusters and serverless workgroups using Terraform infrastructure-as-code.
  name: Terraform
json_schemas:
- name: BatchExecuteStatementInput
  property_count: 15
  slug: amazon-redshift-batch-execute-statement-input
- name: BatchExecuteStatementOutput
  property_count: 12
  slug: amazon-redshift-batch-execute-statement-output
- name: BatchModifyClusterSnapshotsMessage
  property_count: 3
  slug: amazon-redshift-batch-modify-cluster-snapshots-message
- name: CancelStatementRequest
  property_count: 1
  slug: amazon-redshift-cancel-statement-request
- name: CancelStatementResponse
  property_count: 1
  slug: amazon-redshift-cancel-statement-response
- name: ClusterParameterGroupNameMessage
  property_count: 2
  slug: amazon-redshift-cluster-parameter-group-name-message
- name: ClusterParameterGroupsMessage
  property_count: 2
  slug: amazon-redshift-cluster-parameter-groups-message
- name: Amazon Redshift Cluster
  property_count: 32
  slug: amazon-redshift-cluster
- name: ClusterSecurityGroupMessage
  property_count: 2
  slug: amazon-redshift-cluster-security-group-message
- name: ClusterSubnetGroupMessage
  property_count: 2
  slug: amazon-redshift-cluster-subnet-group-message
- name: ClustersMessage
  property_count: 2
  slug: amazon-redshift-clusters-message
- name: CreateAuthenticationProfileMessage
  property_count: 2
  slug: amazon-redshift-create-authentication-profile-message
- name: CreateAuthenticationProfileResult
  property_count: 2
  slug: amazon-redshift-create-authentication-profile-result
- name: CreateClusterMessage
  property_count: 41
  slug: amazon-redshift-create-cluster-message
- name: CreateClusterParameterGroupMessage
  property_count: 4
  slug: amazon-redshift-create-cluster-parameter-group-message
- name: CreateClusterResult
  property_count: 1
  slug: amazon-redshift-create-cluster-result
- name: CreateClusterSecurityGroupMessage
  property_count: 3
  slug: amazon-redshift-create-cluster-security-group-message
- name: CreateClusterSecurityGroupResult
  property_count: 1
  slug: amazon-redshift-create-cluster-security-group-result
- name: CreateClusterSnapshotMessage
  property_count: 4
  slug: amazon-redshift-create-cluster-snapshot-message
- name: CreateClusterSubnetGroupMessage
  property_count: 4
  slug: amazon-redshift-create-cluster-subnet-group-message
- name: CreateClusterSubnetGroupResult
  property_count: 1
  slug: amazon-redshift-create-cluster-subnet-group-result
- name: CreateCustomDomainAssociationResponse
  property_count: 4
  slug: amazon-redshift-create-custom-domain-association-response
- name: CreateCustomDomainAssociationResult
  property_count: 4
  slug: amazon-redshift-create-custom-domain-association-result
- name: CreateEndpointAccessMessage
  property_count: 5
  slug: amazon-redshift-create-endpoint-access-message
- name: CreateEndpointAccessRequest
  property_count: 5
  slug: amazon-redshift-create-endpoint-access-request
- name: CreateEventSubscriptionMessage
  property_count: 8
  slug: amazon-redshift-create-event-subscription-message
- name: CreateEventSubscriptionResult
  property_count: 1
  slug: amazon-redshift-create-event-subscription-result
- name: CreateHsmClientCertificateMessage
  property_count: 2
  slug: amazon-redshift-create-hsm-client-certificate-message
- name: CreateHsmClientCertificateResult
  property_count: 1
  slug: amazon-redshift-create-hsm-client-certificate-result
- name: CreateHsmConfigurationMessage
  property_count: 7
  slug: amazon-redshift-create-hsm-configuration-message
- name: CreateHsmConfigurationResult
  property_count: 1
  slug: amazon-redshift-create-hsm-configuration-result
- name: CreateIntegrationMessage
  property_count: 7
  slug: amazon-redshift-create-integration-message
- name: CreateNamespaceRequest
  property_count: 12
  slug: amazon-redshift-create-namespace-request
- name: CreateQev2IdcApplicationMessage
  property_count: 4
  slug: amazon-redshift-create-qev2-idc-application-message
- name: CreateQev2IdcApplicationResult
  property_count: 1
  slug: amazon-redshift-create-qev2-idc-application-result
- name: CreateRedshiftIdcApplicationMessage
  property_count: 10
  slug: amazon-redshift-create-redshift-idc-application-message
- name: CreateRedshiftIdcApplicationResult
  property_count: 1
  slug: amazon-redshift-create-redshift-idc-application-result
- name: CreateReservationRequest
  property_count: 3
  slug: amazon-redshift-create-reservation-request
- name: CreateScheduledActionMessage
  property_count: 8
  slug: amazon-redshift-create-scheduled-action-message
- name: CreateScheduledActionRequest
  property_count: 9
  slug: amazon-redshift-create-scheduled-action-request
- name: CreateSnapshotCopyConfigurationRequest
  property_count: 4
  slug: amazon-redshift-create-snapshot-copy-configuration-request
- name: CreateSnapshotCopyConfigurationResponse
  property_count: 1
  slug: amazon-redshift-create-snapshot-copy-configuration-response
- name: CreateSnapshotCopyGrantMessage
  property_count: 3
  slug: amazon-redshift-create-snapshot-copy-grant-message
- name: CreateSnapshotCopyGrantResult
  property_count: 1
  slug: amazon-redshift-create-snapshot-copy-grant-result
- name: CreateSnapshotRequest
  property_count: 4
  slug: amazon-redshift-create-snapshot-request
- name: CreateSnapshotScheduleMessage
  property_count: 6
  slug: amazon-redshift-create-snapshot-schedule-message
- name: CreateTagsMessage
  property_count: 2
  slug: amazon-redshift-create-tags-message
- name: CreateUsageLimitMessage
  property_count: 7
  slug: amazon-redshift-create-usage-limit-message
- name: CreateUsageLimitRequest
  property_count: 5
  slug: amazon-redshift-create-usage-limit-request
- name: CreateWorkgroupRequest
  property_count: 15
  slug: amazon-redshift-create-workgroup-request
- name: ActiveStatementsExceededException
  property_count: 1
  slug: amazon-redshift-data-active-statements-exceeded-exception
- name: BatchExecuteStatementRequest
  property_count: 9
  slug: amazon-redshift-data-batch-execute-statement-request
- name: BatchExecuteStatementResponse
  property_count: 7
  slug: amazon-redshift-data-batch-execute-statement-response
- name: CancelStatementRequest
  property_count: 1
  slug: amazon-redshift-data-cancel-statement-request
- name: CancelStatementResponse
  property_count: 1
  slug: amazon-redshift-data-cancel-statement-response
- name: ColumnMetadata
  property_count: 13
  slug: amazon-redshift-data-column-metadata
- name: DescribeStatementRequest
  property_count: 1
  slug: amazon-redshift-data-describe-statement-request
- name: DescribeStatementResponse
  property_count: 19
  slug: amazon-redshift-data-describe-statement-response
- name: DescribeTableRequest
  property_count: 9
  slug: amazon-redshift-data-describe-table-request
- name: DescribeTableResponse
  property_count: 3
  slug: amazon-redshift-data-describe-table-response
- name: ExecuteStatementRequest
  property_count: 10
  slug: amazon-redshift-data-execute-statement-request
- name: ExecuteStatementResponse
  property_count: 7
  slug: amazon-redshift-data-execute-statement-response
- name: Field
  property_count: 6
  slug: amazon-redshift-data-field
- name: GetStatementResultRequest
  property_count: 2
  slug: amazon-redshift-data-get-statement-result-request
- name: GetStatementResultResponse
  property_count: 4
  slug: amazon-redshift-data-get-statement-result-response
- name: InternalServerException
  property_count: 1
  slug: amazon-redshift-data-internal-server-exception
- name: ListDatabasesRequest
  property_count: 7
  slug: amazon-redshift-data-list-databases-request
- name: ListDatabasesResponse
  property_count: 2
  slug: amazon-redshift-data-list-databases-response
- name: ListSchemasRequest
  property_count: 8
  slug: amazon-redshift-data-list-schemas-request
- name: ListSchemasResponse
  property_count: 2
  slug: amazon-redshift-data-list-schemas-response
- name: ListStatementsRequest
  property_count: 5
  slug: amazon-redshift-data-list-statements-request
- name: ListStatementsResponse
  property_count: 2
  slug: amazon-redshift-data-list-statements-response
- name: ListTablesRequest
  property_count: 9
  slug: amazon-redshift-data-list-tables-request
- name: ListTablesResponse
  property_count: 2
  slug: amazon-redshift-data-list-tables-response
- name: ResourceNotFoundException
  property_count: 2
  slug: amazon-redshift-data-resource-not-found-exception
- name: SqlParameter
  property_count: 2
  slug: amazon-redshift-data-sql-parameter
- name: StatementData
  property_count: 12
  slug: amazon-redshift-data-statement-data
- name: SubStatementData
  property_count: 11
  slug: amazon-redshift-data-sub-statement-data
- name: TableMember
  property_count: 3
  slug: amazon-redshift-data-table-member
- name: ValidationException
  property_count: 1
  slug: amazon-redshift-data-validation-exception
- name: DeleteClusterMessage
  property_count: 4
  slug: amazon-redshift-delete-cluster-message
- name: DeleteClusterSecurityGroupMessage
  property_count: 1
  slug: amazon-redshift-delete-cluster-security-group-message
- name: DeleteClusterSnapshotMessage
  property_count: 2
  slug: amazon-redshift-delete-cluster-snapshot-message
- name: DeleteClusterSubnetGroupMessage
  property_count: 1
  slug: amazon-redshift-delete-cluster-subnet-group-message
- name: DeleteEventSubscriptionMessage
  property_count: 1
  slug: amazon-redshift-delete-event-subscription-message
- name: DeleteHsmClientCertificateMessage
  property_count: 1
  slug: amazon-redshift-delete-hsm-client-certificate-message
- name: DeleteHsmConfigurationMessage
  property_count: 1
  slug: amazon-redshift-delete-hsm-configuration-message
- name: DeleteIntegrationMessage
  property_count: 1
  slug: amazon-redshift-delete-integration-message
- name: DeleteNamespaceRequest
  property_count: 3
  slug: amazon-redshift-delete-namespace-request
- name: DeleteQev2IdcApplicationMessage
  property_count: 1
  slug: amazon-redshift-delete-qev2-idc-application-message
- name: DeleteRedshiftIdcApplicationMessage
  property_count: 1
  slug: amazon-redshift-delete-redshift-idc-application-message
- name: DeleteResourcePolicyMessage
  property_count: 1
  slug: amazon-redshift-delete-resource-policy-message
- name: DeleteResourcePolicyRequest
  property_count: 1
  slug: amazon-redshift-delete-resource-policy-request
- name: DeleteSnapshotCopyConfigurationRequest
  property_count: 1
  slug: amazon-redshift-delete-snapshot-copy-configuration-request
- name: DeleteSnapshotCopyGrantMessage
  property_count: 1
  slug: amazon-redshift-delete-snapshot-copy-grant-message
- name: DeleteSnapshotRequest
  property_count: 1
  slug: amazon-redshift-delete-snapshot-request
- name: DeleteSnapshotScheduleMessage
  property_count: 1
  slug: amazon-redshift-delete-snapshot-schedule-message
- name: DeleteTagsMessage
  property_count: 2
  slug: amazon-redshift-delete-tags-message
- name: DeregisterNamespaceInputMessage
  property_count: 2
  slug: amazon-redshift-deregister-namespace-input-message
- name: DescribeAuthenticationProfilesMessage
  property_count: 1
  slug: amazon-redshift-describe-authentication-profiles-message
- name: DescribeAuthenticationProfilesResult
  property_count: 1
  slug: amazon-redshift-describe-authentication-profiles-result
- name: DescribeClusterParameterGroupsMessage
  property_count: 5
  slug: amazon-redshift-describe-cluster-parameter-groups-message
- name: DescribeClusterSecurityGroupsMessage
  property_count: 5
  slug: amazon-redshift-describe-cluster-security-groups-message
- name: DescribeClusterSnapshotsMessage
  property_count: 13
  slug: amazon-redshift-describe-cluster-snapshots-message
- name: DescribeClusterSubnetGroupsMessage
  property_count: 5
  slug: amazon-redshift-describe-cluster-subnet-groups-message
- name: DescribeClustersMessage
  property_count: 5
  slug: amazon-redshift-describe-clusters-message
- name: DescribeDataSharesForProducerMessage
  property_count: 4
  slug: amazon-redshift-describe-data-shares-for-producer-message
- name: DescribeEndpointAccessMessage
  property_count: 6
  slug: amazon-redshift-describe-endpoint-access-message
- name: DescribeEventSubscriptionsMessage
  property_count: 5
  slug: amazon-redshift-describe-event-subscriptions-message
- name: DescribeEventsMessage
  property_count: 7
  slug: amazon-redshift-describe-events-message
- name: DescribeHsmClientCertificatesMessage
  property_count: 5
  slug: amazon-redshift-describe-hsm-client-certificates-message
- name: DescribeHsmConfigurationsMessage
  property_count: 5
  slug: amazon-redshift-describe-hsm-configurations-message
- name: DescribeIntegrationsMessage
  property_count: 4
  slug: amazon-redshift-describe-integrations-message
- name: DescribeNodeConfigurationOptionsMessage
  property_count: 8
  slug: amazon-redshift-describe-node-configuration-options-message
- name: DescribePartnersInputMessage
  property_count: 4
  slug: amazon-redshift-describe-partners-input-message
- name: DescribePartnersOutputMessage
  property_count: 1
  slug: amazon-redshift-describe-partners-output-message
- name: DescribeQev2IdcApplicationsMessage
  property_count: 3
  slug: amazon-redshift-describe-qev2-idc-applications-message
- name: DescribeQev2IdcApplicationsResult
  property_count: 2
  slug: amazon-redshift-describe-qev2-idc-applications-result
- name: DescribeRedshiftIdcApplicationsMessage
  property_count: 3
  slug: amazon-redshift-describe-redshift-idc-applications-message
- name: DescribeRedshiftIdcApplicationsResult
  property_count: 2
  slug: amazon-redshift-describe-redshift-idc-applications-result
- name: DescribeScheduledActionsMessage
  property_count: 8
  slug: amazon-redshift-describe-scheduled-actions-message
- name: DescribeSnapshotCopyGrantsMessage
  property_count: 5
  slug: amazon-redshift-describe-snapshot-copy-grants-message
- name: DescribeSnapshotSchedulesMessage
  property_count: 6
  slug: amazon-redshift-describe-snapshot-schedules-message
- name: DescribeSnapshotSchedulesOutputMessage
  property_count: 2
  slug: amazon-redshift-describe-snapshot-schedules-output-message
- name: DescribeStatementRequest
  property_count: 2
  slug: amazon-redshift-describe-statement-request
- name: DescribeStatementResponse
  property_count: 23
  slug: amazon-redshift-describe-statement-response
- name: DescribeTableRequest
  property_count: 10
  slug: amazon-redshift-describe-table-request
- name: DescribeTableResponse
  property_count: 3
  slug: amazon-redshift-describe-table-response
- name: DescribeTableRestoreStatusMessage
  property_count: 4
  slug: amazon-redshift-describe-table-restore-status-message
- name: DescribeTagsMessage
  property_count: 6
  slug: amazon-redshift-describe-tags-message
- name: DescribeUsageLimitsMessage
  property_count: 7
  slug: amazon-redshift-describe-usage-limits-message
- name: EndpointAccess
  property_count: 10
  slug: amazon-redshift-endpoint-access
- name: EndpointAuthorization
  property_count: 9
  slug: amazon-redshift-endpoint-authorization
- name: EventSubscriptionsMessage
  property_count: 2
  slug: amazon-redshift-event-subscriptions-message
- name: ExecuteStatementInput
  property_count: 14
  slug: amazon-redshift-execute-statement-input
- name: ExecuteStatementOutput
  property_count: 12
  slug: amazon-redshift-execute-statement-output
- name: GetClusterCredentialsMessage
  property_count: 7
  slug: amazon-redshift-get-cluster-credentials-message
- name: GetCustomDomainAssociationResponse
  property_count: 4
  slug: amazon-redshift-get-custom-domain-association-response
- name: GetReservationRequest
  property_count: 1
  slug: amazon-redshift-get-reservation-request
- name: GetResourcePolicyMessage
  property_count: 1
  slug: amazon-redshift-get-resource-policy-message
- name: GetResourcePolicyRequest
  property_count: 1
  slug: amazon-redshift-get-resource-policy-request
- name: GetSnapshotRequest
  property_count: 3
  slug: amazon-redshift-get-snapshot-request
- name: GetStatementResultRequest
  property_count: 3
  slug: amazon-redshift-get-statement-result-request
- name: GetStatementResultResponse
  property_count: 4
  slug: amazon-redshift-get-statement-result-response
- name: GetTableRestoreStatusRequest
  property_count: 1
  slug: amazon-redshift-get-table-restore-status-request
- name: GetTableRestoreStatusResponse
  property_count: 1
  slug: amazon-redshift-get-table-restore-status-response
- name: HsmClientCertificateMessage
  property_count: 2
  slug: amazon-redshift-hsm-client-certificate-message
- name: HsmConfigurationMessage
  property_count: 2
  slug: amazon-redshift-hsm-configuration-message
- name: Integration
  property_count: 11
  slug: amazon-redshift-integration
- name: IntegrationsMessage
  property_count: 2
  slug: amazon-redshift-integrations-message
- name: ListCustomDomainAssociationsRequest
  property_count: 4
  slug: amazon-redshift-list-custom-domain-associations-request
- name: ListDatabasesRequest
  property_count: 7
  slug: amazon-redshift-list-databases-request
- name: ListEndpointAccessRequest
  property_count: 5
  slug: amazon-redshift-list-endpoint-access-request
- name: ListNamespacesRequest
  property_count: 2
  slug: amazon-redshift-list-namespaces-request
- name: ListNamespacesResponse
  property_count: 2
  slug: amazon-redshift-list-namespaces-response
- name: ListReservationsRequest
  property_count: 2
  slug: amazon-redshift-list-reservations-request
- name: ListReservationsResponse
  property_count: 2
  slug: amazon-redshift-list-reservations-response
- name: ListSchemasRequest
  property_count: 9
  slug: amazon-redshift-list-schemas-request
- name: ListSessionsRequest
  property_count: 8
  slug: amazon-redshift-list-sessions-request
- name: ListSnapshotCopyConfigurationsRequest
  property_count: 3
  slug: amazon-redshift-list-snapshot-copy-configurations-request
- name: ListSnapshotCopyConfigurationsResponse
  property_count: 2
  slug: amazon-redshift-list-snapshot-copy-configurations-response
- name: ListSnapshotsRequest
  property_count: 7
  slug: amazon-redshift-list-snapshots-request
- name: ListSnapshotsResponse
  property_count: 2
  slug: amazon-redshift-list-snapshots-response
- name: ListStatementsRequest
  property_count: 8
  slug: amazon-redshift-list-statements-request
- name: ListStatementsResponse
  property_count: 2
  slug: amazon-redshift-list-statements-response
- name: ListTableRestoreStatusRequest
  property_count: 4
  slug: amazon-redshift-list-table-restore-status-request
- name: ListTableRestoreStatusResponse
  property_count: 2
  slug: amazon-redshift-list-table-restore-status-response
- name: ListTablesRequest
  property_count: 10
  slug: amazon-redshift-list-tables-request
- name: ListTablesResponse
  property_count: 2
  slug: amazon-redshift-list-tables-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-redshift-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-redshift-list-tags-for-resource-response
- name: ListUsageLimitsRequest
  property_count: 4
  slug: amazon-redshift-list-usage-limits-request
- name: ModifyAuthenticationProfileMessage
  property_count: 2
  slug: amazon-redshift-modify-authentication-profile-message
- name: ModifyAuthenticationProfileResult
  property_count: 2
  slug: amazon-redshift-modify-authentication-profile-result
- name: ModifyClusterMessage
  property_count: 30
  slug: amazon-redshift-modify-cluster-message
- name: ModifyClusterParameterGroupMessage
  property_count: 2
  slug: amazon-redshift-modify-cluster-parameter-group-message
- name: ModifyClusterSnapshotMessage
  property_count: 3
  slug: amazon-redshift-modify-cluster-snapshot-message
- name: ModifyClusterSubnetGroupMessage
  property_count: 3
  slug: amazon-redshift-modify-cluster-subnet-group-message
- name: ModifyCustomDomainAssociationMessage
  property_count: 3
  slug: amazon-redshift-modify-custom-domain-association-message
- name: ModifyCustomDomainAssociationResult
  property_count: 4
  slug: amazon-redshift-modify-custom-domain-association-result
- name: ModifyEventSubscriptionMessage
  property_count: 7
  slug: amazon-redshift-modify-event-subscription-message
- name: ModifyIntegrationMessage
  property_count: 3
  slug: amazon-redshift-modify-integration-message
- name: ModifyQev2IdcApplicationMessage
  property_count: 2
  slug: amazon-redshift-modify-qev2-idc-application-message
- name: ModifyRedshiftIdcApplicationMessage
  property_count: 6
  slug: amazon-redshift-modify-redshift-idc-application-message
- name: ModifyScheduledActionMessage
  property_count: 8
  slug: amazon-redshift-modify-scheduled-action-message
- name: ModifySnapshotScheduleMessage
  property_count: 2
  slug: amazon-redshift-modify-snapshot-schedule-message
- name: PartnerIntegrationInputMessage
  property_count: 4
  slug: amazon-redshift-partner-integration-input-message
- name: PartnerIntegrationOutputMessage
  property_count: 2
  slug: amazon-redshift-partner-integration-output-message
- name: PutResourcePolicyMessage
  property_count: 2
  slug: amazon-redshift-put-resource-policy-message
- name: PutResourcePolicyRequest
  property_count: 2
  slug: amazon-redshift-put-resource-policy-request
- name: ResetClusterParameterGroupMessage
  property_count: 3
  slug: amazon-redshift-reset-cluster-parameter-group-message
- name: ResizeProgressMessage
  property_count: 16
  slug: amazon-redshift-resize-progress-message
- name: RestoreFromClusterSnapshotMessage
  property_count: 39
  slug: amazon-redshift-restore-from-cluster-snapshot-message
- name: RestoreTableFromClusterSnapshotMessage
  property_count: 9
  slug: amazon-redshift-restore-table-from-cluster-snapshot-message
- name: RestoreTableFromClusterSnapshotResult
  property_count: 1
  slug: amazon-redshift-restore-table-from-cluster-snapshot-result
- name: RestoreTableFromRecoveryPointRequest
  property_count: 10
  slug: amazon-redshift-restore-table-from-recovery-point-request
- name: RestoreTableFromRecoveryPointResponse
  property_count: 1
  slug: amazon-redshift-restore-table-from-recovery-point-response
- name: RestoreTableFromSnapshotRequest
  property_count: 10
  slug: amazon-redshift-restore-table-from-snapshot-request
- name: RestoreTableFromSnapshotResponse
  property_count: 1
  slug: amazon-redshift-restore-table-from-snapshot-response
- name: ScheduledAction
  property_count: 9
  slug: amazon-redshift-scheduled-action
- name: SnapshotCopyGrantMessage
  property_count: 2
  slug: amazon-redshift-snapshot-copy-grant-message
- name: SnapshotMessage
  property_count: 2
  slug: amazon-redshift-snapshot-message
- name: SnapshotSchedule
  property_count: 7
  slug: amazon-redshift-snapshot-schedule
- name: TableRestoreStatusMessage
  property_count: 2
  slug: amazon-redshift-table-restore-status-message
- name: TaggedResourceListMessage
  property_count: 2
  slug: amazon-redshift-tagged-resource-list-message
- name: UpdateNamespaceRequest
  property_count: 14
  slug: amazon-redshift-update-namespace-request
- name: UpdateScheduledActionRequest
  property_count: 8
  slug: amazon-redshift-update-scheduled-action-request
- name: UpdateSnapshotCopyConfigurationRequest
  property_count: 2
  slug: amazon-redshift-update-snapshot-copy-configuration-request
- name: UpdateSnapshotRequest
  property_count: 2
  slug: amazon-redshift-update-snapshot-request
- name: UsageLimitList
  property_count: 2
  slug: amazon-redshift-usage-limit-list
- name: UsageLimit
  property_count: 8
  slug: amazon-redshift-usage-limit
json_structures:
- name: Amazon Redshift Data Active Statements Exceeded Exception Structure
  property_count: 1
  slug: amazon-redshift-data-active-statements-exceeded-exception-structure
- name: Amazon Redshift Data Batch Execute Statement Request Structure
  property_count: 9
  slug: amazon-redshift-data-batch-execute-statement-request-structure
- name: Amazon Redshift Data Batch Execute Statement Response Structure
  property_count: 7
  slug: amazon-redshift-data-batch-execute-statement-response-structure
- name: Amazon Redshift Data Cancel Statement Request Structure
  property_count: 1
  slug: amazon-redshift-data-cancel-statement-request-structure
- name: Amazon Redshift Data Cancel Statement Response Structure
  property_count: 1
  slug: amazon-redshift-data-cancel-statement-response-structure
- name: Amazon Redshift Data Column Metadata Structure
  property_count: 13
  slug: amazon-redshift-data-column-metadata-structure
- name: Amazon Redshift Data Describe Statement Request Structure
  property_count: 1
  slug: amazon-redshift-data-describe-statement-request-structure
- name: Amazon Redshift Data Describe Statement Response Structure
  property_count: 19
  slug: amazon-redshift-data-describe-statement-response-structure
- name: Amazon Redshift Data Describe Table Request Structure
  property_count: 9
  slug: amazon-redshift-data-describe-table-request-structure
- name: Amazon Redshift Data Describe Table Response Structure
  property_count: 3
  slug: amazon-redshift-data-describe-table-response-structure
- name: Amazon Redshift Data Execute Statement Request Structure
  property_count: 10
  slug: amazon-redshift-data-execute-statement-request-structure
- name: Amazon Redshift Data Execute Statement Response Structure
  property_count: 7
  slug: amazon-redshift-data-execute-statement-response-structure
- name: Amazon Redshift Data Field Structure
  property_count: 6
  slug: amazon-redshift-data-field-structure
- name: Amazon Redshift Data Get Statement Result Request Structure
  property_count: 2
  slug: amazon-redshift-data-get-statement-result-request-structure
- name: Amazon Redshift Data Get Statement Result Response Structure
  property_count: 4
  slug: amazon-redshift-data-get-statement-result-response-structure
- name: Amazon Redshift Data Internal Server Exception Structure
  property_count: 1
  slug: amazon-redshift-data-internal-server-exception-structure
- name: Amazon Redshift Data List Databases Request Structure
  property_count: 7
  slug: amazon-redshift-data-list-databases-request-structure
- name: Amazon Redshift Data List Databases Response Structure
  property_count: 2
  slug: amazon-redshift-data-list-databases-response-structure
- name: Amazon Redshift Data List Schemas Request Structure
  property_count: 8
  slug: amazon-redshift-data-list-schemas-request-structure
- name: Amazon Redshift Data List Schemas Response Structure
  property_count: 2
  slug: amazon-redshift-data-list-schemas-response-structure
- name: Amazon Redshift Data List Statements Request Structure
  property_count: 5
  slug: amazon-redshift-data-list-statements-request-structure
- name: Amazon Redshift Data List Statements Response Structure
  property_count: 2
  slug: amazon-redshift-data-list-statements-response-structure
- name: Amazon Redshift Data List Tables Request Structure
  property_count: 9
  slug: amazon-redshift-data-list-tables-request-structure
- name: Amazon Redshift Data List Tables Response Structure
  property_count: 2
  slug: amazon-redshift-data-list-tables-response-structure
- name: Amazon Redshift Data Resource Not Found Exception Structure
  property_count: 2
  slug: amazon-redshift-data-resource-not-found-exception-structure
- name: Amazon Redshift Data Sql Parameter Structure
  property_count: 2
  slug: amazon-redshift-data-sql-parameter-structure
- name: Amazon Redshift Data Statement Data Structure
  property_count: 12
  slug: amazon-redshift-data-statement-data-structure
- name: Amazon Redshift Data Sub Statement Data Structure
  property_count: 11
  slug: amazon-redshift-data-sub-statement-data-structure
- name: Amazon Redshift Data Table Member Structure
  property_count: 3
  slug: amazon-redshift-data-table-member-structure
- name: Amazon Redshift Data Validation Exception Structure
  property_count: 1
  slug: amazon-redshift-data-validation-exception-structure
jsonld:
- class_count: 0
  name: Amazon Redshift Context
  property_count: 6
  slug: amazon-redshift-context
- class_count: 0
  name: Amazon Redshift Data Context
  property_count: 0
  slug: amazon-redshift-data-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon Redshift MCP Server
  slug: amazon-redshift-mcp-server
modified: '2026-09-16'
name: Amazon Redshift
nav: Providers
network: true
overview: 'Amazon Redshift is listed with 35 APIs on the [APIs.io](https://apis.io/) network, including Metadata API, Result Retrieval API, Statement Execution API, and 32 more. Tagged areas include Analytics, Big Data, Cloud, Data Lake, and Data Warehouse.


  The Amazon Redshift catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Redshift''s developer surface includes CLI, signup flow, changelog, authentication, engineering blog, support, documentation, and 46 more developer resources.'
plans:
- name: Amazon Redshift Plans Pricing
  plan_count: 11
  slug: amazon-redshift-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Amazon Redshift Rate Limits
  slug: amazon-redshift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon Redshift — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: amazon-redshift-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon Redshift API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: amazon-redshift-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Amazon Redshift API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 6
  slug: amazon-redshift-spectral-rules
score:
  band: exemplar
  composite: 78.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 74.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.15
  coverage:
    artifact_dirs: 44
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 76.5
    developer_ergonomics: 89.5
    discoverability: 88.3
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 34
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-redshift/amazon-redshift-2026-06-20T171811.png
security:
- kind: authentication
  name: Amazon Redshift Authentication
  slug: amazon-redshift-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Redshift Domain Security
  slug: amazon-redshift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Redshift Vulnerability Disclosure
  slug: amazon-redshift-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Redshift Trust Center
  slug: amazon-redshift-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-redshift
tags:
- Analytics
- Big Data
- Cloud
- Data Lake
- Data Warehouse
- ETL
- Machine Learning
- Serverless
- SQL
use_cases:
- description: Run complex analytical queries across petabytes of structured data for BI dashboards and reporting.
  name: Business Intelligence Analytics
- description: Query data directly in Amazon S3 using Redshift Spectrum without loading it into the warehouse.
  name: Data Lake Analytics
- description: Ingest streaming data and run near-real-time analytics on operational data for instant insights.
  name: Real-Time Analytics
- description: Transform and load large datasets using SQL-based ETL operations within the data warehouse.
  name: ETL Pipeline Processing
- description: Run on-demand analytical queries without provisioning clusters using Redshift Serverless and Data API.
  name: Serverless Ad-Hoc Queries
website: https://aws.amazon.com/redshift/
---
