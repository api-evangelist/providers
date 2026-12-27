---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 4
  name: Amazon IAM Agentic Access
  operation_count: 180
  slug: amazon-iam-agentic-access
  summary_line: 180 operations · 118 acting · 4 human-in-the-loop
api_count: 28
apis:
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: Operations for managing IAM access keys
  name: Amazon IAM Access Keys API
  phrasing_intents:
  - id: CreateAccessKey
    intent: Create an access key for a user
    question: How do I generate a new secret access key for an IAM user?
  - id: DeleteAccessKey
    intent: Delete an access key
    question: How do I rotate a user's access key by removing the old one?
  - id: ListAccessKeys
    intent: List a user's access keys
    question: Which access keys does a user currently have?
  - id: UpdateAccessKey
    intent: Activate or deactivate an access key
    question: How do I temporarily disable a user's access key?
  phrasing_ops: 4
  slug: amazon-iam-access-keys-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: Operations for managing IAM groups
  name: Amazon IAM Groups API
  phrasing_intents:
  - id: CreateGroup
    intent: Create an IAM group
    question: How do I create a new IAM group?
  - id: DeleteGroup
    intent: Delete an IAM group
    question: How do I delete an IAM group?
  - id: GetGroup
    intent: List the users in an IAM group
    question: Which users belong to a given IAM group?
  - id: ListGroups
    intent: List IAM groups
    question: What IAM groups exist in my account?
  - id: ListGroupsForUser
    intent: List the groups a user belongs to
    question: Which groups is a particular IAM user a member of?
  - id: UpdateGroup
    intent: Rename or move an IAM group
    question: How do I rename an existing IAM group?
  - id: AddUserToGroup
    intent: Add a user to an IAM group
    question: How do I put a user into an existing IAM group?
  - id: RemoveUserFromGroup
    intent: Remove a user from an IAM group
    question: How do I take a user out of an IAM group?
  phrasing_ops: 8
  slug: amazon-iam-groups-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: Operations for managing IAM policies
  name: Amazon IAM Policies API
  phrasing_intents:
  - id: CreatePolicy
    intent: Create a managed IAM policy
    question: How do I create a customer-managed policy with a JSON document?
  - id: DeletePolicy
    intent: Delete a managed policy
    question: How do I delete a managed policy I no longer use?
  - id: GetPolicy
    intent: Get a managed policy's details
    question: What is the default version of a managed policy?
  - id: ListPolicies
    intent: List managed policies
    question: Which managed policies exist in my account?
  - id: TagPolicy
    intent: Tag a managed policy
    question: How do I tag a managed policy for cost allocation?
  - id: UntagPolicy
    intent: Remove tags from a managed policy
    question: How do I remove a tag key from a managed policy?
  - id: AttachRolePolicy
    intent: Attach a managed policy to a role
    question: How do I give an IAM role a managed policy?
  - id: DetachRolePolicy
    intent: Detach a managed policy from a role
    question: How do I remove a managed policy from a role?
  phrasing_ops: 10
  slug: amazon-iam-policies-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: Operations for managing IAM roles
  name: Amazon IAM Roles API
  phrasing_intents:
  - id: AddRoleToInstanceProfile
    intent: Add a role to an instance profile
    question: How do I attach an IAM role to an EC2 instance profile?
  - id: CreateRole
    intent: Create an IAM role
    question: How do I create a new IAM role for an application?
  - id: DeleteRole
    intent: Delete an IAM role
    question: How do I delete an IAM role I no longer use?
  - id: GetRole
    intent: Get an IAM role's details
    question: What trust policy does a given role have?
  - id: ListRoles
    intent: List IAM roles
    question: Which IAM roles exist in my account?
  - id: RemoveRoleFromInstanceProfile
    intent: Remove a role from an instance profile
    question: How do I detach a role from an EC2 instance profile?
  - id: TagRole
    intent: Tag an IAM role
    question: How do I add tags to an IAM role?
  - id: UntagRole
    intent: Remove tags from an IAM role
    question: How do I remove tags from an IAM role?
  phrasing_ops: 10
  slug: amazon-iam-roles-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: Operations for managing IAM users
  name: Amazon IAM Users API
  phrasing_intents:
  - id: AddUserToGroup
    intent: Add a user to a group
    question: How do I put an existing user into an IAM group?
  - id: CreateUser
    intent: Create an IAM user
    question: How do I create a new IAM user for my AWS account?
  - id: DeleteUser
    intent: Delete an IAM user
    question: How do I delete an IAM user I no longer need?
  - id: GetUser
    intent: Get information about an IAM user
    question: When was a particular IAM user created and what is their ARN?
  - id: ListUsers
    intent: List IAM users
    question: Which IAM users exist in my AWS account?
  - id: RemoveUserFromGroup
    intent: Remove a user from a group
    question: How do I take a user out of an IAM group?
  - id: TagUser
    intent: Tag an IAM user
    question: How do I add tags to an IAM user?
  - id: UntagUser
    intent: Remove tags from an IAM user
    question: How do I remove tags from an IAM user?
  phrasing_ops: 9
  slug: amazon-iam-users-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Account Password Policy API from Amazon IAM — 3 operation(s) for iam account password policy.
  name: Amazon IAM Iam Account Password Policy API
  phrasing_intents:
  - id: DeleteAccountPasswordPolicy
    intent: Delete the account password policy
    question: How do I remove the IAM password policy for my AWS account?
  - id: GetAccountPasswordPolicy
    intent: Get the account password policy
    question: What length, complexity and rotation rules apply to IAM user passwords in my account?
  - id: UpdateAccountPasswordPolicy
    intent: Update the account password policy
    question: How do I require IAM users to change their passwords every 90 days?
  phrasing_ops: 3
  slug: amazon-iam-account-password-policy-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Delegation Request API from Amazon IAM — 7 operation(s) for iam delegation request.
  name: Amazon IAM Iam Delegation Request API
  phrasing_intents:
  - id: AcceptDelegationRequest
    intent: Accept a partner delegation request
    question: How does a partner accept a delegation request and grant temporary access?
  - id: AssociateDelegationRequest
    intent: Associate a delegation request with the current identity
    question: Can I claim a delegation request that was created for a specific owner account?
  - id: CreateDelegationRequest
    intent: Create a delegation request for temporary access
    question: How do I request temporary access to a partner's account?
  - id: GetDelegationRequest
    intent: Get a delegation request
    question: What are the details of a specific delegation request?
  - id: ListDelegationRequests
    intent: List delegation requests
    question: Which delegation requests have I been assigned?
  - id: RejectDelegationRequest
    intent: Reject a delegation request
    question: How do I deny a partner's request for temporary access?
  - id: UpdateDelegationRequest
    intent: Update a delegation request
    question: Can I add notes to a delegation request after it is created?
  phrasing_ops: 7
  slug: amazon-iam-delegation-request-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Group Policy API from Amazon IAM — 6 operation(s) for iam group policy.
  name: Amazon IAM Iam Group Policy API
  phrasing_intents:
  - id: AttachGroupPolicy
    intent: Attach a managed policy to a group
    question: How do I attach an AWS managed policy to an IAM group?
  - id: DeleteGroupPolicy
    intent: Delete an inline policy from a group
    question: How do I remove an inline policy document from an IAM group?
  - id: DetachGroupPolicy
    intent: Detach a managed policy from a group
    question: How do I detach a managed policy from an IAM group?
  - id: GetGroupPolicy
    intent: Get an inline policy document from a group
    question: How do I retrieve the JSON of an inline policy embedded in an IAM group?
  - id: ListGroupPolicies
    intent: List inline policies on a group
    question: Which inline policies are embedded in an IAM group?
  - id: PutGroupPolicy
    intent: Add or update an inline policy on a group
    question: How do I attach an inline policy document to an IAM group?
  phrasing_ops: 6
  slug: amazon-iam-group-policy-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Instance Profile API from Amazon IAM — 7 operation(s) for iam instance profile.
  name: Amazon IAM Iam Instance Profile API
  phrasing_intents:
  - id: CreateInstanceProfile
    intent: Create an instance profile
    question: How do I create an instance profile for EC2 instances?
  - id: DeleteInstanceProfile
    intent: Delete an instance profile
    question: How do I delete an instance profile?
  - id: GetInstanceProfile
    intent: Get an instance profile
    question: Which role is an instance profile attached to?
  - id: ListInstanceProfiles
    intent: List instance profiles
    question: Which instance profiles exist in my account?
  - id: ListInstanceProfilesForRole
    intent: List instance profiles for a role
    question: Which instance profiles use a particular role?
  - id: TagInstanceProfile
    intent: Tag an instance profile
    question: How do I tag an instance profile?
  - id: UntagInstanceProfile
    intent: Untag an instance profile
    question: How do I remove tags from an instance profile?
  phrasing_ops: 7
  slug: amazon-iam-instance-profile-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Login Profile API from Amazon IAM — 4 operation(s) for iam login profile.
  name: Amazon IAM Iam Login Profile API
  phrasing_intents:
  - id: CreateLoginProfile
    intent: Create a console password for a user
    question: How do I give an IAM user a password so they can sign in to the console?
  - id: DeleteLoginProfile
    intent: Delete a user's console password
    question: How do I remove a console password from an IAM user?
  - id: GetLoginProfile
    intent: Get a user's console password profile
    question: Does a given IAM user have a console password?
  - id: UpdateLoginProfile
    intent: Change an existing user's console password
    question: How do I rotate an IAM user's console password?
  phrasing_ops: 4
  slug: amazon-iam-login-profile-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Mfa Device API from Amazon IAM — 5 operation(s) for iam mfa device.
  name: Amazon IAM Iam Mfa Device API
  phrasing_intents:
  - id: EnableMFADevice
    intent: Enable an MFA device for a user
    question: How do I turn on a virtual MFA device for an IAM user?
  - id: GetMFADevice
    intent: Get an MFA device
    question: What type and status is a user's MFA device?
  - id: ListMFADevices
    intent: List MFA devices for a user
    question: Which MFA devices are attached to a user?
  - id: TagMFADevice
    intent: Tag an MFA device
    question: How do I add tags to a virtual MFA device?
  - id: UntagMFADevice
    intent: Remove tags from an MFA device
    question: How do I remove tags from a virtual MFA device?
  phrasing_ops: 5
  slug: amazon-iam-mfa-device-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Open Id Connect Provider API from Amazon IAM — 6 operation(s) for iam open id connect provider.
  name: Amazon IAM Iam Open Id Connect Provider API
  phrasing_intents:
  - id: CreateOpenIDConnectProvider
    intent: Register an OIDC identity provider
    question: How do I let my apps authenticate with an OpenID Connect identity provider?
  - id: DeleteOpenIDConnectProvider
    intent: Delete an OIDC identity provider
    question: How do I remove an OIDC provider from IAM?
  - id: GetOpenIDConnectProvider
    intent: Get an OIDC identity provider
    question: What URL and thumbprints does an OIDC provider have?
  - id: ListOpenIDConnectProviders
    intent: List OpenID Connect providers in my account
    question: Which OpenID Connect providers are configured in my IAM account?
  - id: TagOpenIDConnectProvider
    intent: Tag an OIDC identity provider
    question: How do I tag an OIDC provider for cost allocation?
  - id: UntagOpenIDConnectProvider
    intent: Untag an OIDC identity provider
    question: How do I remove tags from an OIDC provider?
  phrasing_ops: 6
  slug: amazon-iam-open-id-connect-provider-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Operations API from Amazon IAM — 61 operation(s) for iam operations.
  name: Amazon IAM Iam Operations API
  phrasing_intents:
  - id: AcquireRole
    intent: Create a role from a role template
    question: How do I create a new IAM role from a role template?
  - id: ChangePassword
    intent: Change my own IAM password
    question: How do I change my own IAM user password?
  - id: DeactivateMFADevice
    intent: Deactivate a user's MFA device
    question: How do I deactivate a user's virtual MFA device?
  - id: ResyncMFADevice
    intent: Resync a user's MFA device
    question: How do I resync a user's virtual MFA device with the server?
  - id: SimulateCustomPolicy
    intent: Simulate a custom policy against API actions
    question: Will a custom IAM policy allow a given set of API actions?
  - id: SimulatePrincipalPolicy
    intent: Simulate a user's attached policies
    question: What would a user's attached policies allow them to do?
  - id: UploadServerCertificate
    intent: Upload a server certificate
    question: How do I upload a PEM-encoded server certificate?
  - id: UploadSigningCertificate
    intent: Upload an X.509 signing certificate
    question: How do I upload a signing certificate for an IAM user?
  phrasing_ops: 87
  slug: amazon-iam-operations-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Policy Version API from Amazon IAM — 4 operation(s) for iam policy version.
  name: Amazon IAM Iam Policy Version API
  phrasing_intents:
  - id: CreatePolicyVersion
    intent: Create a version of a managed policy
    question: How do I add a new version to an existing managed policy?
  - id: DeletePolicyVersion
    intent: Delete a version of a managed policy
    question: Can I delete the default version of a managed policy?
  - id: GetPolicyVersion
    intent: Get a version of a managed policy
    question: What does the JSON document of a specific policy version look like?
  - id: ListPolicyVersions
    intent: List versions of a managed policy
    question: Which versions exist for a managed policy?
  phrasing_ops: 4
  slug: amazon-iam-policy-version-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Role Policy API from Amazon IAM — 6 operation(s) for iam role policy.
  name: Amazon IAM Iam Role Policy API
  phrasing_intents:
  - id: AttachRolePolicy
    intent: Attach a managed policy to an IAM role
    question: How do I give an IAM role a managed policy so it can assume another role?
  - id: DeleteRolePolicy
    intent: Delete an inline policy from a role
    question: How do I remove an inline policy document from an IAM role?
  - id: DetachRolePolicy
    intent: Detach a managed policy from a role
    question: How do I detach a managed policy from an IAM role?
  - id: GetRolePolicy
    intent: Get an inline policy document on a role
    question: How do I read the JSON policy document of an inline policy on a role?
  - id: ListRolePolicies
    intent: List inline policies on a role
    question: Which inline policies are embedded in a role?
  - id: PutRolePolicy
    intent: Add or update an inline policy on a role
    question: How do I embed a JSON policy document directly in an IAM role?
  phrasing_ops: 6
  slug: amazon-iam-role-policy-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Saml Provider API from Amazon IAM — 7 operation(s) for iam saml provider.
  name: Amazon IAM Iam Saml Provider API
  phrasing_intents:
  - id: CreateSAMLProvider
    intent: Create a SAML identity provider
    question: How do I set up single sign-on to AWS with my SAML identity provider?
  - id: DeleteSAMLProvider
    intent: Delete a SAML identity provider
    question: How do I remove a SAML provider from IAM?
  - id: GetSAMLProvider
    intent: Get a SAML identity provider's metadata
    question: Where can I download the SAML metadata document for a provider?
  - id: ListSAMLProviders
    intent: List all SAML providers in the account
    question: Which SAML identity providers are registered in my IAM account?
  - id: TagSAMLProvider
    intent: Tag a SAML identity provider
    question: How do I tag a SAML provider for cost allocation?
  - id: UntagSAMLProvider
    intent: Remove tags from a SAML provider
    question: How do I remove tags from a SAML provider?
  - id: UpdateSAMLProvider
    intent: Update a SAML identity provider
    question: How do I rotate the private key on an existing SAML provider?
  phrasing_ops: 7
  slug: amazon-iam-saml-provider-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Server Certificate API from Amazon IAM — 6 operation(s) for iam server certificate.
  name: Amazon IAM Iam Server Certificate API
  phrasing_intents:
  - id: DeleteServerCertificate
    intent: Delete a server certificate
    question: How do I delete a server certificate from IAM?
  - id: GetServerCertificate
    intent: Get a server certificate
    question: What details are stored for a server certificate?
  - id: ListServerCertificates
    intent: List server certificates
    question: Which server certificates are stored in IAM?
  - id: TagServerCertificate
    intent: Tag a server certificate
    question: How do I add tags to a server certificate?
  - id: UntagServerCertificate
    intent: Remove tags from a server certificate
    question: How do I remove tags from a server certificate?
  - id: UpdateServerCertificate
    intent: Rename or move a server certificate
    question: Can I rename a server certificate?
  phrasing_ops: 6
  slug: amazon-iam-server-certificate-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Service Last Accessed Detail API from Amazon IAM — 3 operation(s) for iam service last accessed detail.
  name: Amazon IAM Iam Service Last Accessed Detail API
  phrasing_intents:
  - id: GenerateServiceLastAccessedDetails
    intent: Generate a service last accessed report
    question: How do I find out when a user, group or role last tried to access AWS services?
  - id: GetServiceLastAccessedDetails
    intent: Get a service last accessed report
    question: Is my service last accessed report ready to download?
  - id: GetServiceLastAccessedDetailsWithEntities
    intent: Check who tried to access a service
    question: How do I see which users or roles tried to access a service using their group or policy?
  phrasing_ops: 3
  slug: amazon-iam-service-last-accessed-detail-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Service Specific Credential API from Amazon IAM — 5 operation(s) for iam service specific credential.
  name: Amazon IAM Iam Service Specific Credential API
  phrasing_intents:
  - id: CreateServiceSpecificCredential
    intent: Generate service-specific credentials for a user
    question: How do I generate a username and password for a user to access a specific service?
  - id: DeleteServiceSpecificCredential
    intent: Delete a service-specific credential
    question: How do I remove a service-specific credential for an IAM user?
  - id: ListServiceSpecificCredentials
    intent: List a user's service-specific credentials
    question: Which service-specific credentials exist for a user?
  - id: ResetServiceSpecificCredential
    intent: Reset a service-specific credential's password
    question: How do I generate a new password for a service-specific credential?
  - id: UpdateServiceSpecificCredential
    intent: Activate or deactivate a service-specific credential
    question: How do I deactivate a service-specific credential so it can't authenticate?
  phrasing_ops: 5
  slug: amazon-iam-service-specific-credential-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Signing Certificate API from Amazon IAM — 3 operation(s) for iam signing certificate.
  name: Amazon IAM Iam Signing Certificate API
  phrasing_intents:
  - id: DeleteSigningCertificate
    intent: Delete a user's signing certificate
    question: How do I remove a signing certificate from an IAM user?
  - id: ListSigningCertificates
    intent: List a user's signing certificates
    question: Which signing certificates are attached to an IAM user?
  - id: UpdateSigningCertificate
    intent: Enable or disable a signing certificate
    question: How do I disable a user's signing certificate?
  phrasing_ops: 3
  slug: amazon-iam-signing-certificate-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Ssh Public Key API from Amazon IAM — 4 operation(s) for iam ssh public key.
  name: Amazon IAM Iam Ssh Public Key API
  phrasing_intents:
  - id: DeleteSSHPublicKey
    intent: Delete an SSH public key
    question: How do I remove an SSH public key from a CodeCommit user?
  - id: GetSSHPublicKey
    intent: Get an SSH public key
    question: What is the public key for a user's CodeCommit SSH key?
  - id: ListSSHPublicKeys
    intent: List SSH public keys for a user
    question: Which SSH public keys are associated with a user?
  - id: UpdateSSHPublicKey
    intent: Activate or deactivate an SSH public key
    question: How do I disable an SSH key so it can no longer authenticate?
  phrasing_ops: 4
  slug: amazon-iam-ssh-public-key-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam User Policy API from Amazon IAM — 6 operation(s) for iam user policy.
  name: Amazon IAM Iam User Policy API
  phrasing_intents:
  - id: AttachUserPolicy
    intent: Attach a managed policy to a user
    question: How do I give a user a managed policy without changing the policy itself?
  - id: DeleteUserPolicy
    intent: Delete a user's inline policy
    question: How do I remove an inline policy from a user?
  - id: DetachUserPolicy
    intent: Detach a managed policy from a user
    question: How do I take a managed policy away from a user?
  - id: GetUserPolicy
    intent: Get a user's inline policy document
    question: What does the inline policy on a user look like?
  - id: ListUserPolicies
    intent: List a user's inline policies
    question: Which inline policies are embedded in a user?
  - id: PutUserPolicy
    intent: Add or update a user's inline policy
    question: How do I attach a custom policy document to a user?
  phrasing_ops: 6
  slug: amazon-iam-user-policy-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Virtual Mfa Device API from Amazon IAM — 3 operation(s) for iam virtual mfa device.
  name: Amazon IAM Iam Virtual Mfa Device API
  phrasing_intents:
  - id: CreateVirtualMFADevice
    intent: Create a virtual MFA device
    question: How do I create a virtual MFA device for a user?
  - id: DeleteVirtualMFADevice
    intent: Delete a virtual MFA device
    question: How do I remove a virtual MFA device?
  - id: ListVirtualMFADevices
    intent: List virtual MFA devices
    question: Which users have virtual MFA devices assigned?
  phrasing_ops: 3
  slug: amazon-iam-virtual-mfa-device-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Crl API from Amazon IAM — 1 operation(s) for iam crl.
  name: Amazon IAM Iam Crl API
  phrasing_intents:
  - id: ImportCrl
    intent: Import a certificate revocation list
    question: How do I upload a PEM-formatted CRL so IAM Roles Anywhere validates against it?
  - id: ListCrls
    intent: List certificate revocation lists
    question: Which certificate revocation lists are imported into my account?
  - id: GetCrl
    intent: Get a certificate revocation list
    question: What CRL data is stored for a given CRL ID?
  - id: UpdateCrl
    intent: Update a certificate revocation list
    question: Can I replace the CRL data on an existing certificate revocation list?
  - id: DeleteCrl
    intent: Delete a certificate revocation list
    question: How do I remove a CRL I no longer use?
  phrasing_ops: 5
  slug: amazon-iam-crl-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Disable API from Amazon IAM — 3 operation(s) for iam disable.
  name: Amazon IAM Iam Disable API
  phrasing_intents:
  - id: DisableCrl
    intent: Disable a certificate revocation list
    question: How do I stop a CRL from being used for certificate revocation?
  - id: DisableProfile
    intent: Disable a Roles Anywhere profile
    question: How do I stop temporary credential requests from a profile?
  - id: DisableTrustAnchor
    intent: Disable a trust anchor
    question: How do I stop temporary credential requests from using a trust anchor?
  phrasing_ops: 3
  slug: amazon-iam-disable-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Enable API from Amazon IAM — 3 operation(s) for iam enable.
  name: Amazon IAM Iam Enable API
  phrasing_intents:
  - id: EnableCrl
    intent: Enable a certificate revocation list
    question: How do I stop certificates in a CRL from getting session credentials?
  - id: EnableProfile
    intent: Enable a profile for temporary credentials
    question: How do I allow a profile to request temporary credentials?
  - id: EnableTrustAnchor
    intent: Enable a trust anchor
    question: How do I authorize certificates in a trust anchor chain?
  phrasing_ops: 3
  slug: amazon-iam-enable-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Profile API from Amazon IAM — 1 operation(s) for iam profile.
  name: Amazon IAM Iam Profile API
  phrasing_intents:
  - id: CreateProfile
    intent: Create an IAM Roles Anywhere profile
    question: How do I let Roles Anywhere assume specific IAM roles?
  - id: ListProfiles
    intent: List IAM Roles Anywhere profiles
    question: Which IAM Roles Anywhere profiles exist in my account?
  - id: GetProfile
    intent: Get an IAM Roles Anywhere profile
    question: What roles and settings does a specific profile have?
  - id: UpdateProfile
    intent: Update an IAM Roles Anywhere profile
    question: Can I change which roles a profile can assume?
  - id: DeleteProfile
    intent: Delete an IAM Roles Anywhere profile
    question: How do I remove a profile I no longer use?
  phrasing_ops: 5
  slug: amazon-iam-profile-api
- baseURL: https://iam.amazonaws.com
  baseurl_source: declared
  description: The Iam Trustanchor API from Amazon IAM — 1 operation(s) for iam trustanchor.
  name: Amazon IAM Iam Trustanchor API
  phrasing_intents:
  - id: CreateTrustAnchor
    intent: Create a trust anchor
    question: How do I trust my private certificate authority with IAM Roles Anywhere?
  - id: ListTrustAnchors
    intent: List trust anchors
    question: Which certificate authorities have I established trust anchors for?
  - id: GetTrustAnchor
    intent: Get a trust anchor
    question: What source and revocation settings does a specific trust anchor use?
  - id: UpdateTrustAnchor
    intent: Update a trust anchor
    question: Can I change the source of an existing trust anchor?
  - id: DeleteTrustAnchor
    intent: Delete a trust anchor
    question: How do I stop trusting a private CA by removing its trust anchor?
  phrasing_ops: 5
  slug: amazon-iam-trustanchor-api
artifact_total: 237
collections:
- collection_type: postman
  name: Amazon IAM Access Keys API
  slug: postman-amazon-iam-access-keys-api
- collection_type: postman
  name: Amazon IAM Access Keys Groups API
  slug: postman-amazon-iam-groups-api
- collection_type: postman
  name: Amazon IAM Access Keys Policies API
  slug: postman-amazon-iam-policies-api
- collection_type: postman
  name: Amazon IAM Access Keys Roles API
  slug: postman-amazon-iam-roles-api
- collection_type: postman
  name: Amazon IAM Access Keys Users API
  slug: postman-amazon-iam-users-api
- collection_type: open
  name: Amazon IAM Access Keys API
  slug: open-amazon-iam-access-keys-api
- collection_type: open
  name: Amazon IAM Access Keys Groups API
  slug: open-amazon-iam-groups-api
- collection_type: open
  name: Amazon IAM Access Keys Policies API
  slug: open-amazon-iam-policies-api
- collection_type: open
  name: Amazon IAM Access Keys Roles API
  slug: open-amazon-iam-roles-api
- collection_type: open
  name: Amazon IAM Access Keys Users API
  slug: open-amazon-iam-users-api
- collection_type: open
  name: Amazon IAM API
  slug: open-amazon-iam
common:
- group: design
  href: https://artifacts.apis.io/amazon-iam/rules/amazon-iam-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iam-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam/rules/amazon-iam-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iam-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam/rules/amazon-iam-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-iam-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam/vocabulary/amazon-iam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam/data-model/amazon-iam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-iam-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam/conventions/amazon-iam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-iam-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-iam/lifecycle/amazon-iam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-iam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam/errors/amazon-iam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-iam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam/conformance/amazon-iam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-iam-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-iam/llms/amazon-iam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-iam-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-iam/mcp/amazon-iam-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-iam-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-iam/mcp/amazon-iam-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-iam-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iam/well-known/amazon-iam-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-iam-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-iam/well-known/amazon-iam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-iam-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam/hosts/amazon-iam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-iam-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam/vendors/amazon-iam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-iam-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-iam/packages/amazon-iam-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-iam-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-iam/packages/amazon-iam-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-iam-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: http://docs.aws.amazon.com/cli/latest/reference/sts/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-iam/plans/amazon-iam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-iam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-iam/rate-limits/amazon-iam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-iam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-iam/finops/amazon-iam-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-iam-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam/capabilities/amazon-iam-capability-edges.yml
  title: Amazon IAM Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-iam-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-iam/overview
- group: agent
  href: https://artifacts.apis.io/amazon-iam/agentic-access/amazon-iam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-iam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iam/security/amazon-iam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-iam-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iam/security/amazon-iam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-iam-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iam/security/amazon-iam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-iam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-iam/authentication/amazon-iam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-iam-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/iam/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/iam/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/IAM/latest/UserGuide/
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
  url: https://aws.amazon.com/blogs/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/iam/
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
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-iam
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-iam/json-ld/amazon-iam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-iam-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-iam/rules/amazon-iam-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-iam-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-iam/vocabulary/amazon-iam-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-iam-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-iam/terms/amazon-iam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-iam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam/privacy/amazon-iam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-iam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam/compliance/amazon-iam-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-iam-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-iam/eligibility/amazon-iam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-iam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-iam/ai-preferences/amazon-iam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-iam-ai-preferences.yml
created: '2026-03-16'
description: Amazon Identity and Access Management (IAM) enables you to manage access to AWS services and resources securely. Using IAM, you can create and manage AWS users, groups, roles, and policies, and use permissions to allow and deny their access to AWS resources. IAM is a feature of your AWS account offered at no additional charge.
examples:
- key_count: 5
  name: Amazon IAM Access Key Example
  slug: amazon-iam-access-key-example
- key_count: 1
  name: Amazon IAM Create Access Key Response Example
  slug: amazon-iam-create-access-key-response-example
- key_count: 1
  name: Amazon IAM Create Group Response Example
  slug: amazon-iam-create-group-response-example
- key_count: 1
  name: Amazon IAM Create Policy Response Example
  slug: amazon-iam-create-policy-response-example
- key_count: 1
  name: Amazon IAM Create Role Response Example
  slug: amazon-iam-create-role-response-example
- key_count: 1
  name: Amazon IAM Create User Response Example
  slug: amazon-iam-create-user-response-example
- key_count: 1
  name: Amazon IAM Get Group Response Example
  slug: amazon-iam-get-group-response-example
- key_count: 1
  name: Amazon IAM Get Policy Response Example
  slug: amazon-iam-get-policy-response-example
- key_count: 1
  name: Amazon IAM Get Role Response Example
  slug: amazon-iam-get-role-response-example
- key_count: 1
  name: Amazon IAM Get User Response Example
  slug: amazon-iam-get-user-response-example
- key_count: 5
  name: Amazon IAM Group Example
  slug: amazon-iam-group-example
- key_count: 1
  name: Amazon IAM List Access Keys Response Example
  slug: amazon-iam-list-access-keys-response-example
- key_count: 1
  name: Amazon IAM List Groups Response Example
  slug: amazon-iam-list-groups-response-example
- key_count: 1
  name: Amazon IAM List Policies Response Example
  slug: amazon-iam-list-policies-response-example
- key_count: 1
  name: Amazon IAM List Roles Response Example
  slug: amazon-iam-list-roles-response-example
- key_count: 1
  name: Amazon IAM List Users Response Example
  slug: amazon-iam-list-users-response-example
- key_count: 10
  name: Amazon IAM Policy Example
  slug: amazon-iam-policy-example
- key_count: 9
  name: Amazon IAM Role Example
  slug: amazon-iam-role-example
- key_count: 2
  name: Amazon IAM Tag Example
  slug: amazon-iam-tag-example
- key_count: 8
  name: Amazon IAM User Example
  slug: amazon-iam-user-example
features:
- description: Create, manage, and delete IAM users with fine-grained permissions.
  name: User Management
- description: Define IAM roles that can be assumed by users, services, or applications.
  name: Role-Based Access Control
- description: Create and attach identity-based and resource-based policies to control access.
  name: Policy Management
- description: Enable MFA for IAM users to add an extra layer of security.
  name: Multi-Factor Authentication
- description: Programmatically manage AWS access keys for long-term credentials.
  name: Access Key Management
- description: Use permission boundaries to define the maximum permissions an entity can have.
  name: Permission Boundaries
- description: Centrally control the maximum available permissions across AWS accounts.
  name: Service Control Policies
finops:
- has_sources: true
  method: derived
  name: Amazon IAM Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-iam-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-iam.png
integrations:
- description: Apply Service Control Policies across multiple AWS accounts in an organization.
  name: AWS Organizations
- description: Log all IAM API calls for auditing and compliance tracking.
  name: AWS CloudTrail
- description: Monitor IAM configuration changes and evaluate compliance with rules.
  name: AWS Config
- description: Centralize IAM security findings with other AWS security services.
  name: AWS Security Hub
- description: Federate Cognito user pool identities with IAM roles for application access.
  name: Amazon Cognito
json_schemas:
- name: AccessKey
  property_count: 5
  slug: amazon-iam-access-key
- name: AssumeRoleRequest
  property_count: 13
  slug: amazon-iam-assume-role-request
- name: AssumeRoleWithWebIdentityRequest
  property_count: 8
  slug: amazon-iam-assume-role-with-web-identity-request
- name: CreateAccessKeyResponse
  property_count: 1
  slug: amazon-iam-create-access-key-response
- name: CreateDelegationRequestRequest
  property_count: 9
  slug: amazon-iam-create-delegation-request-request
- name: CreateDelegationRequestResponse
  property_count: 2
  slug: amazon-iam-create-delegation-request-response
- name: CreateGroupResponse
  property_count: 1
  slug: amazon-iam-create-group-response
- name: CreateInstanceProfileRequest
  property_count: 3
  slug: amazon-iam-create-instance-profile-request
- name: CreateLoginProfileRequest
  property_count: 3
  slug: amazon-iam-create-login-profile-request
- name: CreateLoginProfileResponse
  property_count: 1
  slug: amazon-iam-create-login-profile-response
- name: CreateOpenIDConnectProviderRequest
  property_count: 4
  slug: amazon-iam-create-open-idconnect-provider-request
- name: CreateOpenIDConnectProviderResponse
  property_count: 2
  slug: amazon-iam-create-open-idconnect-provider-response
- name: CreatePolicyResponse
  property_count: 1
  slug: amazon-iam-create-policy-response
- name: CreatePolicyVersionRequest
  property_count: 3
  slug: amazon-iam-create-policy-version-request
- name: CreatePolicyVersionResponse
  property_count: 1
  slug: amazon-iam-create-policy-version-response
- name: CreateRoleResponse
  property_count: 1
  slug: amazon-iam-create-role-response
- name: CreateSAMLProviderRequest
  property_count: 5
  slug: amazon-iam-create-samlprovider-request
- name: CreateServiceSpecificCredentialRequest
  property_count: 3
  slug: amazon-iam-create-service-specific-credential-request
- name: CreateUserResponse
  property_count: 1
  slug: amazon-iam-create-user-response
- name: CreateVirtualMFADeviceRequest
  property_count: 3
  slug: amazon-iam-create-virtual-mfadevice-request
- name: CreateVirtualMFADeviceResponse
  property_count: 1
  slug: amazon-iam-create-virtual-mfadevice-response
- name: CrlDetailResponse
  property_count: 1
  slug: amazon-iam-crl-detail-response
- name: DeleteGroupPolicyRequest
  property_count: 2
  slug: amazon-iam-delete-group-policy-request
- name: DeleteLoginProfileRequest
  property_count: 1
  slug: amazon-iam-delete-login-profile-request
- name: DeletePolicyVersionRequest
  property_count: 2
  slug: amazon-iam-delete-policy-version-request
- name: DeleteRolePolicyRequest
  property_count: 2
  slug: amazon-iam-delete-role-policy-request
- name: DeleteServiceSpecificCredentialRequest
  property_count: 2
  slug: amazon-iam-delete-service-specific-credential-request
- name: DeleteSigningCertificateRequest
  property_count: 2
  slug: amazon-iam-delete-signing-certificate-request
- name: DeleteSSHPublicKeyRequest
  property_count: 2
  slug: amazon-iam-delete-sshpublic-key-request
- name: DeleteUserPolicyRequest
  property_count: 2
  slug: amazon-iam-delete-user-policy-request
- name: DeleteVirtualMFADeviceRequest
  property_count: 1
  slug: amazon-iam-delete-virtual-mfadevice-request
- name: DetachGroupPolicyRequest
  property_count: 2
  slug: amazon-iam-detach-group-policy-request
- name: DetachRolePolicyRequest
  property_count: 2
  slug: amazon-iam-detach-role-policy-request
- name: DetachUserPolicyRequest
  property_count: 2
  slug: amazon-iam-detach-user-policy-request
- name: EnableMFADeviceRequest
  property_count: 4
  slug: amazon-iam-enable-mfadevice-request
- name: GenerateServiceLastAccessedDetailsRequest
  property_count: 2
  slug: amazon-iam-generate-service-last-accessed-details-request
- name: GenerateServiceLastAccessedDetailsResponse
  property_count: 1
  slug: amazon-iam-generate-service-last-accessed-details-response
- name: GetAccountPasswordPolicyResponse
  property_count: 1
  slug: amazon-iam-get-account-password-policy-response
- name: GetDelegationRequestRequest
  property_count: 2
  slug: amazon-iam-get-delegation-request-request
- name: GetDelegationRequestResponse
  property_count: 3
  slug: amazon-iam-get-delegation-request-response
- name: GetFederationTokenRequest
  property_count: 6
  slug: amazon-iam-get-federation-token-request
- name: GetGroupPolicyRequest
  property_count: 2
  slug: amazon-iam-get-group-policy-request
- name: GetGroupResponse
  property_count: 1
  slug: amazon-iam-get-group-response
- name: GetLoginProfileRequest
  property_count: 1
  slug: amazon-iam-get-login-profile-request
- name: GetLoginProfileResponse
  property_count: 1
  slug: amazon-iam-get-login-profile-response
- name: GetMFADeviceResponse
  property_count: 4
  slug: amazon-iam-get-mfadevice-response
- name: GetOpenIDConnectProviderRequest
  property_count: 1
  slug: amazon-iam-get-open-idconnect-provider-request
- name: GetOpenIDConnectProviderResponse
  property_count: 5
  slug: amazon-iam-get-open-idconnect-provider-response
- name: GetPolicyResponse
  property_count: 1
  slug: amazon-iam-get-policy-response
- name: GetPolicyVersionRequest
  property_count: 2
  slug: amazon-iam-get-policy-version-request
- name: GetRolePolicyRequest
  property_count: 2
  slug: amazon-iam-get-role-policy-request
- name: GetRoleResponse
  property_count: 1
  slug: amazon-iam-get-role-response
- name: GetSAMLProviderResponse
  property_count: 7
  slug: amazon-iam-get-samlprovider-response
- name: GetServerCertificateRequest
  property_count: 1
  slug: amazon-iam-get-server-certificate-request
- name: GetServiceLastAccessedDetailsRequest
  property_count: 3
  slug: amazon-iam-get-service-last-accessed-details-request
- name: GetServiceLastAccessedDetailsResponse
  property_count: 8
  slug: amazon-iam-get-service-last-accessed-details-response
- name: GetServiceLastAccessedDetailsWithEntitiesRequest
  property_count: 4
  slug: amazon-iam-get-service-last-accessed-details-with-entities-request
- name: GetServiceLastAccessedDetailsWithEntitiesResponse
  property_count: 7
  slug: amazon-iam-get-service-last-accessed-details-with-entities-response
- name: GetSSHPublicKeyRequest
  property_count: 3
  slug: amazon-iam-get-sshpublic-key-request
- name: GetSSHPublicKeyResponse
  property_count: 1
  slug: amazon-iam-get-sshpublic-key-response
- name: GetUserPolicyRequest
  property_count: 2
  slug: amazon-iam-get-user-policy-request
- name: GetUserResponse
  property_count: 1
  slug: amazon-iam-get-user-response
- name: Group
  property_count: 5
  slug: amazon-iam-group
- name: ListAccessKeysResponse
  property_count: 1
  slug: amazon-iam-list-access-keys-response
- name: ListDelegationRequestsRequest
  property_count: 3
  slug: amazon-iam-list-delegation-requests-request
- name: ListDelegationRequestsResponse
  property_count: 3
  slug: amazon-iam-list-delegation-requests-response
- name: ListGroupPoliciesRequest
  property_count: 3
  slug: amazon-iam-list-group-policies-request
- name: ListGroupPoliciesResponse
  property_count: 3
  slug: amazon-iam-list-group-policies-response
- name: ListGroupsResponse
  property_count: 1
  slug: amazon-iam-list-groups-response
- name: ListInstanceProfilesForRoleRequest
  property_count: 3
  slug: amazon-iam-list-instance-profiles-for-role-request
- name: ListInstanceProfilesForRoleResponse
  property_count: 3
  slug: amazon-iam-list-instance-profiles-for-role-response
- name: ListInstanceProfilesRequest
  property_count: 3
  slug: amazon-iam-list-instance-profiles-request
- name: ListInstanceProfilesResponse
  property_count: 3
  slug: amazon-iam-list-instance-profiles-response
- name: ListMFADevicesRequest
  property_count: 3
  slug: amazon-iam-list-mfadevices-request
- name: ListMFADevicesResponse
  property_count: 3
  slug: amazon-iam-list-mfadevices-response
- name: ListPoliciesResponse
  property_count: 1
  slug: amazon-iam-list-policies-response
- name: ListPolicyVersionsRequest
  property_count: 3
  slug: amazon-iam-list-policy-versions-request
- name: ListPolicyVersionsResponse
  property_count: 3
  slug: amazon-iam-list-policy-versions-response
- name: ListRolePoliciesRequest
  property_count: 3
  slug: amazon-iam-list-role-policies-request
- name: ListRolePoliciesResponse
  property_count: 3
  slug: amazon-iam-list-role-policies-response
- name: ListRolesResponse
  property_count: 1
  slug: amazon-iam-list-roles-response
- name: ListServerCertificatesRequest
  property_count: 3
  slug: amazon-iam-list-server-certificates-request
- name: ListServerCertificatesResponse
  property_count: 3
  slug: amazon-iam-list-server-certificates-response
- name: ListServiceSpecificCredentialsRequest
  property_count: 5
  slug: amazon-iam-list-service-specific-credentials-request
- name: ListServiceSpecificCredentialsResponse
  property_count: 3
  slug: amazon-iam-list-service-specific-credentials-response
- name: ListSigningCertificatesRequest
  property_count: 3
  slug: amazon-iam-list-signing-certificates-request
- name: ListSigningCertificatesResponse
  property_count: 3
  slug: amazon-iam-list-signing-certificates-response
- name: ListSSHPublicKeysRequest
  property_count: 3
  slug: amazon-iam-list-sshpublic-keys-request
- name: ListSSHPublicKeysResponse
  property_count: 3
  slug: amazon-iam-list-sshpublic-keys-response
- name: ListUserPoliciesRequest
  property_count: 3
  slug: amazon-iam-list-user-policies-request
- name: ListUserPoliciesResponse
  property_count: 3
  slug: amazon-iam-list-user-policies-response
- name: ListUsersResponse
  property_count: 1
  slug: amazon-iam-list-users-response
- name: ListVirtualMFADevicesRequest
  property_count: 3
  slug: amazon-iam-list-virtual-mfadevices-request
- name: ListVirtualMFADevicesResponse
  property_count: 3
  slug: amazon-iam-list-virtual-mfadevices-response
- name: Policy
  property_count: 10
  slug: amazon-iam-policy
- name: ProfileDetailResponse
  property_count: 1
  slug: amazon-iam-profile-detail-response
- name: PutGroupPolicyRequest
  property_count: 3
  slug: amazon-iam-put-group-policy-request
- name: PutRolePolicyRequest
  property_count: 3
  slug: amazon-iam-put-role-policy-request
- name: PutUserPolicyRequest
  property_count: 3
  slug: amazon-iam-put-user-policy-request
- name: ResetServiceSpecificCredentialRequest
  property_count: 2
  slug: amazon-iam-reset-service-specific-credential-request
- name: Role
  property_count: 9
  slug: amazon-iam-role
- name: ScalarCrlRequest
  property_count: 1
  slug: amazon-iam-scalar-crl-request
- name: ScalarProfileRequest
  property_count: 1
  slug: amazon-iam-scalar-profile-request
- name: ScalarTrustAnchorRequest
  property_count: 1
  slug: amazon-iam-scalar-trust-anchor-request
- name: SimulateCustomPolicyRequest
  property_count: 12
  slug: amazon-iam-simulate-custom-policy-request
- name: SimulatePrincipalPolicyRequest
  property_count: 13
  slug: amazon-iam-simulate-principal-policy-request
- name: TagInstanceProfileRequest
  property_count: 2
  slug: amazon-iam-tag-instance-profile-request
- name: TagMFADeviceRequest
  property_count: 2
  slug: amazon-iam-tag-mfadevice-request
- name: TagOpenIDConnectProviderRequest
  property_count: 2
  slug: amazon-iam-tag-open-idconnect-provider-request
- name: TagSAMLProviderRequest
  property_count: 2
  slug: amazon-iam-tag-samlprovider-request
- name: Tag
  property_count: 2
  slug: amazon-iam-tag
- name: TagServerCertificateRequest
  property_count: 2
  slug: amazon-iam-tag-server-certificate-request
- name: TrustAnchorDetailResponse
  property_count: 1
  slug: amazon-iam-trust-anchor-detail-response
- name: UntagMFADeviceRequest
  property_count: 2
  slug: amazon-iam-untag-mfadevice-request
- name: UntagOpenIDConnectProviderRequest
  property_count: 2
  slug: amazon-iam-untag-open-idconnect-provider-request
- name: UntagServerCertificateRequest
  property_count: 2
  slug: amazon-iam-untag-server-certificate-request
- name: UpdateAccountPasswordPolicyRequest
  property_count: 9
  slug: amazon-iam-update-account-password-policy-request
- name: UpdateCrlRequest
  property_count: 3
  slug: amazon-iam-update-crl-request
- name: UpdateLoginProfileRequest
  property_count: 3
  slug: amazon-iam-update-login-profile-request
- name: UpdateProfileRequest
  property_count: 7
  slug: amazon-iam-update-profile-request
- name: UpdateSAMLProviderRequest
  property_count: 5
  slug: amazon-iam-update-samlprovider-request
- name: UpdateServerCertificateRequest
  property_count: 3
  slug: amazon-iam-update-server-certificate-request
- name: UpdateServiceSpecificCredentialRequest
  property_count: 3
  slug: amazon-iam-update-service-specific-credential-request
- name: UpdateSigningCertificateRequest
  property_count: 3
  slug: amazon-iam-update-signing-certificate-request
- name: UpdateSSHPublicKeyRequest
  property_count: 3
  slug: amazon-iam-update-sshpublic-key-request
- name: UpdateTrustAnchorRequest
  property_count: 4
  slug: amazon-iam-update-trust-anchor-request
- name: UploadServerCertificateRequest
  property_count: 6
  slug: amazon-iam-upload-server-certificate-request
- name: AWS IAM User
  property_count: 8
  slug: amazon-iam-user
json_structures:
- name: Amazon IAM Access Key Structure
  property_count: 5
  slug: amazon-iam-access-key-structure
- name: Amazon IAM Create Access Key Response Structure
  property_count: 1
  slug: amazon-iam-create-access-key-response-structure
- name: Amazon IAM Create Group Response Structure
  property_count: 1
  slug: amazon-iam-create-group-response-structure
- name: Amazon IAM Create Policy Response Structure
  property_count: 1
  slug: amazon-iam-create-policy-response-structure
- name: Amazon IAM Create Role Response Structure
  property_count: 1
  slug: amazon-iam-create-role-response-structure
- name: Amazon IAM Create User Response Structure
  property_count: 1
  slug: amazon-iam-create-user-response-structure
- name: Amazon IAM Get Group Response Structure
  property_count: 1
  slug: amazon-iam-get-group-response-structure
- name: Amazon IAM Get Policy Response Structure
  property_count: 1
  slug: amazon-iam-get-policy-response-structure
- name: Amazon IAM Get Role Response Structure
  property_count: 1
  slug: amazon-iam-get-role-response-structure
- name: Amazon IAM Get User Response Structure
  property_count: 1
  slug: amazon-iam-get-user-response-structure
- name: Amazon IAM Group Structure
  property_count: 5
  slug: amazon-iam-group-structure
- name: Amazon IAM List Access Keys Response Structure
  property_count: 1
  slug: amazon-iam-list-access-keys-response-structure
- name: Amazon IAM List Groups Response Structure
  property_count: 1
  slug: amazon-iam-list-groups-response-structure
- name: Amazon IAM List Policies Response Structure
  property_count: 1
  slug: amazon-iam-list-policies-response-structure
- name: Amazon IAM List Roles Response Structure
  property_count: 1
  slug: amazon-iam-list-roles-response-structure
- name: Amazon IAM List Users Response Structure
  property_count: 1
  slug: amazon-iam-list-users-response-structure
- name: Amazon IAM Policy Structure
  property_count: 10
  slug: amazon-iam-policy-structure
- name: Amazon IAM Role Structure
  property_count: 9
  slug: amazon-iam-role-structure
- name: Amazon IAM Tag Structure
  property_count: 2
  slug: amazon-iam-tag-structure
- name: Amazon IAM User Structure
  property_count: 8
  slug: amazon-iam-user-structure
jsonld:
- class_count: 0
  name: Amazon Iam Context
  property_count: 6
  slug: amazon-iam-context
layout: provider
mcp_servers:
- description: MCP server; 28 tools listed.
  name: AWS IAM MCP Server
  slug: aws-iam-mcp-server
modified: '2026-05-19'
name: Amazon IAM
nav: Providers
network: true
overview: 'Amazon IAM is listed with 28 APIs on the [APIs.io](https://apis.io/) network, including Access Keys API, Groups API, Policies API, and 25 more. Tagged areas include Identity and Access Management, Authentication, Authorization, Amazon Web Services, and Identity.


  The Amazon IAM catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon IAM''s developer surface includes API reference, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 50 more developer resources.'
plans:
- name: Amazon IAM Plans Pricing
  plan_count: 1
  slug: amazon-iam-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Amazon IAM Rate Limits
  slug: amazon-iam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon IAM — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-iam-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon IAM API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 4
  slug: amazon-iam-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon IAM API Rules
  rule_count: 25
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 13
  slug: amazon-iam-spectral-rules
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 69.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.53
  coverage:
    artifact_dirs: 45
    catalog_earned: 79.0
    catalog_earned_first_party: 16.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 81.1
    developer_ergonomics: 70.9
    discoverability: 88.3
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-iam/amazon-iam-2026-06-20T171703.png
security:
- kind: authentication
  name: Amazon IAM Authentication
  slug: amazon-iam-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon IAM Domain Security
  slug: amazon-iam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon IAM Vulnerability Disclosure
  slug: amazon-iam-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon IAM Trust Center
  slug: amazon-iam-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-iam
tags:
- Identity and Access Management
- Authentication
- Authorization
- Amazon Web Services
- Identity
- Security
use_cases:
- description: Grant only the permissions required for specific tasks to reduce the attack surface.
  name: Least Privilege Access
- description: Enable users in one AWS account to assume roles in another account.
  name: Cross-Account Access
- description: Allow AWS services to access other services on your behalf through service roles.
  name: Service-to-Service Authorization
- description: Use STS to issue temporary security credentials for short-lived access.
  name: Temporary Credentials
- description: Audit IAM configurations to ensure compliance with security policies and regulations.
  name: Security Compliance
website: https://aws.amazon.com/iam/
---
