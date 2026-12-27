---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 4
  name: Amazon IAM Identity Center Agentic Access
  operation_count: 105
  slug: amazon-iam-identity-center-agentic-access
  summary_line: 105 operations · 79 acting · 4 human-in-the-loop
api_count: 12
apis:
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The AWS Single Sign On Admin API from Amazon IAM Identity Center — 37 operation(s) for aws single sign on admin.
  name: Amazon IAM Identity Center AWS Single Sign On Admin API
  phrasing_intents:
  - id: AttachCustomerManagedPolicyReferenceToPermissionSet
    intent: Attach a customer-managed policy to a permission set
    question: How do I attach a customer-managed IAM policy to a permission set?
  - id: DetachCustomerManagedPolicyReferenceFromPermissionSet
    intent: Detach a customer-managed policy from a permission set
    question: How do I detach a customer-managed policy from a permission set?
  - id: ListCustomerManagedPolicyReferencesInPermissionSet
    intent: List customer-managed policies on a permission set
    question: Which customer-managed policies are attached to a permission set?
  - id: AttachManagedPolicyToPermissionSet
    intent: Attach an AWS managed policy to a permission set
    question: How do I attach an AWS managed policy to a permission set in IAM Identity Center?
  - id: DetachManagedPolicyFromPermissionSet
    intent: Detach an AWS managed policy from a permission set
    question: How do I detach an AWS managed policy from a permission set?
  - id: ListManagedPoliciesInPermissionSet
    intent: List AWS managed policies on a permission set
    question: Which AWS managed policies are attached to a permission set?
  - id: CreateAccountAssignment
    intent: Assign a principal to an AWS account with a permission set
    question: How do I give a user or group access to an AWS account?
  - id: DeleteAccountAssignment
    intent: Revoke a principal's access to an AWS account
    question: How do I revoke a user's access to an AWS account?
  phrasing_ops: 37
  slug: amazon-iam-identity-center-aws-single-sign-on-admin-api
- baseURL: https://identitystore.{region}.amazonaws.com
  baseurl_source: declared
  description: The AWS SSO Identity Store API from Amazon IAM Identity Center — 19 operation(s) for aws sso identity store.
  name: Amazon IAM Identity Center AWS SSO Identity Store API
  phrasing_intents:
  - id: IsMemberInGroups
    intent: Check if a user is in several groups
    question: Is a given user a member of every one of these groups?
  - id: GetGroupMembershipId
    intent: Get a user's membership ID in a group
    question: What is the membership ID for a user in a group?
  - id: ListGroupMembershipsForMember
    intent: List a user's group memberships
    question: Which groups is a user a member of?
  - id: CreateGroupMembership
    intent: Add a user to a group
    question: How do I add a user to a group in the identity store?
  - id: DescribeGroupMembership
    intent: Get a group membership
    question: What group membership does a membership ID refer to?
  - id: DeleteGroupMembership
    intent: Remove a user from a group
    question: How do I remove a user from a group?
  - id: ListGroupMemberships
    intent: List who belongs to an identity store group
    question: Who are the members of a group in my identity store?
  - id: GetGroupId
    intent: Look up a group by an alternate identifier
    question: How do I find a group's ID from its name or email?
  phrasing_ops: 19
  slug: amazon-iam-identity-center-aws-sso-identity-store-api
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Application Access Scope API from Amazon IAM Identity Center — 4 operation(s) for iam identity center application access scope.
  name: Amazon IAM Identity Center Iam Identity Center Application Access Scope API
  phrasing_intents:
  - id: PutApplicationAccessScope
    intent: Add or update authorized targets for an app access scope
    question: How do I restrict an application access scope to certain targets?
  - id: GetApplicationAccessScope
    intent: Get the authorized targets of an app access scope
    question: Which targets is a given access scope authorized for on an application?
  - id: DeleteApplicationAccessScope
    intent: Delete an access scope from an application
    question: How do I remove an access scope from an application?
  - id: ListApplicationAccessScopes
    intent: List an application's access scopes and targets
    question: Which access scopes exist on an application and who do they cover?
  phrasing_ops: 4
  slug: amazon-iam-identity-center-application-access-scope-api
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Application API from Amazon IAM Identity Center — 5 operation(s) for iam identity center application.
  name: Amazon IAM Identity Center Iam Identity Center Application API
  phrasing_intents:
  - id: CreateApplication
    intent: Create an OAuth 2.0 customer managed app
    question: How do I register an OAuth 2.0 customer managed application in IAM Identity Center?
  - id: DeleteApplication
    intent: Remove an application association
    question: How do I disconnect an application from IAM Identity Center?
  - id: DescribeApplication
    intent: Get an application's details
    question: What are the details of a customer managed application in IAM Identity Center?
  - id: ListApplications
    intent: List applications in an instance
    question: Which applications are associated with my IAM Identity Center instance?
  - id: UpdateApplication
    intent: Update an application's properties
    question: How do I rename an existing application?
  phrasing_ops: 5
  slug: amazon-iam-identity-center-application-api
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Application Assignment API from Amazon IAM Identity Center — 5 operation(s) for iam identity center application assignment.
  name: Amazon IAM Identity Center Iam Identity Center Application Assignment API
  phrasing_intents:
  - id: CreateApplicationAssignment
    intent: Grant a user or group access to an application
    question: How do I give a user direct access to an application in IAM Identity Center?
  - id: DeleteApplicationAssignment
    intent: Revoke a user's or group's application access
    question: How do I remove a user's direct access to an application?
  - id: DescribeApplicationAssignment
    intent: Check a direct assignment to an application
    question: Does a user have a direct assignment to an application?
  - id: ListApplicationAssignments
    intent: List users assigned to an application
    question: Which users have been assigned to a given application?
  - id: ListApplicationAssignmentsForPrincipal
    intent: List applications a principal is assigned to
    question: Which applications is a user or group assigned to?
  phrasing_ops: 5
  slug: amazon-iam-identity-center-application-assignment-api
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Application Authentication Method API from Amazon IAM Identity Center — 4 operation(s) for iam identity center application authentication method.
  name: Amazon IAM Identity Center Iam Identity Center Application Authentication Method API
  phrasing_intents:
  - id: PutApplicationAuthenticationMethod
    intent: Add or update an application's authentication method
    question: How do I add SAML SSO to an application?
  - id: GetApplicationAuthenticationMethod
    intent: Get an application's authentication method
    question: Which authentication method is an application using?
  - id: DeleteApplicationAuthenticationMethod
    intent: Remove an application's authentication method
    question: How do I remove SSO from an application?
  - id: ListApplicationAuthenticationMethods
    intent: List an application's authentication methods
    question: Which authentication methods does an application support?
  phrasing_ops: 4
  slug: amazon-iam-identity-center-application-authentication-method-api
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Application Grant API from Amazon IAM Identity Center — 4 operation(s) for iam identity center application grant.
  name: Amazon IAM Identity Center Iam Identity Center Application Grant API
  phrasing_intents:
  - id: PutApplicationGrant
    intent: Create an application grant
    question: How do I let my application request tokens through IAM Identity Center?
  - id: GetApplicationGrant
    intent: Get an application grant
    question: What grant type is set on my application?
  - id: DeleteApplicationGrant
    intent: Delete an application grant
    question: How do I revoke a grant from an application?
  - id: ListApplicationGrants
    intent: List an application's grants
    question: Which grants are configured on my application?
  phrasing_ops: 4
  slug: amazon-iam-identity-center-application-grant-api
- baseURL: https://identitystore.{region}.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Identity Store API from Amazon IAM Identity Center — 3 operation(s) for iam identity center identity store.
  name: Amazon IAM Identity Center Iam Identity Center Identity Store API
  phrasing_intents:
  - id: DescribeIdentityStore
    intent: Get an identity store's details
    question: What network configuration does my identity store use?
  - id: UpdateIdentityStore
    intent: Update an identity store's network settings
    question: Can I change the network configuration of an identity store?
  - id: ListIdentityStores
    intent: List identity stores I can access
    question: Which identity stores do I have access to?
  phrasing_ops: 3
  slug: amazon-iam-identity-center-identity-store-api
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Instance API from Amazon IAM Identity Center — 4 operation(s) for iam identity center instance.
  name: Amazon IAM Identity Center Iam Identity Center Instance API
  phrasing_intents:
  - id: CreateInstance
    intent: Create an IAM Identity Center instance
    question: How do I set up IAM Identity Center for a standalone account?
  - id: DeleteInstance
    intent: Delete an IAM Identity Center instance
    question: How do I remove IAM Identity Center from my account?
  - id: DescribeInstance
    intent: Describe an IAM Identity Center instance
    question: Is my IAM Identity Center instance active?
  - id: ListInstances
    intent: List IAM Identity Center instances
    question: Which IAM Identity Center instances exist in my account?
  - id: UpdateInstance
    intent: Update an IAM Identity Center instance
    question: How do I change the encryption configuration of my IAM Identity Center instance?
  phrasing_ops: 5
  slug: amazon-iam-identity-center-instance-api
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Operations API from Amazon IAM Identity Center — 11 operation(s) for iam identity center operations.
  name: Amazon IAM Identity Center Iam Identity Center Operations API
  phrasing_intents:
  - id: ProvisionPermissionSet
    intent: Provision a permission set to an account
    question: How do I grant a permission set to an AWS account through IAM Identity Center?
  - id: IsMemberInGroups
    intent: Check if a user is in several groups
    question: Is a given user a member of all the groups I list?
  - id: GetRoleCredentials
    intent: Get short-term credentials for a role
    question: How do I get temporary credentials for a role assigned to a user?
  - id: ListAccountRoles
    intent: List roles assigned to a user
    question: Which IAM roles has a user been assigned in a given account?
  - id: ListAccounts
    intent: List accounts assigned to a user
    question: Which AWS accounts has a user been assigned access to?
  - id: Logout
    intent: Sign out and clear SSO tokens
    question: How do I sign out of IAM Identity Center and clear cached tokens?
  - id: ListAccountAssignmentsForPrincipal
    intent: List accounts a principal can access
    question: Which AWS accounts does a given principal have access to?
  - id: DescribeApplicationProvider
    intent: Describe an application provider
    question: What details are stored for an application provider?
  phrasing_ops: 17
  slug: amazon-iam-identity-center-operations-api
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Region API from Amazon IAM Identity Center — 4 operation(s) for iam identity center region.
  name: Amazon IAM Identity Center Iam Identity Center Region API
  phrasing_intents:
  - id: AddRegion
    intent: Add a region to IAM Identity Center
    question: How do I replicate my IAM Identity Center instance into a new region?
  - id: DescribeRegion
    intent: Describe a region on IAM Identity Center
    question: What is the status of a region I added to IAM Identity Center?
  - id: ListRegions
    intent: List enabled regions on IAM Identity Center
    question: Which regions are enabled on my IAM Identity Center instance?
  - id: RemoveRegion
    intent: Remove a region from IAM Identity Center
    question: How do I remove an additional region from IAM Identity Center?
  phrasing_ops: 4
  slug: amazon-iam-identity-center-region-api
- baseURL: https://sso.amazonaws.com
  baseurl_source: declared
  description: The Iam Identity Center Trusted Token Issuer API from Amazon IAM Identity Center — 5 operation(s) for iam identity center trusted token issuer.
  name: Amazon IAM Identity Center Iam Identity Center Trusted Token Issuer API
  phrasing_intents:
  - id: CreateTrustedTokenIssuer
    intent: Create a trusted token issuer
    question: How do I connect an external identity provider as a trusted token issuer?
  - id: DeleteTrustedTokenIssuer
    intent: Delete a trusted token issuer
    question: What happens to users when I delete a trusted token issuer?
  - id: DescribeTrustedTokenIssuer
    intent: Describe a trusted token issuer
    question: What issuer URL and attribute mappings does a trusted token issuer use?
  - id: ListTrustedTokenIssuers
    intent: List trusted token issuers
    question: Which external identity providers are trusted in my instance?
  - id: UpdateTrustedTokenIssuer
    intent: Update a trusted token issuer
    question: Can I rename a trusted token issuer or change its attribute mappings?
  phrasing_ops: 5
  slug: amazon-iam-identity-center-trusted-token-issuer-api
artifact_total: 729
collections:
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-creategroup-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroupMembership API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-creategroupmembership-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateUser API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-createuser-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DeleteGroup API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-deletegroup-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DeleteGroupMembership API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-deletegroupmembership-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DeleteUser API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-deleteuser-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DescribeGroup API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-describegroup-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DescribeGroupMembership API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-describegroupmembership-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DescribeUser API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-describeuser-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.GetGroupId API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-getgroupid-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.GetGroupMembershipId API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-getgroupmembershipid-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.GetUserId API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-getuserid-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.IsMemberInGroups API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-ismemberingroups-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.ListGroupMemberships API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-listgroupmemberships-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.ListGroupMembershipsForMember API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-listgroupmembershipsformember-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.ListGroups API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-listgroups-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.ListUsers API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-listusers-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.UpdateGroup API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-updategroup-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.UpdateUser API'
  slug: postman-amazon-iam-identity-center-x-amz-target-awsidentitystore-updateuser-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.AttachCustomerManagedPolicyReferenceToPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-attachcustomermanagedpolicyreferencetopermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.AttachManagedPolicyToPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-attachmanagedpolicytopermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.CreateAccountAssignment API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-createaccountassignment-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.CreateInstanceAccessControlAttributeConfiguration API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-createinstanceaccesscontrolattributeconfiguration-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.CreatePermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-createpermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeleteAccountAssignment API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-deleteaccountassignment-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeleteInlinePolicyFromPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-deleteinlinepolicyfrompermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeleteInstanceAccessControlAttributeConfiguration API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-deleteinstanceaccesscontrolattributeconfiguration-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeletePermissionsBoundaryFromPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-deletepermissionsboundaryfrompermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeletePermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-deletepermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribeAccountAssignmentCreationStatus API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-describeaccountassignmentcreationstatus-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribeAccountAssignmentDeletionStatus API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-describeaccountassignmentdeletionstatus-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribeInstanceAccessControlAttributeConfiguration API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-describeinstanceaccesscontrolattributeconfiguration-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribePermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-describepermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribePermissionSetProvisioningStatus API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-describepermissionsetprovisioningstatus-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DetachCustomerManagedPolicyReferenceFromPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-detachcustomermanagedpolicyreferencefrompermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DetachManagedPolicyFromPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-detachmanagedpolicyfrompermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.GetInlinePolicyForPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-getinlinepolicyforpermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.GetPermissionsBoundaryForPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-getpermissionsboundaryforpermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListAccountAssignmentCreationStatus API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listaccountassignmentcreationstatus-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListAccountAssignmentDeletionStatus API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listaccountassignmentdeletionstatus-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListAccountAssignments API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listaccountassignments-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListAccountsForProvisionedPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listaccountsforprovisionedpermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListCustomerManagedPolicyReferencesInPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listcustomermanagedpolicyreferencesinpermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListInstances API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listinstances-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListManagedPoliciesInPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listmanagedpoliciesinpermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListPermissionSetProvisioningStatus API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listpermissionsetprovisioningstatus-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListPermissionSets API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listpermissionsets-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListPermissionSetsProvisionedToAccount API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listpermissionsetsprovisionedtoaccount-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListTagsForResource API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-listtagsforresource-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ProvisionPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-provisionpermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.PutInlinePolicyToPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-putinlinepolicytopermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.PutPermissionsBoundaryToPermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-putpermissionsboundarytopermissionset-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.TagResource API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-tagresource-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.UntagResource API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-untagresource-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.UpdateInstanceAccessControlAttributeConfiguration API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-updateinstanceaccesscontrolattributeconfiguration-api
- collection_type: postman
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.UpdatePermissionSet API'
  slug: postman-amazon-iam-identity-center-x-amz-target-swbexternalservice-updatepermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-creategroup-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroupMembership API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-creategroupmembership-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateUser API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-createuser-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DeleteGroup API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-deletegroup-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DeleteGroupMembership API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-deletegroupmembership-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DeleteUser API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-deleteuser-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DescribeGroup API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-describegroup-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DescribeGroupMembership API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-describegroupmembership-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.DescribeUser API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-describeuser-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.GetGroupId API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-getgroupid-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.GetGroupMembershipId API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-getgroupmembershipid-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.GetUserId API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-getuserid-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.IsMemberInGroups API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-ismemberingroups-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.ListGroupMemberships API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-listgroupmemberships-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.ListGroupMembershipsForMember API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-listgroupmembershipsformember-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.ListGroups API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-listgroups-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.ListUsers API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-listusers-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.UpdateGroup API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-updategroup-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.UpdateUser API'
  slug: open-amazon-iam-identity-center-x-amz-target-awsidentitystore-updateuser-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.AttachCustomerManagedPolicyReferenceToPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-attachcustomermanagedpolicyreferencetopermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.AttachManagedPolicyToPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-attachmanagedpolicytopermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.CreateAccountAssignment API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-createaccountassignment-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.CreateInstanceAccessControlAttributeConfiguration API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-createinstanceaccesscontrolattributeconfiguration-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.CreatePermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-createpermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeleteAccountAssignment API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-deleteaccountassignment-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeleteInlinePolicyFromPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-deleteinlinepolicyfrompermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeleteInstanceAccessControlAttributeConfiguration API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-deleteinstanceaccesscontrolattributeconfiguration-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeletePermissionsBoundaryFromPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-deletepermissionsboundaryfrompermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DeletePermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-deletepermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribeAccountAssignmentCreationStatus API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-describeaccountassignmentcreationstatus-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribeAccountAssignmentDeletionStatus API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-describeaccountassignmentdeletionstatus-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribeInstanceAccessControlAttributeConfiguration API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-describeinstanceaccesscontrolattributeconfiguration-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribePermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-describepermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DescribePermissionSetProvisioningStatus API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-describepermissionsetprovisioningstatus-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DetachCustomerManagedPolicyReferenceFromPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-detachcustomermanagedpolicyreferencefrompermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.DetachManagedPolicyFromPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-detachmanagedpolicyfrompermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.GetInlinePolicyForPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-getinlinepolicyforpermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.GetPermissionsBoundaryForPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-getpermissionsboundaryforpermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListAccountAssignmentCreationStatus API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listaccountassignmentcreationstatus-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListAccountAssignmentDeletionStatus API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listaccountassignmentdeletionstatus-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListAccountAssignments API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listaccountassignments-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListAccountsForProvisionedPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listaccountsforprovisionedpermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListCustomerManagedPolicyReferencesInPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listcustomermanagedpolicyreferencesinpermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListInstances API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listinstances-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListManagedPoliciesInPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listmanagedpoliciesinpermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListPermissionSetProvisioningStatus API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listpermissionsetprovisioningstatus-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListPermissionSets API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listpermissionsets-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListPermissionSetsProvisionedToAccount API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listpermissionsetsprovisionedtoaccount-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ListTagsForResource API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-listtagsforresource-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.ProvisionPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-provisionpermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.PutInlinePolicyToPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-putinlinepolicytopermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.PutPermissionsBoundaryToPermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-putpermissionsboundarytopermissionset-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.TagResource API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-tagresource-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.UntagResource API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-untagresource-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.UpdateInstanceAccessControlAttributeConfiguration API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-updateinstanceaccesscontrolattributeconfiguration-api
- collection_type: open
  name: 'AWS SSO Identity Store #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=AWSIdentityStore.CreateGroup #X Amz Target=SWBExternalService.UpdatePermissionSet API'
  slug: open-amazon-iam-identity-center-x-amz-target-swbexternalservice-updatepermissionset-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/rules/amazon-iam-identity-center-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iam-identity-center-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/rules/amazon-iam-identity-center-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iam-identity-center-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/rules/amazon-iam-identity-center-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iam-identity-center-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/vocabulary/amazon-iam-identity-center-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iam-identity-center-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/data-model/amazon-iam-identity-center-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-iam-identity-center-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-iam-identity-center/cli/amazon-iam-identity-center-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-iam-identity-center-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-iam-identity-center/changelog/amazon-iam-identity-center-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-iam-identity-center-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/conventions/amazon-iam-identity-center-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-iam-identity-center-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/conventions/amazon-iam-identity-center-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-iam-identity-center-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/lifecycle/amazon-iam-identity-center-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-iam-identity-center-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/errors/amazon-iam-identity-center-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-iam-identity-center-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/conformance/amazon-iam-identity-center-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-iam-identity-center-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-iam-identity-center/llms/amazon-iam-identity-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-iam-identity-center-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-iam-identity-center/well-known/amazon-iam-identity-center-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-iam-identity-center-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-iam-identity-center/well-known/amazon-iam-identity-center-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-iam-identity-center-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam-identity-center/hosts/amazon-iam-identity-center-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-iam-identity-center-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam-identity-center/vendors/amazon-iam-identity-center-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-iam-identity-center-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-iam-identity-center/packages/amazon-iam-identity-center-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-iam-identity-center-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-iam-identity-center/packages/amazon-iam-identity-center-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-iam-identity-center-packages.yml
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
- group: operate
  href: https://artifacts.apis.io/amazon-iam-identity-center/rate-limits/amazon-iam-identity-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-iam-identity-center-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-iam-identity-center/finops/amazon-iam-identity-center-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-iam-identity-center-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam-identity-center/capabilities/amazon-iam-identity-center-capability-edges.yml
  title: Amazon IAM Identity Center Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-iam-identity-center-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-iam-identity-center/overview
- group: agent
  href: https://artifacts.apis.io/amazon-iam-identity-center/agentic-access/amazon-iam-identity-center-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-iam-identity-center-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iam-identity-center/security/amazon-iam-identity-center-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-iam-identity-center-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iam-identity-center/security/amazon-iam-identity-center-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-iam-identity-center-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iam-identity-center/security/amazon-iam-identity-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-iam-identity-center-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iam-identity-center/authentication/amazon-iam-identity-center-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-iam-identity-center-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/iam/identity-center/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/iam/identity-center/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/singlesignon/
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
  url: https://aws.amazon.com/blogs/security/tag/aws-iam-identity-center/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/singlesignon/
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
  href: https://artifacts.apis.io/amazon-iam-identity-center/rules/amazon-iam-identity-center-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-iam-identity-center-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/vocabulary/amazon-iam-identity-center-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iam-identity-center-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-iam-identity-center/json-ld/amazon-iam-identity-center-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-iam-identity-center-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-iam-identity-center/terms/amazon-iam-identity-center-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-iam-identity-center-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam-identity-center/privacy/amazon-iam-identity-center-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-iam-identity-center-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam-identity-center/compliance/amazon-iam-identity-center-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-iam-identity-center-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam-identity-center/eligibility/amazon-iam-identity-center-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-iam-identity-center-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-iam-identity-center/ai-preferences/amazon-iam-identity-center-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-iam-identity-center-ai-preferences.yml
created: '2026-03-16'
description: AWS IAM Identity Center (successor to AWS Single Sign-On) is where you create, or connect, your workforce identities in AWS once and manage access centrally across your AWS organization. You can create user identities directly in IAM Identity Center, or bring them from Microsoft Active Directory, and then use IAM Identity Center to manage user access to AWS accounts and business applications with single sign-on.
examples:
- key_count: 8
  name: Identitystore Address Example
  slug: identitystore-address-example
- key_count: 0
  name: Identitystore Addresses Example
  slug: identitystore-addresses-example
- key_count: 2
  name: Identitystore Alternate Identifier Example
  slug: identitystore-alternate-identifier-example
- key_count: 2
  name: Identitystore Attribute Operation Example
  slug: identitystore-attribute-operation-example
- key_count: 0
  name: Identitystore Attribute Operations Example
  slug: identitystore-attribute-operations-example
- key_count: 0
  name: Identitystore Attribute Value Example
  slug: identitystore-attribute-value-example
- key_count: 3
  name: Identitystore Create Group Membership Request Example
  slug: identitystore-create-group-membership-request-example
- key_count: 2
  name: Identitystore Create Group Membership Response Example
  slug: identitystore-create-group-membership-response-example
- key_count: 3
  name: Identitystore Create Group Request Example
  slug: identitystore-create-group-request-example
- key_count: 2
  name: Identitystore Create Group Response Example
  slug: identitystore-create-group-response-example
- key_count: 14
  name: Identitystore Create User Request Example
  slug: identitystore-create-user-request-example
- key_count: 2
  name: Identitystore Create User Response Example
  slug: identitystore-create-user-response-example
- key_count: 2
  name: Identitystore Delete Group Membership Request Example
  slug: identitystore-delete-group-membership-request-example
- key_count: 0
  name: Identitystore Delete Group Membership Response Example
  slug: identitystore-delete-group-membership-response-example
- key_count: 2
  name: Identitystore Delete Group Request Example
  slug: identitystore-delete-group-request-example
- key_count: 0
  name: Identitystore Delete Group Response Example
  slug: identitystore-delete-group-response-example
- key_count: 2
  name: Identitystore Delete User Request Example
  slug: identitystore-delete-user-request-example
- key_count: 0
  name: Identitystore Delete User Response Example
  slug: identitystore-delete-user-response-example
- key_count: 2
  name: Identitystore Describe Group Membership Request Example
  slug: identitystore-describe-group-membership-request-example
- key_count: 4
  name: Identitystore Describe Group Membership Response Example
  slug: identitystore-describe-group-membership-response-example
- key_count: 2
  name: Identitystore Describe Group Request Example
  slug: identitystore-describe-group-request-example
- key_count: 5
  name: Identitystore Describe Group Response Example
  slug: identitystore-describe-group-response-example
- key_count: 2
  name: Identitystore Describe User Request Example
  slug: identitystore-describe-user-request-example
- key_count: 16
  name: Identitystore Describe User Response Example
  slug: identitystore-describe-user-response-example
- key_count: 3
  name: Identitystore Email Example
  slug: identitystore-email-example
- key_count: 0
  name: Identitystore Emails Example
  slug: identitystore-emails-example
- key_count: 2
  name: Identitystore External Id Example
  slug: identitystore-external-id-example
- key_count: 0
  name: Identitystore External Ids Example
  slug: identitystore-external-ids-example
- key_count: 2
  name: Identitystore Filter Example
  slug: identitystore-filter-example
- key_count: 0
  name: Identitystore Filters Example
  slug: identitystore-filters-example
- key_count: 2
  name: Identitystore Get Group Id Request Example
  slug: identitystore-get-group-id-request-example
- key_count: 2
  name: Identitystore Get Group Id Response Example
  slug: identitystore-get-group-id-response-example
- key_count: 3
  name: Identitystore Get Group Membership Id Request Example
  slug: identitystore-get-group-membership-id-request-example
- key_count: 2
  name: Identitystore Get Group Membership Id Response Example
  slug: identitystore-get-group-membership-id-response-example
- key_count: 2
  name: Identitystore Get User Id Request Example
  slug: identitystore-get-user-id-request-example
- key_count: 2
  name: Identitystore Get User Id Response Example
  slug: identitystore-get-user-id-response-example
- key_count: 5
  name: Identitystore Group Example
  slug: identitystore-group-example
- key_count: 0
  name: Identitystore Group Ids Example
  slug: identitystore-group-ids-example
- key_count: 4
  name: Identitystore Group Membership Example
  slug: identitystore-group-membership-example
- key_count: 3
  name: Identitystore Group Membership Existence Result Example
  slug: identitystore-group-membership-existence-result-example
- key_count: 0
  name: Identitystore Group Membership Existence Results Example
  slug: identitystore-group-membership-existence-results-example
- key_count: 0
  name: Identitystore Group Memberships Example
  slug: identitystore-group-memberships-example
- key_count: 0
  name: Identitystore Groups Example
  slug: identitystore-groups-example
- key_count: 3
  name: Identitystore Is Member In Groups Request Example
  slug: identitystore-is-member-in-groups-request-example
- key_count: 1
  name: Identitystore Is Member In Groups Response Example
  slug: identitystore-is-member-in-groups-response-example
- key_count: 4
  name: Identitystore List Group Memberships For Member Request Example
  slug: identitystore-list-group-memberships-for-member-request-example
- key_count: 2
  name: Identitystore List Group Memberships For Member Response Example
  slug: identitystore-list-group-memberships-for-member-response-example
- key_count: 4
  name: Identitystore List Group Memberships Request Example
  slug: identitystore-list-group-memberships-request-example
- key_count: 2
  name: Identitystore List Group Memberships Response Example
  slug: identitystore-list-group-memberships-response-example
- key_count: 4
  name: Identitystore List Groups Request Example
  slug: identitystore-list-groups-request-example
- key_count: 2
  name: Identitystore List Groups Response Example
  slug: identitystore-list-groups-response-example
- key_count: 4
  name: Identitystore List Users Request Example
  slug: identitystore-list-users-request-example
- key_count: 2
  name: Identitystore List Users Response Example
  slug: identitystore-list-users-response-example
- key_count: 1
  name: Identitystore Member Id Example
  slug: identitystore-member-id-example
- key_count: 6
  name: Identitystore Name Example
  slug: identitystore-name-example
- key_count: 3
  name: Identitystore Phone Number Example
  slug: identitystore-phone-number-example
- key_count: 0
  name: Identitystore Phone Numbers Example
  slug: identitystore-phone-numbers-example
- key_count: 2
  name: Identitystore Unique Attribute Example
  slug: identitystore-unique-attribute-example
- key_count: 3
  name: Identitystore Update Group Request Example
  slug: identitystore-update-group-request-example
- key_count: 0
  name: Identitystore Update Group Response Example
  slug: identitystore-update-group-response-example
- key_count: 3
  name: Identitystore Update User Request Example
  slug: identitystore-update-user-request-example
- key_count: 0
  name: Identitystore Update User Response Example
  slug: identitystore-update-user-response-example
- key_count: 16
  name: Identitystore User Example
  slug: identitystore-user-example
- key_count: 0
  name: Identitystore Users Example
  slug: identitystore-users-example
- key_count: 2
  name: Sso Admin Access Control Attribute Example
  slug: sso-admin-access-control-attribute-example
- key_count: 0
  name: Sso Admin Access Control Attribute List Example
  slug: sso-admin-access-control-attribute-list-example
- key_count: 1
  name: Sso Admin Access Control Attribute Value Example
  slug: sso-admin-access-control-attribute-value-example
- key_count: 0
  name: Sso Admin Access Control Attribute Value Source List Example
  slug: sso-admin-access-control-attribute-value-source-list-example
- key_count: 4
  name: Sso Admin Account Assignment Example
  slug: sso-admin-account-assignment-example
- key_count: 0
  name: Sso Admin Account Assignment List Example
  slug: sso-admin-account-assignment-list-example
- key_count: 9
  name: Sso Admin Account Assignment Operation Status Example
  slug: sso-admin-account-assignment-operation-status-example
- key_count: 0
  name: Sso Admin Account Assignment Operation Status List Example
  slug: sso-admin-account-assignment-operation-status-list-example
- key_count: 3
  name: Sso Admin Account Assignment Operation Status Metadata Example
  slug: sso-admin-account-assignment-operation-status-metadata-example
- key_count: 0
  name: Sso Admin Account List Example
  slug: sso-admin-account-list-example
- key_count: 3
  name: Sso Admin Attach Customer Managed Policy Reference To Permission Set Request Example
  slug: sso-admin-attach-customer-managed-policy-reference-to-permission-set-request-example
- key_count: 0
  name: Sso Admin Attach Customer Managed Policy Reference To Permission Set Response Example
  slug: sso-admin-attach-customer-managed-policy-reference-to-permission-set-response-example
- key_count: 3
  name: Sso Admin Attach Managed Policy To Permission Set Request Example
  slug: sso-admin-attach-managed-policy-to-permission-set-request-example
- key_count: 0
  name: Sso Admin Attach Managed Policy To Permission Set Response Example
  slug: sso-admin-attach-managed-policy-to-permission-set-response-example
- key_count: 2
  name: Sso Admin Attached Managed Policy Example
  slug: sso-admin-attached-managed-policy-example
- key_count: 0
  name: Sso Admin Attached Managed Policy List Example
  slug: sso-admin-attached-managed-policy-list-example
- key_count: 6
  name: Sso Admin Create Account Assignment Request Example
  slug: sso-admin-create-account-assignment-request-example
- key_count: 1
  name: Sso Admin Create Account Assignment Response Example
  slug: sso-admin-create-account-assignment-response-example
- key_count: 2
  name: Sso Admin Create Instance Access Control Attribute Configuration Request Example
  slug: sso-admin-create-instance-access-control-attribute-configuration-request-example
- key_count: 0
  name: Sso Admin Create Instance Access Control Attribute Configuration Response Example
  slug: sso-admin-create-instance-access-control-attribute-configuration-response-example
- key_count: 6
  name: Sso Admin Create Permission Set Request Example
  slug: sso-admin-create-permission-set-request-example
- key_count: 1
  name: Sso Admin Create Permission Set Response Example
  slug: sso-admin-create-permission-set-response-example
- key_count: 2
  name: Sso Admin Customer Managed Policy Reference Example
  slug: sso-admin-customer-managed-policy-reference-example
- key_count: 0
  name: Sso Admin Customer Managed Policy Reference List Example
  slug: sso-admin-customer-managed-policy-reference-list-example
- key_count: 6
  name: Sso Admin Delete Account Assignment Request Example
  slug: sso-admin-delete-account-assignment-request-example
- key_count: 1
  name: Sso Admin Delete Account Assignment Response Example
  slug: sso-admin-delete-account-assignment-response-example
- key_count: 2
  name: Sso Admin Delete Inline Policy From Permission Set Request Example
  slug: sso-admin-delete-inline-policy-from-permission-set-request-example
- key_count: 0
  name: Sso Admin Delete Inline Policy From Permission Set Response Example
  slug: sso-admin-delete-inline-policy-from-permission-set-response-example
- key_count: 1
  name: Sso Admin Delete Instance Access Control Attribute Configuration Request Example
  slug: sso-admin-delete-instance-access-control-attribute-configuration-request-example
- key_count: 0
  name: Sso Admin Delete Instance Access Control Attribute Configuration Response Example
  slug: sso-admin-delete-instance-access-control-attribute-configuration-response-example
- key_count: 2
  name: Sso Admin Delete Permission Set Request Example
  slug: sso-admin-delete-permission-set-request-example
- key_count: 0
  name: Sso Admin Delete Permission Set Response Example
  slug: sso-admin-delete-permission-set-response-example
- key_count: 2
  name: Sso Admin Delete Permissions Boundary From Permission Set Request Example
  slug: sso-admin-delete-permissions-boundary-from-permission-set-request-example
- key_count: 0
  name: Sso Admin Delete Permissions Boundary From Permission Set Response Example
  slug: sso-admin-delete-permissions-boundary-from-permission-set-response-example
- key_count: 2
  name: Sso Admin Describe Account Assignment Creation Status Request Example
  slug: sso-admin-describe-account-assignment-creation-status-request-example
- key_count: 1
  name: Sso Admin Describe Account Assignment Creation Status Response Example
  slug: sso-admin-describe-account-assignment-creation-status-response-example
- key_count: 2
  name: Sso Admin Describe Account Assignment Deletion Status Request Example
  slug: sso-admin-describe-account-assignment-deletion-status-request-example
- key_count: 1
  name: Sso Admin Describe Account Assignment Deletion Status Response Example
  slug: sso-admin-describe-account-assignment-deletion-status-response-example
- key_count: 1
  name: Sso Admin Describe Instance Access Control Attribute Configuration Request Example
  slug: sso-admin-describe-instance-access-control-attribute-configuration-request-example
- key_count: 3
  name: Sso Admin Describe Instance Access Control Attribute Configuration Response Example
  slug: sso-admin-describe-instance-access-control-attribute-configuration-response-example
- key_count: 2
  name: Sso Admin Describe Permission Set Provisioning Status Request Example
  slug: sso-admin-describe-permission-set-provisioning-status-request-example
- key_count: 1
  name: Sso Admin Describe Permission Set Provisioning Status Response Example
  slug: sso-admin-describe-permission-set-provisioning-status-response-example
- key_count: 2
  name: Sso Admin Describe Permission Set Request Example
  slug: sso-admin-describe-permission-set-request-example
- key_count: 1
  name: Sso Admin Describe Permission Set Response Example
  slug: sso-admin-describe-permission-set-response-example
- key_count: 3
  name: Sso Admin Detach Customer Managed Policy Reference From Permission Set Request Example
  slug: sso-admin-detach-customer-managed-policy-reference-from-permission-set-request-example
- key_count: 0
  name: Sso Admin Detach Customer Managed Policy Reference From Permission Set Response Example
  slug: sso-admin-detach-customer-managed-policy-reference-from-permission-set-response-example
- key_count: 3
  name: Sso Admin Detach Managed Policy From Permission Set Request Example
  slug: sso-admin-detach-managed-policy-from-permission-set-request-example
- key_count: 0
  name: Sso Admin Detach Managed Policy From Permission Set Response Example
  slug: sso-admin-detach-managed-policy-from-permission-set-response-example
- key_count: 2
  name: Sso Admin Get Inline Policy For Permission Set Request Example
  slug: sso-admin-get-inline-policy-for-permission-set-request-example
- key_count: 1
  name: Sso Admin Get Inline Policy For Permission Set Response Example
  slug: sso-admin-get-inline-policy-for-permission-set-response-example
- key_count: 2
  name: Sso Admin Get Permissions Boundary For Permission Set Request Example
  slug: sso-admin-get-permissions-boundary-for-permission-set-request-example
- key_count: 1
  name: Sso Admin Get Permissions Boundary For Permission Set Response Example
  slug: sso-admin-get-permissions-boundary-for-permission-set-response-example
- key_count: 1
  name: Sso Admin Instance Access Control Attribute Configuration Example
  slug: sso-admin-instance-access-control-attribute-configuration-example
- key_count: 0
  name: Sso Admin Instance List Example
  slug: sso-admin-instance-list-example
- key_count: 2
  name: Sso Admin Instance Metadata Example
  slug: sso-admin-instance-metadata-example
- key_count: 4
  name: Sso Admin List Account Assignment Creation Status Request Example
  slug: sso-admin-list-account-assignment-creation-status-request-example
- key_count: 2
  name: Sso Admin List Account Assignment Creation Status Response Example
  slug: sso-admin-list-account-assignment-creation-status-response-example
- key_count: 4
  name: Sso Admin List Account Assignment Deletion Status Request Example
  slug: sso-admin-list-account-assignment-deletion-status-request-example
- key_count: 2
  name: Sso Admin List Account Assignment Deletion Status Response Example
  slug: sso-admin-list-account-assignment-deletion-status-response-example
- key_count: 5
  name: Sso Admin List Account Assignments Request Example
  slug: sso-admin-list-account-assignments-request-example
- key_count: 2
  name: Sso Admin List Account Assignments Response Example
  slug: sso-admin-list-account-assignments-response-example
- key_count: 5
  name: Sso Admin List Accounts For Provisioned Permission Set Request Example
  slug: sso-admin-list-accounts-for-provisioned-permission-set-request-example
- key_count: 2
  name: Sso Admin List Accounts For Provisioned Permission Set Response Example
  slug: sso-admin-list-accounts-for-provisioned-permission-set-response-example
- key_count: 4
  name: Sso Admin List Customer Managed Policy References In Permission Set Request Example
  slug: sso-admin-list-customer-managed-policy-references-in-permission-set-request-example
- key_count: 2
  name: Sso Admin List Customer Managed Policy References In Permission Set Response Example
  slug: sso-admin-list-customer-managed-policy-references-in-permission-set-response-example
- key_count: 2
  name: Sso Admin List Instances Request Example
  slug: sso-admin-list-instances-request-example
- key_count: 2
  name: Sso Admin List Instances Response Example
  slug: sso-admin-list-instances-response-example
- key_count: 4
  name: Sso Admin List Managed Policies In Permission Set Request Example
  slug: sso-admin-list-managed-policies-in-permission-set-request-example
- key_count: 2
  name: Sso Admin List Managed Policies In Permission Set Response Example
  slug: sso-admin-list-managed-policies-in-permission-set-response-example
- key_count: 4
  name: Sso Admin List Permission Set Provisioning Status Request Example
  slug: sso-admin-list-permission-set-provisioning-status-request-example
- key_count: 2
  name: Sso Admin List Permission Set Provisioning Status Response Example
  slug: sso-admin-list-permission-set-provisioning-status-response-example
- key_count: 5
  name: Sso Admin List Permission Sets Provisioned To Account Request Example
  slug: sso-admin-list-permission-sets-provisioned-to-account-request-example
- key_count: 2
  name: Sso Admin List Permission Sets Provisioned To Account Response Example
  slug: sso-admin-list-permission-sets-provisioned-to-account-response-example
- key_count: 3
  name: Sso Admin List Permission Sets Request Example
  slug: sso-admin-list-permission-sets-request-example
- key_count: 2
  name: Sso Admin List Permission Sets Response Example
  slug: sso-admin-list-permission-sets-response-example
- key_count: 3
  name: Sso Admin List Tags For Resource Request Example
  slug: sso-admin-list-tags-for-resource-request-example
- key_count: 2
  name: Sso Admin List Tags For Resource Response Example
  slug: sso-admin-list-tags-for-resource-response-example
- key_count: 1
  name: Sso Admin Operation Status Filter Example
  slug: sso-admin-operation-status-filter-example
- key_count: 6
  name: Sso Admin Permission Set Example
  slug: sso-admin-permission-set-example
- key_count: 0
  name: Sso Admin Permission Set List Example
  slug: sso-admin-permission-set-list-example
- key_count: 6
  name: Sso Admin Permission Set Provisioning Status Example
  slug: sso-admin-permission-set-provisioning-status-example
- key_count: 0
  name: Sso Admin Permission Set Provisioning Status List Example
  slug: sso-admin-permission-set-provisioning-status-list-example
- key_count: 3
  name: Sso Admin Permission Set Provisioning Status Metadata Example
  slug: sso-admin-permission-set-provisioning-status-metadata-example
- key_count: 2
  name: Sso Admin Permissions Boundary Example
  slug: sso-admin-permissions-boundary-example
- key_count: 4
  name: Sso Admin Provision Permission Set Request Example
  slug: sso-admin-provision-permission-set-request-example
- key_count: 1
  name: Sso Admin Provision Permission Set Response Example
  slug: sso-admin-provision-permission-set-response-example
- key_count: 3
  name: Sso Admin Put Inline Policy To Permission Set Request Example
  slug: sso-admin-put-inline-policy-to-permission-set-request-example
- key_count: 0
  name: Sso Admin Put Inline Policy To Permission Set Response Example
  slug: sso-admin-put-inline-policy-to-permission-set-response-example
- key_count: 3
  name: Sso Admin Put Permissions Boundary To Permission Set Request Example
  slug: sso-admin-put-permissions-boundary-to-permission-set-request-example
- key_count: 0
  name: Sso Admin Put Permissions Boundary To Permission Set Response Example
  slug: sso-admin-put-permissions-boundary-to-permission-set-response-example
- key_count: 2
  name: Sso Admin Tag Example
  slug: sso-admin-tag-example
- key_count: 0
  name: Sso Admin Tag Key List Example
  slug: sso-admin-tag-key-list-example
- key_count: 0
  name: Sso Admin Tag List Example
  slug: sso-admin-tag-list-example
- key_count: 3
  name: Sso Admin Tag Resource Request Example
  slug: sso-admin-tag-resource-request-example
- key_count: 0
  name: Sso Admin Tag Resource Response Example
  slug: sso-admin-tag-resource-response-example
- key_count: 3
  name: Sso Admin Untag Resource Request Example
  slug: sso-admin-untag-resource-request-example
- key_count: 0
  name: Sso Admin Untag Resource Response Example
  slug: sso-admin-untag-resource-response-example
- key_count: 2
  name: Sso Admin Update Instance Access Control Attribute Configuration Request Example
  slug: sso-admin-update-instance-access-control-attribute-configuration-request-example
- key_count: 0
  name: Sso Admin Update Instance Access Control Attribute Configuration Response Example
  slug: sso-admin-update-instance-access-control-attribute-configuration-response-example
- key_count: 5
  name: Sso Admin Update Permission Set Request Example
  slug: sso-admin-update-permission-set-request-example
- key_count: 0
  name: Sso Admin Update Permission Set Response Example
  slug: sso-admin-update-permission-set-response-example
features:
- description: Create and manage workforce user identities directly or connect from an external identity provider.
  name: Workforce Identity Management
- description: Enable employees to sign in once and access all assigned AWS accounts and business applications.
  name: Single Sign-On
- description: Manage access to multiple AWS accounts from a single place using permission sets.
  name: Centralized Access Management
- description: Connect Microsoft Active Directory, Okta, Azure AD, and other SAML 2.0 identity providers.
  name: External Identity Provider Integration
- description: Define and reuse permission policies that can be assigned to users across multiple AWS accounts.
  name: Permission Set Management
- description: Automatically provision and de-provision users and groups using SCIM 2.0.
  name: Automated Provisioning
finops:
- has_sources: false
  method: generated
  name: Amazon IAM Identity Center Finops
  primary_unit: request
  service_category: API
  slug: amazon-iam-identity-center-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-iam-identity-center.png
integrations:
- description: Sync users and groups from Active Directory for SSO and access management.
  name: Microsoft Active Directory
- description: Connect Okta as an external identity provider using SAML 2.0 and SCIM.
  name: Okta
- description: Federate with Azure AD for identity synchronization and SSO.
  name: Azure Active Directory
- description: Manage access across all accounts in an AWS Organization from a single SSO configuration.
  name: AWS Organizations
json_schemas:
- name: AddRegionRequest
  property_count: 2
  slug: amazon-iam-identity-center-add-region-request
- name: CreateAccountAssignmentRequest
  property_count: 6
  slug: amazon-iam-identity-center-create-account-assignment-request
- name: CreateApplicationAssignmentRequest
  property_count: 3
  slug: amazon-iam-identity-center-create-application-assignment-request
- name: CreateApplicationRequest
  property_count: 8
  slug: amazon-iam-identity-center-create-application-request
- name: CreateApplicationResponse
  property_count: 3
  slug: amazon-iam-identity-center-create-application-response
- name: CreateInstanceRequest
  property_count: 3
  slug: amazon-iam-identity-center-create-instance-request
- name: CreateInstanceResponse
  property_count: 1
  slug: amazon-iam-identity-center-create-instance-response
- name: CreatePermissionSetRequest
  property_count: 6
  slug: amazon-iam-identity-center-create-permission-set-request
- name: CreateTokenRequest
  property_count: 9
  slug: amazon-iam-identity-center-create-token-request
- name: CreateTokenResponse
  property_count: 5
  slug: amazon-iam-identity-center-create-token-response
- name: CreateTokenWithIAMRequest
  property_count: 11
  slug: amazon-iam-identity-center-create-token-with-iamrequest
- name: CreateTokenWithIAMResponse
  property_count: 8
  slug: amazon-iam-identity-center-create-token-with-iamresponse
- name: CreateTrustedTokenIssuerRequest
  property_count: 6
  slug: amazon-iam-identity-center-create-trusted-token-issuer-request
- name: CreateUserRequest
  property_count: 19
  slug: amazon-iam-identity-center-create-user-request
- name: DeleteAccountAssignmentRequest
  property_count: 6
  slug: amazon-iam-identity-center-delete-account-assignment-request
- name: DeleteApplicationAccessScopeRequest
  property_count: 2
  slug: amazon-iam-identity-center-delete-application-access-scope-request
- name: DeleteApplicationAuthenticationMethodRequest
  property_count: 2
  slug: amazon-iam-identity-center-delete-application-authentication-method-request
- name: DeleteApplicationGrantRequest
  property_count: 2
  slug: amazon-iam-identity-center-delete-application-grant-request
- name: DescribeApplicationAssignmentRequest
  property_count: 3
  slug: amazon-iam-identity-center-describe-application-assignment-request
- name: DescribeApplicationAssignmentResponse
  property_count: 3
  slug: amazon-iam-identity-center-describe-application-assignment-response
- name: DescribeApplicationResponse
  property_count: 11
  slug: amazon-iam-identity-center-describe-application-response
- name: DescribeGroupResponse
  property_count: 11
  slug: amazon-iam-identity-center-describe-group-response
- name: DescribeIdentityStoreRequest
  property_count: 1
  slug: amazon-iam-identity-center-describe-identity-store-request
- name: DescribeIdentityStoreResponse
  property_count: 3
  slug: amazon-iam-identity-center-describe-identity-store-response
- name: DescribeInstanceResponse
  property_count: 12
  slug: amazon-iam-identity-center-describe-instance-response
- name: DescribeRegionRequest
  property_count: 2
  slug: amazon-iam-identity-center-describe-region-request
- name: DescribeRegionResponse
  property_count: 4
  slug: amazon-iam-identity-center-describe-region-response
- name: DescribeTrustedTokenIssuerRequest
  property_count: 1
  slug: amazon-iam-identity-center-describe-trusted-token-issuer-request
- name: DescribeTrustedTokenIssuerResponse
  property_count: 4
  slug: amazon-iam-identity-center-describe-trusted-token-issuer-response
- name: DescribeUserResponse
  property_count: 28
  slug: amazon-iam-identity-center-describe-user-response
- name: GetApplicationAccessScopeRequest
  property_count: 2
  slug: amazon-iam-identity-center-get-application-access-scope-request
- name: GetApplicationAccessScopeResponse
  property_count: 2
  slug: amazon-iam-identity-center-get-application-access-scope-response
- name: GetApplicationAuthenticationMethodRequest
  property_count: 2
  slug: amazon-iam-identity-center-get-application-authentication-method-request
- name: GetApplicationAuthenticationMethodResponse
  property_count: 1
  slug: amazon-iam-identity-center-get-application-authentication-method-response
- name: GetApplicationGrantRequest
  property_count: 2
  slug: amazon-iam-identity-center-get-application-grant-request
- name: GetApplicationGrantResponse
  property_count: 1
  slug: amazon-iam-identity-center-get-application-grant-response
- name: ListAccountAssignmentsForPrincipalRequest
  property_count: 6
  slug: amazon-iam-identity-center-list-account-assignments-for-principal-request
- name: ListAccountAssignmentsRequest
  property_count: 5
  slug: amazon-iam-identity-center-list-account-assignments-request
- name: ListAccountsForProvisionedPermissionSetRequest
  property_count: 5
  slug: amazon-iam-identity-center-list-accounts-for-provisioned-permission-set-request
- name: ListApplicationAccessScopesRequest
  property_count: 3
  slug: amazon-iam-identity-center-list-application-access-scopes-request
- name: ListApplicationAccessScopesResponse
  property_count: 2
  slug: amazon-iam-identity-center-list-application-access-scopes-response
- name: ListApplicationAssignmentsForPrincipalRequest
  property_count: 6
  slug: amazon-iam-identity-center-list-application-assignments-for-principal-request
- name: ListApplicationAssignmentsForPrincipalResponse
  property_count: 2
  slug: amazon-iam-identity-center-list-application-assignments-for-principal-response
- name: ListApplicationAssignmentsRequest
  property_count: 3
  slug: amazon-iam-identity-center-list-application-assignments-request
- name: ListApplicationAuthenticationMethodsRequest
  property_count: 2
  slug: amazon-iam-identity-center-list-application-authentication-methods-request
- name: ListApplicationAuthenticationMethodsResponse
  property_count: 2
  slug: amazon-iam-identity-center-list-application-authentication-methods-response
- name: ListApplicationGrantsRequest
  property_count: 2
  slug: amazon-iam-identity-center-list-application-grants-request
- name: ListApplicationGrantsResponse
  property_count: 2
  slug: amazon-iam-identity-center-list-application-grants-response
- name: ListApplicationsRequest
  property_count: 4
  slug: amazon-iam-identity-center-list-applications-request
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-iam-identity-center-list-applications-response
- name: ListIdentityStoresRequest
  property_count: 2
  slug: amazon-iam-identity-center-list-identity-stores-request
- name: ListIdentityStoresResponse
  property_count: 2
  slug: amazon-iam-identity-center-list-identity-stores-response
- name: ListInstancesRequest
  property_count: 3
  slug: amazon-iam-identity-center-list-instances-request
- name: ListInstancesResponse
  property_count: 2
  slug: amazon-iam-identity-center-list-instances-response
- name: ListPermissionSetsProvisionedToAccountRequest
  property_count: 5
  slug: amazon-iam-identity-center-list-permission-sets-provisioned-to-account-request
- name: ListRegionsRequest
  property_count: 3
  slug: amazon-iam-identity-center-list-regions-request
- name: ListRegionsResponse
  property_count: 2
  slug: amazon-iam-identity-center-list-regions-response
- name: ListTrustedTokenIssuersRequest
  property_count: 3
  slug: amazon-iam-identity-center-list-trusted-token-issuers-request
- name: ListTrustedTokenIssuersResponse
  property_count: 2
  slug: amazon-iam-identity-center-list-trusted-token-issuers-response
- name: ListUsersRequest
  property_count: 5
  slug: amazon-iam-identity-center-list-users-request
- name: PutApplicationAccessScopeRequest
  property_count: 3
  slug: amazon-iam-identity-center-put-application-access-scope-request
- name: PutApplicationAuthenticationMethodRequest
  property_count: 3
  slug: amazon-iam-identity-center-put-application-authentication-method-request
- name: PutApplicationGrantRequest
  property_count: 3
  slug: amazon-iam-identity-center-put-application-grant-request
- name: RegisterClientRequest
  property_count: 7
  slug: amazon-iam-identity-center-register-client-request
- name: RemoveRegionRequest
  property_count: 2
  slug: amazon-iam-identity-center-remove-region-request
- name: UpdateApplicationRequest
  property_count: 5
  slug: amazon-iam-identity-center-update-application-request
- name: UpdateGroupRequest
  property_count: 4
  slug: amazon-iam-identity-center-update-group-request
- name: UpdateIdentityStoreRequest
  property_count: 2
  slug: amazon-iam-identity-center-update-identity-store-request
- name: UpdateIdentityStoreResponse
  property_count: 2
  slug: amazon-iam-identity-center-update-identity-store-response
- name: UpdateInstanceRequest
  property_count: 4
  slug: amazon-iam-identity-center-update-instance-request
- name: UpdateTrustedTokenIssuerRequest
  property_count: 3
  slug: amazon-iam-identity-center-update-trusted-token-issuer-request
- name: UpdateUserRequest
  property_count: 4
  slug: amazon-iam-identity-center-update-user-request
- name: Address
  property_count: 8
  slug: identitystore-address
- name: Addresses
  property_count: 0
  slug: identitystore-addresses
- name: AlternateIdentifier
  property_count: 2
  slug: identitystore-alternate-identifier
- name: AttributeOperation
  property_count: 2
  slug: identitystore-attribute-operation
- name: AttributeOperations
  property_count: 0
  slug: identitystore-attribute-operations
- name: AttributeValue
  property_count: 0
  slug: identitystore-attribute-value
- name: CreateGroupMembershipRequest
  property_count: 3
  slug: identitystore-create-group-membership-request
- name: CreateGroupMembershipResponse
  property_count: 2
  slug: identitystore-create-group-membership-response
- name: CreateGroupRequest
  property_count: 3
  slug: identitystore-create-group-request
- name: CreateGroupResponse
  property_count: 2
  slug: identitystore-create-group-response
- name: CreateUserRequest
  property_count: 14
  slug: identitystore-create-user-request
- name: CreateUserResponse
  property_count: 2
  slug: identitystore-create-user-response
- name: DeleteGroupMembershipRequest
  property_count: 2
  slug: identitystore-delete-group-membership-request
- name: DeleteGroupMembershipResponse
  property_count: 0
  slug: identitystore-delete-group-membership-response
- name: DeleteGroupRequest
  property_count: 2
  slug: identitystore-delete-group-request
- name: DeleteGroupResponse
  property_count: 0
  slug: identitystore-delete-group-response
- name: DeleteUserRequest
  property_count: 2
  slug: identitystore-delete-user-request
- name: DeleteUserResponse
  property_count: 0
  slug: identitystore-delete-user-response
- name: DescribeGroupMembershipRequest
  property_count: 2
  slug: identitystore-describe-group-membership-request
- name: DescribeGroupMembershipResponse
  property_count: 4
  slug: identitystore-describe-group-membership-response
- name: DescribeGroupRequest
  property_count: 2
  slug: identitystore-describe-group-request
- name: DescribeGroupResponse
  property_count: 5
  slug: identitystore-describe-group-response
- name: DescribeUserRequest
  property_count: 2
  slug: identitystore-describe-user-request
- name: DescribeUserResponse
  property_count: 16
  slug: identitystore-describe-user-response
- name: Email
  property_count: 3
  slug: identitystore-email
- name: Emails
  property_count: 0
  slug: identitystore-emails
- name: ExternalId
  property_count: 2
  slug: identitystore-external-id
- name: ExternalIds
  property_count: 0
  slug: identitystore-external-ids
- name: Filter
  property_count: 2
  slug: identitystore-filter
- name: Filters
  property_count: 0
  slug: identitystore-filters
- name: GetGroupIdRequest
  property_count: 2
  slug: identitystore-get-group-id-request
- name: GetGroupIdResponse
  property_count: 2
  slug: identitystore-get-group-id-response
- name: GetGroupMembershipIdRequest
  property_count: 3
  slug: identitystore-get-group-membership-id-request
- name: GetGroupMembershipIdResponse
  property_count: 2
  slug: identitystore-get-group-membership-id-response
- name: GetUserIdRequest
  property_count: 2
  slug: identitystore-get-user-id-request
- name: GetUserIdResponse
  property_count: 2
  slug: identitystore-get-user-id-response
- name: GroupIds
  property_count: 0
  slug: identitystore-group-ids
- name: GroupMembershipExistenceResult
  property_count: 3
  slug: identitystore-group-membership-existence-result
- name: GroupMembershipExistenceResults
  property_count: 0
  slug: identitystore-group-membership-existence-results
- name: GroupMembership
  property_count: 4
  slug: identitystore-group-membership
- name: GroupMemberships
  property_count: 0
  slug: identitystore-group-memberships
- name: Group
  property_count: 5
  slug: identitystore-group
- name: Groups
  property_count: 0
  slug: identitystore-groups
- name: IsMemberInGroupsRequest
  property_count: 3
  slug: identitystore-is-member-in-groups-request
- name: IsMemberInGroupsResponse
  property_count: 1
  slug: identitystore-is-member-in-groups-response
- name: ListGroupMembershipsForMemberRequest
  property_count: 4
  slug: identitystore-list-group-memberships-for-member-request
- name: ListGroupMembershipsForMemberResponse
  property_count: 2
  slug: identitystore-list-group-memberships-for-member-response
- name: ListGroupMembershipsRequest
  property_count: 4
  slug: identitystore-list-group-memberships-request
- name: ListGroupMembershipsResponse
  property_count: 2
  slug: identitystore-list-group-memberships-response
- name: ListGroupsRequest
  property_count: 4
  slug: identitystore-list-groups-request
- name: ListGroupsResponse
  property_count: 2
  slug: identitystore-list-groups-response
- name: ListUsersRequest
  property_count: 4
  slug: identitystore-list-users-request
- name: ListUsersResponse
  property_count: 2
  slug: identitystore-list-users-response
- name: MemberId
  property_count: 1
  slug: identitystore-member-id
- name: Name
  property_count: 6
  slug: identitystore-name
- name: PhoneNumber
  property_count: 3
  slug: identitystore-phone-number
- name: PhoneNumbers
  property_count: 0
  slug: identitystore-phone-numbers
- name: UniqueAttribute
  property_count: 2
  slug: identitystore-unique-attribute
- name: UpdateGroupRequest
  property_count: 3
  slug: identitystore-update-group-request
- name: UpdateGroupResponse
  property_count: 0
  slug: identitystore-update-group-response
- name: UpdateUserRequest
  property_count: 3
  slug: identitystore-update-user-request
- name: UpdateUserResponse
  property_count: 0
  slug: identitystore-update-user-response
- name: User
  property_count: 16
  slug: identitystore-user
- name: Users
  property_count: 0
  slug: identitystore-users
- name: AccessControlAttributeList
  property_count: 0
  slug: sso-admin-access-control-attribute-list
- name: AccessControlAttribute
  property_count: 2
  slug: sso-admin-access-control-attribute
- name: AccessControlAttributeValue
  property_count: 1
  slug: sso-admin-access-control-attribute-value
- name: AccessControlAttributeValueSourceList
  property_count: 0
  slug: sso-admin-access-control-attribute-value-source-list
- name: AccountAssignmentList
  property_count: 0
  slug: sso-admin-account-assignment-list
- name: AccountAssignmentOperationStatusList
  property_count: 0
  slug: sso-admin-account-assignment-operation-status-list
- name: AccountAssignmentOperationStatusMetadata
  property_count: 3
  slug: sso-admin-account-assignment-operation-status-metadata
- name: AccountAssignmentOperationStatus
  property_count: 9
  slug: sso-admin-account-assignment-operation-status
- name: AccountAssignment
  property_count: 4
  slug: sso-admin-account-assignment
- name: AccountList
  property_count: 0
  slug: sso-admin-account-list
- name: AttachCustomerManagedPolicyReferenceToPermissionSetRequest
  property_count: 3
  slug: sso-admin-attach-customer-managed-policy-reference-to-permission-set-request
- name: AttachCustomerManagedPolicyReferenceToPermissionSetResponse
  property_count: 0
  slug: sso-admin-attach-customer-managed-policy-reference-to-permission-set-response
- name: AttachManagedPolicyToPermissionSetRequest
  property_count: 3
  slug: sso-admin-attach-managed-policy-to-permission-set-request
- name: AttachManagedPolicyToPermissionSetResponse
  property_count: 0
  slug: sso-admin-attach-managed-policy-to-permission-set-response
- name: AttachedManagedPolicyList
  property_count: 0
  slug: sso-admin-attached-managed-policy-list
- name: AttachedManagedPolicy
  property_count: 2
  slug: sso-admin-attached-managed-policy
- name: CreateAccountAssignmentRequest
  property_count: 6
  slug: sso-admin-create-account-assignment-request
- name: CreateAccountAssignmentResponse
  property_count: 1
  slug: sso-admin-create-account-assignment-response
- name: CreateInstanceAccessControlAttributeConfigurationRequest
  property_count: 2
  slug: sso-admin-create-instance-access-control-attribute-configuration-request
- name: CreateInstanceAccessControlAttributeConfigurationResponse
  property_count: 0
  slug: sso-admin-create-instance-access-control-attribute-configuration-response
- name: CreatePermissionSetRequest
  property_count: 6
  slug: sso-admin-create-permission-set-request
- name: CreatePermissionSetResponse
  property_count: 1
  slug: sso-admin-create-permission-set-response
- name: CustomerManagedPolicyReferenceList
  property_count: 0
  slug: sso-admin-customer-managed-policy-reference-list
- name: CustomerManagedPolicyReference
  property_count: 2
  slug: sso-admin-customer-managed-policy-reference
- name: DeleteAccountAssignmentRequest
  property_count: 6
  slug: sso-admin-delete-account-assignment-request
- name: DeleteAccountAssignmentResponse
  property_count: 1
  slug: sso-admin-delete-account-assignment-response
- name: DeleteInlinePolicyFromPermissionSetRequest
  property_count: 2
  slug: sso-admin-delete-inline-policy-from-permission-set-request
- name: DeleteInlinePolicyFromPermissionSetResponse
  property_count: 0
  slug: sso-admin-delete-inline-policy-from-permission-set-response
- name: DeleteInstanceAccessControlAttributeConfigurationRequest
  property_count: 1
  slug: sso-admin-delete-instance-access-control-attribute-configuration-request
- name: DeleteInstanceAccessControlAttributeConfigurationResponse
  property_count: 0
  slug: sso-admin-delete-instance-access-control-attribute-configuration-response
- name: DeletePermissionSetRequest
  property_count: 2
  slug: sso-admin-delete-permission-set-request
- name: DeletePermissionSetResponse
  property_count: 0
  slug: sso-admin-delete-permission-set-response
- name: DeletePermissionsBoundaryFromPermissionSetRequest
  property_count: 2
  slug: sso-admin-delete-permissions-boundary-from-permission-set-request
- name: DeletePermissionsBoundaryFromPermissionSetResponse
  property_count: 0
  slug: sso-admin-delete-permissions-boundary-from-permission-set-response
- name: DescribeAccountAssignmentCreationStatusRequest
  property_count: 2
  slug: sso-admin-describe-account-assignment-creation-status-request
- name: DescribeAccountAssignmentCreationStatusResponse
  property_count: 1
  slug: sso-admin-describe-account-assignment-creation-status-response
- name: DescribeAccountAssignmentDeletionStatusRequest
  property_count: 2
  slug: sso-admin-describe-account-assignment-deletion-status-request
- name: DescribeAccountAssignmentDeletionStatusResponse
  property_count: 1
  slug: sso-admin-describe-account-assignment-deletion-status-response
- name: DescribeInstanceAccessControlAttributeConfigurationRequest
  property_count: 1
  slug: sso-admin-describe-instance-access-control-attribute-configuration-request
- name: DescribeInstanceAccessControlAttributeConfigurationResponse
  property_count: 3
  slug: sso-admin-describe-instance-access-control-attribute-configuration-response
- name: DescribePermissionSetProvisioningStatusRequest
  property_count: 2
  slug: sso-admin-describe-permission-set-provisioning-status-request
- name: DescribePermissionSetProvisioningStatusResponse
  property_count: 1
  slug: sso-admin-describe-permission-set-provisioning-status-response
- name: DescribePermissionSetRequest
  property_count: 2
  slug: sso-admin-describe-permission-set-request
- name: DescribePermissionSetResponse
  property_count: 1
  slug: sso-admin-describe-permission-set-response
- name: DetachCustomerManagedPolicyReferenceFromPermissionSetRequest
  property_count: 3
  slug: sso-admin-detach-customer-managed-policy-reference-from-permission-set-request
- name: DetachCustomerManagedPolicyReferenceFromPermissionSetResponse
  property_count: 0
  slug: sso-admin-detach-customer-managed-policy-reference-from-permission-set-response
- name: DetachManagedPolicyFromPermissionSetRequest
  property_count: 3
  slug: sso-admin-detach-managed-policy-from-permission-set-request
- name: DetachManagedPolicyFromPermissionSetResponse
  property_count: 0
  slug: sso-admin-detach-managed-policy-from-permission-set-response
- name: GetInlinePolicyForPermissionSetRequest
  property_count: 2
  slug: sso-admin-get-inline-policy-for-permission-set-request
- name: GetInlinePolicyForPermissionSetResponse
  property_count: 1
  slug: sso-admin-get-inline-policy-for-permission-set-response
- name: GetPermissionsBoundaryForPermissionSetRequest
  property_count: 2
  slug: sso-admin-get-permissions-boundary-for-permission-set-request
- name: GetPermissionsBoundaryForPermissionSetResponse
  property_count: 1
  slug: sso-admin-get-permissions-boundary-for-permission-set-response
- name: InstanceAccessControlAttributeConfiguration
  property_count: 1
  slug: sso-admin-instance-access-control-attribute-configuration
- name: InstanceAccessControlAttributeConfigurationStatus
  property_count: 0
  slug: sso-admin-instance-access-control-attribute-configuration-status
- name: InstanceList
  property_count: 0
  slug: sso-admin-instance-list
- name: InstanceMetadata
  property_count: 2
  slug: sso-admin-instance-metadata
- name: ListAccountAssignmentCreationStatusRequest
  property_count: 4
  slug: sso-admin-list-account-assignment-creation-status-request
- name: ListAccountAssignmentCreationStatusResponse
  property_count: 2
  slug: sso-admin-list-account-assignment-creation-status-response
- name: ListAccountAssignmentDeletionStatusRequest
  property_count: 4
  slug: sso-admin-list-account-assignment-deletion-status-request
- name: ListAccountAssignmentDeletionStatusResponse
  property_count: 2
  slug: sso-admin-list-account-assignment-deletion-status-response
- name: ListAccountAssignmentsRequest
  property_count: 5
  slug: sso-admin-list-account-assignments-request
- name: ListAccountAssignmentsResponse
  property_count: 2
  slug: sso-admin-list-account-assignments-response
- name: ListAccountsForProvisionedPermissionSetRequest
  property_count: 5
  slug: sso-admin-list-accounts-for-provisioned-permission-set-request
- name: ListAccountsForProvisionedPermissionSetResponse
  property_count: 2
  slug: sso-admin-list-accounts-for-provisioned-permission-set-response
- name: ListCustomerManagedPolicyReferencesInPermissionSetRequest
  property_count: 4
  slug: sso-admin-list-customer-managed-policy-references-in-permission-set-request
- name: ListCustomerManagedPolicyReferencesInPermissionSetResponse
  property_count: 2
  slug: sso-admin-list-customer-managed-policy-references-in-permission-set-response
- name: ListInstancesRequest
  property_count: 2
  slug: sso-admin-list-instances-request
- name: ListInstancesResponse
  property_count: 2
  slug: sso-admin-list-instances-response
- name: ListManagedPoliciesInPermissionSetRequest
  property_count: 4
  slug: sso-admin-list-managed-policies-in-permission-set-request
- name: ListManagedPoliciesInPermissionSetResponse
  property_count: 2
  slug: sso-admin-list-managed-policies-in-permission-set-response
- name: ListPermissionSetProvisioningStatusRequest
  property_count: 4
  slug: sso-admin-list-permission-set-provisioning-status-request
- name: ListPermissionSetProvisioningStatusResponse
  property_count: 2
  slug: sso-admin-list-permission-set-provisioning-status-response
- name: ListPermissionSetsProvisionedToAccountRequest
  property_count: 5
  slug: sso-admin-list-permission-sets-provisioned-to-account-request
- name: ListPermissionSetsProvisionedToAccountResponse
  property_count: 2
  slug: sso-admin-list-permission-sets-provisioned-to-account-response
- name: ListPermissionSetsRequest
  property_count: 3
  slug: sso-admin-list-permission-sets-request
- name: ListPermissionSetsResponse
  property_count: 2
  slug: sso-admin-list-permission-sets-response
- name: ListTagsForResourceRequest
  property_count: 3
  slug: sso-admin-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 2
  slug: sso-admin-list-tags-for-resource-response
- name: OperationStatusFilter
  property_count: 1
  slug: sso-admin-operation-status-filter
- name: PermissionSetList
  property_count: 0
  slug: sso-admin-permission-set-list
- name: PermissionSetProvisioningStatusList
  property_count: 0
  slug: sso-admin-permission-set-provisioning-status-list
- name: PermissionSetProvisioningStatusMetadata
  property_count: 3
  slug: sso-admin-permission-set-provisioning-status-metadata
- name: PermissionSetProvisioningStatus
  property_count: 6
  slug: sso-admin-permission-set-provisioning-status
- name: PermissionSet
  property_count: 6
  slug: sso-admin-permission-set
- name: PermissionsBoundary
  property_count: 2
  slug: sso-admin-permissions-boundary
- name: PrincipalType
  property_count: 0
  slug: sso-admin-principal-type
- name: ProvisionPermissionSetRequest
  property_count: 4
  slug: sso-admin-provision-permission-set-request
- name: ProvisionPermissionSetResponse
  property_count: 1
  slug: sso-admin-provision-permission-set-response
- name: ProvisionTargetType
  property_count: 0
  slug: sso-admin-provision-target-type
- name: ProvisioningStatus
  property_count: 0
  slug: sso-admin-provisioning-status
- name: PutInlinePolicyToPermissionSetRequest
  property_count: 3
  slug: sso-admin-put-inline-policy-to-permission-set-request
- name: PutInlinePolicyToPermissionSetResponse
  property_count: 0
  slug: sso-admin-put-inline-policy-to-permission-set-response
- name: PutPermissionsBoundaryToPermissionSetRequest
  property_count: 3
  slug: sso-admin-put-permissions-boundary-to-permission-set-request
- name: PutPermissionsBoundaryToPermissionSetResponse
  property_count: 0
  slug: sso-admin-put-permissions-boundary-to-permission-set-response
- name: StatusValues
  property_count: 0
  slug: sso-admin-status-values
- name: TagKeyList
  property_count: 0
  slug: sso-admin-tag-key-list
- name: TagList
  property_count: 0
  slug: sso-admin-tag-list
- name: TagResourceRequest
  property_count: 3
  slug: sso-admin-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: sso-admin-tag-resource-response
- name: Tag
  property_count: 2
  slug: sso-admin-tag
- name: TargetType
  property_count: 0
  slug: sso-admin-target-type
- name: UntagResourceRequest
  property_count: 3
  slug: sso-admin-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: sso-admin-untag-resource-response
- name: UpdateInstanceAccessControlAttributeConfigurationRequest
  property_count: 2
  slug: sso-admin-update-instance-access-control-attribute-configuration-request
- name: UpdateInstanceAccessControlAttributeConfigurationResponse
  property_count: 0
  slug: sso-admin-update-instance-access-control-attribute-configuration-response
- name: UpdatePermissionSetRequest
  property_count: 5
  slug: sso-admin-update-permission-set-request
- name: UpdatePermissionSetResponse
  property_count: 0
  slug: sso-admin-update-permission-set-response
json_structures:
- name: Identitystore Address Structure
  property_count: 8
  slug: identitystore-address-structure
- name: Identitystore Addresses Structure
  property_count: 0
  slug: identitystore-addresses-structure
- name: Identitystore Alternate Identifier Structure
  property_count: 2
  slug: identitystore-alternate-identifier-structure
- name: Identitystore Attribute Operation Structure
  property_count: 2
  slug: identitystore-attribute-operation-structure
- name: Identitystore Attribute Operations Structure
  property_count: 0
  slug: identitystore-attribute-operations-structure
- name: Identitystore Attribute Value Structure
  property_count: 0
  slug: identitystore-attribute-value-structure
- name: Identitystore Create Group Membership Request Structure
  property_count: 3
  slug: identitystore-create-group-membership-request-structure
- name: Identitystore Create Group Membership Response Structure
  property_count: 2
  slug: identitystore-create-group-membership-response-structure
- name: Identitystore Create Group Request Structure
  property_count: 3
  slug: identitystore-create-group-request-structure
- name: Identitystore Create Group Response Structure
  property_count: 2
  slug: identitystore-create-group-response-structure
- name: Identitystore Create User Request Structure
  property_count: 14
  slug: identitystore-create-user-request-structure
- name: Identitystore Create User Response Structure
  property_count: 2
  slug: identitystore-create-user-response-structure
- name: Identitystore Delete Group Membership Request Structure
  property_count: 2
  slug: identitystore-delete-group-membership-request-structure
- name: Identitystore Delete Group Membership Response Structure
  property_count: 0
  slug: identitystore-delete-group-membership-response-structure
- name: Identitystore Delete Group Request Structure
  property_count: 2
  slug: identitystore-delete-group-request-structure
- name: Identitystore Delete Group Response Structure
  property_count: 0
  slug: identitystore-delete-group-response-structure
- name: Identitystore Delete User Request Structure
  property_count: 2
  slug: identitystore-delete-user-request-structure
- name: Identitystore Delete User Response Structure
  property_count: 0
  slug: identitystore-delete-user-response-structure
- name: Identitystore Describe Group Membership Request Structure
  property_count: 2
  slug: identitystore-describe-group-membership-request-structure
- name: Identitystore Describe Group Membership Response Structure
  property_count: 4
  slug: identitystore-describe-group-membership-response-structure
- name: Identitystore Describe Group Request Structure
  property_count: 2
  slug: identitystore-describe-group-request-structure
- name: Identitystore Describe Group Response Structure
  property_count: 5
  slug: identitystore-describe-group-response-structure
- name: Identitystore Describe User Request Structure
  property_count: 2
  slug: identitystore-describe-user-request-structure
- name: Identitystore Describe User Response Structure
  property_count: 16
  slug: identitystore-describe-user-response-structure
- name: Identitystore Email Structure
  property_count: 3
  slug: identitystore-email-structure
- name: Identitystore Emails Structure
  property_count: 0
  slug: identitystore-emails-structure
- name: Identitystore External Id Structure
  property_count: 2
  slug: identitystore-external-id-structure
- name: Identitystore External Ids Structure
  property_count: 0
  slug: identitystore-external-ids-structure
- name: Identitystore Filter Structure
  property_count: 2
  slug: identitystore-filter-structure
- name: Identitystore Filters Structure
  property_count: 0
  slug: identitystore-filters-structure
- name: Identitystore Get Group Id Request Structure
  property_count: 2
  slug: identitystore-get-group-id-request-structure
- name: Identitystore Get Group Id Response Structure
  property_count: 2
  slug: identitystore-get-group-id-response-structure
- name: Identitystore Get Group Membership Id Request Structure
  property_count: 3
  slug: identitystore-get-group-membership-id-request-structure
- name: Identitystore Get Group Membership Id Response Structure
  property_count: 2
  slug: identitystore-get-group-membership-id-response-structure
- name: Identitystore Get User Id Request Structure
  property_count: 2
  slug: identitystore-get-user-id-request-structure
- name: Identitystore Get User Id Response Structure
  property_count: 2
  slug: identitystore-get-user-id-response-structure
- name: Identitystore Group Ids Structure
  property_count: 0
  slug: identitystore-group-ids-structure
- name: Identitystore Group Membership Existence Result Structure
  property_count: 3
  slug: identitystore-group-membership-existence-result-structure
- name: Identitystore Group Membership Existence Results Structure
  property_count: 0
  slug: identitystore-group-membership-existence-results-structure
- name: Identitystore Group Membership Structure
  property_count: 4
  slug: identitystore-group-membership-structure
- name: Identitystore Group Memberships Structure
  property_count: 0
  slug: identitystore-group-memberships-structure
- name: Identitystore Group Structure
  property_count: 5
  slug: identitystore-group-structure
- name: Identitystore Groups Structure
  property_count: 0
  slug: identitystore-groups-structure
- name: Identitystore Is Member In Groups Request Structure
  property_count: 3
  slug: identitystore-is-member-in-groups-request-structure
- name: Identitystore Is Member In Groups Response Structure
  property_count: 1
  slug: identitystore-is-member-in-groups-response-structure
- name: Identitystore List Group Memberships For Member Request Structure
  property_count: 4
  slug: identitystore-list-group-memberships-for-member-request-structure
- name: Identitystore List Group Memberships For Member Response Structure
  property_count: 2
  slug: identitystore-list-group-memberships-for-member-response-structure
- name: Identitystore List Group Memberships Request Structure
  property_count: 4
  slug: identitystore-list-group-memberships-request-structure
- name: Identitystore List Group Memberships Response Structure
  property_count: 2
  slug: identitystore-list-group-memberships-response-structure
- name: Identitystore List Groups Request Structure
  property_count: 4
  slug: identitystore-list-groups-request-structure
- name: Identitystore List Groups Response Structure
  property_count: 2
  slug: identitystore-list-groups-response-structure
- name: Identitystore List Users Request Structure
  property_count: 4
  slug: identitystore-list-users-request-structure
- name: Identitystore List Users Response Structure
  property_count: 2
  slug: identitystore-list-users-response-structure
- name: Identitystore Member Id Structure
  property_count: 1
  slug: identitystore-member-id-structure
- name: Identitystore Name Structure
  property_count: 6
  slug: identitystore-name-structure
- name: Identitystore Phone Number Structure
  property_count: 3
  slug: identitystore-phone-number-structure
- name: Identitystore Phone Numbers Structure
  property_count: 0
  slug: identitystore-phone-numbers-structure
- name: Identitystore Unique Attribute Structure
  property_count: 2
  slug: identitystore-unique-attribute-structure
- name: Identitystore Update Group Request Structure
  property_count: 3
  slug: identitystore-update-group-request-structure
- name: Identitystore Update Group Response Structure
  property_count: 0
  slug: identitystore-update-group-response-structure
- name: Identitystore Update User Request Structure
  property_count: 3
  slug: identitystore-update-user-request-structure
- name: Identitystore Update User Response Structure
  property_count: 0
  slug: identitystore-update-user-response-structure
- name: Identitystore User Structure
  property_count: 16
  slug: identitystore-user-structure
- name: Identitystore Users Structure
  property_count: 0
  slug: identitystore-users-structure
- name: Sso Admin Access Control Attribute List Structure
  property_count: 0
  slug: sso-admin-access-control-attribute-list-structure
- name: Sso Admin Access Control Attribute Structure
  property_count: 2
  slug: sso-admin-access-control-attribute-structure
- name: Sso Admin Access Control Attribute Value Source List Structure
  property_count: 0
  slug: sso-admin-access-control-attribute-value-source-list-structure
- name: Sso Admin Access Control Attribute Value Structure
  property_count: 1
  slug: sso-admin-access-control-attribute-value-structure
- name: Sso Admin Account Assignment List Structure
  property_count: 0
  slug: sso-admin-account-assignment-list-structure
- name: Sso Admin Account Assignment Operation Status List Structure
  property_count: 0
  slug: sso-admin-account-assignment-operation-status-list-structure
- name: Sso Admin Account Assignment Operation Status Metadata Structure
  property_count: 3
  slug: sso-admin-account-assignment-operation-status-metadata-structure
- name: Sso Admin Account Assignment Operation Status Structure
  property_count: 9
  slug: sso-admin-account-assignment-operation-status-structure
- name: Sso Admin Account Assignment Structure
  property_count: 4
  slug: sso-admin-account-assignment-structure
- name: Sso Admin Account List Structure
  property_count: 0
  slug: sso-admin-account-list-structure
- name: Sso Admin Attach Customer Managed Policy Reference To Permission Set Request Structure
  property_count: 3
  slug: sso-admin-attach-customer-managed-policy-reference-to-permission-set-request-structure
- name: Sso Admin Attach Customer Managed Policy Reference To Permission Set Response Structure
  property_count: 0
  slug: sso-admin-attach-customer-managed-policy-reference-to-permission-set-response-structure
- name: Sso Admin Attach Managed Policy To Permission Set Request Structure
  property_count: 3
  slug: sso-admin-attach-managed-policy-to-permission-set-request-structure
- name: Sso Admin Attach Managed Policy To Permission Set Response Structure
  property_count: 0
  slug: sso-admin-attach-managed-policy-to-permission-set-response-structure
- name: Sso Admin Attached Managed Policy List Structure
  property_count: 0
  slug: sso-admin-attached-managed-policy-list-structure
- name: Sso Admin Attached Managed Policy Structure
  property_count: 2
  slug: sso-admin-attached-managed-policy-structure
- name: Sso Admin Create Account Assignment Request Structure
  property_count: 6
  slug: sso-admin-create-account-assignment-request-structure
- name: Sso Admin Create Account Assignment Response Structure
  property_count: 1
  slug: sso-admin-create-account-assignment-response-structure
- name: Sso Admin Create Instance Access Control Attribute Configuration Request Structure
  property_count: 2
  slug: sso-admin-create-instance-access-control-attribute-configuration-request-structure
- name: Sso Admin Create Instance Access Control Attribute Configuration Response Structure
  property_count: 0
  slug: sso-admin-create-instance-access-control-attribute-configuration-response-structure
- name: Sso Admin Create Permission Set Request Structure
  property_count: 6
  slug: sso-admin-create-permission-set-request-structure
- name: Sso Admin Create Permission Set Response Structure
  property_count: 1
  slug: sso-admin-create-permission-set-response-structure
- name: Sso Admin Customer Managed Policy Reference List Structure
  property_count: 0
  slug: sso-admin-customer-managed-policy-reference-list-structure
- name: Sso Admin Customer Managed Policy Reference Structure
  property_count: 2
  slug: sso-admin-customer-managed-policy-reference-structure
- name: Sso Admin Delete Account Assignment Request Structure
  property_count: 6
  slug: sso-admin-delete-account-assignment-request-structure
- name: Sso Admin Delete Account Assignment Response Structure
  property_count: 1
  slug: sso-admin-delete-account-assignment-response-structure
- name: Sso Admin Delete Inline Policy From Permission Set Request Structure
  property_count: 2
  slug: sso-admin-delete-inline-policy-from-permission-set-request-structure
- name: Sso Admin Delete Inline Policy From Permission Set Response Structure
  property_count: 0
  slug: sso-admin-delete-inline-policy-from-permission-set-response-structure
- name: Sso Admin Delete Instance Access Control Attribute Configuration Request Structure
  property_count: 1
  slug: sso-admin-delete-instance-access-control-attribute-configuration-request-structure
- name: Sso Admin Delete Instance Access Control Attribute Configuration Response Structure
  property_count: 0
  slug: sso-admin-delete-instance-access-control-attribute-configuration-response-structure
- name: Sso Admin Delete Permission Set Request Structure
  property_count: 2
  slug: sso-admin-delete-permission-set-request-structure
- name: Sso Admin Delete Permission Set Response Structure
  property_count: 0
  slug: sso-admin-delete-permission-set-response-structure
- name: Sso Admin Delete Permissions Boundary From Permission Set Request Structure
  property_count: 2
  slug: sso-admin-delete-permissions-boundary-from-permission-set-request-structure
- name: Sso Admin Delete Permissions Boundary From Permission Set Response Structure
  property_count: 0
  slug: sso-admin-delete-permissions-boundary-from-permission-set-response-structure
- name: Sso Admin Describe Account Assignment Creation Status Request Structure
  property_count: 2
  slug: sso-admin-describe-account-assignment-creation-status-request-structure
- name: Sso Admin Describe Account Assignment Creation Status Response Structure
  property_count: 1
  slug: sso-admin-describe-account-assignment-creation-status-response-structure
- name: Sso Admin Describe Account Assignment Deletion Status Request Structure
  property_count: 2
  slug: sso-admin-describe-account-assignment-deletion-status-request-structure
- name: Sso Admin Describe Account Assignment Deletion Status Response Structure
  property_count: 1
  slug: sso-admin-describe-account-assignment-deletion-status-response-structure
- name: Sso Admin Describe Instance Access Control Attribute Configuration Request Structure
  property_count: 1
  slug: sso-admin-describe-instance-access-control-attribute-configuration-request-structure
- name: Sso Admin Describe Instance Access Control Attribute Configuration Response Structure
  property_count: 3
  slug: sso-admin-describe-instance-access-control-attribute-configuration-response-structure
- name: Sso Admin Describe Permission Set Provisioning Status Request Structure
  property_count: 2
  slug: sso-admin-describe-permission-set-provisioning-status-request-structure
- name: Sso Admin Describe Permission Set Provisioning Status Response Structure
  property_count: 1
  slug: sso-admin-describe-permission-set-provisioning-status-response-structure
- name: Sso Admin Describe Permission Set Request Structure
  property_count: 2
  slug: sso-admin-describe-permission-set-request-structure
- name: Sso Admin Describe Permission Set Response Structure
  property_count: 1
  slug: sso-admin-describe-permission-set-response-structure
- name: Sso Admin Detach Customer Managed Policy Reference From Permission Set Request Structure
  property_count: 3
  slug: sso-admin-detach-customer-managed-policy-reference-from-permission-set-request-structure
- name: Sso Admin Detach Customer Managed Policy Reference From Permission Set Response Structure
  property_count: 0
  slug: sso-admin-detach-customer-managed-policy-reference-from-permission-set-response-structure
- name: Sso Admin Detach Managed Policy From Permission Set Request Structure
  property_count: 3
  slug: sso-admin-detach-managed-policy-from-permission-set-request-structure
- name: Sso Admin Detach Managed Policy From Permission Set Response Structure
  property_count: 0
  slug: sso-admin-detach-managed-policy-from-permission-set-response-structure
- name: Sso Admin Get Inline Policy For Permission Set Request Structure
  property_count: 2
  slug: sso-admin-get-inline-policy-for-permission-set-request-structure
- name: Sso Admin Get Inline Policy For Permission Set Response Structure
  property_count: 1
  slug: sso-admin-get-inline-policy-for-permission-set-response-structure
- name: Sso Admin Get Permissions Boundary For Permission Set Request Structure
  property_count: 2
  slug: sso-admin-get-permissions-boundary-for-permission-set-request-structure
- name: Sso Admin Get Permissions Boundary For Permission Set Response Structure
  property_count: 1
  slug: sso-admin-get-permissions-boundary-for-permission-set-response-structure
- name: Sso Admin Instance Access Control Attribute Configuration Status Structure
  property_count: 0
  slug: sso-admin-instance-access-control-attribute-configuration-status-structure
- name: Sso Admin Instance Access Control Attribute Configuration Structure
  property_count: 1
  slug: sso-admin-instance-access-control-attribute-configuration-structure
- name: Sso Admin Instance List Structure
  property_count: 0
  slug: sso-admin-instance-list-structure
- name: Sso Admin Instance Metadata Structure
  property_count: 2
  slug: sso-admin-instance-metadata-structure
- name: Sso Admin List Account Assignment Creation Status Request Structure
  property_count: 4
  slug: sso-admin-list-account-assignment-creation-status-request-structure
- name: Sso Admin List Account Assignment Creation Status Response Structure
  property_count: 2
  slug: sso-admin-list-account-assignment-creation-status-response-structure
- name: Sso Admin List Account Assignment Deletion Status Request Structure
  property_count: 4
  slug: sso-admin-list-account-assignment-deletion-status-request-structure
- name: Sso Admin List Account Assignment Deletion Status Response Structure
  property_count: 2
  slug: sso-admin-list-account-assignment-deletion-status-response-structure
- name: Sso Admin List Account Assignments Request Structure
  property_count: 5
  slug: sso-admin-list-account-assignments-request-structure
- name: Sso Admin List Account Assignments Response Structure
  property_count: 2
  slug: sso-admin-list-account-assignments-response-structure
- name: Sso Admin List Accounts For Provisioned Permission Set Request Structure
  property_count: 5
  slug: sso-admin-list-accounts-for-provisioned-permission-set-request-structure
- name: Sso Admin List Accounts For Provisioned Permission Set Response Structure
  property_count: 2
  slug: sso-admin-list-accounts-for-provisioned-permission-set-response-structure
- name: Sso Admin List Customer Managed Policy References In Permission Set Request Structure
  property_count: 4
  slug: sso-admin-list-customer-managed-policy-references-in-permission-set-request-structure
- name: Sso Admin List Customer Managed Policy References In Permission Set Response Structure
  property_count: 2
  slug: sso-admin-list-customer-managed-policy-references-in-permission-set-response-structure
- name: Sso Admin List Instances Request Structure
  property_count: 2
  slug: sso-admin-list-instances-request-structure
- name: Sso Admin List Instances Response Structure
  property_count: 2
  slug: sso-admin-list-instances-response-structure
- name: Sso Admin List Managed Policies In Permission Set Request Structure
  property_count: 4
  slug: sso-admin-list-managed-policies-in-permission-set-request-structure
- name: Sso Admin List Managed Policies In Permission Set Response Structure
  property_count: 2
  slug: sso-admin-list-managed-policies-in-permission-set-response-structure
- name: Sso Admin List Permission Set Provisioning Status Request Structure
  property_count: 4
  slug: sso-admin-list-permission-set-provisioning-status-request-structure
- name: Sso Admin List Permission Set Provisioning Status Response Structure
  property_count: 2
  slug: sso-admin-list-permission-set-provisioning-status-response-structure
- name: Sso Admin List Permission Sets Provisioned To Account Request Structure
  property_count: 5
  slug: sso-admin-list-permission-sets-provisioned-to-account-request-structure
- name: Sso Admin List Permission Sets Provisioned To Account Response Structure
  property_count: 2
  slug: sso-admin-list-permission-sets-provisioned-to-account-response-structure
- name: Sso Admin List Permission Sets Request Structure
  property_count: 3
  slug: sso-admin-list-permission-sets-request-structure
- name: Sso Admin List Permission Sets Response Structure
  property_count: 2
  slug: sso-admin-list-permission-sets-response-structure
- name: Sso Admin List Tags For Resource Request Structure
  property_count: 3
  slug: sso-admin-list-tags-for-resource-request-structure
- name: Sso Admin List Tags For Resource Response Structure
  property_count: 2
  slug: sso-admin-list-tags-for-resource-response-structure
- name: Sso Admin Operation Status Filter Structure
  property_count: 1
  slug: sso-admin-operation-status-filter-structure
- name: Sso Admin Permission Set List Structure
  property_count: 0
  slug: sso-admin-permission-set-list-structure
- name: Sso Admin Permission Set Provisioning Status List Structure
  property_count: 0
  slug: sso-admin-permission-set-provisioning-status-list-structure
- name: Sso Admin Permission Set Provisioning Status Metadata Structure
  property_count: 3
  slug: sso-admin-permission-set-provisioning-status-metadata-structure
- name: Sso Admin Permission Set Provisioning Status Structure
  property_count: 6
  slug: sso-admin-permission-set-provisioning-status-structure
- name: Sso Admin Permission Set Structure
  property_count: 6
  slug: sso-admin-permission-set-structure
- name: Sso Admin Permissions Boundary Structure
  property_count: 2
  slug: sso-admin-permissions-boundary-structure
- name: Sso Admin Principal Type Structure
  property_count: 0
  slug: sso-admin-principal-type-structure
- name: Sso Admin Provision Permission Set Request Structure
  property_count: 4
  slug: sso-admin-provision-permission-set-request-structure
- name: Sso Admin Provision Permission Set Response Structure
  property_count: 1
  slug: sso-admin-provision-permission-set-response-structure
- name: Sso Admin Provision Target Type Structure
  property_count: 0
  slug: sso-admin-provision-target-type-structure
- name: Sso Admin Provisioning Status Structure
  property_count: 0
  slug: sso-admin-provisioning-status-structure
- name: Sso Admin Put Inline Policy To Permission Set Request Structure
  property_count: 3
  slug: sso-admin-put-inline-policy-to-permission-set-request-structure
- name: Sso Admin Put Inline Policy To Permission Set Response Structure
  property_count: 0
  slug: sso-admin-put-inline-policy-to-permission-set-response-structure
- name: Sso Admin Put Permissions Boundary To Permission Set Request Structure
  property_count: 3
  slug: sso-admin-put-permissions-boundary-to-permission-set-request-structure
- name: Sso Admin Put Permissions Boundary To Permission Set Response Structure
  property_count: 0
  slug: sso-admin-put-permissions-boundary-to-permission-set-response-structure
- name: Sso Admin Status Values Structure
  property_count: 0
  slug: sso-admin-status-values-structure
- name: Sso Admin Tag Key List Structure
  property_count: 0
  slug: sso-admin-tag-key-list-structure
- name: Sso Admin Tag List Structure
  property_count: 0
  slug: sso-admin-tag-list-structure
- name: Sso Admin Tag Resource Request Structure
  property_count: 3
  slug: sso-admin-tag-resource-request-structure
- name: Sso Admin Tag Resource Response Structure
  property_count: 0
  slug: sso-admin-tag-resource-response-structure
- name: Sso Admin Tag Structure
  property_count: 2
  slug: sso-admin-tag-structure
- name: Sso Admin Target Type Structure
  property_count: 0
  slug: sso-admin-target-type-structure
- name: Sso Admin Untag Resource Request Structure
  property_count: 3
  slug: sso-admin-untag-resource-request-structure
- name: Sso Admin Untag Resource Response Structure
  property_count: 0
  slug: sso-admin-untag-resource-response-structure
- name: Sso Admin Update Instance Access Control Attribute Configuration Request Structure
  property_count: 2
  slug: sso-admin-update-instance-access-control-attribute-configuration-request-structure
- name: Sso Admin Update Instance Access Control Attribute Configuration Response Structure
  property_count: 0
  slug: sso-admin-update-instance-access-control-attribute-configuration-response-structure
- name: Sso Admin Update Permission Set Request Structure
  property_count: 5
  slug: sso-admin-update-permission-set-request-structure
- name: Sso Admin Update Permission Set Response Structure
  property_count: 0
  slug: sso-admin-update-permission-set-response-structure
jsonld:
- class_count: 130
  name: Amazon Iam Identity Center Context
  property_count: 96
  slug: amazon-iam-identity-center-context
layout: provider
modified: '2026-05-19'
name: Amazon IAM Identity Center
nav: Providers
network: true
overview: 'Amazon IAM Identity Center is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including AWS Single Sign On Admin API, AWS SSO Identity Store API, Iam Identity Center Application Access Scope API, and 9 more. Tagged areas include Access Control, Authentication, Amazon Web Services, Identity and Access Management, and SSO.


  The Amazon IAM Identity Center catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon IAM Identity Center''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 47 more developer resources.'
plans:
- name: Amazon IAM Identity Center Plans Pricing
  plan_count: 0
  slug: amazon-iam-identity-center-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 9
  name: Amazon IAM Identity Center Rate Limits
  slug: amazon-iam-identity-center-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon IAM Identity Center — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-iam-identity-center-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Amazon IAM Identity Center API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 6
  slug: amazon-iam-identity-center-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon IAM Identity Center API Rules
  rule_count: 22
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 12
  slug: amazon-iam-identity-center-spectral-rules
score:
  band: exemplar
  composite: 71.9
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
    base: 69.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.86
  coverage:
    artifact_dirs: 46
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 76.3
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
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
screenshot: https://apis.io/screenshots/amazon-iam-identity-center/amazon-iam-identity-center-2026-06-20T171703.png
security:
- kind: authentication
  name: Amazon IAM Identity Center Authentication
  slug: amazon-iam-identity-center-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon IAM Identity Center Domain Security
  slug: amazon-iam-identity-center-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon IAM Identity Center Vulnerability Disclosure
  slug: amazon-iam-identity-center-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon IAM Identity Center Trust Center
  slug: amazon-iam-identity-center-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-iam-identity-center
tags:
- Access Control
- Authentication
- Amazon Web Services
- Identity and Access Management
- SSO
use_cases:
- description: Enable employees to access all AWS accounts and business apps with a single set of credentials.
  name: Workforce SSO
- description: Manage access to dozens or hundreds of AWS accounts from a single control plane.
  name: Centralized AWS Account Access
- description: Grant temporary elevated access to AWS accounts without permanent permissions.
  name: Just-in-Time Access
- description: Centralize access logging and produce audit reports for security compliance reviews.
  name: Compliance and Audit
website: https://aws.amazon.com/iam/identity-center/
---
