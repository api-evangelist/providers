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
    openapi_examples: partial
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 7
  name: Amazon Directory Service Agentic Access
  operation_count: 84
  slug: amazon-directory-service-agentic-access
  summary_line: 84 operations · 76 acting · 7 human-in-the-loop
api_count: 8
apis:
- baseURL: https://ds.amazonaws.com
  baseurl_source: declared
  description: The AWS Directory Service API from Amazon Directory Service — 67 operation(s) for aws directory service.
  name: Amazon Directory Service AWS Directory Service API
  phrasing_intents:
  - id: AcceptSharedDirectory
    intent: Accept a directory sharing request
    question: How do I accept a directory sharing request from another account?
  - id: DescribeSharedDirectories
    intent: List shared directories
    question: Which directories have been shared with my account?
  - id: RejectSharedDirectory
    intent: Reject a directory sharing request
    question: How do I decline a directory sharing request?
  - id: AddIpRoutes
    intent: Add IP address blocks to a directory
    question: How do I route DNS traffic to my self-managed domain?
  - id: ListIpRoutes
    intent: List IP address blocks on a directory
    question: Which IP address blocks have been added to a directory?
  - id: RemoveIpRoutes
    intent: Remove IP address blocks from a directory
    question: How do I stop routing traffic through certain IP blocks?
  - id: AddRegion
    intent: Add a region for multi-Region replication
    question: How do I replicate a directory into another region?
  - id: DescribeRegions
    intent: Describe regions with multi-Region replication
    question: Which regions are configured for multi-Region replication?
  phrasing_ops: 67
  slug: amazon-directory-service-aws-directory-service-api
- baseURL: https://ds.amazonaws.com
  baseurl_source: declared
  description: The Directory Service Ad Assessment API from Amazon Directory Service — 4 operation(s) for directory service ad assessment.
  name: Amazon Directory Service Directory Service Ad Assessment API
  phrasing_intents:
  - id: DeleteADAssessment
    intent: Delete a directory assessment
    question: How do I permanently remove a directory assessment and its results?
  - id: DescribeADAssessment
    intent: Describe a directory assessment
    question: What is the current status and validation results of a directory assessment?
  - id: ListADAssessments
    intent: List directory assessments
    question: Which directory assessments exist in my account?
  - id: StartADAssessment
    intent: Start a directory assessment
    question: How do I validate a self-managed AD environment for hybrid domain join?
  phrasing_ops: 4
  slug: amazon-directory-service-ad-assessment-api
- baseURL: https://ds.amazonaws.com
  baseurl_source: declared
  description: The Directory Service Ca Enrollment Policy API from Amazon Directory Service — 3 operation(s) for directory service ca enrollment policy.
  name: Amazon Directory Service Directory Service Ca Enrollment Policy API
  phrasing_intents:
  - id: DescribeCAEnrollmentPolicy
    intent: Get a directory's CA enrollment policy
    question: What certificate enrollment policy is set on my directory?
  - id: DisableCAEnrollmentPolicy
    intent: Turn off automatic client certificate enrollment
    question: How do I stop domain-joined clients from getting certificates automatically?
  - id: EnableCAEnrollmentPolicy
    intent: Turn on automatic client certificate enrollment
    question: How do I let domain-joined clients request certificates automatically?
  phrasing_ops: 3
  slug: amazon-directory-service-ca-enrollment-policy-api
- baseURL: https://ds.amazonaws.com
  baseurl_source: declared
  description: The Directory Service Directory Data Access API from Amazon Directory Service — 3 operation(s) for directory service directory data access.
  name: Amazon Directory Service Directory Service Directory Data Access API
  phrasing_intents:
  - id: DescribeDirectoryDataAccess
    intent: Check whether a directory's data API is enabled
    question: Is the Directory Service Data API enabled for my directory?
  - id: DisableDirectoryDataAccess
    intent: Disable data access for a directory
    question: How do I stop the Directory Service Data API from accessing my directory?
  - id: EnableDirectoryDataAccess
    intent: Enable data access for a directory
    question: How do I allow the Directory Service Data API to read my directory?
  phrasing_ops: 3
  slug: amazon-directory-service-directory-data-access-api
- baseURL: https://ds.amazonaws.com
  baseurl_source: declared
  description: The Directory Service Operations API from Amazon Directory Service — 3 operation(s) for directory service operations.
  name: Amazon Directory Service Directory Service Operations API
  phrasing_intents:
  - id: RestoreFromSnapshot
    intent: Restore a directory from a snapshot
    question: How do I roll back a Managed Microsoft AD directory to an earlier snapshot?
  - id: ShareDirectory
    intent: Share a directory with another AWS account
    question: How do I let another AWS account access my Managed Microsoft AD directory?
  - id: UnshareDirectory
    intent: Stop sharing a directory with another account
    question: How do I revoke directory sharing with a consumer account?
  - id: VerifyTrust
    intent: Verify a trust relationship with an external domain
    question: How do I confirm a trust relationship between my directory and an external domain?
  - id: CreateHybridAD
    intent: Create a hybrid directory
    question: How do I connect my self-managed Active Directory to AWS?
  - id: UpdateHybridAD
    intent: Update a hybrid directory's settings
    question: How do I change the self-managed instance settings of a hybrid directory?
  - id: DescribeHybridADUpdate
    intent: Describe update activities on a hybrid directory
    question: What changes have been applied to my hybrid directory?
  phrasing_ops: 7
  slug: amazon-directory-service-operations-api
- baseURL: https://ds.amazonaws.com
  baseurl_source: declared
  description: The Directory Service Groupmemberships API from Amazon Directory Service — 4 operation(s) for directory service groupmemberships.
  name: Amazon Directory Service Directory Service Groupmemberships API
  phrasing_intents:
  - id: AddGroupMember
    intent: Add a user, group or computer to a group
    question: How do I add an existing user to an Active Directory group?
  - id: ListGroupMembers
    intent: List the members of a group
    question: Who are the members of a particular group?
  - id: ListGroupsForMember
    intent: List the groups a member belongs to
    question: Which groups does a given user or computer belong to?
  - id: RemoveGroupMember
    intent: Remove a member from a group
    question: How do I remove a user from a group?
  phrasing_ops: 4
  slug: amazon-directory-service-groupmemberships-api
- baseURL: https://ds.amazonaws.com
  baseurl_source: declared
  description: The Directory Service Groups API from Amazon Directory Service — 6 operation(s) for directory service groups.
  name: Amazon Directory Service Directory Service Groups API
  phrasing_intents:
  - id: CreateGroup
    intent: Create a group in a directory
    question: How do I create a new Active Directory group in a Managed Microsoft AD directory?
  - id: DeleteGroup
    intent: Delete a group from a directory
    question: How do I remove a group from a Managed Microsoft AD directory?
  - id: DescribeGroup
    intent: Get information about one group
    question: What type and scope does a particular directory group have?
  - id: ListGroups
    intent: List groups in a directory
    question: Which groups exist in my Managed Microsoft AD directory?
  - id: SearchGroups
    intent: Search groups by attribute value
    question: How do I find a directory group whose attributes match a string?
  - id: UpdateGroup
    intent: Update a group's type, scope or attributes
    question: How do I change the scope of an existing directory group?
  phrasing_ops: 6
  slug: amazon-directory-service-groups-api
- baseURL: https://ds.amazonaws.com
  baseurl_source: declared
  description: The Directory Service Users API from Amazon Directory Service — 7 operation(s) for directory service users.
  name: Amazon Directory Service Directory Service Users API
  phrasing_intents:
  - id: CreateUser
    intent: Create a user in a directory
    question: How do I add a new user to a Managed Microsoft AD directory?
  - id: DeleteUser
    intent: Delete a user from a directory
    question: How do I remove a user from a directory?
  - id: DescribeUser
    intent: Get information about a directory user
    question: What are the details of a specific user in my directory?
  - id: DisableUser
    intent: Deactivate a user account
    question: How do I deactivate a user without deleting them?
  - id: ListUsers
    intent: List users in a directory
    question: Which users exist in my directory?
  - id: SearchUsers
    intent: Search users in a directory
    question: How do I find a user by part of their name or email?
  - id: UpdateUser
    intent: Update a user's information
    question: How do I change a user's email or name?
  phrasing_ops: 7
  slug: amazon-directory-service-users-api
artifact_total: 295
collections:
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-acceptshareddirectory-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AddIpRoutes API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-addiproutes-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AddRegion API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-addregion-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AddTagsToResource API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-addtagstoresource-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CancelSchemaExtension API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-cancelschemaextension-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ConnectDirectory API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-connectdirectory-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateAlias API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-createalias-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateComputer API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-createcomputer-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateConditionalForwarder API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-createconditionalforwarder-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateDirectory API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-createdirectory-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateLogSubscription API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-createlogsubscription-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateMicrosoftAD API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-createmicrosoftad-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateSnapshot API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-createsnapshot-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateTrust API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-createtrust-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteConditionalForwarder API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-deleteconditionalforwarder-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteDirectory API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-deletedirectory-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteLogSubscription API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-deletelogsubscription-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteSnapshot API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-deletesnapshot-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteTrust API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-deletetrust-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeregisterCertificate API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-deregistercertificate-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeregisterEventTopic API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-deregistereventtopic-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeCertificate API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describecertificate-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeClientAuthenticationSettings API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describeclientauthenticationsettings-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeConditionalForwarders API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describeconditionalforwarders-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeDirectories API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describedirectories-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeDomainControllers API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describedomaincontrollers-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeEventTopics API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describeeventtopics-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeLDAPSSettings API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describeldapssettings-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeRegions API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describeregions-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeSettings API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describesettings-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeSharedDirectories API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describeshareddirectories-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeSnapshots API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describesnapshots-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeTrusts API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describetrusts-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeUpdateDirectory API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-describeupdatedirectory-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DisableClientAuthentication API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-disableclientauthentication-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DisableLDAPS API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-disableldaps-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DisableRadius API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-disableradius-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DisableSso API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-disablesso-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.EnableClientAuthentication API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-enableclientauthentication-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.EnableLDAPS API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-enableldaps-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.EnableRadius API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-enableradius-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.EnableSso API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-enablesso-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.GetDirectoryLimits API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-getdirectorylimits-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.GetSnapshotLimits API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-getsnapshotlimits-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListCertificates API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-listcertificates-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListIpRoutes API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-listiproutes-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListLogSubscriptions API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-listlogsubscriptions-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListSchemaExtensions API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-listschemaextensions-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListTagsForResource API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-listtagsforresource-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RegisterCertificate API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-registercertificate-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RegisterEventTopic API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-registereventtopic-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RejectSharedDirectory API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-rejectshareddirectory-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RemoveIpRoutes API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-removeiproutes-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RemoveRegion API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-removeregion-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RemoveTagsFromResource API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-removetagsfromresource-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ResetUserPassword API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-resetuserpassword-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RestoreFromSnapshot API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-restorefromsnapshot-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ShareDirectory API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-sharedirectory-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.StartSchemaExtension API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-startschemaextension-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UnshareDirectory API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-unsharedirectory-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateConditionalForwarder API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-updateconditionalforwarder-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateDirectorySetup API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-updatedirectorysetup-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateNumberOfDomainControllers API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-updatenumberofdomaincontrollers-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateRadius API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-updateradius-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateSettings API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-updatesettings-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateTrust API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-updatetrust-api
- collection_type: postman
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.VerifyTrust API'
  slug: postman-amazon-directory-service-x-amz-target-directoryservice-20150416-verifytrust-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-acceptshareddirectory-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AddIpRoutes API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-addiproutes-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AddRegion API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-addregion-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AddTagsToResource API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-addtagstoresource-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CancelSchemaExtension API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-cancelschemaextension-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ConnectDirectory API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-connectdirectory-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateAlias API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-createalias-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateComputer API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-createcomputer-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateConditionalForwarder API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-createconditionalforwarder-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateDirectory API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-createdirectory-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateLogSubscription API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-createlogsubscription-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateMicrosoftAD API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-createmicrosoftad-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateSnapshot API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-createsnapshot-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.CreateTrust API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-createtrust-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteConditionalForwarder API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-deleteconditionalforwarder-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteDirectory API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-deletedirectory-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteLogSubscription API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-deletelogsubscription-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteSnapshot API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-deletesnapshot-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeleteTrust API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-deletetrust-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeregisterCertificate API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-deregistercertificate-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DeregisterEventTopic API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-deregistereventtopic-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeCertificate API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describecertificate-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeClientAuthenticationSettings API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describeclientauthenticationsettings-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeConditionalForwarders API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describeconditionalforwarders-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeDirectories API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describedirectories-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeDomainControllers API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describedomaincontrollers-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeEventTopics API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describeeventtopics-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeLDAPSSettings API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describeldapssettings-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeRegions API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describeregions-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeSettings API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describesettings-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeSharedDirectories API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describeshareddirectories-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeSnapshots API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describesnapshots-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeTrusts API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describetrusts-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DescribeUpdateDirectory API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-describeupdatedirectory-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DisableClientAuthentication API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-disableclientauthentication-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DisableLDAPS API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-disableldaps-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DisableRadius API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-disableradius-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.DisableSso API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-disablesso-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.EnableClientAuthentication API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-enableclientauthentication-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.EnableLDAPS API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-enableldaps-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.EnableRadius API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-enableradius-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.EnableSso API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-enablesso-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.GetDirectoryLimits API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-getdirectorylimits-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.GetSnapshotLimits API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-getsnapshotlimits-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListCertificates API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-listcertificates-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListIpRoutes API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-listiproutes-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListLogSubscriptions API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-listlogsubscriptions-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListSchemaExtensions API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-listschemaextensions-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ListTagsForResource API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-listtagsforresource-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RegisterCertificate API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-registercertificate-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RegisterEventTopic API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-registereventtopic-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RejectSharedDirectory API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-rejectshareddirectory-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RemoveIpRoutes API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-removeiproutes-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RemoveRegion API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-removeregion-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RemoveTagsFromResource API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-removetagsfromresource-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ResetUserPassword API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-resetuserpassword-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.RestoreFromSnapshot API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-restorefromsnapshot-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.ShareDirectory API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-sharedirectory-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.StartSchemaExtension API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-startschemaextension-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UnshareDirectory API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-unsharedirectory-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateConditionalForwarder API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-updateconditionalforwarder-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateDirectorySetup API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-updatedirectorysetup-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateNumberOfDomainControllers API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-updatenumberofdomaincontrollers-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateRadius API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-updateradius-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateSettings API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-updatesettings-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.UpdateTrust API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-updatetrust-api
- collection_type: open
  name: 'AWS Directory Service #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.AcceptSharedDirectory #X Amz Target=DirectoryService 20150416.VerifyTrust API'
  slug: open-amazon-directory-service-x-amz-target-directoryservice-20150416-verifytrust-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/rules/amazon-directory-service-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-directory-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/rules/amazon-directory-service-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-directory-service-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/rules/amazon-directory-service-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-directory-service-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/json-ld/amazon-directory-service-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-directory-service-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/vocabulary/amazon-directory-service-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-directory-service-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/data-model/amazon-directory-service-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-directory-service-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-directory-service/cli/amazon-directory-service-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-directory-service-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/conventions/amazon-directory-service-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-directory-service-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/conventions/amazon-directory-service-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-directory-service-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/lifecycle/amazon-directory-service-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-directory-service-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/errors/amazon-directory-service-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-directory-service-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-directory-service/conformance/amazon-directory-service-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-directory-service-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-directory-service/llms/amazon-directory-service-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-directory-service-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-directory-service/well-known/amazon-directory-service-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-directory-service-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-directory-service/well-known/amazon-directory-service-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-directory-service-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-directory-service/hosts/amazon-directory-service-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-directory-service-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-directory-service/vendors/amazon-directory-service-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-directory-service-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-directory-service/packages/amazon-directory-service-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-directory-service-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-directory-service/packages/amazon-directory-service-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-directory-service-packages.yml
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
  href: https://artifacts.apis.io/amazon-directory-service/rate-limits/amazon-directory-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-directory-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-directory-service/finops/amazon-directory-service-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-directory-service-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/pricing/?nc2=h_pr_hub
- group: commercial
  href: https://artifacts.apis.io/amazon-directory-service/plans/amazon-directory-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-directory-service-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-directory-service/capabilities/amazon-directory-service-capability-edges.yml
  title: Amazon Directory Service Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-directory-service-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-directory-service/overview
- group: agent
  href: https://artifacts.apis.io/amazon-directory-service/agentic-access/amazon-directory-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-directory-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-directory-service/security/amazon-directory-service-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-directory-service-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-directory-service/security/amazon-directory-service-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-directory-service-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-directory-service/security/amazon-directory-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-directory-service-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-directory-service/authentication/amazon-directory-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-directory-service-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/directoryservice/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/directoryservice/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/directoryservice/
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
  url: https://aws.amazon.com/blogs/security/tag/aws-directory-service/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/directoryservicev2/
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
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-directory-service/terms/amazon-directory-service-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-directory-service-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-directory-service/privacy/amazon-directory-service-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-directory-service-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-directory-service/compliance/amazon-directory-service-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-directory-service-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-directory-service/eligibility/amazon-directory-service-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-directory-service-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-directory-service/ai-preferences/amazon-directory-service-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-directory-service-ai-preferences.yml
created: '2026-03-16'
description: AWS Directory Service for Microsoft Active Directory, also known as AWS Managed Microsoft AD, enables your directory-aware workloads and AWS resources to use managed Active Directory in AWS. It provides a fully managed, highly available Microsoft Active Directory in the AWS Cloud, with features including trust relationships, domain controllers, LDAPS, and multi-account sharing.
examples:
- key_count: 8
  name: Amazon Directory Service Certificate Example
  slug: amazon-directory-service-certificate-example
- key_count: 1
  name: Amazon Directory Service Client Cert Auth Settings Example
  slug: amazon-directory-service-client-cert-auth-settings-example
- key_count: 3
  name: Amazon Directory Service Computer Example
  slug: amazon-directory-service-computer-example
- key_count: 3
  name: Amazon Directory Service Conditional Forwarder Example
  slug: amazon-directory-service-conditional-forwarder-example
- key_count: 6
  name: Amazon Directory Service Directory Connect Settings Description Example
  slug: amazon-directory-service-directory-connect-settings-description-example
- key_count: 4
  name: Amazon Directory Service Directory Connect Settings Example
  slug: amazon-directory-service-directory-connect-settings-example
- key_count: 26
  name: Amazon Directory Service Directory Description Example
  slug: amazon-directory-service-directory-description-example
- key_count: 9
  name: Amazon Directory Service Directory Limits Example
  slug: amazon-directory-service-directory-limits-example
- key_count: 4
  name: Amazon Directory Service Directory Vpc Settings Description Example
  slug: amazon-directory-service-directory-vpc-settings-description-example
- key_count: 2
  name: Amazon Directory Service Directory Vpc Settings Example
  slug: amazon-directory-service-directory-vpc-settings-example
- key_count: 5
  name: Amazon Directory Service Event Topic Example
  slug: amazon-directory-service-event-topic-example
- key_count: 2
  name: Amazon Directory Service Ip Route Example
  slug: amazon-directory-service-ip-route-example
- key_count: 6
  name: Amazon Directory Service Ip Route Info Example
  slug: amazon-directory-service-ip-route-info-example
- key_count: 3
  name: Amazon Directory Service Ldaps Setting Info Example
  slug: amazon-directory-service-ldaps-setting-info-example
- key_count: 3
  name: Amazon Directory Service Log Subscription Example
  slug: amazon-directory-service-log-subscription-example
- key_count: 1
  name: Amazon Directory Service Os Update Settings Example
  slug: amazon-directory-service-os-update-settings-example
- key_count: 6
  name: Amazon Directory Service Owner Directory Description Example
  slug: amazon-directory-service-owner-directory-description-example
- key_count: 8
  name: Amazon Directory Service Radius Settings Example
  slug: amazon-directory-service-radius-settings-example
- key_count: 9
  name: Amazon Directory Service Region Description Example
  slug: amazon-directory-service-region-description-example
- key_count: 7
  name: Amazon Directory Service Schema Extension Info Example
  slug: amazon-directory-service-schema-extension-info-example
- key_count: 9
  name: Amazon Directory Service Shared Directory Example
  slug: amazon-directory-service-shared-directory-example
- key_count: 6
  name: Amazon Directory Service Snapshot Example
  slug: amazon-directory-service-snapshot-example
- key_count: 3
  name: Amazon Directory Service Snapshot Limits Example
  slug: amazon-directory-service-snapshot-limits-example
- key_count: 2
  name: Amazon Directory Service Tag Example
  slug: amazon-directory-service-tag-example
- key_count: 11
  name: Amazon Directory Service Trust Example
  slug: amazon-directory-service-trust-example
features:
- description: Fully managed AWS Managed Microsoft Active Directory with automatic patching and monitoring
  name: Managed Microsoft AD
- description: Standalone managed directory powered by Samba 4 for basic AD functionality
  name: Simple AD
- description: Proxy service for connecting AWS applications to existing on-premises AD
  name: AD Connector
- description: One-way and two-way trust relationships between AWS and on-premises directories
  name: Trust Relationships
- description: Replicate your AWS Managed Microsoft AD across multiple AWS Regions
  name: Multi-Region Replication
- description: Share a single directory across multiple AWS accounts and VPCs
  name: Directory Sharing
finops:
- has_sources: true
  method: derived
  name: Amazon Directory Service Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-directory-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-directory-service.png
integrations:
- description: Join WorkSpaces desktops to managed AD for enterprise desktop management
  name: Amazon WorkSpaces
- description: Enable Windows Authentication for SQL Server RDS instances via managed AD
  name: Amazon RDS
- description: Use managed AD as identity source for centralized access management
  name: AWS IAM Identity Center
- description: Audit all Directory Service API calls for compliance and security monitoring
  name: AWS CloudTrail
- description: Receive directory event notifications via SNS topic subscriptions
  name: Amazon SNS
json_schemas:
- name: AddGroupMemberRequest
  property_count: 5
  slug: amazon-directory-service-add-group-member-request
- name: AddIpRoutesRequest
  property_count: 3
  slug: amazon-directory-service-add-ip-routes-request
- name: Certificate
  property_count: 8
  slug: amazon-directory-service-certificate
- name: ClientCertAuthSettings
  property_count: 1
  slug: amazon-directory-service-client-cert-auth-settings
- name: Computer
  property_count: 3
  slug: amazon-directory-service-computer
- name: ConditionalForwarder
  property_count: 3
  slug: amazon-directory-service-conditional-forwarder
- name: ConnectDirectoryRequest
  property_count: 8
  slug: amazon-directory-service-connect-directory-request
- name: CreateDirectoryRequest
  property_count: 8
  slug: amazon-directory-service-create-directory-request
- name: CreateGroupRequest
  property_count: 6
  slug: amazon-directory-service-create-group-request
- name: CreateHybridADRequest
  property_count: 3
  slug: amazon-directory-service-create-hybrid-adrequest
- name: CreateMicrosoftADRequest
  property_count: 8
  slug: amazon-directory-service-create-microsoft-adrequest
- name: CreateTrustRequest
  property_count: 8
  slug: amazon-directory-service-create-trust-request
- name: CreateUserRequest
  property_count: 7
  slug: amazon-directory-service-create-user-request
- name: DeleteADAssessmentRequest
  property_count: 1
  slug: amazon-directory-service-delete-adassessment-request
- name: DeleteGroupRequest
  property_count: 3
  slug: amazon-directory-service-delete-group-request
- name: DeleteUserRequest
  property_count: 3
  slug: amazon-directory-service-delete-user-request
- name: DescribeADAssessmentResult
  property_count: 2
  slug: amazon-directory-service-describe-adassessment-result
- name: DescribeCAEnrollmentPolicyRequest
  property_count: 1
  slug: amazon-directory-service-describe-caenrollment-policy-request
- name: DescribeCAEnrollmentPolicyResult
  property_count: 5
  slug: amazon-directory-service-describe-caenrollment-policy-result
- name: DescribeDirectoryDataAccessRequest
  property_count: 1
  slug: amazon-directory-service-describe-directory-data-access-request
- name: DescribeDirectoryDataAccessResult
  property_count: 1
  slug: amazon-directory-service-describe-directory-data-access-result
- name: DescribeGroupRequest
  property_count: 4
  slug: amazon-directory-service-describe-group-request
- name: DescribeGroupResult
  property_count: 8
  slug: amazon-directory-service-describe-group-result
- name: DescribeHybridADUpdateRequest
  property_count: 3
  slug: amazon-directory-service-describe-hybrid-adupdate-request
- name: DescribeHybridADUpdateResult
  property_count: 2
  slug: amazon-directory-service-describe-hybrid-adupdate-result
- name: DescribeUserResult
  property_count: 11
  slug: amazon-directory-service-describe-user-result
- name: DirectoryConfigurationStatus
  property_count: 0
  slug: amazon-directory-service-directory-configuration-status
- name: DirectoryConnectSettingsDescription
  property_count: 6
  slug: amazon-directory-service-directory-connect-settings-description
- name: DirectoryConnectSettings
  property_count: 4
  slug: amazon-directory-service-directory-connect-settings
- name: DirectoryDescription
  property_count: 26
  slug: amazon-directory-service-directory-description
- name: DirectoryLimits
  property_count: 9
  slug: amazon-directory-service-directory-limits
- name: DirectoryVpcSettingsDescription
  property_count: 4
  slug: amazon-directory-service-directory-vpc-settings-description
- name: DirectoryVpcSettings
  property_count: 2
  slug: amazon-directory-service-directory-vpc-settings
- name: DisableCAEnrollmentPolicyRequest
  property_count: 1
  slug: amazon-directory-service-disable-caenrollment-policy-request
- name: DisableCAEnrollmentPolicyResult
  property_count: 0
  slug: amazon-directory-service-disable-caenrollment-policy-result
- name: DisableDirectoryDataAccessRequest
  property_count: 1
  slug: amazon-directory-service-disable-directory-data-access-request
- name: DisableDirectoryDataAccessResult
  property_count: 0
  slug: amazon-directory-service-disable-directory-data-access-result
- name: DisableSsoRequest
  property_count: 3
  slug: amazon-directory-service-disable-sso-request
- name: DisableUserRequest
  property_count: 3
  slug: amazon-directory-service-disable-user-request
- name: EnableCAEnrollmentPolicyRequest
  property_count: 2
  slug: amazon-directory-service-enable-caenrollment-policy-request
- name: EnableCAEnrollmentPolicyResult
  property_count: 0
  slug: amazon-directory-service-enable-caenrollment-policy-result
- name: EnableDirectoryDataAccessRequest
  property_count: 1
  slug: amazon-directory-service-enable-directory-data-access-request
- name: EnableDirectoryDataAccessResult
  property_count: 0
  slug: amazon-directory-service-enable-directory-data-access-result
- name: EventTopic
  property_count: 5
  slug: amazon-directory-service-event-topic
- name: IpRouteInfo
  property_count: 6
  slug: amazon-directory-service-ip-route-info
- name: IpRoute
  property_count: 2
  slug: amazon-directory-service-ip-route
- name: LDAPSSettingInfo
  property_count: 3
  slug: amazon-directory-service-ldaps-setting-info
- name: ListADAssessmentsRequest
  property_count: 3
  slug: amazon-directory-service-list-adassessments-request
- name: ListADAssessmentsResult
  property_count: 2
  slug: amazon-directory-service-list-adassessments-result
- name: ListGroupMembersRequest
  property_count: 6
  slug: amazon-directory-service-list-group-members-request
- name: ListGroupMembersResult
  property_count: 5
  slug: amazon-directory-service-list-group-members-result
- name: ListGroupsForMemberRequest
  property_count: 6
  slug: amazon-directory-service-list-groups-for-member-request
- name: ListGroupsForMemberResult
  property_count: 5
  slug: amazon-directory-service-list-groups-for-member-result
- name: LogSubscription
  property_count: 3
  slug: amazon-directory-service-log-subscription
- name: OSUpdateSettings
  property_count: 1
  slug: amazon-directory-service-os-update-settings
- name: OwnerDirectoryDescription
  property_count: 6
  slug: amazon-directory-service-owner-directory-description
- name: RadiusSettings
  property_count: 8
  slug: amazon-directory-service-radius-settings
- name: RegionDescription
  property_count: 9
  slug: amazon-directory-service-region-description
- name: RemoveGroupMemberRequest
  property_count: 5
  slug: amazon-directory-service-remove-group-member-request
- name: SchemaExtensionInfo
  property_count: 7
  slug: amazon-directory-service-schema-extension-info
- name: SearchGroupsRequest
  property_count: 6
  slug: amazon-directory-service-search-groups-request
- name: SearchUsersRequest
  property_count: 6
  slug: amazon-directory-service-search-users-request
- name: ShareDirectoryRequest
  property_count: 4
  slug: amazon-directory-service-share-directory-request
- name: SharedDirectory
  property_count: 9
  slug: amazon-directory-service-shared-directory
- name: SnapshotLimits
  property_count: 3
  slug: amazon-directory-service-snapshot-limits
- name: Snapshot
  property_count: 6
  slug: amazon-directory-service-snapshot
- name: StartADAssessmentRequest
  property_count: 2
  slug: amazon-directory-service-start-adassessment-request
- name: StartADAssessmentResult
  property_count: 1
  slug: amazon-directory-service-start-adassessment-result
- name: Tag
  property_count: 2
  slug: amazon-directory-service-tag
- name: Trust
  property_count: 11
  slug: amazon-directory-service-trust
- name: UpdateGroupRequest
  property_count: 7
  slug: amazon-directory-service-update-group-request
- name: UpdateHybridADRequest
  property_count: 3
  slug: amazon-directory-service-update-hybrid-adrequest
- name: UpdateHybridADResult
  property_count: 2
  slug: amazon-directory-service-update-hybrid-adresult
- name: UpdateUserRequest
  property_count: 8
  slug: amazon-directory-service-update-user-request
json_structures:
- name: Amazon Directory Service Certificate Structure
  property_count: 8
  slug: amazon-directory-service-certificate-structure
- name: Amazon Directory Service Client Cert Auth Settings Structure
  property_count: 1
  slug: amazon-directory-service-client-cert-auth-settings-structure
- name: Amazon Directory Service Computer Structure
  property_count: 3
  slug: amazon-directory-service-computer-structure
- name: Amazon Directory Service Conditional Forwarder Structure
  property_count: 3
  slug: amazon-directory-service-conditional-forwarder-structure
- name: Amazon Directory Service Directory Configuration Status Structure
  property_count: 0
  slug: amazon-directory-service-directory-configuration-status-structure
- name: Amazon Directory Service Directory Connect Settings Description Structure
  property_count: 6
  slug: amazon-directory-service-directory-connect-settings-description-structure
- name: Amazon Directory Service Directory Connect Settings Structure
  property_count: 4
  slug: amazon-directory-service-directory-connect-settings-structure
- name: Amazon Directory Service Directory Description Structure
  property_count: 26
  slug: amazon-directory-service-directory-description-structure
- name: Amazon Directory Service Directory Limits Structure
  property_count: 9
  slug: amazon-directory-service-directory-limits-structure
- name: Amazon Directory Service Directory Vpc Settings Description Structure
  property_count: 4
  slug: amazon-directory-service-directory-vpc-settings-description-structure
- name: Amazon Directory Service Directory Vpc Settings Structure
  property_count: 2
  slug: amazon-directory-service-directory-vpc-settings-structure
- name: Amazon Directory Service Event Topic Structure
  property_count: 5
  slug: amazon-directory-service-event-topic-structure
- name: Amazon Directory Service Ip Route Info Structure
  property_count: 6
  slug: amazon-directory-service-ip-route-info-structure
- name: Amazon Directory Service Ip Route Structure
  property_count: 2
  slug: amazon-directory-service-ip-route-structure
- name: Amazon Directory Service Ldaps Setting Info Structure
  property_count: 3
  slug: amazon-directory-service-ldaps-setting-info-structure
- name: Amazon Directory Service Log Subscription Structure
  property_count: 3
  slug: amazon-directory-service-log-subscription-structure
- name: Amazon Directory Service Os Update Settings Structure
  property_count: 1
  slug: amazon-directory-service-os-update-settings-structure
- name: Amazon Directory Service Owner Directory Description Structure
  property_count: 6
  slug: amazon-directory-service-owner-directory-description-structure
- name: Amazon Directory Service Radius Settings Structure
  property_count: 8
  slug: amazon-directory-service-radius-settings-structure
- name: Amazon Directory Service Region Description Structure
  property_count: 9
  slug: amazon-directory-service-region-description-structure
- name: Amazon Directory Service Schema Extension Info Structure
  property_count: 7
  slug: amazon-directory-service-schema-extension-info-structure
- name: Amazon Directory Service Shared Directory Structure
  property_count: 9
  slug: amazon-directory-service-shared-directory-structure
- name: Amazon Directory Service Snapshot Limits Structure
  property_count: 3
  slug: amazon-directory-service-snapshot-limits-structure
- name: Amazon Directory Service Snapshot Structure
  property_count: 6
  slug: amazon-directory-service-snapshot-structure
- name: Amazon Directory Service Tag Structure
  property_count: 2
  slug: amazon-directory-service-tag-structure
- name: Amazon Directory Service Trust Structure
  property_count: 11
  slug: amazon-directory-service-trust-structure
jsonld:
- class_count: 26
  name: Amazon Directory Service Context
  property_count: 101
  slug: amazon-directory-service-context
layout: provider
modified: '2026-05-19'
name: Amazon Directory Service
nav: Providers
network: true
overview: 'Amazon Directory Service is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including AWS Directory Service API, Directory Service Ad Assessment API, Directory Service Ca Enrollment Policy API, and 5 more. Tagged areas include Active Directory, Authentication, Amazon Web Services, Directory Services, and Identity and Access Management.


  The Amazon Directory Service catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Directory Service''s developer surface includes CLI, getting-started guide, pricing, authentication, developer portal, documentation, support, and 46 more developer resources.'
plans:
- name: Amazon Directory Service Plans Pricing
  plan_count: 0
  slug: amazon-directory-service-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 11
  name: Amazon Directory Service Rate Limits
  slug: amazon-directory-service-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Directory Service — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-directory-service-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon Directory Service API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 2
  slug: amazon-directory-service-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon Directory Service API Rules
  rule_count: 22
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 8
  slug: amazon-directory-service-spectral-rules
score:
  band: exemplar
  composite: 72.1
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
    base: 69.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.07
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
    contract_quality: 82.9
    developer_ergonomics: 76.3
    discoverability: 91.1
    operational_transparency: 57.1
  previous_composite: 72.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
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
screenshot: https://apis.io/screenshots/amazon-directory-service/amazon-directory-service-2026-06-20T171625.png
security:
- kind: authentication
  name: Amazon Directory Service Authentication
  slug: amazon-directory-service-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Directory Service Domain Security
  slug: amazon-directory-service-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Directory Service Vulnerability Disclosure
  slug: amazon-directory-service-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Directory Service Trust Center
  slug: amazon-directory-service-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-directory-service
tags:
- Active Directory
- Authentication
- Amazon Web Services
- Directory Services
- Identity and Access Management
use_cases:
- description: Extend on-premises Active Directory into AWS for unified identity management
  name: Hybrid Identity
- description: Enable Windows and Linux workloads to join and authenticate against managed AD
  name: Workload Authentication
- description: Use managed AD for AWS WorkSpaces, RDS, and other AD-aware services
  name: AWS Application Integration
- description: Secure LDAP communications with certificates for compliance requirements
  name: LDAPS Encryption
- description: Use directory snapshots for point-in-time recovery of directory data
  name: Disaster Recovery
website: https://aws.amazon.com/directoryservice/
---
