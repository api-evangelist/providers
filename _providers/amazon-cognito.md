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
    pagination_ratio: paginated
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
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 124
  human_in_the_loop: 5
  name: Amazon Cognito Agentic Access
  operation_count: 155
  slug: amazon-cognito-agentic-access
  summary_line: 155 operations · 124 acting · 5 human-in-the-loop
api_count: 8
apis:
- baseURL: https://cognito-identity.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Amazon Cognito Identity API from Amazon Cognito — 23 operation(s) for amazon cognito identity.
  name: Amazon Cognito Amazon Cognito Identity API
  slug: amazon-cognito-amazon-cognito-identity-api
- baseURL: https://cognito-idp.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Amazon Cognito Identity Provider API from Amazon Cognito — 103 operation(s) for amazon cognito identity provider.
  name: Amazon Cognito Amazon Cognito Identity Provider API
  slug: amazon-cognito-amazon-cognito-identity-provider-api
- baseURL: https://cognito-idp.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cognito Managed Login Branding API from Amazon Cognito — 5 operation(s) for cognito managed login branding.
  name: Amazon Cognito Cognito Managed Login Branding API
  phrasing_intents:
  - id: CreateManagedLoginBranding
    intent: Create a managed login branding style
    question: How do I create a branded login page style for my app client?
  - id: DeleteManagedLoginBranding
    intent: Delete a managed login branding style
    question: How do I remove a branded login style so the login pages stop using it?
  - id: DescribeManagedLoginBranding
    intent: Get a managed login branding style
    question: What settings and assets are in a particular login style?
  - id: DescribeManagedLoginBrandingByClient
    intent: Get the login style assigned to an app client
    question: Which login style is my app client using?
  - id: UpdateManagedLoginBranding
    intent: Update a managed login branding style
    question: How do I change the logo or colors on a branded login style?
  phrasing_ops: 5
  slug: amazon-cognito-managed-login-branding-api
- baseURL: https://cognito-idp.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cognito Operations API from Amazon Cognito — 11 operation(s) for cognito operations.
  name: Amazon Cognito Cognito Operations API
  phrasing_intents:
  - id: AdminAddUserToGroup
    intent: Add a user to a group
    question: How do I put a user into a user pool group?
  - id: AdminConfirmSignUp
    intent: Confirm a user's sign-up
    question: How do I confirm a user's sign-up without a confirmation code?
  - id: AdminCreateUser
    intent: Create a user in a user pool
    question: How do I create a new user in a user pool?
  - id: AdminDeleteSoftwareToken
    intent: Delete a user's TOTP MFA factor
    question: How do I remove a user's time-based one-time password MFA factor?
  - id: AdminDeleteUser
    intent: Delete a user from a user pool
    question: How do I delete a user from a user pool?
  - id: AdminDeleteUserAttributes
    intent: Delete a user's attributes
    question: How do I remove a user's custom attributes?
  - id: AdminDisableProviderForUser
    intent: Block a user's external identity provider
    question: How do I stop a federated user from signing in with their external identity provider?
  - id: AdminDisableUser
    intent: Deactivate a user
    question: How do I deactivate a user so they can't sign in?
  phrasing_ops: 75
  slug: amazon-cognito-operations-api
- baseURL: https://cognito-idp.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cognito Term API from Amazon Cognito — 6 operation(s) for cognito term.
  name: Amazon Cognito Cognito Term API
  phrasing_intents:
  - id: CreateTerms
    intent: Create terms documents for an app client
    question: How do I add a terms of use document to my app client's sign-up page?
  - id: DeleteTerms
    intent: Delete a user pool terms document
    question: How do I remove an outdated terms-of-use document from my user pool?
  - id: DescribeTerms
    intent: Get one terms document
    question: What links are configured for a specific terms document?
  - id: DescribeTermsByClient
    intent: Get terms documents for an app client
    question: Which terms documents are attached to a given app client?
  - id: ListTerms
    intent: List all terms documents in a user pool
    question: What terms documents exist in my user pool?
  - id: UpdateTerms
    intent: Update an existing terms document
    question: How do I change the links on a terms document I already created?
  phrasing_ops: 6
  slug: amazon-cognito-term-api
- baseURL: https://cognito-idp.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cognito User Pool Client Secret API from Amazon Cognito — 3 operation(s) for cognito user pool client secret.
  name: Amazon Cognito Cognito User Pool Client Secret API
  phrasing_intents:
  - id: AddUserPoolClientSecret
    intent: Add a client secret to a confidential app client
    question: How do I rotate a confidential app client's secret without downtime?
  - id: DeleteUserPoolClientSecret
    intent: Delete a client secret from an app client
    question: Can I delete the last remaining secret on an app client?
  - id: ListUserPoolClientSecrets
    intent: List the client secrets of an app client
    question: Which client secrets exist for my confidential app client?
  phrasing_ops: 3
  slug: amazon-cognito-user-pool-client-secret-api
- baseURL: https://cognito-idp.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cognito User Pool Replica API from Amazon Cognito — 4 operation(s) for cognito user pool replica.
  name: Amazon Cognito Cognito User Pool Replica API
  phrasing_intents:
  - id: CreateUserPoolReplica
    intent: Create a replica of a user pool in another region
    question: How do I set up a secondary replica of my user pool for disaster recovery?
  - id: DeleteUserPoolReplica
    intent: Delete a secondary user pool replica
    question: How do I remove a user pool replica that is no longer needed?
  - id: ListUserPoolReplicas
    intent: List all replicas of a user pool
    question: Which regions host replicas of my user pool?
  - id: UpdateUserPoolReplica
    intent: Activate or deactivate a user pool replica
    question: How do I reactivate a deactivated user pool replica?
  phrasing_ops: 4
  slug: amazon-cognito-user-pool-replica-api
- baseURL: https://cognito-sync.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cognito Datasets API from Amazon Cognito — 2 operation(s) for cognito datasets.
  name: Amazon Cognito Cognito Datasets API
  phrasing_intents:
  - id: DeleteDataset
    intent: Delete a sync dataset
    question: Can I permanently delete a dataset so it can't be merged with others?
  - id: DescribeDataset
    intent: Get a sync dataset's metadata
    question: What is the sync count and last modified date of a dataset?
  - id: UpdateRecords
    intent: Sync records to a dataset
    question: How do I send new values to a dataset without losing other users' changes?
  - id: ListDatasets
    intent: List a user's sync datasets
    question: Which datasets does a user have in a pool?
  phrasing_ops: 4
  slug: amazon-cognito-datasets-api
artifact_total: 1699
collections:
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-addcustomattributes-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminAddUserToGroup API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminaddusertogroup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminConfirmSignUp API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminconfirmsignup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminCreateUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admincreateuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminDeleteUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admindeleteuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminDeleteUserAttributes API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admindeleteuserattributes-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminDisableProviderForUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admindisableproviderforuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminDisableUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admindisableuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminEnableUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminenableuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminForgetDevice API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminforgetdevice-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminGetDevice API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admingetdevice-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminGetUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admingetuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminInitiateAuth API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admininitiateauth-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminLinkProviderForUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminlinkproviderforuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminListDevices API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminlistdevices-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminListGroupsForUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminlistgroupsforuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminListUserAuthEvents API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminlistuserauthevents-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminRemoveUserFromGroup API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminremoveuserfromgroup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminResetUserPassword API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminresetuserpassword-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminRespondToAuthChallenge API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminrespondtoauthchallenge-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminSetUserMFAPreference API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminsetusermfapreference-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminSetUserPassword API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminsetuserpassword-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminSetUserSettings API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminsetusersettings-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminUpdateAuthEventFeedback API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminupdateautheventfeedback-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminUpdateDeviceStatus API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminupdatedevicestatus-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminUpdateUserAttributes API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminupdateuserattributes-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminUserGlobalSignOut API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminuserglobalsignout-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AssociateSoftwareToken API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-associatesoftwaretoken-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ChangePassword API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-changepassword-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ConfirmDevice API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-confirmdevice-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ConfirmForgotPassword API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-confirmforgotpassword-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ConfirmSignUp API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-confirmsignup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateGroup API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-creategroup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateIdentityProvider API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createidentityprovider-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateResourceServer API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createresourceserver-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateUserImportJob API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createuserimportjob-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateUserPool API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createuserpool-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateUserPoolClient API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createuserpoolclient-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateUserPoolDomain API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createuserpooldomain-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteGroup API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deletegroup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteIdentityProvider API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteidentityprovider-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteResourceServer API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteresourceserver-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUserAttributes API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuserattributes-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUserPool API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuserpool-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUserPoolClient API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuserpoolclient-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUserPoolDomain API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuserpooldomain-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeIdentityProvider API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeidentityprovider-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeResourceServer API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeresourceserver-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeRiskConfiguration API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeriskconfiguration-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeUserImportJob API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeuserimportjob-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeUserPool API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeuserpool-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeUserPoolClient API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeuserpoolclient-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeUserPoolDomain API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeuserpooldomain-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ForgetDevice API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-forgetdevice-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ForgotPassword API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-forgotpassword-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetCSVHeader API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getcsvheader-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetDevice API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getdevice-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetGroup API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getgroup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetIdentityProviderByIdentifier API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getidentityproviderbyidentifier-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetLogDeliveryConfiguration API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getlogdeliveryconfiguration-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetSigningCertificate API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getsigningcertificate-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetUICustomization API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getuicustomization-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetUser API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getuser-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetUserAttributeVerificationCode API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getuserattributeverificationcode-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetUserPoolMfaConfig API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getuserpoolmfaconfig-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GlobalSignOut API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-globalsignout-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.InitiateAuth API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-initiateauth-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListDevices API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listdevices-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListGroups API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listgroups-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListIdentityProviders API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listidentityproviders-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListResourceServers API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listresourceservers-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListTagsForResource API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listtagsforresource-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUserImportJobs API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listuserimportjobs-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUserPoolClients API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listuserpoolclients-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUserPools API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listuserpools-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUsers API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listusers-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUsersInGroup API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listusersingroup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ResendConfirmationCode API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-resendconfirmationcode-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.RespondToAuthChallenge API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-respondtoauthchallenge-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.RevokeToken API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-revoketoken-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetLogDeliveryConfiguration API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setlogdeliveryconfiguration-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetRiskConfiguration API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setriskconfiguration-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetUICustomization API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setuicustomization-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetUserMFAPreference API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setusermfapreference-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetUserPoolMfaConfig API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setuserpoolmfaconfig-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetUserSettings API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setusersettings-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SignUp API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-signup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.StartUserImportJob API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-startuserimportjob-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.StopUserImportJob API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-stopuserimportjob-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.TagResource API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-tagresource-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UntagResource API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-untagresource-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateAuthEventFeedback API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateautheventfeedback-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateDeviceStatus API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updatedevicestatus-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateGroup API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updategroup-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateIdentityProvider API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateidentityprovider-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateResourceServer API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateresourceserver-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateUserAttributes API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateuserattributes-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateUserPool API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateuserpool-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateUserPoolClient API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateuserpoolclient-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateUserPoolDomain API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateuserpooldomain-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.VerifySoftwareToken API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-verifysoftwaretoken-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.VerifyUserAttribute API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-verifyuserattribute-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.CreateIdentityPool API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-createidentitypool-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.DeleteIdentities API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-deleteidentities-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.DeleteIdentityPool API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-deleteidentitypool-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.DescribeIdentity API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-describeidentity-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.DescribeIdentityPool API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-describeidentitypool-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetCredentialsForIdentity API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-getcredentialsforidentity-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetId API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-getid-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetIdentityPoolRoles API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-getidentitypoolroles-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetOpenIdToken API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-getopenidtoken-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetOpenIdTokenForDeveloperIdentity API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-getopenidtokenfordeveloperidentity-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetPrincipalTagAttributeMap API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-getprincipaltagattributemap-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.ListIdentities API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-listidentities-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.ListIdentityPools API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-listidentitypools-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.ListTagsForResource API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-listtagsforresource-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.LookupDeveloperIdentity API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-lookupdeveloperidentity-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.MergeDeveloperIdentities API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-mergedeveloperidentities-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.SetIdentityPoolRoles API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-setidentitypoolroles-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.SetPrincipalTagAttributeMap API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-setprincipaltagattributemap-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.TagResource API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-tagresource-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.UnlinkDeveloperIdentity API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-unlinkdeveloperidentity-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.UnlinkIdentity API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-unlinkidentity-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.UntagResource API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-untagresource-api
- collection_type: postman
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.UpdateIdentityPool API'
  slug: postman-amazon-cognito-x-amz-target-awscognitoidentityservice-updateidentitypool-api
- collection_type: open
  name: Amazon Cognito Identity
  slug: open-amazon-cognito-identity-pools
- collection_type: open
  name: Amazon Cognito Identity Provider
  slug: open-amazon-cognito-user-pools
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-addcustomattributes-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminAddUserToGroup API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminaddusertogroup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminConfirmSignUp API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminconfirmsignup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminCreateUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admincreateuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminDeleteUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admindeleteuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminDeleteUserAttributes API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admindeleteuserattributes-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminDisableProviderForUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admindisableproviderforuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminDisableUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admindisableuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminEnableUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminenableuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminForgetDevice API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminforgetdevice-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminGetDevice API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admingetdevice-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminGetUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admingetuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminInitiateAuth API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-admininitiateauth-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminLinkProviderForUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminlinkproviderforuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminListDevices API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminlistdevices-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminListGroupsForUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminlistgroupsforuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminListUserAuthEvents API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminlistuserauthevents-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminRemoveUserFromGroup API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminremoveuserfromgroup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminResetUserPassword API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminresetuserpassword-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminRespondToAuthChallenge API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminrespondtoauthchallenge-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminSetUserMFAPreference API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminsetusermfapreference-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminSetUserPassword API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminsetuserpassword-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminSetUserSettings API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminsetusersettings-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminUpdateAuthEventFeedback API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminupdateautheventfeedback-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminUpdateDeviceStatus API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminupdatedevicestatus-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminUpdateUserAttributes API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminupdateuserattributes-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AdminUserGlobalSignOut API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-adminuserglobalsignout-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AssociateSoftwareToken API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-associatesoftwaretoken-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ChangePassword API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-changepassword-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ConfirmDevice API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-confirmdevice-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ConfirmForgotPassword API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-confirmforgotpassword-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ConfirmSignUp API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-confirmsignup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateGroup API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-creategroup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateIdentityProvider API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createidentityprovider-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateResourceServer API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createresourceserver-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateUserImportJob API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createuserimportjob-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateUserPool API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createuserpool-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateUserPoolClient API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createuserpoolclient-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.CreateUserPoolDomain API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-createuserpooldomain-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteGroup API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deletegroup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteIdentityProvider API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteidentityprovider-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteResourceServer API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteresourceserver-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUserAttributes API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuserattributes-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUserPool API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuserpool-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUserPoolClient API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuserpoolclient-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DeleteUserPoolDomain API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-deleteuserpooldomain-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeIdentityProvider API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeidentityprovider-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeResourceServer API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeresourceserver-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeRiskConfiguration API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeriskconfiguration-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeUserImportJob API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeuserimportjob-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeUserPool API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeuserpool-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeUserPoolClient API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeuserpoolclient-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.DescribeUserPoolDomain API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-describeuserpooldomain-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ForgetDevice API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-forgetdevice-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ForgotPassword API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-forgotpassword-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetCSVHeader API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getcsvheader-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetDevice API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getdevice-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetGroup API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getgroup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetIdentityProviderByIdentifier API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getidentityproviderbyidentifier-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetLogDeliveryConfiguration API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getlogdeliveryconfiguration-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetSigningCertificate API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getsigningcertificate-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetUICustomization API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getuicustomization-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetUser API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getuser-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetUserAttributeVerificationCode API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getuserattributeverificationcode-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GetUserPoolMfaConfig API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-getuserpoolmfaconfig-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.GlobalSignOut API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-globalsignout-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.InitiateAuth API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-initiateauth-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListDevices API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listdevices-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListGroups API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listgroups-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListIdentityProviders API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listidentityproviders-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListResourceServers API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listresourceservers-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListTagsForResource API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listtagsforresource-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUserImportJobs API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listuserimportjobs-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUserPoolClients API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listuserpoolclients-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUserPools API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listuserpools-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUsers API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listusers-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ListUsersInGroup API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-listusersingroup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.ResendConfirmationCode API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-resendconfirmationcode-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.RespondToAuthChallenge API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-respondtoauthchallenge-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.RevokeToken API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-revoketoken-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetLogDeliveryConfiguration API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setlogdeliveryconfiguration-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetRiskConfiguration API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setriskconfiguration-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetUICustomization API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setuicustomization-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetUserMFAPreference API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setusermfapreference-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetUserPoolMfaConfig API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setuserpoolmfaconfig-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SetUserSettings API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-setusersettings-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.SignUp API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-signup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.StartUserImportJob API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-startuserimportjob-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.StopUserImportJob API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-stopuserimportjob-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.TagResource API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-tagresource-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UntagResource API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-untagresource-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateAuthEventFeedback API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateautheventfeedback-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateDeviceStatus API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updatedevicestatus-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateGroup API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updategroup-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateIdentityProvider API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateidentityprovider-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateResourceServer API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateresourceserver-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateUserAttributes API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateuserattributes-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateUserPool API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateuserpool-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateUserPoolClient API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateuserpoolclient-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.UpdateUserPoolDomain API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-updateuserpooldomain-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.VerifySoftwareToken API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-verifysoftwaretoken-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.VerifyUserAttribute API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityproviderservice-verifyuserattribute-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.CreateIdentityPool API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-createidentitypool-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.DeleteIdentities API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-deleteidentities-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.DeleteIdentityPool API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-deleteidentitypool-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.DescribeIdentity API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-describeidentity-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.DescribeIdentityPool API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-describeidentitypool-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetCredentialsForIdentity API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-getcredentialsforidentity-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetId API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-getid-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetIdentityPoolRoles API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-getidentitypoolroles-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetOpenIdToken API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-getopenidtoken-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetOpenIdTokenForDeveloperIdentity API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-getopenidtokenfordeveloperidentity-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.GetPrincipalTagAttributeMap API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-getprincipaltagattributemap-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.ListIdentities API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-listidentities-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.ListIdentityPools API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-listidentitypools-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.ListTagsForResource API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-listtagsforresource-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.LookupDeveloperIdentity API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-lookupdeveloperidentity-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.MergeDeveloperIdentities API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-mergedeveloperidentities-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.SetIdentityPoolRoles API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-setidentitypoolroles-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.SetPrincipalTagAttributeMap API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-setprincipaltagattributemap-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.TagResource API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-tagresource-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.UnlinkDeveloperIdentity API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-unlinkdeveloperidentity-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.UnlinkIdentity API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-unlinkidentity-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.UntagResource API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-untagresource-api
- collection_type: open
  name: 'Amazon Cognito Identity #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityProviderService.AddCustomAttributes #X Amz Target=AWSCognitoIdentityService.UpdateIdentityPool API'
  slug: open-amazon-cognito-x-amz-target-awscognitoidentityservice-updateidentitypool-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-cognito/rules/amazon-cognito-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cognito-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cognito/rules/amazon-cognito-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cognito-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cognito/rules/amazon-cognito-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cognito-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cognito/json-ld/amazon-cognito-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-cognito-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-cognito/json-ld/amazon-cognito-cognito-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-cognito-cognito-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-cognito/vocabulary/amazon-cognito-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cognito-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-cognito/data-model/amazon-cognito-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-cognito-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-cognito/cli/amazon-cognito-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-cognito-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-cognito/lifecycle/amazon-cognito-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-cognito-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-cognito/errors/amazon-cognito-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-cognito-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-cognito/conformance/amazon-cognito-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-cognito-conformance.yml
- group: other
  href: https://artifacts.apis.io/amazon-cognito/overlays/amazon-cognito-amazon-cognito-identity-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-cognito-amazon-cognito-identity-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-cognito/llms/amazon-cognito-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-cognito-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-cognito/well-known/amazon-cognito-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-cognito-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-cognito/well-known/amazon-cognito-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-cognito-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-cognito/hosts/amazon-cognito-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-cognito-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-cognito/vendors/amazon-cognito-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-cognito-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-cognito/packages/amazon-cognito-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-cognito-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-cognito/packages/amazon-cognito-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-cognito-packages.yml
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
  href: https://artifacts.apis.io/amazon-cognito/rate-limits/amazon-cognito-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-cognito-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cognito/finops/amazon-cognito-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-cognito-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-cognito/vendor-facets/amazon-cognito-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/amazon-cognito-vendor-facets.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cognito/plans/amazon-cognito-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-cognito-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-cognito/capabilities/amazon-cognito-capability-edges.yml
  title: Amazon Cognito Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-cognito-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-cognito/overview
- group: agent
  href: https://artifacts.apis.io/amazon-cognito/agentic-access/amazon-cognito-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-cognito-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cognito/security/amazon-cognito-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-cognito-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cognito/security/amazon-cognito-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-cognito-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cognito/security/amazon-cognito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-cognito-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cognito/authentication/amazon-cognito-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-cognito-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cognito/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/cognito/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/cognito/pricing/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cognito/
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/security/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/cognito/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-cognito
- group: design
  href: https://artifacts.apis.io/amazon-cognito/rules/amazon-cognito-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-cognito-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cognito/vocabulary/amazon-cognito-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cognito-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-cognito/terms/amazon-cognito-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-cognito-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-cognito/privacy/amazon-cognito-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-cognito-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/amazon-cognito/ai-preferences/amazon-cognito-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-cognito-ai-preferences.yml
created: '2026-05-11'
description: Amazon Cognito is a fully managed AWS user identity and authentication service that adds sign-up, sign-in, and access control to web and mobile applications, scaling to millions of users. It provides User Pools for authentication (user directories, MFA, customizable auth flows) and Identity Pools for authorization (federated identities that dispense temporary AWS credentials), with support for OAuth 2.0, OpenID Connect, and SAML 2.0. The Cognito APIs are AWS regional service endpoints accessed over HTTPS using AWS Signature Version 4 (SigV4), typically via the AWS SDKs.
examples:
- key_count: 16
  name: Amazon Cognito User Pool Example
  slug: amazon-cognito-user-pool-example
- key_count: 3
  name: Identity Pools Cognito Identity Provider Example
  slug: identity-pools-cognito-identity-provider-example
- key_count: 9
  name: Identity Pools Create Identity Pool Input Example
  slug: identity-pools-create-identity-pool-input-example
- key_count: 4
  name: Identity Pools Credentials Example
  slug: identity-pools-credentials-example
- key_count: 1
  name: Identity Pools Delete Identities Input Example
  slug: identity-pools-delete-identities-input-example
- key_count: 1
  name: Identity Pools Delete Identities Response Example
  slug: identity-pools-delete-identities-response-example
- key_count: 1
  name: Identity Pools Delete Identity Pool Input Example
  slug: identity-pools-delete-identity-pool-input-example
- key_count: 1
  name: Identity Pools Describe Identity Input Example
  slug: identity-pools-describe-identity-input-example
- key_count: 1
  name: Identity Pools Describe Identity Pool Input Example
  slug: identity-pools-describe-identity-pool-input-example
- key_count: 3
  name: Identity Pools Get Credentials For Identity Input Example
  slug: identity-pools-get-credentials-for-identity-input-example
- key_count: 2
  name: Identity Pools Get Credentials For Identity Response Example
  slug: identity-pools-get-credentials-for-identity-response-example
- key_count: 3
  name: Identity Pools Get Id Input Example
  slug: identity-pools-get-id-input-example
- key_count: 1
  name: Identity Pools Get Id Response Example
  slug: identity-pools-get-id-response-example
- key_count: 1
  name: Identity Pools Get Identity Pool Roles Input Example
  slug: identity-pools-get-identity-pool-roles-input-example
- key_count: 3
  name: Identity Pools Get Identity Pool Roles Response Example
  slug: identity-pools-get-identity-pool-roles-response-example
- key_count: 5
  name: Identity Pools Get Open Id Token For Developer Identity Input Example
  slug: identity-pools-get-open-id-token-for-developer-identity-input-example
- key_count: 2
  name: Identity Pools Get Open Id Token For Developer Identity Response Example
  slug: identity-pools-get-open-id-token-for-developer-identity-response-example
- key_count: 2
  name: Identity Pools Get Open Id Token Input Example
  slug: identity-pools-get-open-id-token-input-example
- key_count: 2
  name: Identity Pools Get Open Id Token Response Example
  slug: identity-pools-get-open-id-token-response-example
- key_count: 2
  name: Identity Pools Get Principal Tag Attribute Map Input Example
  slug: identity-pools-get-principal-tag-attribute-map-input-example
- key_count: 4
  name: Identity Pools Get Principal Tag Attribute Map Response Example
  slug: identity-pools-get-principal-tag-attribute-map-response-example
- key_count: 4
  name: Identity Pools Identity Description Example
  slug: identity-pools-identity-description-example
- key_count: 10
  name: Identity Pools Identity Pool Example
  slug: identity-pools-identity-pool-example
- key_count: 2
  name: Identity Pools Identity Pool Short Description Example
  slug: identity-pools-identity-pool-short-description-example
- key_count: 0
  name: Identity Pools Identity Pool Tags Type Example
  slug: identity-pools-identity-pool-tags-type-example
- key_count: 0
  name: Identity Pools Identity Providers Example
  slug: identity-pools-identity-providers-example
- key_count: 4
  name: Identity Pools List Identities Input Example
  slug: identity-pools-list-identities-input-example
- key_count: 3
  name: Identity Pools List Identities Response Example
  slug: identity-pools-list-identities-response-example
- key_count: 2
  name: Identity Pools List Identity Pools Input Example
  slug: identity-pools-list-identity-pools-input-example
- key_count: 2
  name: Identity Pools List Identity Pools Response Example
  slug: identity-pools-list-identity-pools-response-example
- key_count: 1
  name: Identity Pools List Tags For Resource Input Example
  slug: identity-pools-list-tags-for-resource-input-example
- key_count: 1
  name: Identity Pools List Tags For Resource Response Example
  slug: identity-pools-list-tags-for-resource-response-example
- key_count: 0
  name: Identity Pools Logins Map Example
  slug: identity-pools-logins-map-example
- key_count: 5
  name: Identity Pools Lookup Developer Identity Input Example
  slug: identity-pools-lookup-developer-identity-input-example
- key_count: 3
  name: Identity Pools Lookup Developer Identity Response Example
  slug: identity-pools-lookup-developer-identity-response-example
- key_count: 4
  name: Identity Pools Mapping Rule Example
  slug: identity-pools-mapping-rule-example
- key_count: 4
  name: Identity Pools Merge Developer Identities Input Example
  slug: identity-pools-merge-developer-identities-input-example
- key_count: 1
  name: Identity Pools Merge Developer Identities Response Example
  slug: identity-pools-merge-developer-identities-response-example
- key_count: 0
  name: Identity Pools Principal Tags Example
  slug: identity-pools-principal-tags-example
- key_count: 3
  name: Identity Pools Role Mapping Example
  slug: identity-pools-role-mapping-example
- key_count: 0
  name: Identity Pools Role Mapping Map Example
  slug: identity-pools-role-mapping-map-example
- key_count: 0
  name: Identity Pools Roles Map Example
  slug: identity-pools-roles-map-example
- key_count: 1
  name: Identity Pools Rules Configuration Type Example
  slug: identity-pools-rules-configuration-type-example
- key_count: 3
  name: Identity Pools Set Identity Pool Roles Input Example
  slug: identity-pools-set-identity-pool-roles-input-example
- key_count: 4
  name: Identity Pools Set Principal Tag Attribute Map Input Example
  slug: identity-pools-set-principal-tag-attribute-map-input-example
- key_count: 4
  name: Identity Pools Set Principal Tag Attribute Map Response Example
  slug: identity-pools-set-principal-tag-attribute-map-response-example
- key_count: 2
  name: Identity Pools Tag Resource Input Example
  slug: identity-pools-tag-resource-input-example
- key_count: 0
  name: Identity Pools Tag Resource Response Example
  slug: identity-pools-tag-resource-response-example
- key_count: 4
  name: Identity Pools Unlink Developer Identity Input Example
  slug: identity-pools-unlink-developer-identity-input-example
- key_count: 3
  name: Identity Pools Unlink Identity Input Example
  slug: identity-pools-unlink-identity-input-example
- key_count: 2
  name: Identity Pools Unprocessed Identity Id Example
  slug: identity-pools-unprocessed-identity-id-example
- key_count: 2
  name: Identity Pools Untag Resource Input Example
  slug: identity-pools-untag-resource-input-example
- key_count: 0
  name: Identity Pools Untag Resource Response Example
  slug: identity-pools-untag-resource-response-example
- key_count: 1
  name: User Pools Account Recovery Setting Type Example
  slug: user-pools-account-recovery-setting-type-example
- key_count: 2
  name: User Pools Account Takeover Action Type Example
  slug: user-pools-account-takeover-action-type-example
- key_count: 3
  name: User Pools Account Takeover Actions Type Example
  slug: user-pools-account-takeover-actions-type-example
- key_count: 2
  name: User Pools Account Takeover Risk Configuration Type Example
  slug: user-pools-account-takeover-risk-configuration-type-example
- key_count: 2
  name: User Pools Add Custom Attributes Request Example
  slug: user-pools-add-custom-attributes-request-example
- key_count: 0
  name: User Pools Add Custom Attributes Response Example
  slug: user-pools-add-custom-attributes-response-example
- key_count: 3
  name: User Pools Admin Add User To Group Request Example
  slug: user-pools-admin-add-user-to-group-request-example
- key_count: 3
  name: User Pools Admin Confirm Sign Up Request Example
  slug: user-pools-admin-confirm-sign-up-request-example
- key_count: 0
  name: User Pools Admin Confirm Sign Up Response Example
  slug: user-pools-admin-confirm-sign-up-response-example
- key_count: 3
  name: User Pools Admin Create User Config Type Example
  slug: user-pools-admin-create-user-config-type-example
- key_count: 9
  name: User Pools Admin Create User Request Example
  slug: user-pools-admin-create-user-request-example
- key_count: 1
  name: User Pools Admin Create User Response Example
  slug: user-pools-admin-create-user-response-example
- key_count: 3
  name: User Pools Admin Delete User Attributes Request Example
  slug: user-pools-admin-delete-user-attributes-request-example
- key_count: 0
  name: User Pools Admin Delete User Attributes Response Example
  slug: user-pools-admin-delete-user-attributes-response-example
- key_count: 2
  name: User Pools Admin Delete User Request Example
  slug: user-pools-admin-delete-user-request-example
- key_count: 2
  name: User Pools Admin Disable Provider For User Request Example
  slug: user-pools-admin-disable-provider-for-user-request-example
- key_count: 0
  name: User Pools Admin Disable Provider For User Response Example
  slug: user-pools-admin-disable-provider-for-user-response-example
- key_count: 2
  name: User Pools Admin Disable User Request Example
  slug: user-pools-admin-disable-user-request-example
- key_count: 0
  name: User Pools Admin Disable User Response Example
  slug: user-pools-admin-disable-user-response-example
- key_count: 2
  name: User Pools Admin Enable User Request Example
  slug: user-pools-admin-enable-user-request-example
- key_count: 0
  name: User Pools Admin Enable User Response Example
  slug: user-pools-admin-enable-user-response-example
- key_count: 3
  name: User Pools Admin Forget Device Request Example
  slug: user-pools-admin-forget-device-request-example
- key_count: 3
  name: User Pools Admin Get Device Request Example
  slug: user-pools-admin-get-device-request-example
- key_count: 1
  name: User Pools Admin Get Device Response Example
  slug: user-pools-admin-get-device-response-example
- key_count: 2
  name: User Pools Admin Get User Request Example
  slug: user-pools-admin-get-user-request-example
- key_count: 9
  name: User Pools Admin Get User Response Example
  slug: user-pools-admin-get-user-response-example
- key_count: 7
  name: User Pools Admin Initiate Auth Request Example
  slug: user-pools-admin-initiate-auth-request-example
- key_count: 4
  name: User Pools Admin Initiate Auth Response Example
  slug: user-pools-admin-initiate-auth-response-example
- key_count: 3
  name: User Pools Admin Link Provider For User Request Example
  slug: user-pools-admin-link-provider-for-user-request-example
- key_count: 0
  name: User Pools Admin Link Provider For User Response Example
  slug: user-pools-admin-link-provider-for-user-response-example
- key_count: 4
  name: User Pools Admin List Devices Request Example
  slug: user-pools-admin-list-devices-request-example
- key_count: 2
  name: User Pools Admin List Devices Response Example
  slug: user-pools-admin-list-devices-response-example
- key_count: 4
  name: User Pools Admin List Groups For User Request Example
  slug: user-pools-admin-list-groups-for-user-request-example
- key_count: 2
  name: User Pools Admin List Groups For User Response Example
  slug: user-pools-admin-list-groups-for-user-response-example
- key_count: 4
  name: User Pools Admin List User Auth Events Request Example
  slug: user-pools-admin-list-user-auth-events-request-example
- key_count: 2
  name: User Pools Admin List User Auth Events Response Example
  slug: user-pools-admin-list-user-auth-events-response-example
- key_count: 3
  name: User Pools Admin Remove User From Group Request Example
  slug: user-pools-admin-remove-user-from-group-request-example
- key_count: 3
  name: User Pools Admin Reset User Password Request Example
  slug: user-pools-admin-reset-user-password-request-example
- key_count: 0
  name: User Pools Admin Reset User Password Response Example
  slug: user-pools-admin-reset-user-password-response-example
- key_count: 8
  name: User Pools Admin Respond To Auth Challenge Request Example
  slug: user-pools-admin-respond-to-auth-challenge-request-example
- key_count: 4
  name: User Pools Admin Respond To Auth Challenge Response Example
  slug: user-pools-admin-respond-to-auth-challenge-response-example
- key_count: 4
  name: User Pools Admin Set User Mfa Preference Request Example
  slug: user-pools-admin-set-user-mfa-preference-request-example
- key_count: 0
  name: User Pools Admin Set User Mfa Preference Response Example
  slug: user-pools-admin-set-user-mfa-preference-response-example
- key_count: 4
  name: User Pools Admin Set User Password Request Example
  slug: user-pools-admin-set-user-password-request-example
- key_count: 0
  name: User Pools Admin Set User Password Response Example
  slug: user-pools-admin-set-user-password-response-example
- key_count: 3
  name: User Pools Admin Set User Settings Request Example
  slug: user-pools-admin-set-user-settings-request-example
- key_count: 0
  name: User Pools Admin Set User Settings Response Example
  slug: user-pools-admin-set-user-settings-response-example
- key_count: 4
  name: User Pools Admin Update Auth Event Feedback Request Example
  slug: user-pools-admin-update-auth-event-feedback-request-example
- key_count: 0
  name: User Pools Admin Update Auth Event Feedback Response Example
  slug: user-pools-admin-update-auth-event-feedback-response-example
- key_count: 4
  name: User Pools Admin Update Device Status Request Example
  slug: user-pools-admin-update-device-status-request-example
- key_count: 0
  name: User Pools Admin Update Device Status Response Example
  slug: user-pools-admin-update-device-status-response-example
- key_count: 4
  name: User Pools Admin Update User Attributes Request Example
  slug: user-pools-admin-update-user-attributes-request-example
- key_count: 0
  name: User Pools Admin Update User Attributes Response Example
  slug: user-pools-admin-update-user-attributes-response-example
- key_count: 2
  name: User Pools Admin User Global Sign Out Request Example
  slug: user-pools-admin-user-global-sign-out-request-example
- key_count: 0
  name: User Pools Admin User Global Sign Out Response Example
  slug: user-pools-admin-user-global-sign-out-response-example
- key_count: 5
  name: User Pools Analytics Configuration Type Example
  slug: user-pools-analytics-configuration-type-example
- key_count: 1
  name: User Pools Analytics Metadata Type Example
  slug: user-pools-analytics-metadata-type-example
- key_count: 2
  name: User Pools Associate Software Token Request Example
  slug: user-pools-associate-software-token-request-example
- key_count: 2
  name: User Pools Associate Software Token Response Example
  slug: user-pools-associate-software-token-response-example
- key_count: 0
  name: User Pools Attribute Mapping Type Example
  slug: user-pools-attribute-mapping-type-example
- key_count: 2
  name: User Pools Attribute Type Example
  slug: user-pools-attribute-type-example
- key_count: 8
  name: User Pools Auth Event Type Example
  slug: user-pools-auth-event-type-example
- key_count: 0
  name: User Pools Auth Parameters Type Example
  slug: user-pools-auth-parameters-type-example
- key_count: 6
  name: User Pools Authentication Result Type Example
  slug: user-pools-authentication-result-type-example
- key_count: 0
  name: User Pools Challenge Parameters Type Example
  slug: user-pools-challenge-parameters-type-example
- key_count: 2
  name: User Pools Challenge Response Type Example
  slug: user-pools-challenge-response-type-example
- key_count: 0
  name: User Pools Challenge Responses Type Example
  slug: user-pools-challenge-responses-type-example
- key_count: 3
  name: User Pools Change Password Request Example
  slug: user-pools-change-password-request-example
- key_count: 0
  name: User Pools Change Password Response Example
  slug: user-pools-change-password-response-example
- key_count: 0
  name: User Pools Client Metadata Type Example
  slug: user-pools-client-metadata-type-example
- key_count: 1
  name: User Pools Cloud Watch Logs Configuration Type Example
  slug: user-pools-cloud-watch-logs-configuration-type-example
- key_count: 3
  name: User Pools Code Delivery Details Type Example
  slug: user-pools-code-delivery-details-type-example
- key_count: 1
  name: User Pools Compromised Credentials Actions Type Example
  slug: user-pools-compromised-credentials-actions-type-example
- key_count: 2
  name: User Pools Compromised Credentials Risk Configuration Type Example
  slug: user-pools-compromised-credentials-risk-configuration-type-example
- key_count: 4
  name: User Pools Confirm Device Request Example
  slug: user-pools-confirm-device-request-example
- key_count: 1
  name: User Pools Confirm Device Response Example
  slug: user-pools-confirm-device-response-example
- key_count: 8
  name: User Pools Confirm Forgot Password Request Example
  slug: user-pools-confirm-forgot-password-request-example
- key_count: 0
  name: User Pools Confirm Forgot Password Response Example
  slug: user-pools-confirm-forgot-password-response-example
- key_count: 8
  name: User Pools Confirm Sign Up Request Example
  slug: user-pools-confirm-sign-up-request-example
- key_count: 0
  name: User Pools Confirm Sign Up Response Example
  slug: user-pools-confirm-sign-up-response-example
- key_count: 5
  name: User Pools Context Data Type Example
  slug: user-pools-context-data-type-example
- key_count: 5
  name: User Pools Create Group Request Example
  slug: user-pools-create-group-request-example
- key_count: 1
  name: User Pools Create Group Response Example
  slug: user-pools-create-group-response-example
- key_count: 6
  name: User Pools Create Identity Provider Request Example
  slug: user-pools-create-identity-provider-request-example
- key_count: 1
  name: User Pools Create Identity Provider Response Example
  slug: user-pools-create-identity-provider-response-example
- key_count: 4
  name: User Pools Create Resource Server Request Example
  slug: user-pools-create-resource-server-request-example
- key_count: 1
  name: User Pools Create Resource Server Response Example
  slug: user-pools-create-resource-server-response-example
- key_count: 3
  name: User Pools Create User Import Job Request Example
  slug: user-pools-create-user-import-job-request-example
- key_count: 1
  name: User Pools Create User Import Job Response Example
  slug: user-pools-create-user-import-job-response-example
- key_count: 22
  name: User Pools Create User Pool Client Request Example
  slug: user-pools-create-user-pool-client-request-example
- key_count: 1
  name: User Pools Create User Pool Client Response Example
  slug: user-pools-create-user-pool-client-response-example
- key_count: 3
  name: User Pools Create User Pool Domain Request Example
  slug: user-pools-create-user-pool-domain-request-example
- key_count: 1
  name: User Pools Create User Pool Domain Response Example
  slug: user-pools-create-user-pool-domain-response-example
- key_count: 23
  name: User Pools Create User Pool Request Example
  slug: user-pools-create-user-pool-request-example
- key_count: 1
  name: User Pools Create User Pool Response Example
  slug: user-pools-create-user-pool-response-example
- key_count: 1
  name: User Pools Custom Domain Config Type Example
  slug: user-pools-custom-domain-config-type-example
- key_count: 2
  name: User Pools Custom Email Lambda Version Config Type Example
  slug: user-pools-custom-email-lambda-version-config-type-example
- key_count: 2
  name: User Pools Custom Sms Lambda Version Config Type Example
  slug: user-pools-custom-sms-lambda-version-config-type-example
- key_count: 2
  name: User Pools Delete Group Request Example
  slug: user-pools-delete-group-request-example
- key_count: 2
  name: User Pools Delete Identity Provider Request Example
  slug: user-pools-delete-identity-provider-request-example
- key_count: 2
  name: User Pools Delete Resource Server Request Example
  slug: user-pools-delete-resource-server-request-example
- key_count: 2
  name: User Pools Delete User Attributes Request Example
  slug: user-pools-delete-user-attributes-request-example
- key_count: 0
  name: User Pools Delete User Attributes Response Example
  slug: user-pools-delete-user-attributes-response-example
- key_count: 2
  name: User Pools Delete User Pool Client Request Example
  slug: user-pools-delete-user-pool-client-request-example
- key_count: 2
  name: User Pools Delete User Pool Domain Request Example
  slug: user-pools-delete-user-pool-domain-request-example
- key_count: 0
  name: User Pools Delete User Pool Domain Response Example
  slug: user-pools-delete-user-pool-domain-response-example
- key_count: 1
  name: User Pools Delete User Pool Request Example
  slug: user-pools-delete-user-pool-request-example
- key_count: 1
  name: User Pools Delete User Request Example
  slug: user-pools-delete-user-request-example
- key_count: 2
  name: User Pools Describe Identity Provider Request Example
  slug: user-pools-describe-identity-provider-request-example
- key_count: 1
  name: User Pools Describe Identity Provider Response Example
  slug: user-pools-describe-identity-provider-response-example
- key_count: 2
  name: User Pools Describe Resource Server Request Example
  slug: user-pools-describe-resource-server-request-example
- key_count: 1
  name: User Pools Describe Resource Server Response Example
  slug: user-pools-describe-resource-server-response-example
- key_count: 2
  name: User Pools Describe Risk Configuration Request Example
  slug: user-pools-describe-risk-configuration-request-example
- key_count: 1
  name: User Pools Describe Risk Configuration Response Example
  slug: user-pools-describe-risk-configuration-response-example
- key_count: 2
  name: User Pools Describe User Import Job Request Example
  slug: user-pools-describe-user-import-job-request-example
- key_count: 1
  name: User Pools Describe User Import Job Response Example
  slug: user-pools-describe-user-import-job-response-example
- key_count: 2
  name: User Pools Describe User Pool Client Request Example
  slug: user-pools-describe-user-pool-client-request-example
- key_count: 1
  name: User Pools Describe User Pool Client Response Example
  slug: user-pools-describe-user-pool-client-response-example
- key_count: 1
  name: User Pools Describe User Pool Domain Request Example
  slug: user-pools-describe-user-pool-domain-request-example
- key_count: 1
  name: User Pools Describe User Pool Domain Response Example
  slug: user-pools-describe-user-pool-domain-response-example
- key_count: 1
  name: User Pools Describe User Pool Request Example
  slug: user-pools-describe-user-pool-request-example
- key_count: 1
  name: User Pools Describe User Pool Response Example
  slug: user-pools-describe-user-pool-response-example
- key_count: 2
  name: User Pools Device Configuration Type Example
  slug: user-pools-device-configuration-type-example
- key_count: 2
  name: User Pools Device Secret Verifier Config Type Example
  slug: user-pools-device-secret-verifier-config-type-example
- key_count: 5
  name: User Pools Device Type Example
  slug: user-pools-device-type-example
- key_count: 8
  name: User Pools Domain Description Type Example
  slug: user-pools-domain-description-type-example
- key_count: 5
  name: User Pools Email Configuration Type Example
  slug: user-pools-email-configuration-type-example
- key_count: 5
  name: User Pools Event Context Data Type Example
  slug: user-pools-event-context-data-type-example
- key_count: 3
  name: User Pools Event Feedback Type Example
  slug: user-pools-event-feedback-type-example
- key_count: 3
  name: User Pools Event Risk Type Example
  slug: user-pools-event-risk-type-example
- key_count: 2
  name: User Pools Forget Device Request Example
  slug: user-pools-forget-device-request-example
- key_count: 6
  name: User Pools Forgot Password Request Example
  slug: user-pools-forgot-password-request-example
- key_count: 1
  name: User Pools Forgot Password Response Example
  slug: user-pools-forgot-password-response-example
- key_count: 1
  name: User Pools Get Csv Header Request Example
  slug: user-pools-get-csv-header-request-example
- key_count: 2
  name: User Pools Get Csv Header Response Example
  slug: user-pools-get-csv-header-response-example
- key_count: 2
  name: User Pools Get Device Request Example
  slug: user-pools-get-device-request-example
- key_count: 1
  name: User Pools Get Device Response Example
  slug: user-pools-get-device-response-example
- key_count: 2
  name: User Pools Get Group Request Example
  slug: user-pools-get-group-request-example
- key_count: 1
  name: User Pools Get Group Response Example
  slug: user-pools-get-group-response-example
- key_count: 2
  name: User Pools Get Identity Provider By Identifier Request Example
  slug: user-pools-get-identity-provider-by-identifier-request-example
- key_count: 1
  name: User Pools Get Identity Provider By Identifier Response Example
  slug: user-pools-get-identity-provider-by-identifier-response-example
- key_count: 1
  name: User Pools Get Log Delivery Configuration Request Example
  slug: user-pools-get-log-delivery-configuration-request-example
- key_count: 1
  name: User Pools Get Log Delivery Configuration Response Example
  slug: user-pools-get-log-delivery-configuration-response-example
- key_count: 1
  name: User Pools Get Signing Certificate Request Example
  slug: user-pools-get-signing-certificate-request-example
- key_count: 1
  name: User Pools Get Signing Certificate Response Example
  slug: user-pools-get-signing-certificate-response-example
- key_count: 2
  name: User Pools Get Ui Customization Request Example
  slug: user-pools-get-ui-customization-request-example
- key_count: 1
  name: User Pools Get Ui Customization Response Example
  slug: user-pools-get-ui-customization-response-example
- key_count: 3
  name: User Pools Get User Attribute Verification Code Request Example
  slug: user-pools-get-user-attribute-verification-code-request-example
- key_count: 1
  name: User Pools Get User Attribute Verification Code Response Example
  slug: user-pools-get-user-attribute-verification-code-response-example
- key_count: 1
  name: User Pools Get User Pool Mfa Config Request Example
  slug: user-pools-get-user-pool-mfa-config-request-example
- key_count: 3
  name: User Pools Get User Pool Mfa Config Response Example
  slug: user-pools-get-user-pool-mfa-config-response-example
- key_count: 1
  name: User Pools Get User Request Example
  slug: user-pools-get-user-request-example
- key_count: 5
  name: User Pools Get User Response Example
  slug: user-pools-get-user-response-example
- key_count: 1
  name: User Pools Global Sign Out Request Example
  slug: user-pools-global-sign-out-request-example
- key_count: 0
  name: User Pools Global Sign Out Response Example
  slug: user-pools-global-sign-out-response-example
- key_count: 7
  name: User Pools Group Type Example
  slug: user-pools-group-type-example
- key_count: 2
  name: User Pools Http Header Example
  slug: user-pools-http-header-example
- key_count: 8
  name: User Pools Identity Provider Type Example
  slug: user-pools-identity-provider-type-example
- key_count: 6
  name: User Pools Initiate Auth Request Example
  slug: user-pools-initiate-auth-request-example
- key_count: 4
  name: User Pools Initiate Auth Response Example
  slug: user-pools-initiate-auth-response-example
- key_count: 13
  name: User Pools Lambda Config Type Example
  slug: user-pools-lambda-config-type-example
- key_count: 3
  name: User Pools List Devices Request Example
  slug: user-pools-list-devices-request-example
- key_count: 2
  name: User Pools List Devices Response Example
  slug: user-pools-list-devices-response-example
- key_count: 3
  name: User Pools List Groups Request Example
  slug: user-pools-list-groups-request-example
- key_count: 2
  name: User Pools List Groups Response Example
  slug: user-pools-list-groups-response-example
- key_count: 3
  name: User Pools List Identity Providers Request Example
  slug: user-pools-list-identity-providers-request-example
- key_count: 2
  name: User Pools List Identity Providers Response Example
  slug: user-pools-list-identity-providers-response-example
- key_count: 3
  name: User Pools List Resource Servers Request Example
  slug: user-pools-list-resource-servers-request-example
- key_count: 2
  name: User Pools List Resource Servers Response Example
  slug: user-pools-list-resource-servers-response-example
- key_count: 1
  name: User Pools List Tags For Resource Request Example
  slug: user-pools-list-tags-for-resource-request-example
- key_count: 1
  name: User Pools List Tags For Resource Response Example
  slug: user-pools-list-tags-for-resource-response-example
- key_count: 3
  name: User Pools List User Import Jobs Request Example
  slug: user-pools-list-user-import-jobs-request-example
- key_count: 2
  name: User Pools List User Import Jobs Response Example
  slug: user-pools-list-user-import-jobs-response-example
- key_count: 3
  name: User Pools List User Pool Clients Request Example
  slug: user-pools-list-user-pool-clients-request-example
- key_count: 2
  name: User Pools List User Pool Clients Response Example
  slug: user-pools-list-user-pool-clients-response-example
- key_count: 2
  name: User Pools List User Pools Request Example
  slug: user-pools-list-user-pools-request-example
- key_count: 2
  name: User Pools List User Pools Response Example
  slug: user-pools-list-user-pools-response-example
- key_count: 4
  name: User Pools List Users In Group Request Example
  slug: user-pools-list-users-in-group-request-example
- key_count: 2
  name: User Pools List Users In Group Response Example
  slug: user-pools-list-users-in-group-response-example
- key_count: 5
  name: User Pools List Users Request Example
  slug: user-pools-list-users-request-example
- key_count: 2
  name: User Pools List Users Response Example
  slug: user-pools-list-users-response-example
- key_count: 3
  name: User Pools Log Configuration Type Example
  slug: user-pools-log-configuration-type-example
- key_count: 2
  name: User Pools Log Delivery Configuration Type Example
  slug: user-pools-log-delivery-configuration-type-example
- key_count: 3
  name: User Pools Message Template Type Example
  slug: user-pools-message-template-type-example
- key_count: 2
  name: User Pools Mfa Option Type Example
  slug: user-pools-mfa-option-type-example
- key_count: 2
  name: User Pools New Device Metadata Type Example
  slug: user-pools-new-device-metadata-type-example
- key_count: 6
  name: User Pools Notify Configuration Type Example
  slug: user-pools-notify-configuration-type-example
- key_count: 3
  name: User Pools Notify Email Type Example
  slug: user-pools-notify-email-type-example
- key_count: 2
  name: User Pools Number Attribute Constraints Type Example
  slug: user-pools-number-attribute-constraints-type-example
- key_count: 6
  name: User Pools Password Policy Type Example
  slug: user-pools-password-policy-type-example
- key_count: 4
  name: User Pools Provider Description Example
  slug: user-pools-provider-description-example
- key_count: 0
  name: User Pools Provider Details Type Example
  slug: user-pools-provider-details-type-example
- key_count: 3
  name: User Pools Provider User Identifier Type Example
  slug: user-pools-provider-user-identifier-type-example
- key_count: 2
  name: User Pools Recovery Option Type Example
  slug: user-pools-recovery-option-type-example
- key_count: 6
  name: User Pools Resend Confirmation Code Request Example
  slug: user-pools-resend-confirmation-code-request-example
- key_count: 1
  name: User Pools Resend Confirmation Code Response Example
  slug: user-pools-resend-confirmation-code-response-example
- key_count: 2
  name: User Pools Resource Server Scope Type Example
  slug: user-pools-resource-server-scope-type-example
- key_count: 4
  name: User Pools Resource Server Type Example
  slug: user-pools-resource-server-type-example
- key_count: 7
  name: User Pools Respond To Auth Challenge Request Example
  slug: user-pools-respond-to-auth-challenge-request-example
- key_count: 4
  name: User Pools Respond To Auth Challenge Response Example
  slug: user-pools-respond-to-auth-challenge-response-example
- key_count: 3
  name: User Pools Revoke Token Request Example
  slug: user-pools-revoke-token-request-example
- key_count: 0
  name: User Pools Revoke Token Response Example
  slug: user-pools-revoke-token-response-example
- key_count: 6
  name: User Pools Risk Configuration Type Example
  slug: user-pools-risk-configuration-type-example
- key_count: 7
  name: User Pools Schema Attribute Type Example
  slug: user-pools-schema-attribute-type-example
- key_count: 2
  name: User Pools Set Log Delivery Configuration Request Example
  slug: user-pools-set-log-delivery-configuration-request-example
- key_count: 1
  name: User Pools Set Log Delivery Configuration Response Example
  slug: user-pools-set-log-delivery-configuration-response-example
- key_count: 5
  name: User Pools Set Risk Configuration Request Example
  slug: user-pools-set-risk-configuration-request-example
- key_count: 1
  name: User Pools Set Risk Configuration Response Example
  slug: user-pools-set-risk-configuration-response-example
- key_count: 4
  name: User Pools Set Ui Customization Request Example
  slug: user-pools-set-ui-customization-request-example
- key_count: 1
  name: User Pools Set Ui Customization Response Example
  slug: user-pools-set-ui-customization-response-example
- key_count: 3
  name: User Pools Set User Mfa Preference Request Example
  slug: user-pools-set-user-mfa-preference-request-example
- key_count: 0
  name: User Pools Set User Mfa Preference Response Example
  slug: user-pools-set-user-mfa-preference-response-example
- key_count: 4
  name: User Pools Set User Pool Mfa Config Request Example
  slug: user-pools-set-user-pool-mfa-config-request-example
- key_count: 3
  name: User Pools Set User Pool Mfa Config Response Example
  slug: user-pools-set-user-pool-mfa-config-response-example
- key_count: 2
  name: User Pools Set User Settings Request Example
  slug: user-pools-set-user-settings-request-example
- key_count: 0
  name: User Pools Set User Settings Response Example
  slug: user-pools-set-user-settings-response-example
- key_count: 9
  name: User Pools Sign Up Request Example
  slug: user-pools-sign-up-request-example
- key_count: 3
  name: User Pools Sign Up Response Example
  slug: user-pools-sign-up-response-example
- key_count: 3
  name: User Pools Sms Configuration Type Example
  slug: user-pools-sms-configuration-type-example
- key_count: 2
  name: User Pools Sms Mfa Config Type Example
  slug: user-pools-sms-mfa-config-type-example
- key_count: 2
  name: User Pools Sms Mfa Settings Type Example
  slug: user-pools-sms-mfa-settings-type-example
- key_count: 1
  name: User Pools Software Token Mfa Config Type Example
  slug: user-pools-software-token-mfa-config-type-example
- key_count: 2
  name: User Pools Software Token Mfa Settings Type Example
  slug: user-pools-software-token-mfa-settings-type-example
- key_count: 2
  name: User Pools Start User Import Job Request Example
  slug: user-pools-start-user-import-job-request-example
- key_count: 1
  name: User Pools Start User Import Job Response Example
  slug: user-pools-start-user-import-job-response-example
- key_count: 2
  name: User Pools Stop User Import Job Request Example
  slug: user-pools-stop-user-import-job-request-example
- key_count: 1
  name: User Pools Stop User Import Job Response Example
  slug: user-pools-stop-user-import-job-response-example
- key_count: 2
  name: User Pools String Attribute Constraints Type Example
  slug: user-pools-string-attribute-constraints-type-example
- key_count: 2
  name: User Pools Tag Resource Request Example
  slug: user-pools-tag-resource-request-example
- key_count: 0
  name: User Pools Tag Resource Response Example
  slug: user-pools-tag-resource-response-example
- key_count: 3
  name: User Pools Token Validity Units Type Example
  slug: user-pools-token-validity-units-type-example
- key_count: 7
  name: User Pools Ui Customization Type Example
  slug: user-pools-ui-customization-type-example
- key_count: 2
  name: User Pools Untag Resource Request Example
  slug: user-pools-untag-resource-request-example
- key_count: 0
  name: User Pools Untag Resource Response Example
  slug: user-pools-untag-resource-response-example
- key_count: 5
  name: User Pools Update Auth Event Feedback Request Example
  slug: user-pools-update-auth-event-feedback-request-example
- key_count: 0
  name: User Pools Update Auth Event Feedback Response Example
  slug: user-pools-update-auth-event-feedback-response-example
- key_count: 3
  name: User Pools Update Device Status Request Example
  slug: user-pools-update-device-status-request-example
- key_count: 0
  name: User Pools Update Device Status Response Example
  slug: user-pools-update-device-status-response-example
- key_count: 5
  name: User Pools Update Group Request Example
  slug: user-pools-update-group-request-example
- key_count: 1
  name: User Pools Update Group Response Example
  slug: user-pools-update-group-response-example
- key_count: 5
  name: User Pools Update Identity Provider Request Example
  slug: user-pools-update-identity-provider-request-example
- key_count: 1
  name: User Pools Update Identity Provider Response Example
  slug: user-pools-update-identity-provider-response-example
- key_count: 4
  name: User Pools Update Resource Server Request Example
  slug: user-pools-update-resource-server-request-example
- key_count: 1
  name: User Pools Update Resource Server Response Example
  slug: user-pools-update-resource-server-response-example
- key_count: 3
  name: User Pools Update User Attributes Request Example
  slug: user-pools-update-user-attributes-request-example
- key_count: 1
  name: User Pools Update User Attributes Response Example
  slug: user-pools-update-user-attributes-response-example
- key_count: 22
  name: User Pools Update User Pool Client Request Example
  slug: user-pools-update-user-pool-client-request-example
- key_count: 1
  name: User Pools Update User Pool Client Response Example
  slug: user-pools-update-user-pool-client-response-example
- key_count: 3
  name: User Pools Update User Pool Domain Request Example
  slug: user-pools-update-user-pool-domain-request-example
- key_count: 1
  name: User Pools Update User Pool Domain Response Example
  slug: user-pools-update-user-pool-domain-response-example
- key_count: 19
  name: User Pools Update User Pool Request Example
  slug: user-pools-update-user-pool-request-example
- key_count: 0
  name: User Pools Update User Pool Response Example
  slug: user-pools-update-user-pool-response-example
- key_count: 1
  name: User Pools User Attribute Update Settings Type Example
  slug: user-pools-user-attribute-update-settings-type-example
- key_count: 2
  name: User Pools User Context Data Type Example
  slug: user-pools-user-context-data-type-example
- key_count: 13
  name: User Pools User Import Job Type Example
  slug: user-pools-user-import-job-type-example
- key_count: 1
  name: User Pools User Pool Add Ons Type Example
  slug: user-pools-user-pool-add-ons-type-example
- key_count: 3
  name: User Pools User Pool Client Description Example
  slug: user-pools-user-pool-client-description-example
- key_count: 25
  name: User Pools User Pool Client Type Example
  slug: user-pools-user-pool-client-type-example
- key_count: 6
  name: User Pools User Pool Description Type Example
  slug: user-pools-user-pool-description-type-example
- key_count: 1
  name: User Pools User Pool Policy Type Example
  slug: user-pools-user-pool-policy-type-example
- key_count: 0
  name: User Pools User Pool Tags Type Example
  slug: user-pools-user-pool-tags-type-example
- key_count: 33
  name: User Pools User Pool Type Example
  slug: user-pools-user-pool-type-example
- key_count: 7
  name: User Pools User Type Example
  slug: user-pools-user-type-example
- key_count: 1
  name: User Pools Username Configuration Type Example
  slug: user-pools-username-configuration-type-example
- key_count: 6
  name: User Pools Verification Message Template Type Example
  slug: user-pools-verification-message-template-type-example
- key_count: 4
  name: User Pools Verify Software Token Request Example
  slug: user-pools-verify-software-token-request-example
- key_count: 2
  name: User Pools Verify Software Token Response Example
  slug: user-pools-verify-software-token-response-example
- key_count: 3
  name: User Pools Verify User Attribute Request Example
  slug: user-pools-verify-user-attribute-request-example
- key_count: 0
  name: User Pools Verify User Attribute Response Example
  slug: user-pools-verify-user-attribute-response-example
finops:
- has_sources: true
  method: derived
  name: Amazon Cognito Finops
  primary_unit: mau
  service_category: ''
  slug: amazon-cognito-finops
  template: false
graphqls:
- description: This GraphQL schema provides a conceptual representation of the Amazon Cognito API surface, covering both User Pools and Identity Pools. It is designed as a reference schema that maps Cognito's REST/S
  name: Amazon Cognito GraphQL Schema
  slug: amazon-cognito-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-cognito.png
json_schemas:
- name: AddUserPoolClientSecretRequest
  property_count: 3
  slug: amazon-cognito-add-user-pool-client-secret-request
- name: AddUserPoolClientSecretResponse
  property_count: 1
  slug: amazon-cognito-add-user-pool-client-secret-response
- name: AdminGetUserAuthFactorsRequest
  property_count: 2
  slug: amazon-cognito-admin-get-user-auth-factors-request
- name: AdminGetUserAuthFactorsResponse
  property_count: 4
  slug: amazon-cognito-admin-get-user-auth-factors-response
- name: CreateManagedLoginBrandingRequest
  property_count: 5
  slug: amazon-cognito-create-managed-login-branding-request
- name: CreateManagedLoginBrandingResponse
  property_count: 1
  slug: amazon-cognito-create-managed-login-branding-response
- name: CreateTermsRequest
  property_count: 6
  slug: amazon-cognito-create-terms-request
- name: CreateUserPoolReplicaRequest
  property_count: 3
  slug: amazon-cognito-create-user-pool-replica-request
- name: CreateUserPoolReplicaResponse
  property_count: 1
  slug: amazon-cognito-create-user-pool-replica-response
- name: DeleteDatasetRequest
  property_count: 3
  slug: amazon-cognito-delete-dataset-request
- name: DeleteManagedLoginBrandingRequest
  property_count: 2
  slug: amazon-cognito-delete-managed-login-branding-request
- name: DeleteUserPoolClientSecretRequest
  property_count: 3
  slug: amazon-cognito-delete-user-pool-client-secret-request
- name: DeleteUserPoolClientSecretResponse
  property_count: 0
  slug: amazon-cognito-delete-user-pool-client-secret-response
- name: DeleteUserPoolReplicaRequest
  property_count: 2
  slug: amazon-cognito-delete-user-pool-replica-request
- name: DescribeDatasetRequest
  property_count: 3
  slug: amazon-cognito-describe-dataset-request
- name: DescribeManagedLoginBrandingByClientRequest
  property_count: 3
  slug: amazon-cognito-describe-managed-login-branding-by-client-request
- name: DescribeManagedLoginBrandingRequest
  property_count: 3
  slug: amazon-cognito-describe-managed-login-branding-request
- name: DescribeTermsByClientRequest
  property_count: 3
  slug: amazon-cognito-describe-terms-by-client-request
- name: DescribeTermsRequest
  property_count: 2
  slug: amazon-cognito-describe-terms-request
- name: GetClientTokenRequest
  property_count: 4
  slug: amazon-cognito-get-client-token-request
- name: GetTokensFromRefreshTokenRequest
  property_count: 5
  slug: amazon-cognito-get-tokens-from-refresh-token-request
- name: GetUserAuthFactorsResponse
  property_count: 4
  slug: amazon-cognito-get-user-auth-factors-response
- name: ListDatasetsRequest
  property_count: 4
  slug: amazon-cognito-list-datasets-request
- name: ListDatasetsResponse
  property_count: 3
  slug: amazon-cognito-list-datasets-response
- name: ListTermsRequest
  property_count: 3
  slug: amazon-cognito-list-terms-request
- name: ListTermsResponse
  property_count: 2
  slug: amazon-cognito-list-terms-response
- name: ListUserPoolClientSecretsRequest
  property_count: 3
  slug: amazon-cognito-list-user-pool-client-secrets-request
- name: ListUserPoolClientSecretsResponse
  property_count: 2
  slug: amazon-cognito-list-user-pool-client-secrets-response
- name: ListUserPoolReplicasRequest
  property_count: 2
  slug: amazon-cognito-list-user-pool-replicas-request
- name: ListUserPoolReplicasResponse
  property_count: 2
  slug: amazon-cognito-list-user-pool-replicas-response
- name: ListWebAuthnCredentialsRequest
  property_count: 3
  slug: amazon-cognito-list-web-authn-credentials-request
- name: UpdateManagedLoginBrandingRequest
  property_count: 5
  slug: amazon-cognito-update-managed-login-branding-request
- name: UpdateRecordsRequest
  property_count: 7
  slug: amazon-cognito-update-records-request
- name: UpdateRecordsResponse
  property_count: 1
  slug: amazon-cognito-update-records-response
- name: UpdateTermsRequest
  property_count: 6
  slug: amazon-cognito-update-terms-request
- name: UpdateUserPoolReplicaRequest
  property_count: 3
  slug: amazon-cognito-update-user-pool-replica-request
- name: Amazon Cognito User Pool
  property_count: 16
  slug: amazon-cognito-user-pool
- name: AccessKeyString
  property_count: 0
  slug: identity-pools-access-key-string
- name: AccountId
  property_count: 0
  slug: identity-pools-account-id
- name: AmbiguousRoleResolutionType
  property_count: 0
  slug: identity-pools-ambiguous-role-resolution-type
- name: ARNString
  property_count: 0
  slug: identity-pools-arn-string
- name: ClaimName
  property_count: 0
  slug: identity-pools-claim-name
- name: ClaimValue
  property_count: 0
  slug: identity-pools-claim-value
- name: ClassicFlow
  property_count: 0
  slug: identity-pools-classic-flow
- name: CognitoIdentityProviderClientId
  property_count: 0
  slug: identity-pools-cognito-identity-provider-client-id
- name: CognitoIdentityProviderList
  property_count: 0
  slug: identity-pools-cognito-identity-provider-list
- name: CognitoIdentityProviderName
  property_count: 0
  slug: identity-pools-cognito-identity-provider-name
- name: CognitoIdentityProvider
  property_count: 3
  slug: identity-pools-cognito-identity-provider
- name: CognitoIdentityProviderTokenCheck
  property_count: 0
  slug: identity-pools-cognito-identity-provider-token-check
- name: CreateIdentityPoolInput
  property_count: 9
  slug: identity-pools-create-identity-pool-input
- name: Credentials
  property_count: 4
  slug: identity-pools-credentials
- name: DateType
  property_count: 0
  slug: identity-pools-date-type
- name: DeleteIdentitiesInput
  property_count: 1
  slug: identity-pools-delete-identities-input
- name: DeleteIdentitiesResponse
  property_count: 1
  slug: identity-pools-delete-identities-response
- name: DeleteIdentityPoolInput
  property_count: 1
  slug: identity-pools-delete-identity-pool-input
- name: DescribeIdentityInput
  property_count: 1
  slug: identity-pools-describe-identity-input
- name: DescribeIdentityPoolInput
  property_count: 1
  slug: identity-pools-describe-identity-pool-input
- name: DeveloperProviderName
  property_count: 0
  slug: identity-pools-developer-provider-name
- name: DeveloperUserIdentifierList
  property_count: 0
  slug: identity-pools-developer-user-identifier-list
- name: DeveloperUserIdentifier
  property_count: 0
  slug: identity-pools-developer-user-identifier
- name: GetCredentialsForIdentityInput
  property_count: 3
  slug: identity-pools-get-credentials-for-identity-input
- name: GetCredentialsForIdentityResponse
  property_count: 2
  slug: identity-pools-get-credentials-for-identity-response
- name: GetIdInput
  property_count: 3
  slug: identity-pools-get-id-input
- name: GetIdResponse
  property_count: 1
  slug: identity-pools-get-id-response
- name: GetIdentityPoolRolesInput
  property_count: 1
  slug: identity-pools-get-identity-pool-roles-input
- name: GetIdentityPoolRolesResponse
  property_count: 3
  slug: identity-pools-get-identity-pool-roles-response
- name: GetOpenIdTokenForDeveloperIdentityInput
  property_count: 5
  slug: identity-pools-get-open-id-token-for-developer-identity-input
- name: GetOpenIdTokenForDeveloperIdentityResponse
  property_count: 2
  slug: identity-pools-get-open-id-token-for-developer-identity-response
- name: GetOpenIdTokenInput
  property_count: 2
  slug: identity-pools-get-open-id-token-input
- name: GetOpenIdTokenResponse
  property_count: 2
  slug: identity-pools-get-open-id-token-response
- name: GetPrincipalTagAttributeMapInput
  property_count: 2
  slug: identity-pools-get-principal-tag-attribute-map-input
- name: GetPrincipalTagAttributeMapResponse
  property_count: 4
  slug: identity-pools-get-principal-tag-attribute-map-response
- name: HideDisabled
  property_count: 0
  slug: identity-pools-hide-disabled
- name: IdentitiesList
  property_count: 0
  slug: identity-pools-identities-list
- name: IdentityDescription
  property_count: 4
  slug: identity-pools-identity-description
- name: IdentityIdList
  property_count: 0
  slug: identity-pools-identity-id-list
- name: IdentityId
  property_count: 0
  slug: identity-pools-identity-id
- name: IdentityPoolId
  property_count: 0
  slug: identity-pools-identity-pool-id
- name: IdentityPoolName
  property_count: 0
  slug: identity-pools-identity-pool-name
- name: IdentityPool
  property_count: 10
  slug: identity-pools-identity-pool
- name: IdentityPoolShortDescription
  property_count: 2
  slug: identity-pools-identity-pool-short-description
- name: IdentityPoolTagsListType
  property_count: 0
  slug: identity-pools-identity-pool-tags-list-type
- name: IdentityPoolTagsType
  property_count: 0
  slug: identity-pools-identity-pool-tags-type
- name: IdentityPoolUnauthenticated
  property_count: 0
  slug: identity-pools-identity-pool-unauthenticated
- name: IdentityPoolsList
  property_count: 0
  slug: identity-pools-identity-pools-list
- name: IdentityProviderId
  property_count: 0
  slug: identity-pools-identity-provider-id
- name: IdentityProviderName
  property_count: 0
  slug: identity-pools-identity-provider-name
- name: IdentityProviderToken
  property_count: 0
  slug: identity-pools-identity-provider-token
- name: IdentityProviders
  property_count: 0
  slug: identity-pools-identity-providers
- name: ListIdentitiesInput
  property_count: 4
  slug: identity-pools-list-identities-input
- name: ListIdentitiesResponse
  property_count: 3
  slug: identity-pools-list-identities-response
- name: ListIdentityPoolsInput
  property_count: 2
  slug: identity-pools-list-identity-pools-input
- name: ListIdentityPoolsResponse
  property_count: 2
  slug: identity-pools-list-identity-pools-response
- name: ListTagsForResourceInput
  property_count: 1
  slug: identity-pools-list-tags-for-resource-input
- name: ListTagsForResourceResponse
  property_count: 1
  slug: identity-pools-list-tags-for-resource-response
- name: LoginsList
  property_count: 0
  slug: identity-pools-logins-list
- name: LoginsMap
  property_count: 0
  slug: identity-pools-logins-map
- name: LookupDeveloperIdentityInput
  property_count: 5
  slug: identity-pools-lookup-developer-identity-input
- name: LookupDeveloperIdentityResponse
  property_count: 3
  slug: identity-pools-lookup-developer-identity-response
- name: MappingRuleMatchType
  property_count: 0
  slug: identity-pools-mapping-rule-match-type
- name: MappingRule
  property_count: 4
  slug: identity-pools-mapping-rule
- name: MappingRulesList
  property_count: 0
  slug: identity-pools-mapping-rules-list
- name: MergeDeveloperIdentitiesInput
  property_count: 4
  slug: identity-pools-merge-developer-identities-input
- name: MergeDeveloperIdentitiesResponse
  property_count: 1
  slug: identity-pools-merge-developer-identities-response
- name: OIDCProviderList
  property_count: 0
  slug: identity-pools-oidc-provider-list
- name: OIDCToken
  property_count: 0
  slug: identity-pools-oidc-token
- name: PaginationKey
  property_count: 0
  slug: identity-pools-pagination-key
- name: PrincipalTagID
  property_count: 0
  slug: identity-pools-principal-tag-id
- name: PrincipalTagValue
  property_count: 0
  slug: identity-pools-principal-tag-value
- name: PrincipalTags
  property_count: 0
  slug: identity-pools-principal-tags
- name: QueryLimit
  property_count: 0
  slug: identity-pools-query-limit
- name: RoleMappingMap
  property_count: 0
  slug: identity-pools-role-mapping-map
- name: RoleMapping
  property_count: 3
  slug: identity-pools-role-mapping
- name: RoleMappingType
  property_count: 0
  slug: identity-pools-role-mapping-type
- name: RoleType
  property_count: 0
  slug: identity-pools-role-type
- name: RolesMap
  property_count: 0
  slug: identity-pools-roles-map
- name: RulesConfigurationType
  property_count: 1
  slug: identity-pools-rules-configuration-type
- name: SAMLProviderList
  property_count: 0
  slug: identity-pools-saml-provider-list
- name: SecretKeyString
  property_count: 0
  slug: identity-pools-secret-key-string
- name: SessionTokenString
  property_count: 0
  slug: identity-pools-session-token-string
- name: SetIdentityPoolRolesInput
  property_count: 3
  slug: identity-pools-set-identity-pool-roles-input
- name: SetPrincipalTagAttributeMapInput
  property_count: 4
  slug: identity-pools-set-principal-tag-attribute-map-input
- name: SetPrincipalTagAttributeMapResponse
  property_count: 4
  slug: identity-pools-set-principal-tag-attribute-map-response
- name: TagKeysType
  property_count: 0
  slug: identity-pools-tag-keys-type
- name: TagResourceInput
  property_count: 2
  slug: identity-pools-tag-resource-input
- name: TagResourceResponse
  property_count: 0
  slug: identity-pools-tag-resource-response
- name: TagValueType
  property_count: 0
  slug: identity-pools-tag-value-type
- name: TokenDuration
  property_count: 0
  slug: identity-pools-token-duration
- name: UnlinkDeveloperIdentityInput
  property_count: 4
  slug: identity-pools-unlink-developer-identity-input
- name: UnlinkIdentityInput
  property_count: 3
  slug: identity-pools-unlink-identity-input
- name: UnprocessedIdentityIdList
  property_count: 0
  slug: identity-pools-unprocessed-identity-id-list
- name: UnprocessedIdentityId
  property_count: 2
  slug: identity-pools-unprocessed-identity-id
- name: UntagResourceInput
  property_count: 2
  slug: identity-pools-untag-resource-input
- name: UntagResourceResponse
  property_count: 0
  slug: identity-pools-untag-resource-response
- name: UseDefaults
  property_count: 0
  slug: identity-pools-use-defaults
- name: AccessTokenValidityType
  property_count: 0
  slug: user-pools-access-token-validity-type
- name: AccountRecoverySettingType
  property_count: 1
  slug: user-pools-account-recovery-setting-type
- name: AccountTakeoverActionNotifyType
  property_count: 0
  slug: user-pools-account-takeover-action-notify-type
- name: AccountTakeoverActionType
  property_count: 2
  slug: user-pools-account-takeover-action-type
- name: AccountTakeoverActionsType
  property_count: 3
  slug: user-pools-account-takeover-actions-type
- name: AccountTakeoverEventActionType
  property_count: 0
  slug: user-pools-account-takeover-event-action-type
- name: AccountTakeoverRiskConfigurationType
  property_count: 2
  slug: user-pools-account-takeover-risk-configuration-type
- name: AddCustomAttributesRequest
  property_count: 2
  slug: user-pools-add-custom-attributes-request
- name: AddCustomAttributesResponse
  property_count: 0
  slug: user-pools-add-custom-attributes-response
- name: AdminAddUserToGroupRequest
  property_count: 3
  slug: user-pools-admin-add-user-to-group-request
- name: AdminConfirmSignUpRequest
  property_count: 3
  slug: user-pools-admin-confirm-sign-up-request
- name: AdminConfirmSignUpResponse
  property_count: 0
  slug: user-pools-admin-confirm-sign-up-response
- name: AdminCreateUserConfigType
  property_count: 3
  slug: user-pools-admin-create-user-config-type
- name: AdminCreateUserRequest
  property_count: 9
  slug: user-pools-admin-create-user-request
- name: AdminCreateUserResponse
  property_count: 1
  slug: user-pools-admin-create-user-response
- name: AdminCreateUserUnusedAccountValidityDaysType
  property_count: 0
  slug: user-pools-admin-create-user-unused-account-validity-days-type
- name: AdminDeleteUserAttributesRequest
  property_count: 3
  slug: user-pools-admin-delete-user-attributes-request
- name: AdminDeleteUserAttributesResponse
  property_count: 0
  slug: user-pools-admin-delete-user-attributes-response
- name: AdminDeleteUserRequest
  property_count: 2
  slug: user-pools-admin-delete-user-request
- name: AdminDisableProviderForUserRequest
  property_count: 2
  slug: user-pools-admin-disable-provider-for-user-request
- name: AdminDisableProviderForUserResponse
  property_count: 0
  slug: user-pools-admin-disable-provider-for-user-response
- name: AdminDisableUserRequest
  property_count: 2
  slug: user-pools-admin-disable-user-request
- name: AdminDisableUserResponse
  property_count: 0
  slug: user-pools-admin-disable-user-response
- name: AdminEnableUserRequest
  property_count: 2
  slug: user-pools-admin-enable-user-request
- name: AdminEnableUserResponse
  property_count: 0
  slug: user-pools-admin-enable-user-response
- name: AdminForgetDeviceRequest
  property_count: 3
  slug: user-pools-admin-forget-device-request
- name: AdminGetDeviceRequest
  property_count: 3
  slug: user-pools-admin-get-device-request
- name: AdminGetDeviceResponse
  property_count: 1
  slug: user-pools-admin-get-device-response
- name: AdminGetUserRequest
  property_count: 2
  slug: user-pools-admin-get-user-request
- name: AdminGetUserResponse
  property_count: 9
  slug: user-pools-admin-get-user-response
- name: AdminInitiateAuthRequest
  property_count: 7
  slug: user-pools-admin-initiate-auth-request
- name: AdminInitiateAuthResponse
  property_count: 4
  slug: user-pools-admin-initiate-auth-response
- name: AdminLinkProviderForUserRequest
  property_count: 3
  slug: user-pools-admin-link-provider-for-user-request
- name: AdminLinkProviderForUserResponse
  property_count: 0
  slug: user-pools-admin-link-provider-for-user-response
- name: AdminListDevicesRequest
  property_count: 4
  slug: user-pools-admin-list-devices-request
- name: AdminListDevicesResponse
  property_count: 2
  slug: user-pools-admin-list-devices-response
- name: AdminListGroupsForUserRequest
  property_count: 4
  slug: user-pools-admin-list-groups-for-user-request
- name: AdminListGroupsForUserResponse
  property_count: 2
  slug: user-pools-admin-list-groups-for-user-response
- name: AdminListUserAuthEventsRequest
  property_count: 4
  slug: user-pools-admin-list-user-auth-events-request
- name: AdminListUserAuthEventsResponse
  property_count: 2
  slug: user-pools-admin-list-user-auth-events-response
- name: AdminRemoveUserFromGroupRequest
  property_count: 3
  slug: user-pools-admin-remove-user-from-group-request
- name: AdminResetUserPasswordRequest
  property_count: 3
  slug: user-pools-admin-reset-user-password-request
- name: AdminResetUserPasswordResponse
  property_count: 0
  slug: user-pools-admin-reset-user-password-response
- name: AdminRespondToAuthChallengeRequest
  property_count: 8
  slug: user-pools-admin-respond-to-auth-challenge-request
- name: AdminRespondToAuthChallengeResponse
  property_count: 4
  slug: user-pools-admin-respond-to-auth-challenge-response
- name: AdminSetUserMFAPreferenceRequest
  property_count: 4
  slug: user-pools-admin-set-user-mfa-preference-request
- name: AdminSetUserMFAPreferenceResponse
  property_count: 0
  slug: user-pools-admin-set-user-mfa-preference-response
- name: AdminSetUserPasswordRequest
  property_count: 4
  slug: user-pools-admin-set-user-password-request
- name: AdminSetUserPasswordResponse
  property_count: 0
  slug: user-pools-admin-set-user-password-response
- name: AdminSetUserSettingsRequest
  property_count: 3
  slug: user-pools-admin-set-user-settings-request
- name: AdminSetUserSettingsResponse
  property_count: 0
  slug: user-pools-admin-set-user-settings-response
- name: AdminUpdateAuthEventFeedbackRequest
  property_count: 4
  slug: user-pools-admin-update-auth-event-feedback-request
- name: AdminUpdateAuthEventFeedbackResponse
  property_count: 0
  slug: user-pools-admin-update-auth-event-feedback-response
- name: AdminUpdateDeviceStatusRequest
  property_count: 4
  slug: user-pools-admin-update-device-status-request
- name: AdminUpdateDeviceStatusResponse
  property_count: 0
  slug: user-pools-admin-update-device-status-response
- name: AdminUpdateUserAttributesRequest
  property_count: 4
  slug: user-pools-admin-update-user-attributes-request
- name: AdminUpdateUserAttributesResponse
  property_count: 0
  slug: user-pools-admin-update-user-attributes-response
- name: AdminUserGlobalSignOutRequest
  property_count: 2
  slug: user-pools-admin-user-global-sign-out-request
- name: AdminUserGlobalSignOutResponse
  property_count: 0
  slug: user-pools-admin-user-global-sign-out-response
- name: AdvancedSecurityModeType
  property_count: 0
  slug: user-pools-advanced-security-mode-type
- name: AliasAttributeType
  property_count: 0
  slug: user-pools-alias-attribute-type
- name: AliasAttributesListType
  property_count: 0
  slug: user-pools-alias-attributes-list-type
- name: AnalyticsConfigurationType
  property_count: 5
  slug: user-pools-analytics-configuration-type
- name: AnalyticsMetadataType
  property_count: 1
  slug: user-pools-analytics-metadata-type
- name: ArnType
  property_count: 0
  slug: user-pools-arn-type
- name: AssociateSoftwareTokenRequest
  property_count: 2
  slug: user-pools-associate-software-token-request
- name: AssociateSoftwareTokenResponse
  property_count: 2
  slug: user-pools-associate-software-token-response
- name: AttributeDataType
  property_count: 0
  slug: user-pools-attribute-data-type
- name: AttributeListType
  property_count: 0
  slug: user-pools-attribute-list-type
- name: AttributeMappingKeyType
  property_count: 0
  slug: user-pools-attribute-mapping-key-type
- name: AttributeMappingType
  property_count: 0
  slug: user-pools-attribute-mapping-type
- name: AttributeNameListType
  property_count: 0
  slug: user-pools-attribute-name-list-type
- name: AttributeNameType
  property_count: 0
  slug: user-pools-attribute-name-type
- name: AttributeType
  property_count: 2
  slug: user-pools-attribute-type
- name: AttributeValueType
  property_count: 0
  slug: user-pools-attribute-value-type
- name: AttributesRequireVerificationBeforeUpdateType
  property_count: 0
  slug: user-pools-attributes-require-verification-before-update-type
- name: AuthEventType
  property_count: 8
  slug: user-pools-auth-event-type
- name: AuthEventsType
  property_count: 0
  slug: user-pools-auth-events-type
- name: AuthFlowType
  property_count: 0
  slug: user-pools-auth-flow-type
- name: AuthParametersType
  property_count: 0
  slug: user-pools-auth-parameters-type
- name: AuthSessionValidityType
  property_count: 0
  slug: user-pools-auth-session-validity-type
- name: AuthenticationResultType
  property_count: 6
  slug: user-pools-authentication-result-type
- name: AWSAccountIdType
  property_count: 0
  slug: user-pools-aws-account-id-type
- name: BlockedIPRangeListType
  property_count: 0
  slug: user-pools-blocked-ip-range-list-type
- name: BooleanType
  property_count: 0
  slug: user-pools-boolean-type
- name: CallbackURLsListType
  property_count: 0
  slug: user-pools-callback-ur-ls-list-type
- name: ChallengeName
  property_count: 0
  slug: user-pools-challenge-name
- name: ChallengeNameType
  property_count: 0
  slug: user-pools-challenge-name-type
- name: ChallengeParametersType
  property_count: 0
  slug: user-pools-challenge-parameters-type
- name: ChallengeResponseListType
  property_count: 0
  slug: user-pools-challenge-response-list-type
- name: ChallengeResponse
  property_count: 0
  slug: user-pools-challenge-response
- name: ChallengeResponseType
  property_count: 2
  slug: user-pools-challenge-response-type
- name: ChallengeResponsesType
  property_count: 0
  slug: user-pools-challenge-responses-type
- name: ChangePasswordRequest
  property_count: 3
  slug: user-pools-change-password-request
- name: ChangePasswordResponse
  property_count: 0
  slug: user-pools-change-password-response
- name: ClientIdType
  property_count: 0
  slug: user-pools-client-id-type
- name: ClientMetadataType
  property_count: 0
  slug: user-pools-client-metadata-type
- name: ClientNameType
  property_count: 0
  slug: user-pools-client-name-type
- name: ClientPermissionListType
  property_count: 0
  slug: user-pools-client-permission-list-type
- name: ClientPermissionType
  property_count: 0
  slug: user-pools-client-permission-type
- name: ClientSecretType
  property_count: 0
  slug: user-pools-client-secret-type
- name: CloudWatchLogsConfigurationType
  property_count: 1
  slug: user-pools-cloud-watch-logs-configuration-type
- name: CodeDeliveryDetailsListType
  property_count: 0
  slug: user-pools-code-delivery-details-list-type
- name: CodeDeliveryDetailsType
  property_count: 3
  slug: user-pools-code-delivery-details-type
- name: CompletionMessageType
  property_count: 0
  slug: user-pools-completion-message-type
- name: CompromisedCredentialsActionsType
  property_count: 1
  slug: user-pools-compromised-credentials-actions-type
- name: CompromisedCredentialsEventActionType
  property_count: 0
  slug: user-pools-compromised-credentials-event-action-type
- name: CompromisedCredentialsRiskConfigurationType
  property_count: 2
  slug: user-pools-compromised-credentials-risk-configuration-type
- name: ConfirmDeviceRequest
  property_count: 4
  slug: user-pools-confirm-device-request
- name: ConfirmDeviceResponse
  property_count: 1
  slug: user-pools-confirm-device-response
- name: ConfirmForgotPasswordRequest
  property_count: 8
  slug: user-pools-confirm-forgot-password-request
- name: ConfirmForgotPasswordResponse
  property_count: 0
  slug: user-pools-confirm-forgot-password-response
- name: ConfirmSignUpRequest
  property_count: 8
  slug: user-pools-confirm-sign-up-request
- name: ConfirmSignUpResponse
  property_count: 0
  slug: user-pools-confirm-sign-up-response
- name: ConfirmationCodeType
  property_count: 0
  slug: user-pools-confirmation-code-type
- name: ContextDataType
  property_count: 5
  slug: user-pools-context-data-type
- name: CreateGroupRequest
  property_count: 5
  slug: user-pools-create-group-request
- name: CreateGroupResponse
  property_count: 1
  slug: user-pools-create-group-response
- name: CreateIdentityProviderRequest
  property_count: 6
  slug: user-pools-create-identity-provider-request
- name: CreateIdentityProviderResponse
  property_count: 1
  slug: user-pools-create-identity-provider-response
- name: CreateResourceServerRequest
  property_count: 4
  slug: user-pools-create-resource-server-request
- name: CreateResourceServerResponse
  property_count: 1
  slug: user-pools-create-resource-server-response
- name: CreateUserImportJobRequest
  property_count: 3
  slug: user-pools-create-user-import-job-request
- name: CreateUserImportJobResponse
  property_count: 1
  slug: user-pools-create-user-import-job-response
- name: CreateUserPoolClientRequest
  property_count: 22
  slug: user-pools-create-user-pool-client-request
- name: CreateUserPoolClientResponse
  property_count: 1
  slug: user-pools-create-user-pool-client-response
- name: CreateUserPoolDomainRequest
  property_count: 3
  slug: user-pools-create-user-pool-domain-request
- name: CreateUserPoolDomainResponse
  property_count: 1
  slug: user-pools-create-user-pool-domain-response
- name: CreateUserPoolRequest
  property_count: 23
  slug: user-pools-create-user-pool-request
- name: CreateUserPoolResponse
  property_count: 1
  slug: user-pools-create-user-pool-response
- name: CSSType
  property_count: 0
  slug: user-pools-css-type
- name: CSSVersionType
  property_count: 0
  slug: user-pools-css-version-type
- name: CustomAttributeNameType
  property_count: 0
  slug: user-pools-custom-attribute-name-type
- name: CustomAttributesListType
  property_count: 0
  slug: user-pools-custom-attributes-list-type
- name: CustomDomainConfigType
  property_count: 1
  slug: user-pools-custom-domain-config-type
- name: CustomEmailLambdaVersionConfigType
  property_count: 2
  slug: user-pools-custom-email-lambda-version-config-type
- name: CustomEmailSenderLambdaVersionType
  property_count: 0
  slug: user-pools-custom-email-sender-lambda-version-type
- name: CustomSMSLambdaVersionConfigType
  property_count: 2
  slug: user-pools-custom-sms-lambda-version-config-type
- name: CustomSMSSenderLambdaVersionType
  property_count: 0
  slug: user-pools-custom-sms-sender-lambda-version-type
- name: DateType
  property_count: 0
  slug: user-pools-date-type
- name: DefaultEmailOptionType
  property_count: 0
  slug: user-pools-default-email-option-type
- name: DeleteGroupRequest
  property_count: 2
  slug: user-pools-delete-group-request
- name: DeleteIdentityProviderRequest
  property_count: 2
  slug: user-pools-delete-identity-provider-request
- name: DeleteResourceServerRequest
  property_count: 2
  slug: user-pools-delete-resource-server-request
- name: DeleteUserAttributesRequest
  property_count: 2
  slug: user-pools-delete-user-attributes-request
- name: DeleteUserAttributesResponse
  property_count: 0
  slug: user-pools-delete-user-attributes-response
- name: DeleteUserPoolClientRequest
  property_count: 2
  slug: user-pools-delete-user-pool-client-request
- name: DeleteUserPoolDomainRequest
  property_count: 2
  slug: user-pools-delete-user-pool-domain-request
- name: DeleteUserPoolDomainResponse
  property_count: 0
  slug: user-pools-delete-user-pool-domain-response
- name: DeleteUserPoolRequest
  property_count: 1
  slug: user-pools-delete-user-pool-request
- name: DeleteUserRequest
  property_count: 1
  slug: user-pools-delete-user-request
- name: DeletionProtectionType
  property_count: 0
  slug: user-pools-deletion-protection-type
- name: DeliveryMediumListType
  property_count: 0
  slug: user-pools-delivery-medium-list-type
- name: DeliveryMediumType
  property_count: 0
  slug: user-pools-delivery-medium-type
- name: DescribeIdentityProviderRequest
  property_count: 2
  slug: user-pools-describe-identity-provider-request
- name: DescribeIdentityProviderResponse
  property_count: 1
  slug: user-pools-describe-identity-provider-response
- name: DescribeResourceServerRequest
  property_count: 2
  slug: user-pools-describe-resource-server-request
- name: DescribeResourceServerResponse
  property_count: 1
  slug: user-pools-describe-resource-server-response
- name: DescribeRiskConfigurationRequest
  property_count: 2
  slug: user-pools-describe-risk-configuration-request
- name: DescribeRiskConfigurationResponse
  property_count: 1
  slug: user-pools-describe-risk-configuration-response
- name: DescribeUserImportJobRequest
  property_count: 2
  slug: user-pools-describe-user-import-job-request
- name: DescribeUserImportJobResponse
  property_count: 1
  slug: user-pools-describe-user-import-job-response
- name: DescribeUserPoolClientRequest
  property_count: 2
  slug: user-pools-describe-user-pool-client-request
- name: DescribeUserPoolClientResponse
  property_count: 1
  slug: user-pools-describe-user-pool-client-response
- name: DescribeUserPoolDomainRequest
  property_count: 1
  slug: user-pools-describe-user-pool-domain-request
- name: DescribeUserPoolDomainResponse
  property_count: 1
  slug: user-pools-describe-user-pool-domain-response
- name: DescribeUserPoolRequest
  property_count: 1
  slug: user-pools-describe-user-pool-request
- name: DescribeUserPoolResponse
  property_count: 1
  slug: user-pools-describe-user-pool-response
- name: DescriptionType
  property_count: 0
  slug: user-pools-description-type
- name: DeviceConfigurationType
  property_count: 2
  slug: user-pools-device-configuration-type
- name: DeviceKeyType
  property_count: 0
  slug: user-pools-device-key-type
- name: DeviceListType
  property_count: 0
  slug: user-pools-device-list-type
- name: DeviceNameType
  property_count: 0
  slug: user-pools-device-name-type
- name: DeviceRememberedStatusType
  property_count: 0
  slug: user-pools-device-remembered-status-type
- name: DeviceSecretVerifierConfigType
  property_count: 2
  slug: user-pools-device-secret-verifier-config-type
- name: DeviceType
  property_count: 5
  slug: user-pools-device-type
- name: DomainDescriptionType
  property_count: 8
  slug: user-pools-domain-description-type
- name: DomainStatusType
  property_count: 0
  slug: user-pools-domain-status-type
- name: DomainType
  property_count: 0
  slug: user-pools-domain-type
- name: DomainVersionType
  property_count: 0
  slug: user-pools-domain-version-type
- name: EmailAddressType
  property_count: 0
  slug: user-pools-email-address-type
- name: EmailConfigurationType
  property_count: 5
  slug: user-pools-email-configuration-type
- name: EmailNotificationBodyType
  property_count: 0
  slug: user-pools-email-notification-body-type
- name: EmailNotificationSubjectType
  property_count: 0
  slug: user-pools-email-notification-subject-type
- name: EmailSendingAccountType
  property_count: 0
  slug: user-pools-email-sending-account-type
- name: EmailVerificationMessageByLinkType
  property_count: 0
  slug: user-pools-email-verification-message-by-link-type
- name: EmailVerificationMessageType
  property_count: 0
  slug: user-pools-email-verification-message-type
- name: EmailVerificationSubjectByLinkType
  property_count: 0
  slug: user-pools-email-verification-subject-by-link-type
- name: EmailVerificationSubjectType
  property_count: 0
  slug: user-pools-email-verification-subject-type
- name: EventContextDataType
  property_count: 5
  slug: user-pools-event-context-data-type
- name: EventFeedbackType
  property_count: 3
  slug: user-pools-event-feedback-type
- name: EventFilterType
  property_count: 0
  slug: user-pools-event-filter-type
- name: EventFiltersType
  property_count: 0
  slug: user-pools-event-filters-type
- name: EventIdType
  property_count: 0
  slug: user-pools-event-id-type
- name: EventResponseType
  property_count: 0
  slug: user-pools-event-response-type
- name: EventRiskType
  property_count: 3
  slug: user-pools-event-risk-type
- name: EventSourceName
  property_count: 0
  slug: user-pools-event-source-name
- name: EventType
  property_count: 0
  slug: user-pools-event-type
- name: ExplicitAuthFlowsListType
  property_count: 0
  slug: user-pools-explicit-auth-flows-list-type
- name: ExplicitAuthFlowsType
  property_count: 0
  slug: user-pools-explicit-auth-flows-type
- name: FeedbackValueType
  property_count: 0
  slug: user-pools-feedback-value-type
- name: ForceAliasCreation
  property_count: 0
  slug: user-pools-force-alias-creation
- name: ForgetDeviceRequest
  property_count: 2
  slug: user-pools-forget-device-request
- name: ForgotPasswordRequest
  property_count: 6
  slug: user-pools-forgot-password-request
- name: ForgotPasswordResponse
  property_count: 1
  slug: user-pools-forgot-password-response
- name: GenerateSecret
  property_count: 0
  slug: user-pools-generate-secret
- name: GetCSVHeaderRequest
  property_count: 1
  slug: user-pools-get-csv-header-request
- name: GetCSVHeaderResponse
  property_count: 2
  slug: user-pools-get-csv-header-response
- name: GetDeviceRequest
  property_count: 2
  slug: user-pools-get-device-request
- name: GetDeviceResponse
  property_count: 1
  slug: user-pools-get-device-response
- name: GetGroupRequest
  property_count: 2
  slug: user-pools-get-group-request
- name: GetGroupResponse
  property_count: 1
  slug: user-pools-get-group-response
- name: GetIdentityProviderByIdentifierRequest
  property_count: 2
  slug: user-pools-get-identity-provider-by-identifier-request
- name: GetIdentityProviderByIdentifierResponse
  property_count: 1
  slug: user-pools-get-identity-provider-by-identifier-response
- name: GetLogDeliveryConfigurationRequest
  property_count: 1
  slug: user-pools-get-log-delivery-configuration-request
- name: GetLogDeliveryConfigurationResponse
  property_count: 1
  slug: user-pools-get-log-delivery-configuration-response
- name: GetSigningCertificateRequest
  property_count: 1
  slug: user-pools-get-signing-certificate-request
- name: GetSigningCertificateResponse
  property_count: 1
  slug: user-pools-get-signing-certificate-response
- name: GetUICustomizationRequest
  property_count: 2
  slug: user-pools-get-ui-customization-request
- name: GetUICustomizationResponse
  property_count: 1
  slug: user-pools-get-ui-customization-response
- name: GetUserAttributeVerificationCodeRequest
  property_count: 3
  slug: user-pools-get-user-attribute-verification-code-request
- name: GetUserAttributeVerificationCodeResponse
  property_count: 1
  slug: user-pools-get-user-attribute-verification-code-response
- name: GetUserPoolMfaConfigRequest
  property_count: 1
  slug: user-pools-get-user-pool-mfa-config-request
- name: GetUserPoolMfaConfigResponse
  property_count: 3
  slug: user-pools-get-user-pool-mfa-config-response
- name: GetUserRequest
  property_count: 1
  slug: user-pools-get-user-request
- name: GetUserResponse
  property_count: 5
  slug: user-pools-get-user-response
- name: GlobalSignOutRequest
  property_count: 1
  slug: user-pools-global-sign-out-request
- name: GlobalSignOutResponse
  property_count: 0
  slug: user-pools-global-sign-out-response
- name: GroupListType
  property_count: 0
  slug: user-pools-group-list-type
- name: GroupNameType
  property_count: 0
  slug: user-pools-group-name-type
- name: GroupType
  property_count: 7
  slug: user-pools-group-type
- name: HexStringType
  property_count: 0
  slug: user-pools-hex-string-type
- name: HttpHeaderList
  property_count: 0
  slug: user-pools-http-header-list
- name: HttpHeader
  property_count: 2
  slug: user-pools-http-header
- name: IdTokenValidityType
  property_count: 0
  slug: user-pools-id-token-validity-type
- name: IdentityProviderType
  property_count: 8
  slug: user-pools-identity-provider-type
- name: IdentityProviderTypeType
  property_count: 0
  slug: user-pools-identity-provider-type-type
- name: IdpIdentifierType
  property_count: 0
  slug: user-pools-idp-identifier-type
- name: IdpIdentifiersListType
  property_count: 0
  slug: user-pools-idp-identifiers-list-type
- name: ImageFileType
  property_count: 0
  slug: user-pools-image-file-type
- name: ImageUrlType
  property_count: 0
  slug: user-pools-image-url-type
- name: InitiateAuthRequest
  property_count: 6
  slug: user-pools-initiate-auth-request
- name: InitiateAuthResponse
  property_count: 4
  slug: user-pools-initiate-auth-response
- name: IntegerType
  property_count: 0
  slug: user-pools-integer-type
- name: LambdaConfigType
  property_count: 13
  slug: user-pools-lambda-config-type
- name: ListDevicesRequest
  property_count: 3
  slug: user-pools-list-devices-request
- name: ListDevicesResponse
  property_count: 2
  slug: user-pools-list-devices-response
- name: ListGroupsRequest
  property_count: 3
  slug: user-pools-list-groups-request
- name: ListGroupsResponse
  property_count: 2
  slug: user-pools-list-groups-response
- name: ListIdentityProvidersRequest
  property_count: 3
  slug: user-pools-list-identity-providers-request
- name: ListIdentityProvidersResponse
  property_count: 2
  slug: user-pools-list-identity-providers-response
- name: ListOfStringTypes
  property_count: 0
  slug: user-pools-list-of-string-types
- name: ListProvidersLimitType
  property_count: 0
  slug: user-pools-list-providers-limit-type
- name: ListResourceServersLimitType
  property_count: 0
  slug: user-pools-list-resource-servers-limit-type
- name: ListResourceServersRequest
  property_count: 3
  slug: user-pools-list-resource-servers-request
- name: ListResourceServersResponse
  property_count: 2
  slug: user-pools-list-resource-servers-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: user-pools-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: user-pools-list-tags-for-resource-response
- name: ListUserImportJobsRequest
  property_count: 3
  slug: user-pools-list-user-import-jobs-request
- name: ListUserImportJobsResponse
  property_count: 2
  slug: user-pools-list-user-import-jobs-response
- name: ListUserPoolClientsRequest
  property_count: 3
  slug: user-pools-list-user-pool-clients-request
- name: ListUserPoolClientsResponse
  property_count: 2
  slug: user-pools-list-user-pool-clients-response
- name: ListUserPoolsRequest
  property_count: 2
  slug: user-pools-list-user-pools-request
- name: ListUserPoolsResponse
  property_count: 2
  slug: user-pools-list-user-pools-response
- name: ListUsersInGroupRequest
  property_count: 4
  slug: user-pools-list-users-in-group-request
- name: ListUsersInGroupResponse
  property_count: 2
  slug: user-pools-list-users-in-group-response
- name: ListUsersRequest
  property_count: 5
  slug: user-pools-list-users-request
- name: ListUsersResponse
  property_count: 2
  slug: user-pools-list-users-response
- name: LogConfigurationListType
  property_count: 0
  slug: user-pools-log-configuration-list-type
- name: LogConfigurationType
  property_count: 3
  slug: user-pools-log-configuration-type
- name: LogDeliveryConfigurationType
  property_count: 2
  slug: user-pools-log-delivery-configuration-type
- name: LogLevel
  property_count: 0
  slug: user-pools-log-level
- name: LogoutURLsListType
  property_count: 0
  slug: user-pools-logout-ur-ls-list-type
- name: LongType
  property_count: 0
  slug: user-pools-long-type
- name: MessageActionType
  property_count: 0
  slug: user-pools-message-action-type
- name: MessageTemplateType
  property_count: 3
  slug: user-pools-message-template-type
- name: MFAOptionListType
  property_count: 0
  slug: user-pools-mfa-option-list-type
- name: MFAOptionType
  property_count: 2
  slug: user-pools-mfa-option-type
- name: NewDeviceMetadataType
  property_count: 2
  slug: user-pools-new-device-metadata-type
- name: NotifyConfigurationType
  property_count: 6
  slug: user-pools-notify-configuration-type
- name: NotifyEmailType
  property_count: 3
  slug: user-pools-notify-email-type
- name: NumberAttributeConstraintsType
  property_count: 2
  slug: user-pools-number-attribute-constraints-type
- name: OAuthFlowType
  property_count: 0
  slug: user-pools-o-auth-flow-type
- name: OAuthFlowsType
  property_count: 0
  slug: user-pools-o-auth-flows-type
- name: PaginationKey
  property_count: 0
  slug: user-pools-pagination-key
- name: PaginationKeyType
  property_count: 0
  slug: user-pools-pagination-key-type
- name: PasswordPolicyMinLengthType
  property_count: 0
  slug: user-pools-password-policy-min-length-type
- name: PasswordPolicyType
  property_count: 6
  slug: user-pools-password-policy-type
- name: PasswordType
  property_count: 0
  slug: user-pools-password-type
- name: PoolQueryLimitType
  property_count: 0
  slug: user-pools-pool-query-limit-type
- name: PreSignedUrlType
  property_count: 0
  slug: user-pools-pre-signed-url-type
- name: PrecedenceType
  property_count: 0
  slug: user-pools-precedence-type
- name: PriorityType
  property_count: 0
  slug: user-pools-priority-type
- name: ProviderDescription
  property_count: 4
  slug: user-pools-provider-description
- name: ProviderDetailsType
  property_count: 0
  slug: user-pools-provider-details-type
- name: ProviderNameType
  property_count: 0
  slug: user-pools-provider-name-type
- name: ProviderNameTypeV1
  property_count: 0
  slug: user-pools-provider-name-type-v1
- name: ProviderUserIdentifierType
  property_count: 3
  slug: user-pools-provider-user-identifier-type
- name: ProvidersListType
  property_count: 0
  slug: user-pools-providers-list-type
- name: QueryLimit
  property_count: 0
  slug: user-pools-query-limit
- name: QueryLimitType
  property_count: 0
  slug: user-pools-query-limit-type
- name: RecoveryMechanismsType
  property_count: 0
  slug: user-pools-recovery-mechanisms-type
- name: RecoveryOptionNameType
  property_count: 0
  slug: user-pools-recovery-option-name-type
- name: RecoveryOptionType
  property_count: 2
  slug: user-pools-recovery-option-type
- name: RedirectUrlType
  property_count: 0
  slug: user-pools-redirect-url-type
- name: RefreshTokenValidityType
  property_count: 0
  slug: user-pools-refresh-token-validity-type
- name: RegionCodeType
  property_count: 0
  slug: user-pools-region-code-type
- name: ResendConfirmationCodeRequest
  property_count: 6
  slug: user-pools-resend-confirmation-code-request
- name: ResendConfirmationCodeResponse
  property_count: 1
  slug: user-pools-resend-confirmation-code-response
- name: ResourceServerIdentifierType
  property_count: 0
  slug: user-pools-resource-server-identifier-type
- name: ResourceServerNameType
  property_count: 0
  slug: user-pools-resource-server-name-type
- name: ResourceServerScopeDescriptionType
  property_count: 0
  slug: user-pools-resource-server-scope-description-type
- name: ResourceServerScopeListType
  property_count: 0
  slug: user-pools-resource-server-scope-list-type
- name: ResourceServerScopeNameType
  property_count: 0
  slug: user-pools-resource-server-scope-name-type
- name: ResourceServerScopeType
  property_count: 2
  slug: user-pools-resource-server-scope-type
- name: ResourceServerType
  property_count: 4
  slug: user-pools-resource-server-type
- name: ResourceServersListType
  property_count: 0
  slug: user-pools-resource-servers-list-type
- name: RespondToAuthChallengeRequest
  property_count: 7
  slug: user-pools-respond-to-auth-challenge-request
- name: RespondToAuthChallengeResponse
  property_count: 4
  slug: user-pools-respond-to-auth-challenge-response
- name: RevokeTokenRequest
  property_count: 3
  slug: user-pools-revoke-token-request
- name: RevokeTokenResponse
  property_count: 0
  slug: user-pools-revoke-token-response
- name: RiskConfigurationType
  property_count: 6
  slug: user-pools-risk-configuration-type
- name: RiskDecisionType
  property_count: 0
  slug: user-pools-risk-decision-type
- name: RiskLevelType
  property_count: 0
  slug: user-pools-risk-level-type
- name: S3BucketType
  property_count: 0
  slug: user-pools-s3-bucket-type
- name: SchemaAttributeType
  property_count: 7
  slug: user-pools-schema-attribute-type
- name: SchemaAttributesListType
  property_count: 0
  slug: user-pools-schema-attributes-list-type
- name: ScopeListType
  property_count: 0
  slug: user-pools-scope-list-type
- name: ScopeType
  property_count: 0
  slug: user-pools-scope-type
- name: SearchPaginationTokenType
  property_count: 0
  slug: user-pools-search-pagination-token-type
- name: SearchedAttributeNamesListType
  property_count: 0
  slug: user-pools-searched-attribute-names-list-type
- name: SecretCodeType
  property_count: 0
  slug: user-pools-secret-code-type
- name: SecretHashType
  property_count: 0
  slug: user-pools-secret-hash-type
- name: SESConfigurationSet
  property_count: 0
  slug: user-pools-ses-configuration-set
- name: SessionType
  property_count: 0
  slug: user-pools-session-type
- name: SetLogDeliveryConfigurationRequest
  property_count: 2
  slug: user-pools-set-log-delivery-configuration-request
- name: SetLogDeliveryConfigurationResponse
  property_count: 1
  slug: user-pools-set-log-delivery-configuration-response
- name: SetRiskConfigurationRequest
  property_count: 5
  slug: user-pools-set-risk-configuration-request
- name: SetRiskConfigurationResponse
  property_count: 1
  slug: user-pools-set-risk-configuration-response
- name: SetUICustomizationRequest
  property_count: 4
  slug: user-pools-set-ui-customization-request
- name: SetUICustomizationResponse
  property_count: 1
  slug: user-pools-set-ui-customization-response
- name: SetUserMFAPreferenceRequest
  property_count: 3
  slug: user-pools-set-user-mfa-preference-request
- name: SetUserMFAPreferenceResponse
  property_count: 0
  slug: user-pools-set-user-mfa-preference-response
- name: SetUserPoolMfaConfigRequest
  property_count: 4
  slug: user-pools-set-user-pool-mfa-config-request
- name: SetUserPoolMfaConfigResponse
  property_count: 3
  slug: user-pools-set-user-pool-mfa-config-response
- name: SetUserSettingsRequest
  property_count: 2
  slug: user-pools-set-user-settings-request
- name: SetUserSettingsResponse
  property_count: 0
  slug: user-pools-set-user-settings-response
- name: SignUpRequest
  property_count: 9
  slug: user-pools-sign-up-request
- name: SignUpResponse
  property_count: 3
  slug: user-pools-sign-up-response
- name: SkippedIPRangeListType
  property_count: 0
  slug: user-pools-skipped-ip-range-list-type
- name: SmsConfigurationType
  property_count: 3
  slug: user-pools-sms-configuration-type
- name: SmsMfaConfigType
  property_count: 2
  slug: user-pools-sms-mfa-config-type
- name: SMSMfaSettingsType
  property_count: 2
  slug: user-pools-sms-mfa-settings-type
- name: SmsVerificationMessageType
  property_count: 0
  slug: user-pools-sms-verification-message-type
- name: SoftwareTokenMfaConfigType
  property_count: 1
  slug: user-pools-software-token-mfa-config-type
- name: SoftwareTokenMfaSettingsType
  property_count: 2
  slug: user-pools-software-token-mfa-settings-type
- name: SoftwareTokenMFAUserCodeType
  property_count: 0
  slug: user-pools-software-token-mfa-user-code-type
- name: StartUserImportJobRequest
  property_count: 2
  slug: user-pools-start-user-import-job-request
- name: StartUserImportJobResponse
  property_count: 1
  slug: user-pools-start-user-import-job-response
- name: StatusType
  property_count: 0
  slug: user-pools-status-type
- name: StopUserImportJobRequest
  property_count: 2
  slug: user-pools-stop-user-import-job-request
- name: StopUserImportJobResponse
  property_count: 1
  slug: user-pools-stop-user-import-job-response
- name: StringAttributeConstraintsType
  property_count: 2
  slug: user-pools-string-attribute-constraints-type
- name: StringType
  property_count: 0
  slug: user-pools-string-type
- name: SupportedIdentityProvidersListType
  property_count: 0
  slug: user-pools-supported-identity-providers-list-type
- name: TagKeysType
  property_count: 0
  slug: user-pools-tag-keys-type
- name: TagResourceRequest
  property_count: 2
  slug: user-pools-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: user-pools-tag-resource-response
- name: TagValueType
  property_count: 0
  slug: user-pools-tag-value-type
- name: TemporaryPasswordValidityDaysType
  property_count: 0
  slug: user-pools-temporary-password-validity-days-type
- name: TimeUnitsType
  property_count: 0
  slug: user-pools-time-units-type
- name: TokenModelType
  property_count: 0
  slug: user-pools-token-model-type
- name: TokenValidityUnitsType
  property_count: 3
  slug: user-pools-token-validity-units-type
- name: UICustomizationType
  property_count: 7
  slug: user-pools-ui-customization-type
- name: UntagResourceRequest
  property_count: 2
  slug: user-pools-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: user-pools-untag-resource-response
- name: UpdateAuthEventFeedbackRequest
  property_count: 5
  slug: user-pools-update-auth-event-feedback-request
- name: UpdateAuthEventFeedbackResponse
  property_count: 0
  slug: user-pools-update-auth-event-feedback-response
- name: UpdateDeviceStatusRequest
  property_count: 3
  slug: user-pools-update-device-status-request
- name: UpdateDeviceStatusResponse
  property_count: 0
  slug: user-pools-update-device-status-response
- name: UpdateGroupRequest
  property_count: 5
  slug: user-pools-update-group-request
- name: UpdateGroupResponse
  property_count: 1
  slug: user-pools-update-group-response
- name: UpdateIdentityProviderRequest
  property_count: 5
  slug: user-pools-update-identity-provider-request
- name: UpdateIdentityProviderResponse
  property_count: 1
  slug: user-pools-update-identity-provider-response
- name: UpdateResourceServerRequest
  property_count: 4
  slug: user-pools-update-resource-server-request
- name: UpdateResourceServerResponse
  property_count: 1
  slug: user-pools-update-resource-server-response
- name: UpdateUserAttributesRequest
  property_count: 3
  slug: user-pools-update-user-attributes-request
- name: UpdateUserAttributesResponse
  property_count: 1
  slug: user-pools-update-user-attributes-response
- name: UpdateUserPoolClientRequest
  property_count: 22
  slug: user-pools-update-user-pool-client-request
- name: UpdateUserPoolClientResponse
  property_count: 1
  slug: user-pools-update-user-pool-client-response
- name: UpdateUserPoolDomainRequest
  property_count: 3
  slug: user-pools-update-user-pool-domain-request
- name: UpdateUserPoolDomainResponse
  property_count: 1
  slug: user-pools-update-user-pool-domain-response
- name: UpdateUserPoolRequest
  property_count: 19
  slug: user-pools-update-user-pool-request
- name: UpdateUserPoolResponse
  property_count: 0
  slug: user-pools-update-user-pool-response
- name: UserAttributeUpdateSettingsType
  property_count: 1
  slug: user-pools-user-attribute-update-settings-type
- name: UserContextDataType
  property_count: 2
  slug: user-pools-user-context-data-type
- name: UserFilterType
  property_count: 0
  slug: user-pools-user-filter-type
- name: UserImportJobIdType
  property_count: 0
  slug: user-pools-user-import-job-id-type
- name: UserImportJobNameType
  property_count: 0
  slug: user-pools-user-import-job-name-type
- name: UserImportJobStatusType
  property_count: 0
  slug: user-pools-user-import-job-status-type
- name: UserImportJobType
  property_count: 13
  slug: user-pools-user-import-job-type
- name: UserImportJobsListType
  property_count: 0
  slug: user-pools-user-import-jobs-list-type
- name: UserMFASettingListType
  property_count: 0
  slug: user-pools-user-mfa-setting-list-type
- name: UserPoolAddOnsType
  property_count: 1
  slug: user-pools-user-pool-add-ons-type
- name: UserPoolClientDescription
  property_count: 3
  slug: user-pools-user-pool-client-description
- name: UserPoolClientListType
  property_count: 0
  slug: user-pools-user-pool-client-list-type
- name: UserPoolClientType
  property_count: 25
  slug: user-pools-user-pool-client-type
- name: UserPoolDescriptionType
  property_count: 6
  slug: user-pools-user-pool-description-type
- name: UserPoolIdType
  property_count: 0
  slug: user-pools-user-pool-id-type
- name: UserPoolListType
  property_count: 0
  slug: user-pools-user-pool-list-type
- name: UserPoolMfaType
  property_count: 0
  slug: user-pools-user-pool-mfa-type
- name: UserPoolNameType
  property_count: 0
  slug: user-pools-user-pool-name-type
- name: UserPoolPolicyType
  property_count: 1
  slug: user-pools-user-pool-policy-type
- name: UserPoolTagsListType
  property_count: 0
  slug: user-pools-user-pool-tags-list-type
- name: UserPoolTagsType
  property_count: 0
  slug: user-pools-user-pool-tags-type
- name: UserPoolType
  property_count: 33
  slug: user-pools-user-pool-type
- name: UserStatusType
  property_count: 0
  slug: user-pools-user-status-type
- name: UserType
  property_count: 7
  slug: user-pools-user-type
- name: UsernameAttributeType
  property_count: 0
  slug: user-pools-username-attribute-type
- name: UsernameAttributesListType
  property_count: 0
  slug: user-pools-username-attributes-list-type
- name: UsernameConfigurationType
  property_count: 1
  slug: user-pools-username-configuration-type
- name: UsernameType
  property_count: 0
  slug: user-pools-username-type
- name: UsersListType
  property_count: 0
  slug: user-pools-users-list-type
- name: VerificationMessageTemplateType
  property_count: 6
  slug: user-pools-verification-message-template-type
- name: VerifiedAttributeType
  property_count: 0
  slug: user-pools-verified-attribute-type
- name: VerifiedAttributesListType
  property_count: 0
  slug: user-pools-verified-attributes-list-type
- name: VerifySoftwareTokenRequest
  property_count: 4
  slug: user-pools-verify-software-token-request
- name: VerifySoftwareTokenResponse
  property_count: 2
  slug: user-pools-verify-software-token-response
- name: VerifySoftwareTokenResponseType
  property_count: 0
  slug: user-pools-verify-software-token-response-type
- name: VerifyUserAttributeRequest
  property_count: 3
  slug: user-pools-verify-user-attribute-request
- name: VerifyUserAttributeResponse
  property_count: 0
  slug: user-pools-verify-user-attribute-response
- name: WrappedBooleanType
  property_count: 0
  slug: user-pools-wrapped-boolean-type
json_structures:
- name: Amazon Cognito User Pool Structure
  property_count: 16
  slug: amazon-cognito-user-pool-structure
- name: Identity Pools Access Key String Structure
  property_count: 0
  slug: identity-pools-access-key-string-structure
- name: Identity Pools Account Id Structure
  property_count: 0
  slug: identity-pools-account-id-structure
- name: Identity Pools Ambiguous Role Resolution Type Structure
  property_count: 0
  slug: identity-pools-ambiguous-role-resolution-type-structure
- name: Identity Pools Arn String Structure
  property_count: 0
  slug: identity-pools-arn-string-structure
- name: Identity Pools Claim Name Structure
  property_count: 0
  slug: identity-pools-claim-name-structure
- name: Identity Pools Claim Value Structure
  property_count: 0
  slug: identity-pools-claim-value-structure
- name: Identity Pools Classic Flow Structure
  property_count: 0
  slug: identity-pools-classic-flow-structure
- name: Identity Pools Cognito Identity Provider Client Id Structure
  property_count: 0
  slug: identity-pools-cognito-identity-provider-client-id-structure
- name: Identity Pools Cognito Identity Provider List Structure
  property_count: 0
  slug: identity-pools-cognito-identity-provider-list-structure
- name: Identity Pools Cognito Identity Provider Name Structure
  property_count: 0
  slug: identity-pools-cognito-identity-provider-name-structure
- name: Identity Pools Cognito Identity Provider Structure
  property_count: 3
  slug: identity-pools-cognito-identity-provider-structure
- name: Identity Pools Cognito Identity Provider Token Check Structure
  property_count: 0
  slug: identity-pools-cognito-identity-provider-token-check-structure
- name: Identity Pools Create Identity Pool Input Structure
  property_count: 9
  slug: identity-pools-create-identity-pool-input-structure
- name: Identity Pools Credentials Structure
  property_count: 4
  slug: identity-pools-credentials-structure
- name: Identity Pools Date Type Structure
  property_count: 0
  slug: identity-pools-date-type-structure
- name: Identity Pools Delete Identities Input Structure
  property_count: 1
  slug: identity-pools-delete-identities-input-structure
- name: Identity Pools Delete Identities Response Structure
  property_count: 1
  slug: identity-pools-delete-identities-response-structure
- name: Identity Pools Delete Identity Pool Input Structure
  property_count: 1
  slug: identity-pools-delete-identity-pool-input-structure
- name: Identity Pools Describe Identity Input Structure
  property_count: 1
  slug: identity-pools-describe-identity-input-structure
- name: Identity Pools Describe Identity Pool Input Structure
  property_count: 1
  slug: identity-pools-describe-identity-pool-input-structure
- name: Identity Pools Developer Provider Name Structure
  property_count: 0
  slug: identity-pools-developer-provider-name-structure
- name: Identity Pools Developer User Identifier List Structure
  property_count: 0
  slug: identity-pools-developer-user-identifier-list-structure
- name: Identity Pools Developer User Identifier Structure
  property_count: 0
  slug: identity-pools-developer-user-identifier-structure
- name: Identity Pools Get Credentials For Identity Input Structure
  property_count: 3
  slug: identity-pools-get-credentials-for-identity-input-structure
- name: Identity Pools Get Credentials For Identity Response Structure
  property_count: 2
  slug: identity-pools-get-credentials-for-identity-response-structure
- name: Identity Pools Get Id Input Structure
  property_count: 3
  slug: identity-pools-get-id-input-structure
- name: Identity Pools Get Id Response Structure
  property_count: 1
  slug: identity-pools-get-id-response-structure
- name: Identity Pools Get Identity Pool Roles Input Structure
  property_count: 1
  slug: identity-pools-get-identity-pool-roles-input-structure
- name: Identity Pools Get Identity Pool Roles Response Structure
  property_count: 3
  slug: identity-pools-get-identity-pool-roles-response-structure
- name: Identity Pools Get Open Id Token For Developer Identity Input Structure
  property_count: 5
  slug: identity-pools-get-open-id-token-for-developer-identity-input-structure
- name: Identity Pools Get Open Id Token For Developer Identity Response Structure
  property_count: 2
  slug: identity-pools-get-open-id-token-for-developer-identity-response-structure
- name: Identity Pools Get Open Id Token Input Structure
  property_count: 2
  slug: identity-pools-get-open-id-token-input-structure
- name: Identity Pools Get Open Id Token Response Structure
  property_count: 2
  slug: identity-pools-get-open-id-token-response-structure
- name: Identity Pools Get Principal Tag Attribute Map Input Structure
  property_count: 2
  slug: identity-pools-get-principal-tag-attribute-map-input-structure
- name: Identity Pools Get Principal Tag Attribute Map Response Structure
  property_count: 4
  slug: identity-pools-get-principal-tag-attribute-map-response-structure
- name: Identity Pools Hide Disabled Structure
  property_count: 0
  slug: identity-pools-hide-disabled-structure
- name: Identity Pools Identities List Structure
  property_count: 0
  slug: identity-pools-identities-list-structure
- name: Identity Pools Identity Description Structure
  property_count: 4
  slug: identity-pools-identity-description-structure
- name: Identity Pools Identity Id List Structure
  property_count: 0
  slug: identity-pools-identity-id-list-structure
- name: Identity Pools Identity Id Structure
  property_count: 0
  slug: identity-pools-identity-id-structure
- name: Identity Pools Identity Pool Id Structure
  property_count: 0
  slug: identity-pools-identity-pool-id-structure
- name: Identity Pools Identity Pool Name Structure
  property_count: 0
  slug: identity-pools-identity-pool-name-structure
- name: Identity Pools Identity Pool Short Description Structure
  property_count: 2
  slug: identity-pools-identity-pool-short-description-structure
- name: Identity Pools Identity Pool Structure
  property_count: 10
  slug: identity-pools-identity-pool-structure
- name: Identity Pools Identity Pool Tags List Type Structure
  property_count: 0
  slug: identity-pools-identity-pool-tags-list-type-structure
- name: Identity Pools Identity Pool Tags Type Structure
  property_count: 0
  slug: identity-pools-identity-pool-tags-type-structure
- name: Identity Pools Identity Pool Unauthenticated Structure
  property_count: 0
  slug: identity-pools-identity-pool-unauthenticated-structure
- name: Identity Pools Identity Pools List Structure
  property_count: 0
  slug: identity-pools-identity-pools-list-structure
- name: Identity Pools Identity Provider Id Structure
  property_count: 0
  slug: identity-pools-identity-provider-id-structure
- name: Identity Pools Identity Provider Name Structure
  property_count: 0
  slug: identity-pools-identity-provider-name-structure
- name: Identity Pools Identity Provider Token Structure
  property_count: 0
  slug: identity-pools-identity-provider-token-structure
- name: Identity Pools Identity Providers Structure
  property_count: 0
  slug: identity-pools-identity-providers-structure
- name: Identity Pools List Identities Input Structure
  property_count: 4
  slug: identity-pools-list-identities-input-structure
- name: Identity Pools List Identities Response Structure
  property_count: 3
  slug: identity-pools-list-identities-response-structure
- name: Identity Pools List Identity Pools Input Structure
  property_count: 2
  slug: identity-pools-list-identity-pools-input-structure
- name: Identity Pools List Identity Pools Response Structure
  property_count: 2
  slug: identity-pools-list-identity-pools-response-structure
- name: Identity Pools List Tags For Resource Input Structure
  property_count: 1
  slug: identity-pools-list-tags-for-resource-input-structure
- name: Identity Pools List Tags For Resource Response Structure
  property_count: 1
  slug: identity-pools-list-tags-for-resource-response-structure
- name: Identity Pools Logins List Structure
  property_count: 0
  slug: identity-pools-logins-list-structure
- name: Identity Pools Logins Map Structure
  property_count: 0
  slug: identity-pools-logins-map-structure
- name: Identity Pools Lookup Developer Identity Input Structure
  property_count: 5
  slug: identity-pools-lookup-developer-identity-input-structure
- name: Identity Pools Lookup Developer Identity Response Structure
  property_count: 3
  slug: identity-pools-lookup-developer-identity-response-structure
- name: Identity Pools Mapping Rule Match Type Structure
  property_count: 0
  slug: identity-pools-mapping-rule-match-type-structure
- name: Identity Pools Mapping Rule Structure
  property_count: 4
  slug: identity-pools-mapping-rule-structure
- name: Identity Pools Mapping Rules List Structure
  property_count: 0
  slug: identity-pools-mapping-rules-list-structure
- name: Identity Pools Merge Developer Identities Input Structure
  property_count: 4
  slug: identity-pools-merge-developer-identities-input-structure
- name: Identity Pools Merge Developer Identities Response Structure
  property_count: 1
  slug: identity-pools-merge-developer-identities-response-structure
- name: Identity Pools Oidc Provider List Structure
  property_count: 0
  slug: identity-pools-oidc-provider-list-structure
- name: Identity Pools Oidc Token Structure
  property_count: 0
  slug: identity-pools-oidc-token-structure
- name: Identity Pools Pagination Key Structure
  property_count: 0
  slug: identity-pools-pagination-key-structure
- name: Identity Pools Principal Tag Id Structure
  property_count: 0
  slug: identity-pools-principal-tag-id-structure
- name: Identity Pools Principal Tag Value Structure
  property_count: 0
  slug: identity-pools-principal-tag-value-structure
- name: Identity Pools Principal Tags Structure
  property_count: 0
  slug: identity-pools-principal-tags-structure
- name: Identity Pools Query Limit Structure
  property_count: 0
  slug: identity-pools-query-limit-structure
- name: Identity Pools Role Mapping Map Structure
  property_count: 0
  slug: identity-pools-role-mapping-map-structure
- name: Identity Pools Role Mapping Structure
  property_count: 3
  slug: identity-pools-role-mapping-structure
- name: Identity Pools Role Mapping Type Structure
  property_count: 0
  slug: identity-pools-role-mapping-type-structure
- name: Identity Pools Role Type Structure
  property_count: 0
  slug: identity-pools-role-type-structure
- name: Identity Pools Roles Map Structure
  property_count: 0
  slug: identity-pools-roles-map-structure
- name: Identity Pools Rules Configuration Type Structure
  property_count: 1
  slug: identity-pools-rules-configuration-type-structure
- name: Identity Pools Saml Provider List Structure
  property_count: 0
  slug: identity-pools-saml-provider-list-structure
- name: Identity Pools Secret Key String Structure
  property_count: 0
  slug: identity-pools-secret-key-string-structure
- name: Identity Pools Session Token String Structure
  property_count: 0
  slug: identity-pools-session-token-string-structure
- name: Identity Pools Set Identity Pool Roles Input Structure
  property_count: 3
  slug: identity-pools-set-identity-pool-roles-input-structure
- name: Identity Pools Set Principal Tag Attribute Map Input Structure
  property_count: 4
  slug: identity-pools-set-principal-tag-attribute-map-input-structure
- name: Identity Pools Set Principal Tag Attribute Map Response Structure
  property_count: 4
  slug: identity-pools-set-principal-tag-attribute-map-response-structure
- name: Identity Pools Tag Keys Type Structure
  property_count: 0
  slug: identity-pools-tag-keys-type-structure
- name: Identity Pools Tag Resource Input Structure
  property_count: 2
  slug: identity-pools-tag-resource-input-structure
- name: Identity Pools Tag Resource Response Structure
  property_count: 0
  slug: identity-pools-tag-resource-response-structure
- name: Identity Pools Tag Value Type Structure
  property_count: 0
  slug: identity-pools-tag-value-type-structure
- name: Identity Pools Token Duration Structure
  property_count: 0
  slug: identity-pools-token-duration-structure
- name: Identity Pools Unlink Developer Identity Input Structure
  property_count: 4
  slug: identity-pools-unlink-developer-identity-input-structure
- name: Identity Pools Unlink Identity Input Structure
  property_count: 3
  slug: identity-pools-unlink-identity-input-structure
- name: Identity Pools Unprocessed Identity Id List Structure
  property_count: 0
  slug: identity-pools-unprocessed-identity-id-list-structure
- name: Identity Pools Unprocessed Identity Id Structure
  property_count: 2
  slug: identity-pools-unprocessed-identity-id-structure
- name: Identity Pools Untag Resource Input Structure
  property_count: 2
  slug: identity-pools-untag-resource-input-structure
- name: Identity Pools Untag Resource Response Structure
  property_count: 0
  slug: identity-pools-untag-resource-response-structure
- name: Identity Pools Use Defaults Structure
  property_count: 0
  slug: identity-pools-use-defaults-structure
- name: User Pools Access Token Validity Type Structure
  property_count: 0
  slug: user-pools-access-token-validity-type-structure
- name: User Pools Account Recovery Setting Type Structure
  property_count: 1
  slug: user-pools-account-recovery-setting-type-structure
- name: User Pools Account Takeover Action Notify Type Structure
  property_count: 0
  slug: user-pools-account-takeover-action-notify-type-structure
- name: User Pools Account Takeover Action Type Structure
  property_count: 2
  slug: user-pools-account-takeover-action-type-structure
- name: User Pools Account Takeover Actions Type Structure
  property_count: 3
  slug: user-pools-account-takeover-actions-type-structure
- name: User Pools Account Takeover Event Action Type Structure
  property_count: 0
  slug: user-pools-account-takeover-event-action-type-structure
- name: User Pools Account Takeover Risk Configuration Type Structure
  property_count: 2
  slug: user-pools-account-takeover-risk-configuration-type-structure
- name: User Pools Add Custom Attributes Request Structure
  property_count: 2
  slug: user-pools-add-custom-attributes-request-structure
- name: User Pools Add Custom Attributes Response Structure
  property_count: 0
  slug: user-pools-add-custom-attributes-response-structure
- name: User Pools Admin Add User To Group Request Structure
  property_count: 3
  slug: user-pools-admin-add-user-to-group-request-structure
- name: User Pools Admin Confirm Sign Up Request Structure
  property_count: 3
  slug: user-pools-admin-confirm-sign-up-request-structure
- name: User Pools Admin Confirm Sign Up Response Structure
  property_count: 0
  slug: user-pools-admin-confirm-sign-up-response-structure
- name: User Pools Admin Create User Config Type Structure
  property_count: 3
  slug: user-pools-admin-create-user-config-type-structure
- name: User Pools Admin Create User Request Structure
  property_count: 9
  slug: user-pools-admin-create-user-request-structure
- name: User Pools Admin Create User Response Structure
  property_count: 1
  slug: user-pools-admin-create-user-response-structure
- name: User Pools Admin Create User Unused Account Validity Days Type Structure
  property_count: 0
  slug: user-pools-admin-create-user-unused-account-validity-days-type-structure
- name: User Pools Admin Delete User Attributes Request Structure
  property_count: 3
  slug: user-pools-admin-delete-user-attributes-request-structure
- name: User Pools Admin Delete User Attributes Response Structure
  property_count: 0
  slug: user-pools-admin-delete-user-attributes-response-structure
- name: User Pools Admin Delete User Request Structure
  property_count: 2
  slug: user-pools-admin-delete-user-request-structure
- name: User Pools Admin Disable Provider For User Request Structure
  property_count: 2
  slug: user-pools-admin-disable-provider-for-user-request-structure
- name: User Pools Admin Disable Provider For User Response Structure
  property_count: 0
  slug: user-pools-admin-disable-provider-for-user-response-structure
- name: User Pools Admin Disable User Request Structure
  property_count: 2
  slug: user-pools-admin-disable-user-request-structure
- name: User Pools Admin Disable User Response Structure
  property_count: 0
  slug: user-pools-admin-disable-user-response-structure
- name: User Pools Admin Enable User Request Structure
  property_count: 2
  slug: user-pools-admin-enable-user-request-structure
- name: User Pools Admin Enable User Response Structure
  property_count: 0
  slug: user-pools-admin-enable-user-response-structure
- name: User Pools Admin Forget Device Request Structure
  property_count: 3
  slug: user-pools-admin-forget-device-request-structure
- name: User Pools Admin Get Device Request Structure
  property_count: 3
  slug: user-pools-admin-get-device-request-structure
- name: User Pools Admin Get Device Response Structure
  property_count: 1
  slug: user-pools-admin-get-device-response-structure
- name: User Pools Admin Get User Request Structure
  property_count: 2
  slug: user-pools-admin-get-user-request-structure
- name: User Pools Admin Get User Response Structure
  property_count: 9
  slug: user-pools-admin-get-user-response-structure
- name: User Pools Admin Initiate Auth Request Structure
  property_count: 7
  slug: user-pools-admin-initiate-auth-request-structure
- name: User Pools Admin Initiate Auth Response Structure
  property_count: 4
  slug: user-pools-admin-initiate-auth-response-structure
- name: User Pools Admin Link Provider For User Request Structure
  property_count: 3
  slug: user-pools-admin-link-provider-for-user-request-structure
- name: User Pools Admin Link Provider For User Response Structure
  property_count: 0
  slug: user-pools-admin-link-provider-for-user-response-structure
- name: User Pools Admin List Devices Request Structure
  property_count: 4
  slug: user-pools-admin-list-devices-request-structure
- name: User Pools Admin List Devices Response Structure
  property_count: 2
  slug: user-pools-admin-list-devices-response-structure
- name: User Pools Admin List Groups For User Request Structure
  property_count: 4
  slug: user-pools-admin-list-groups-for-user-request-structure
- name: User Pools Admin List Groups For User Response Structure
  property_count: 2
  slug: user-pools-admin-list-groups-for-user-response-structure
- name: User Pools Admin List User Auth Events Request Structure
  property_count: 4
  slug: user-pools-admin-list-user-auth-events-request-structure
- name: User Pools Admin List User Auth Events Response Structure
  property_count: 2
  slug: user-pools-admin-list-user-auth-events-response-structure
- name: User Pools Admin Remove User From Group Request Structure
  property_count: 3
  slug: user-pools-admin-remove-user-from-group-request-structure
- name: User Pools Admin Reset User Password Request Structure
  property_count: 3
  slug: user-pools-admin-reset-user-password-request-structure
- name: User Pools Admin Reset User Password Response Structure
  property_count: 0
  slug: user-pools-admin-reset-user-password-response-structure
- name: User Pools Admin Respond To Auth Challenge Request Structure
  property_count: 8
  slug: user-pools-admin-respond-to-auth-challenge-request-structure
- name: User Pools Admin Respond To Auth Challenge Response Structure
  property_count: 4
  slug: user-pools-admin-respond-to-auth-challenge-response-structure
- name: User Pools Admin Set User Mfa Preference Request Structure
  property_count: 4
  slug: user-pools-admin-set-user-mfa-preference-request-structure
- name: User Pools Admin Set User Mfa Preference Response Structure
  property_count: 0
  slug: user-pools-admin-set-user-mfa-preference-response-structure
- name: User Pools Admin Set User Password Request Structure
  property_count: 4
  slug: user-pools-admin-set-user-password-request-structure
- name: User Pools Admin Set User Password Response Structure
  property_count: 0
  slug: user-pools-admin-set-user-password-response-structure
- name: User Pools Admin Set User Settings Request Structure
  property_count: 3
  slug: user-pools-admin-set-user-settings-request-structure
- name: User Pools Admin Set User Settings Response Structure
  property_count: 0
  slug: user-pools-admin-set-user-settings-response-structure
- name: User Pools Admin Update Auth Event Feedback Request Structure
  property_count: 4
  slug: user-pools-admin-update-auth-event-feedback-request-structure
- name: User Pools Admin Update Auth Event Feedback Response Structure
  property_count: 0
  slug: user-pools-admin-update-auth-event-feedback-response-structure
- name: User Pools Admin Update Device Status Request Structure
  property_count: 4
  slug: user-pools-admin-update-device-status-request-structure
- name: User Pools Admin Update Device Status Response Structure
  property_count: 0
  slug: user-pools-admin-update-device-status-response-structure
- name: User Pools Admin Update User Attributes Request Structure
  property_count: 4
  slug: user-pools-admin-update-user-attributes-request-structure
- name: User Pools Admin Update User Attributes Response Structure
  property_count: 0
  slug: user-pools-admin-update-user-attributes-response-structure
- name: User Pools Admin User Global Sign Out Request Structure
  property_count: 2
  slug: user-pools-admin-user-global-sign-out-request-structure
- name: User Pools Admin User Global Sign Out Response Structure
  property_count: 0
  slug: user-pools-admin-user-global-sign-out-response-structure
- name: User Pools Advanced Security Mode Type Structure
  property_count: 0
  slug: user-pools-advanced-security-mode-type-structure
- name: User Pools Alias Attribute Type Structure
  property_count: 0
  slug: user-pools-alias-attribute-type-structure
- name: User Pools Alias Attributes List Type Structure
  property_count: 0
  slug: user-pools-alias-attributes-list-type-structure
- name: User Pools Analytics Configuration Type Structure
  property_count: 5
  slug: user-pools-analytics-configuration-type-structure
- name: User Pools Analytics Metadata Type Structure
  property_count: 1
  slug: user-pools-analytics-metadata-type-structure
- name: User Pools Arn Type Structure
  property_count: 0
  slug: user-pools-arn-type-structure
- name: User Pools Associate Software Token Request Structure
  property_count: 2
  slug: user-pools-associate-software-token-request-structure
- name: User Pools Associate Software Token Response Structure
  property_count: 2
  slug: user-pools-associate-software-token-response-structure
- name: User Pools Attribute Data Type Structure
  property_count: 0
  slug: user-pools-attribute-data-type-structure
- name: User Pools Attribute List Type Structure
  property_count: 0
  slug: user-pools-attribute-list-type-structure
- name: User Pools Attribute Mapping Key Type Structure
  property_count: 0
  slug: user-pools-attribute-mapping-key-type-structure
- name: User Pools Attribute Mapping Type Structure
  property_count: 0
  slug: user-pools-attribute-mapping-type-structure
- name: User Pools Attribute Name List Type Structure
  property_count: 0
  slug: user-pools-attribute-name-list-type-structure
- name: User Pools Attribute Name Type Structure
  property_count: 0
  slug: user-pools-attribute-name-type-structure
- name: User Pools Attribute Type Structure
  property_count: 2
  slug: user-pools-attribute-type-structure
- name: User Pools Attribute Value Type Structure
  property_count: 0
  slug: user-pools-attribute-value-type-structure
- name: User Pools Attributes Require Verification Before Update Type Structure
  property_count: 0
  slug: user-pools-attributes-require-verification-before-update-type-structure
- name: User Pools Auth Event Type Structure
  property_count: 8
  slug: user-pools-auth-event-type-structure
- name: User Pools Auth Events Type Structure
  property_count: 0
  slug: user-pools-auth-events-type-structure
- name: User Pools Auth Flow Type Structure
  property_count: 0
  slug: user-pools-auth-flow-type-structure
- name: User Pools Auth Parameters Type Structure
  property_count: 0
  slug: user-pools-auth-parameters-type-structure
- name: User Pools Auth Session Validity Type Structure
  property_count: 0
  slug: user-pools-auth-session-validity-type-structure
- name: User Pools Authentication Result Type Structure
  property_count: 6
  slug: user-pools-authentication-result-type-structure
- name: User Pools Aws Account Id Type Structure
  property_count: 0
  slug: user-pools-aws-account-id-type-structure
- name: User Pools Blocked Ip Range List Type Structure
  property_count: 0
  slug: user-pools-blocked-ip-range-list-type-structure
- name: User Pools Boolean Type Structure
  property_count: 0
  slug: user-pools-boolean-type-structure
- name: User Pools Callback Ur Ls List Type Structure
  property_count: 0
  slug: user-pools-callback-ur-ls-list-type-structure
- name: User Pools Challenge Name Structure
  property_count: 0
  slug: user-pools-challenge-name-structure
- name: User Pools Challenge Name Type Structure
  property_count: 0
  slug: user-pools-challenge-name-type-structure
- name: User Pools Challenge Parameters Type Structure
  property_count: 0
  slug: user-pools-challenge-parameters-type-structure
- name: User Pools Challenge Response List Type Structure
  property_count: 0
  slug: user-pools-challenge-response-list-type-structure
- name: User Pools Challenge Response Structure
  property_count: 0
  slug: user-pools-challenge-response-structure
- name: User Pools Challenge Response Type Structure
  property_count: 2
  slug: user-pools-challenge-response-type-structure
- name: User Pools Challenge Responses Type Structure
  property_count: 0
  slug: user-pools-challenge-responses-type-structure
- name: User Pools Change Password Request Structure
  property_count: 3
  slug: user-pools-change-password-request-structure
- name: User Pools Change Password Response Structure
  property_count: 0
  slug: user-pools-change-password-response-structure
- name: User Pools Client Id Type Structure
  property_count: 0
  slug: user-pools-client-id-type-structure
- name: User Pools Client Metadata Type Structure
  property_count: 0
  slug: user-pools-client-metadata-type-structure
- name: User Pools Client Name Type Structure
  property_count: 0
  slug: user-pools-client-name-type-structure
- name: User Pools Client Permission List Type Structure
  property_count: 0
  slug: user-pools-client-permission-list-type-structure
- name: User Pools Client Permission Type Structure
  property_count: 0
  slug: user-pools-client-permission-type-structure
- name: User Pools Client Secret Type Structure
  property_count: 0
  slug: user-pools-client-secret-type-structure
- name: User Pools Cloud Watch Logs Configuration Type Structure
  property_count: 1
  slug: user-pools-cloud-watch-logs-configuration-type-structure
- name: User Pools Code Delivery Details List Type Structure
  property_count: 0
  slug: user-pools-code-delivery-details-list-type-structure
- name: User Pools Code Delivery Details Type Structure
  property_count: 3
  slug: user-pools-code-delivery-details-type-structure
- name: User Pools Completion Message Type Structure
  property_count: 0
  slug: user-pools-completion-message-type-structure
- name: User Pools Compromised Credentials Actions Type Structure
  property_count: 1
  slug: user-pools-compromised-credentials-actions-type-structure
- name: User Pools Compromised Credentials Event Action Type Structure
  property_count: 0
  slug: user-pools-compromised-credentials-event-action-type-structure
- name: User Pools Compromised Credentials Risk Configuration Type Structure
  property_count: 2
  slug: user-pools-compromised-credentials-risk-configuration-type-structure
- name: User Pools Confirm Device Request Structure
  property_count: 4
  slug: user-pools-confirm-device-request-structure
- name: User Pools Confirm Device Response Structure
  property_count: 1
  slug: user-pools-confirm-device-response-structure
- name: User Pools Confirm Forgot Password Request Structure
  property_count: 8
  slug: user-pools-confirm-forgot-password-request-structure
- name: User Pools Confirm Forgot Password Response Structure
  property_count: 0
  slug: user-pools-confirm-forgot-password-response-structure
- name: User Pools Confirm Sign Up Request Structure
  property_count: 8
  slug: user-pools-confirm-sign-up-request-structure
- name: User Pools Confirm Sign Up Response Structure
  property_count: 0
  slug: user-pools-confirm-sign-up-response-structure
- name: User Pools Confirmation Code Type Structure
  property_count: 0
  slug: user-pools-confirmation-code-type-structure
- name: User Pools Context Data Type Structure
  property_count: 5
  slug: user-pools-context-data-type-structure
- name: User Pools Create Group Request Structure
  property_count: 5
  slug: user-pools-create-group-request-structure
- name: User Pools Create Group Response Structure
  property_count: 1
  slug: user-pools-create-group-response-structure
- name: User Pools Create Identity Provider Request Structure
  property_count: 6
  slug: user-pools-create-identity-provider-request-structure
- name: User Pools Create Identity Provider Response Structure
  property_count: 1
  slug: user-pools-create-identity-provider-response-structure
- name: User Pools Create Resource Server Request Structure
  property_count: 4
  slug: user-pools-create-resource-server-request-structure
- name: User Pools Create Resource Server Response Structure
  property_count: 1
  slug: user-pools-create-resource-server-response-structure
- name: User Pools Create User Import Job Request Structure
  property_count: 3
  slug: user-pools-create-user-import-job-request-structure
- name: User Pools Create User Import Job Response Structure
  property_count: 1
  slug: user-pools-create-user-import-job-response-structure
- name: User Pools Create User Pool Client Request Structure
  property_count: 22
  slug: user-pools-create-user-pool-client-request-structure
- name: User Pools Create User Pool Client Response Structure
  property_count: 1
  slug: user-pools-create-user-pool-client-response-structure
- name: User Pools Create User Pool Domain Request Structure
  property_count: 3
  slug: user-pools-create-user-pool-domain-request-structure
- name: User Pools Create User Pool Domain Response Structure
  property_count: 1
  slug: user-pools-create-user-pool-domain-response-structure
- name: User Pools Create User Pool Request Structure
  property_count: 23
  slug: user-pools-create-user-pool-request-structure
- name: User Pools Create User Pool Response Structure
  property_count: 1
  slug: user-pools-create-user-pool-response-structure
- name: User Pools Css Type Structure
  property_count: 0
  slug: user-pools-css-type-structure
- name: User Pools Css Version Type Structure
  property_count: 0
  slug: user-pools-css-version-type-structure
- name: User Pools Custom Attribute Name Type Structure
  property_count: 0
  slug: user-pools-custom-attribute-name-type-structure
- name: User Pools Custom Attributes List Type Structure
  property_count: 0
  slug: user-pools-custom-attributes-list-type-structure
- name: User Pools Custom Domain Config Type Structure
  property_count: 1
  slug: user-pools-custom-domain-config-type-structure
- name: User Pools Custom Email Lambda Version Config Type Structure
  property_count: 2
  slug: user-pools-custom-email-lambda-version-config-type-structure
- name: User Pools Custom Email Sender Lambda Version Type Structure
  property_count: 0
  slug: user-pools-custom-email-sender-lambda-version-type-structure
- name: User Pools Custom Sms Lambda Version Config Type Structure
  property_count: 2
  slug: user-pools-custom-sms-lambda-version-config-type-structure
- name: User Pools Custom Sms Sender Lambda Version Type Structure
  property_count: 0
  slug: user-pools-custom-sms-sender-lambda-version-type-structure
- name: User Pools Date Type Structure
  property_count: 0
  slug: user-pools-date-type-structure
- name: User Pools Default Email Option Type Structure
  property_count: 0
  slug: user-pools-default-email-option-type-structure
- name: User Pools Delete Group Request Structure
  property_count: 2
  slug: user-pools-delete-group-request-structure
- name: User Pools Delete Identity Provider Request Structure
  property_count: 2
  slug: user-pools-delete-identity-provider-request-structure
- name: User Pools Delete Resource Server Request Structure
  property_count: 2
  slug: user-pools-delete-resource-server-request-structure
- name: User Pools Delete User Attributes Request Structure
  property_count: 2
  slug: user-pools-delete-user-attributes-request-structure
- name: User Pools Delete User Attributes Response Structure
  property_count: 0
  slug: user-pools-delete-user-attributes-response-structure
- name: User Pools Delete User Pool Client Request Structure
  property_count: 2
  slug: user-pools-delete-user-pool-client-request-structure
- name: User Pools Delete User Pool Domain Request Structure
  property_count: 2
  slug: user-pools-delete-user-pool-domain-request-structure
- name: User Pools Delete User Pool Domain Response Structure
  property_count: 0
  slug: user-pools-delete-user-pool-domain-response-structure
- name: User Pools Delete User Pool Request Structure
  property_count: 1
  slug: user-pools-delete-user-pool-request-structure
- name: User Pools Delete User Request Structure
  property_count: 1
  slug: user-pools-delete-user-request-structure
- name: User Pools Deletion Protection Type Structure
  property_count: 0
  slug: user-pools-deletion-protection-type-structure
- name: User Pools Delivery Medium List Type Structure
  property_count: 0
  slug: user-pools-delivery-medium-list-type-structure
- name: User Pools Delivery Medium Type Structure
  property_count: 0
  slug: user-pools-delivery-medium-type-structure
- name: User Pools Describe Identity Provider Request Structure
  property_count: 2
  slug: user-pools-describe-identity-provider-request-structure
- name: User Pools Describe Identity Provider Response Structure
  property_count: 1
  slug: user-pools-describe-identity-provider-response-structure
- name: User Pools Describe Resource Server Request Structure
  property_count: 2
  slug: user-pools-describe-resource-server-request-structure
- name: User Pools Describe Resource Server Response Structure
  property_count: 1
  slug: user-pools-describe-resource-server-response-structure
- name: User Pools Describe Risk Configuration Request Structure
  property_count: 2
  slug: user-pools-describe-risk-configuration-request-structure
- name: User Pools Describe Risk Configuration Response Structure
  property_count: 1
  slug: user-pools-describe-risk-configuration-response-structure
- name: User Pools Describe User Import Job Request Structure
  property_count: 2
  slug: user-pools-describe-user-import-job-request-structure
- name: User Pools Describe User Import Job Response Structure
  property_count: 1
  slug: user-pools-describe-user-import-job-response-structure
- name: User Pools Describe User Pool Client Request Structure
  property_count: 2
  slug: user-pools-describe-user-pool-client-request-structure
- name: User Pools Describe User Pool Client Response Structure
  property_count: 1
  slug: user-pools-describe-user-pool-client-response-structure
- name: User Pools Describe User Pool Domain Request Structure
  property_count: 1
  slug: user-pools-describe-user-pool-domain-request-structure
- name: User Pools Describe User Pool Domain Response Structure
  property_count: 1
  slug: user-pools-describe-user-pool-domain-response-structure
- name: User Pools Describe User Pool Request Structure
  property_count: 1
  slug: user-pools-describe-user-pool-request-structure
- name: User Pools Describe User Pool Response Structure
  property_count: 1
  slug: user-pools-describe-user-pool-response-structure
- name: User Pools Description Type Structure
  property_count: 0
  slug: user-pools-description-type-structure
- name: User Pools Device Configuration Type Structure
  property_count: 2
  slug: user-pools-device-configuration-type-structure
- name: User Pools Device Key Type Structure
  property_count: 0
  slug: user-pools-device-key-type-structure
- name: User Pools Device List Type Structure
  property_count: 0
  slug: user-pools-device-list-type-structure
- name: User Pools Device Name Type Structure
  property_count: 0
  slug: user-pools-device-name-type-structure
- name: User Pools Device Remembered Status Type Structure
  property_count: 0
  slug: user-pools-device-remembered-status-type-structure
- name: User Pools Device Secret Verifier Config Type Structure
  property_count: 2
  slug: user-pools-device-secret-verifier-config-type-structure
- name: User Pools Device Type Structure
  property_count: 5
  slug: user-pools-device-type-structure
- name: User Pools Domain Description Type Structure
  property_count: 8
  slug: user-pools-domain-description-type-structure
- name: User Pools Domain Status Type Structure
  property_count: 0
  slug: user-pools-domain-status-type-structure
- name: User Pools Domain Type Structure
  property_count: 0
  slug: user-pools-domain-type-structure
- name: User Pools Domain Version Type Structure
  property_count: 0
  slug: user-pools-domain-version-type-structure
- name: User Pools Email Address Type Structure
  property_count: 0
  slug: user-pools-email-address-type-structure
- name: User Pools Email Configuration Type Structure
  property_count: 5
  slug: user-pools-email-configuration-type-structure
- name: User Pools Email Notification Body Type Structure
  property_count: 0
  slug: user-pools-email-notification-body-type-structure
- name: User Pools Email Notification Subject Type Structure
  property_count: 0
  slug: user-pools-email-notification-subject-type-structure
- name: User Pools Email Sending Account Type Structure
  property_count: 0
  slug: user-pools-email-sending-account-type-structure
- name: User Pools Email Verification Message By Link Type Structure
  property_count: 0
  slug: user-pools-email-verification-message-by-link-type-structure
- name: User Pools Email Verification Message Type Structure
  property_count: 0
  slug: user-pools-email-verification-message-type-structure
- name: User Pools Email Verification Subject By Link Type Structure
  property_count: 0
  slug: user-pools-email-verification-subject-by-link-type-structure
- name: User Pools Email Verification Subject Type Structure
  property_count: 0
  slug: user-pools-email-verification-subject-type-structure
- name: User Pools Event Context Data Type Structure
  property_count: 5
  slug: user-pools-event-context-data-type-structure
- name: User Pools Event Feedback Type Structure
  property_count: 3
  slug: user-pools-event-feedback-type-structure
- name: User Pools Event Filter Type Structure
  property_count: 0
  slug: user-pools-event-filter-type-structure
- name: User Pools Event Filters Type Structure
  property_count: 0
  slug: user-pools-event-filters-type-structure
- name: User Pools Event Id Type Structure
  property_count: 0
  slug: user-pools-event-id-type-structure
- name: User Pools Event Response Type Structure
  property_count: 0
  slug: user-pools-event-response-type-structure
- name: User Pools Event Risk Type Structure
  property_count: 3
  slug: user-pools-event-risk-type-structure
- name: User Pools Event Source Name Structure
  property_count: 0
  slug: user-pools-event-source-name-structure
- name: User Pools Event Type Structure
  property_count: 0
  slug: user-pools-event-type-structure
- name: User Pools Explicit Auth Flows List Type Structure
  property_count: 0
  slug: user-pools-explicit-auth-flows-list-type-structure
- name: User Pools Explicit Auth Flows Type Structure
  property_count: 0
  slug: user-pools-explicit-auth-flows-type-structure
- name: User Pools Feedback Value Type Structure
  property_count: 0
  slug: user-pools-feedback-value-type-structure
- name: User Pools Force Alias Creation Structure
  property_count: 0
  slug: user-pools-force-alias-creation-structure
- name: User Pools Forget Device Request Structure
  property_count: 2
  slug: user-pools-forget-device-request-structure
- name: User Pools Forgot Password Request Structure
  property_count: 6
  slug: user-pools-forgot-password-request-structure
- name: User Pools Forgot Password Response Structure
  property_count: 1
  slug: user-pools-forgot-password-response-structure
- name: User Pools Generate Secret Structure
  property_count: 0
  slug: user-pools-generate-secret-structure
- name: User Pools Get Csv Header Request Structure
  property_count: 1
  slug: user-pools-get-csv-header-request-structure
- name: User Pools Get Csv Header Response Structure
  property_count: 2
  slug: user-pools-get-csv-header-response-structure
- name: User Pools Get Device Request Structure
  property_count: 2
  slug: user-pools-get-device-request-structure
- name: User Pools Get Device Response Structure
  property_count: 1
  slug: user-pools-get-device-response-structure
- name: User Pools Get Group Request Structure
  property_count: 2
  slug: user-pools-get-group-request-structure
- name: User Pools Get Group Response Structure
  property_count: 1
  slug: user-pools-get-group-response-structure
- name: User Pools Get Identity Provider By Identifier Request Structure
  property_count: 2
  slug: user-pools-get-identity-provider-by-identifier-request-structure
- name: User Pools Get Identity Provider By Identifier Response Structure
  property_count: 1
  slug: user-pools-get-identity-provider-by-identifier-response-structure
- name: User Pools Get Log Delivery Configuration Request Structure
  property_count: 1
  slug: user-pools-get-log-delivery-configuration-request-structure
- name: User Pools Get Log Delivery Configuration Response Structure
  property_count: 1
  slug: user-pools-get-log-delivery-configuration-response-structure
- name: User Pools Get Signing Certificate Request Structure
  property_count: 1
  slug: user-pools-get-signing-certificate-request-structure
- name: User Pools Get Signing Certificate Response Structure
  property_count: 1
  slug: user-pools-get-signing-certificate-response-structure
- name: User Pools Get Ui Customization Request Structure
  property_count: 2
  slug: user-pools-get-ui-customization-request-structure
- name: User Pools Get Ui Customization Response Structure
  property_count: 1
  slug: user-pools-get-ui-customization-response-structure
- name: User Pools Get User Attribute Verification Code Request Structure
  property_count: 3
  slug: user-pools-get-user-attribute-verification-code-request-structure
- name: User Pools Get User Attribute Verification Code Response Structure
  property_count: 1
  slug: user-pools-get-user-attribute-verification-code-response-structure
- name: User Pools Get User Pool Mfa Config Request Structure
  property_count: 1
  slug: user-pools-get-user-pool-mfa-config-request-structure
- name: User Pools Get User Pool Mfa Config Response Structure
  property_count: 3
  slug: user-pools-get-user-pool-mfa-config-response-structure
- name: User Pools Get User Request Structure
  property_count: 1
  slug: user-pools-get-user-request-structure
- name: User Pools Get User Response Structure
  property_count: 5
  slug: user-pools-get-user-response-structure
- name: User Pools Global Sign Out Request Structure
  property_count: 1
  slug: user-pools-global-sign-out-request-structure
- name: User Pools Global Sign Out Response Structure
  property_count: 0
  slug: user-pools-global-sign-out-response-structure
- name: User Pools Group List Type Structure
  property_count: 0
  slug: user-pools-group-list-type-structure
- name: User Pools Group Name Type Structure
  property_count: 0
  slug: user-pools-group-name-type-structure
- name: User Pools Group Type Structure
  property_count: 7
  slug: user-pools-group-type-structure
- name: User Pools Hex String Type Structure
  property_count: 0
  slug: user-pools-hex-string-type-structure
- name: User Pools Http Header List Structure
  property_count: 0
  slug: user-pools-http-header-list-structure
- name: User Pools Http Header Structure
  property_count: 2
  slug: user-pools-http-header-structure
- name: User Pools Id Token Validity Type Structure
  property_count: 0
  slug: user-pools-id-token-validity-type-structure
- name: User Pools Identity Provider Type Structure
  property_count: 8
  slug: user-pools-identity-provider-type-structure
- name: User Pools Identity Provider Type Type Structure
  property_count: 0
  slug: user-pools-identity-provider-type-type-structure
- name: User Pools Idp Identifier Type Structure
  property_count: 0
  slug: user-pools-idp-identifier-type-structure
- name: User Pools Idp Identifiers List Type Structure
  property_count: 0
  slug: user-pools-idp-identifiers-list-type-structure
- name: User Pools Image File Type Structure
  property_count: 0
  slug: user-pools-image-file-type-structure
- name: User Pools Image Url Type Structure
  property_count: 0
  slug: user-pools-image-url-type-structure
- name: User Pools Initiate Auth Request Structure
  property_count: 6
  slug: user-pools-initiate-auth-request-structure
- name: User Pools Initiate Auth Response Structure
  property_count: 4
  slug: user-pools-initiate-auth-response-structure
- name: User Pools Integer Type Structure
  property_count: 0
  slug: user-pools-integer-type-structure
- name: User Pools Lambda Config Type Structure
  property_count: 13
  slug: user-pools-lambda-config-type-structure
- name: User Pools List Devices Request Structure
  property_count: 3
  slug: user-pools-list-devices-request-structure
- name: User Pools List Devices Response Structure
  property_count: 2
  slug: user-pools-list-devices-response-structure
- name: User Pools List Groups Request Structure
  property_count: 3
  slug: user-pools-list-groups-request-structure
- name: User Pools List Groups Response Structure
  property_count: 2
  slug: user-pools-list-groups-response-structure
- name: User Pools List Identity Providers Request Structure
  property_count: 3
  slug: user-pools-list-identity-providers-request-structure
- name: User Pools List Identity Providers Response Structure
  property_count: 2
  slug: user-pools-list-identity-providers-response-structure
- name: User Pools List Of String Types Structure
  property_count: 0
  slug: user-pools-list-of-string-types-structure
- name: User Pools List Providers Limit Type Structure
  property_count: 0
  slug: user-pools-list-providers-limit-type-structure
- name: User Pools List Resource Servers Limit Type Structure
  property_count: 0
  slug: user-pools-list-resource-servers-limit-type-structure
- name: User Pools List Resource Servers Request Structure
  property_count: 3
  slug: user-pools-list-resource-servers-request-structure
- name: User Pools List Resource Servers Response Structure
  property_count: 2
  slug: user-pools-list-resource-servers-response-structure
- name: User Pools List Tags For Resource Request Structure
  property_count: 1
  slug: user-pools-list-tags-for-resource-request-structure
- name: User Pools List Tags For Resource Response Structure
  property_count: 1
  slug: user-pools-list-tags-for-resource-response-structure
- name: User Pools List User Import Jobs Request Structure
  property_count: 3
  slug: user-pools-list-user-import-jobs-request-structure
- name: User Pools List User Import Jobs Response Structure
  property_count: 2
  slug: user-pools-list-user-import-jobs-response-structure
- name: User Pools List User Pool Clients Request Structure
  property_count: 3
  slug: user-pools-list-user-pool-clients-request-structure
- name: User Pools List User Pool Clients Response Structure
  property_count: 2
  slug: user-pools-list-user-pool-clients-response-structure
- name: User Pools List User Pools Request Structure
  property_count: 2
  slug: user-pools-list-user-pools-request-structure
- name: User Pools List User Pools Response Structure
  property_count: 2
  slug: user-pools-list-user-pools-response-structure
- name: User Pools List Users In Group Request Structure
  property_count: 4
  slug: user-pools-list-users-in-group-request-structure
- name: User Pools List Users In Group Response Structure
  property_count: 2
  slug: user-pools-list-users-in-group-response-structure
- name: User Pools List Users Request Structure
  property_count: 5
  slug: user-pools-list-users-request-structure
- name: User Pools List Users Response Structure
  property_count: 2
  slug: user-pools-list-users-response-structure
- name: User Pools Log Configuration List Type Structure
  property_count: 0
  slug: user-pools-log-configuration-list-type-structure
- name: User Pools Log Configuration Type Structure
  property_count: 3
  slug: user-pools-log-configuration-type-structure
- name: User Pools Log Delivery Configuration Type Structure
  property_count: 2
  slug: user-pools-log-delivery-configuration-type-structure
- name: User Pools Log Level Structure
  property_count: 0
  slug: user-pools-log-level-structure
- name: User Pools Logout Ur Ls List Type Structure
  property_count: 0
  slug: user-pools-logout-ur-ls-list-type-structure
- name: User Pools Long Type Structure
  property_count: 0
  slug: user-pools-long-type-structure
- name: User Pools Message Action Type Structure
  property_count: 0
  slug: user-pools-message-action-type-structure
- name: User Pools Message Template Type Structure
  property_count: 3
  slug: user-pools-message-template-type-structure
- name: User Pools Mfa Option List Type Structure
  property_count: 0
  slug: user-pools-mfa-option-list-type-structure
- name: User Pools Mfa Option Type Structure
  property_count: 2
  slug: user-pools-mfa-option-type-structure
- name: User Pools New Device Metadata Type Structure
  property_count: 2
  slug: user-pools-new-device-metadata-type-structure
- name: User Pools Notify Configuration Type Structure
  property_count: 6
  slug: user-pools-notify-configuration-type-structure
- name: User Pools Notify Email Type Structure
  property_count: 3
  slug: user-pools-notify-email-type-structure
- name: User Pools Number Attribute Constraints Type Structure
  property_count: 2
  slug: user-pools-number-attribute-constraints-type-structure
- name: User Pools O Auth Flow Type Structure
  property_count: 0
  slug: user-pools-o-auth-flow-type-structure
- name: User Pools O Auth Flows Type Structure
  property_count: 0
  slug: user-pools-o-auth-flows-type-structure
- name: User Pools Pagination Key Structure
  property_count: 0
  slug: user-pools-pagination-key-structure
- name: User Pools Pagination Key Type Structure
  property_count: 0
  slug: user-pools-pagination-key-type-structure
- name: User Pools Password Policy Min Length Type Structure
  property_count: 0
  slug: user-pools-password-policy-min-length-type-structure
- name: User Pools Password Policy Type Structure
  property_count: 6
  slug: user-pools-password-policy-type-structure
- name: User Pools Password Type Structure
  property_count: 0
  slug: user-pools-password-type-structure
- name: User Pools Pool Query Limit Type Structure
  property_count: 0
  slug: user-pools-pool-query-limit-type-structure
- name: User Pools Pre Signed Url Type Structure
  property_count: 0
  slug: user-pools-pre-signed-url-type-structure
- name: User Pools Precedence Type Structure
  property_count: 0
  slug: user-pools-precedence-type-structure
- name: User Pools Priority Type Structure
  property_count: 0
  slug: user-pools-priority-type-structure
- name: User Pools Provider Description Structure
  property_count: 4
  slug: user-pools-provider-description-structure
- name: User Pools Provider Details Type Structure
  property_count: 0
  slug: user-pools-provider-details-type-structure
- name: User Pools Provider Name Type Structure
  property_count: 0
  slug: user-pools-provider-name-type-structure
- name: User Pools Provider Name Type V1 Structure
  property_count: 0
  slug: user-pools-provider-name-type-v1-structure
- name: User Pools Provider User Identifier Type Structure
  property_count: 3
  slug: user-pools-provider-user-identifier-type-structure
- name: User Pools Providers List Type Structure
  property_count: 0
  slug: user-pools-providers-list-type-structure
- name: User Pools Query Limit Structure
  property_count: 0
  slug: user-pools-query-limit-structure
- name: User Pools Query Limit Type Structure
  property_count: 0
  slug: user-pools-query-limit-type-structure
- name: User Pools Recovery Mechanisms Type Structure
  property_count: 0
  slug: user-pools-recovery-mechanisms-type-structure
- name: User Pools Recovery Option Name Type Structure
  property_count: 0
  slug: user-pools-recovery-option-name-type-structure
- name: User Pools Recovery Option Type Structure
  property_count: 2
  slug: user-pools-recovery-option-type-structure
- name: User Pools Redirect Url Type Structure
  property_count: 0
  slug: user-pools-redirect-url-type-structure
- name: User Pools Refresh Token Validity Type Structure
  property_count: 0
  slug: user-pools-refresh-token-validity-type-structure
- name: User Pools Region Code Type Structure
  property_count: 0
  slug: user-pools-region-code-type-structure
- name: User Pools Resend Confirmation Code Request Structure
  property_count: 6
  slug: user-pools-resend-confirmation-code-request-structure
- name: User Pools Resend Confirmation Code Response Structure
  property_count: 1
  slug: user-pools-resend-confirmation-code-response-structure
- name: User Pools Resource Server Identifier Type Structure
  property_count: 0
  slug: user-pools-resource-server-identifier-type-structure
- name: User Pools Resource Server Name Type Structure
  property_count: 0
  slug: user-pools-resource-server-name-type-structure
- name: User Pools Resource Server Scope Description Type Structure
  property_count: 0
  slug: user-pools-resource-server-scope-description-type-structure
- name: User Pools Resource Server Scope List Type Structure
  property_count: 0
  slug: user-pools-resource-server-scope-list-type-structure
- name: User Pools Resource Server Scope Name Type Structure
  property_count: 0
  slug: user-pools-resource-server-scope-name-type-structure
- name: User Pools Resource Server Scope Type Structure
  property_count: 2
  slug: user-pools-resource-server-scope-type-structure
- name: User Pools Resource Server Type Structure
  property_count: 4
  slug: user-pools-resource-server-type-structure
- name: User Pools Resource Servers List Type Structure
  property_count: 0
  slug: user-pools-resource-servers-list-type-structure
- name: User Pools Respond To Auth Challenge Request Structure
  property_count: 7
  slug: user-pools-respond-to-auth-challenge-request-structure
- name: User Pools Respond To Auth Challenge Response Structure
  property_count: 4
  slug: user-pools-respond-to-auth-challenge-response-structure
- name: User Pools Revoke Token Request Structure
  property_count: 3
  slug: user-pools-revoke-token-request-structure
- name: User Pools Revoke Token Response Structure
  property_count: 0
  slug: user-pools-revoke-token-response-structure
- name: User Pools Risk Configuration Type Structure
  property_count: 6
  slug: user-pools-risk-configuration-type-structure
- name: User Pools Risk Decision Type Structure
  property_count: 0
  slug: user-pools-risk-decision-type-structure
- name: User Pools Risk Level Type Structure
  property_count: 0
  slug: user-pools-risk-level-type-structure
- name: User Pools S3 Bucket Type Structure
  property_count: 0
  slug: user-pools-s3-bucket-type-structure
- name: User Pools Schema Attribute Type Structure
  property_count: 7
  slug: user-pools-schema-attribute-type-structure
- name: User Pools Schema Attributes List Type Structure
  property_count: 0
  slug: user-pools-schema-attributes-list-type-structure
- name: User Pools Scope List Type Structure
  property_count: 0
  slug: user-pools-scope-list-type-structure
- name: User Pools Scope Type Structure
  property_count: 0
  slug: user-pools-scope-type-structure
- name: User Pools Search Pagination Token Type Structure
  property_count: 0
  slug: user-pools-search-pagination-token-type-structure
- name: User Pools Searched Attribute Names List Type Structure
  property_count: 0
  slug: user-pools-searched-attribute-names-list-type-structure
- name: User Pools Secret Code Type Structure
  property_count: 0
  slug: user-pools-secret-code-type-structure
- name: User Pools Secret Hash Type Structure
  property_count: 0
  slug: user-pools-secret-hash-type-structure
- name: User Pools Ses Configuration Set Structure
  property_count: 0
  slug: user-pools-ses-configuration-set-structure
- name: User Pools Session Type Structure
  property_count: 0
  slug: user-pools-session-type-structure
- name: User Pools Set Log Delivery Configuration Request Structure
  property_count: 2
  slug: user-pools-set-log-delivery-configuration-request-structure
- name: User Pools Set Log Delivery Configuration Response Structure
  property_count: 1
  slug: user-pools-set-log-delivery-configuration-response-structure
- name: User Pools Set Risk Configuration Request Structure
  property_count: 5
  slug: user-pools-set-risk-configuration-request-structure
- name: User Pools Set Risk Configuration Response Structure
  property_count: 1
  slug: user-pools-set-risk-configuration-response-structure
- name: User Pools Set Ui Customization Request Structure
  property_count: 4
  slug: user-pools-set-ui-customization-request-structure
- name: User Pools Set Ui Customization Response Structure
  property_count: 1
  slug: user-pools-set-ui-customization-response-structure
- name: User Pools Set User Mfa Preference Request Structure
  property_count: 3
  slug: user-pools-set-user-mfa-preference-request-structure
- name: User Pools Set User Mfa Preference Response Structure
  property_count: 0
  slug: user-pools-set-user-mfa-preference-response-structure
- name: User Pools Set User Pool Mfa Config Request Structure
  property_count: 4
  slug: user-pools-set-user-pool-mfa-config-request-structure
- name: User Pools Set User Pool Mfa Config Response Structure
  property_count: 3
  slug: user-pools-set-user-pool-mfa-config-response-structure
- name: User Pools Set User Settings Request Structure
  property_count: 2
  slug: user-pools-set-user-settings-request-structure
- name: User Pools Set User Settings Response Structure
  property_count: 0
  slug: user-pools-set-user-settings-response-structure
- name: User Pools Sign Up Request Structure
  property_count: 9
  slug: user-pools-sign-up-request-structure
- name: User Pools Sign Up Response Structure
  property_count: 3
  slug: user-pools-sign-up-response-structure
- name: User Pools Skipped Ip Range List Type Structure
  property_count: 0
  slug: user-pools-skipped-ip-range-list-type-structure
- name: User Pools Sms Configuration Type Structure
  property_count: 3
  slug: user-pools-sms-configuration-type-structure
- name: User Pools Sms Mfa Config Type Structure
  property_count: 2
  slug: user-pools-sms-mfa-config-type-structure
- name: User Pools Sms Mfa Settings Type Structure
  property_count: 2
  slug: user-pools-sms-mfa-settings-type-structure
- name: User Pools Sms Verification Message Type Structure
  property_count: 0
  slug: user-pools-sms-verification-message-type-structure
- name: User Pools Software Token Mfa Config Type Structure
  property_count: 1
  slug: user-pools-software-token-mfa-config-type-structure
- name: User Pools Software Token Mfa Settings Type Structure
  property_count: 2
  slug: user-pools-software-token-mfa-settings-type-structure
- name: User Pools Software Token Mfa User Code Type Structure
  property_count: 0
  slug: user-pools-software-token-mfa-user-code-type-structure
- name: User Pools Start User Import Job Request Structure
  property_count: 2
  slug: user-pools-start-user-import-job-request-structure
- name: User Pools Start User Import Job Response Structure
  property_count: 1
  slug: user-pools-start-user-import-job-response-structure
- name: User Pools Status Type Structure
  property_count: 0
  slug: user-pools-status-type-structure
- name: User Pools Stop User Import Job Request Structure
  property_count: 2
  slug: user-pools-stop-user-import-job-request-structure
- name: User Pools Stop User Import Job Response Structure
  property_count: 1
  slug: user-pools-stop-user-import-job-response-structure
- name: User Pools String Attribute Constraints Type Structure
  property_count: 2
  slug: user-pools-string-attribute-constraints-type-structure
- name: User Pools String Type Structure
  property_count: 0
  slug: user-pools-string-type-structure
- name: User Pools Supported Identity Providers List Type Structure
  property_count: 0
  slug: user-pools-supported-identity-providers-list-type-structure
- name: User Pools Tag Keys Type Structure
  property_count: 0
  slug: user-pools-tag-keys-type-structure
- name: User Pools Tag Resource Request Structure
  property_count: 2
  slug: user-pools-tag-resource-request-structure
- name: User Pools Tag Resource Response Structure
  property_count: 0
  slug: user-pools-tag-resource-response-structure
- name: User Pools Tag Value Type Structure
  property_count: 0
  slug: user-pools-tag-value-type-structure
- name: User Pools Temporary Password Validity Days Type Structure
  property_count: 0
  slug: user-pools-temporary-password-validity-days-type-structure
- name: User Pools Time Units Type Structure
  property_count: 0
  slug: user-pools-time-units-type-structure
- name: User Pools Token Model Type Structure
  property_count: 0
  slug: user-pools-token-model-type-structure
- name: User Pools Token Validity Units Type Structure
  property_count: 3
  slug: user-pools-token-validity-units-type-structure
- name: User Pools Ui Customization Type Structure
  property_count: 7
  slug: user-pools-ui-customization-type-structure
- name: User Pools Untag Resource Request Structure
  property_count: 2
  slug: user-pools-untag-resource-request-structure
- name: User Pools Untag Resource Response Structure
  property_count: 0
  slug: user-pools-untag-resource-response-structure
- name: User Pools Update Auth Event Feedback Request Structure
  property_count: 5
  slug: user-pools-update-auth-event-feedback-request-structure
- name: User Pools Update Auth Event Feedback Response Structure
  property_count: 0
  slug: user-pools-update-auth-event-feedback-response-structure
- name: User Pools Update Device Status Request Structure
  property_count: 3
  slug: user-pools-update-device-status-request-structure
- name: User Pools Update Device Status Response Structure
  property_count: 0
  slug: user-pools-update-device-status-response-structure
- name: User Pools Update Group Request Structure
  property_count: 5
  slug: user-pools-update-group-request-structure
- name: User Pools Update Group Response Structure
  property_count: 1
  slug: user-pools-update-group-response-structure
- name: User Pools Update Identity Provider Request Structure
  property_count: 5
  slug: user-pools-update-identity-provider-request-structure
- name: User Pools Update Identity Provider Response Structure
  property_count: 1
  slug: user-pools-update-identity-provider-response-structure
- name: User Pools Update Resource Server Request Structure
  property_count: 4
  slug: user-pools-update-resource-server-request-structure
- name: User Pools Update Resource Server Response Structure
  property_count: 1
  slug: user-pools-update-resource-server-response-structure
- name: User Pools Update User Attributes Request Structure
  property_count: 3
  slug: user-pools-update-user-attributes-request-structure
- name: User Pools Update User Attributes Response Structure
  property_count: 1
  slug: user-pools-update-user-attributes-response-structure
- name: User Pools Update User Pool Client Request Structure
  property_count: 22
  slug: user-pools-update-user-pool-client-request-structure
- name: User Pools Update User Pool Client Response Structure
  property_count: 1
  slug: user-pools-update-user-pool-client-response-structure
- name: User Pools Update User Pool Domain Request Structure
  property_count: 3
  slug: user-pools-update-user-pool-domain-request-structure
- name: User Pools Update User Pool Domain Response Structure
  property_count: 1
  slug: user-pools-update-user-pool-domain-response-structure
- name: User Pools Update User Pool Request Structure
  property_count: 19
  slug: user-pools-update-user-pool-request-structure
- name: User Pools Update User Pool Response Structure
  property_count: 0
  slug: user-pools-update-user-pool-response-structure
- name: User Pools User Attribute Update Settings Type Structure
  property_count: 1
  slug: user-pools-user-attribute-update-settings-type-structure
- name: User Pools User Context Data Type Structure
  property_count: 2
  slug: user-pools-user-context-data-type-structure
- name: User Pools User Filter Type Structure
  property_count: 0
  slug: user-pools-user-filter-type-structure
- name: User Pools User Import Job Id Type Structure
  property_count: 0
  slug: user-pools-user-import-job-id-type-structure
- name: User Pools User Import Job Name Type Structure
  property_count: 0
  slug: user-pools-user-import-job-name-type-structure
- name: User Pools User Import Job Status Type Structure
  property_count: 0
  slug: user-pools-user-import-job-status-type-structure
- name: User Pools User Import Job Type Structure
  property_count: 13
  slug: user-pools-user-import-job-type-structure
- name: User Pools User Import Jobs List Type Structure
  property_count: 0
  slug: user-pools-user-import-jobs-list-type-structure
- name: User Pools User Mfa Setting List Type Structure
  property_count: 0
  slug: user-pools-user-mfa-setting-list-type-structure
- name: User Pools User Pool Add Ons Type Structure
  property_count: 1
  slug: user-pools-user-pool-add-ons-type-structure
- name: User Pools User Pool Client Description Structure
  property_count: 3
  slug: user-pools-user-pool-client-description-structure
- name: User Pools User Pool Client List Type Structure
  property_count: 0
  slug: user-pools-user-pool-client-list-type-structure
- name: User Pools User Pool Client Type Structure
  property_count: 25
  slug: user-pools-user-pool-client-type-structure
- name: User Pools User Pool Description Type Structure
  property_count: 6
  slug: user-pools-user-pool-description-type-structure
- name: User Pools User Pool Id Type Structure
  property_count: 0
  slug: user-pools-user-pool-id-type-structure
- name: User Pools User Pool List Type Structure
  property_count: 0
  slug: user-pools-user-pool-list-type-structure
- name: User Pools User Pool Mfa Type Structure
  property_count: 0
  slug: user-pools-user-pool-mfa-type-structure
- name: User Pools User Pool Name Type Structure
  property_count: 0
  slug: user-pools-user-pool-name-type-structure
- name: User Pools User Pool Policy Type Structure
  property_count: 1
  slug: user-pools-user-pool-policy-type-structure
- name: User Pools User Pool Tags List Type Structure
  property_count: 0
  slug: user-pools-user-pool-tags-list-type-structure
- name: User Pools User Pool Tags Type Structure
  property_count: 0
  slug: user-pools-user-pool-tags-type-structure
- name: User Pools User Pool Type Structure
  property_count: 33
  slug: user-pools-user-pool-type-structure
- name: User Pools User Status Type Structure
  property_count: 0
  slug: user-pools-user-status-type-structure
- name: User Pools User Type Structure
  property_count: 7
  slug: user-pools-user-type-structure
- name: User Pools Username Attribute Type Structure
  property_count: 0
  slug: user-pools-username-attribute-type-structure
- name: User Pools Username Attributes List Type Structure
  property_count: 0
  slug: user-pools-username-attributes-list-type-structure
- name: User Pools Username Configuration Type Structure
  property_count: 1
  slug: user-pools-username-configuration-type-structure
- name: User Pools Username Type Structure
  property_count: 0
  slug: user-pools-username-type-structure
- name: User Pools Users List Type Structure
  property_count: 0
  slug: user-pools-users-list-type-structure
- name: User Pools Verification Message Template Type Structure
  property_count: 6
  slug: user-pools-verification-message-template-type-structure
- name: User Pools Verified Attribute Type Structure
  property_count: 0
  slug: user-pools-verified-attribute-type-structure
- name: User Pools Verified Attributes List Type Structure
  property_count: 0
  slug: user-pools-verified-attributes-list-type-structure
- name: User Pools Verify Software Token Request Structure
  property_count: 4
  slug: user-pools-verify-software-token-request-structure
- name: User Pools Verify Software Token Response Structure
  property_count: 2
  slug: user-pools-verify-software-token-response-structure
- name: User Pools Verify Software Token Response Type Structure
  property_count: 0
  slug: user-pools-verify-software-token-response-type-structure
- name: User Pools Verify User Attribute Request Structure
  property_count: 3
  slug: user-pools-verify-user-attribute-request-structure
- name: User Pools Verify User Attribute Response Structure
  property_count: 0
  slug: user-pools-verify-user-attribute-response-structure
- name: User Pools Wrapped Boolean Type Structure
  property_count: 0
  slug: user-pools-wrapped-boolean-type-structure
jsonld:
- class_count: 1
  name: Amazon Cognito Cognito Context
  property_count: 35
  slug: amazon-cognito-cognito-context
- class_count: 0
  name: Amazon Cognito Context
  property_count: 3
  slug: amazon-cognito-context
- class_count: 50
  name: Amazon Cognito Identity Pools Context
  property_count: 55
  slug: amazon-cognito-identity-pools-context
- class_count: 269
  name: Amazon Cognito User Pools Context
  property_count: 308
  slug: amazon-cognito-user-pools-context
layout: provider
modified: '2026-09-16'
name: Amazon Cognito
nav: Providers
network: true
overview: 'Amazon Cognito is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Amazon Cognito Identity API, Amazon Cognito Identity Provider API, Cognito Managed Login Branding API, and 5 more. Tagged areas include Authentication, Amazon Web Services, Identity, OpenID Connect, and SAML.


  The Amazon Cognito catalog on APIs.io includes 4 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Cognito''s developer surface includes CLI, getting-started guide, authentication, documentation, pricing, signup flow, developer portal, and 47 more developer resources.'
plans:
- name: Amazon Cognito Plans Pricing
  plan_count: 8
  slug: amazon-cognito-plans-pricing
- name: Amazon Cognito Price Estimates
  plan_count: 0
  slug: amazon-cognito-price-estimates
random_paper: 6
rate_limits:
- limit_count: 2
  name: Amazon Cognito Rate Limits
  slug: amazon-cognito-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Cognito — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-cognito-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon Cognito API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: amazon-cognito-rules
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Amazon Cognito API Rules
  rule_count: 28
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 15
  slug: amazon-cognito-spectral-rules
score:
  band: exemplar
  composite: 75.1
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
    base: 72.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.06
  coverage:
    artifact_dirs: 45
    catalog_earned: 86.0
    catalog_earned_first_party: 12.0
    catalog_gap: 29.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 81.9
    developer_ergonomics: 83.3
    discoverability: 91.1
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.1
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-cognito/amazon-cognito-2026-06-20T171607.png
security:
- kind: authentication
  name: Amazon Cognito Authentication
  slug: amazon-cognito-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Cognito Domain Security
  slug: amazon-cognito-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Cognito Vulnerability Disclosure
  slug: amazon-cognito-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Cognito Trust Center
  slug: amazon-cognito-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-cognito
tags:
- Authentication
- Amazon Web Services
- Identity
- OpenID Connect
- SAML
- User Management
- Federated Identity
- Identity Federation
website: https://aws.amazon.com/cognito/
---
