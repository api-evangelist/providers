---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 3
  name: Amazon Organizations Agentic Access
  operation_count: 63
  slug: amazon-organizations-agentic-access
  summary_line: 63 operations · 44 acting · 3 human-in-the-loop
api_count: 9
apis:
- baseURL: https://organizations.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing organizations
  name: Amazon Organizations API
  phrasing_intents:
  - id: CreateOrganization
    intent: Create an organization
    question: How do I create a new AWS organization?
  - id: DeleteOrganization
    intent: Delete the organization
    question: How do I delete my AWS organization once all member accounts are gone?
  - id: DescribeOrganization
    intent: Describe the organization my account belongs to
    question: How do I look up details about the organization my account belongs to?
  phrasing_ops: 3
  slug: amazon-organizations-organizations-api
- baseURL: https://organizations.amazonaws.com
  baseurl_source: declared
  description: The Organizations Account API from Amazon Organizations — 6 operation(s) for organizations account.
  name: Amazon Organizations Organizations Account API
  phrasing_intents:
  - id: CreateAccount
    intent: Create a new member account
    question: How do I create a new AWS account that joins my organization automatically?
  - id: DescribeAccount
    intent: Get details about an account
    question: What are the details of a specific account in my organization?
  - id: ListAccounts
    intent: List all accounts in the organization
    question: Which accounts are in my organization?
  - id: ListAccountsForParent
    intent: List accounts in a root or OU
    question: Which accounts are in a particular root or organizational unit?
  - id: ListAccountsWithInvalidEffectivePolicy
    intent: Find accounts with invalid effective policies
    question: Which accounts in my organization have effective policies that fail validation?
  - id: RemoveAccountFromOrganization
    intent: Remove an account from the organization
    question: How do I pull an account out of my organization?
  phrasing_ops: 6
  slug: amazon-organizations-account-api
- baseURL: https://organizations.amazonaws.com
  baseurl_source: declared
  description: The Organizations Aws Service Access API from Amazon Organizations — 3 operation(s) for organizations aws service access.
  name: Amazon Organizations Organizations Aws Service Access API
  phrasing_intents:
  - id: DisableAWSServiceAccess
    intent: Disable a service's integration with Organizations
    question: How do I stop a service from creating roles in new accounts?
  - id: EnableAWSServiceAccess
    intent: Enable a service's integration with Organizations
    question: How do I let a service view my organization structure?
  - id: ListAWSServiceAccessForOrganization
    intent: List services integrated with Organizations
    question: Which services are integrated with my organization?
  phrasing_ops: 3
  slug: amazon-organizations-aws-service-access-api
- baseURL: https://organizations.amazonaws.com
  baseurl_source: declared
  description: The Organizations Delegated Administrator API from Amazon Organizations — 3 operation(s) for organizations delegated administrator.
  name: Amazon Organizations Organizations Delegated Administrator API
  phrasing_intents:
  - id: DeregisterDelegatedAdministrator
    intent: Remove a delegated administrator for a service
    question: How do I stop a member account from administering a service for the whole organization?
  - id: ListDelegatedAdministrators
    intent: List delegated administrators for a service
    question: Which member accounts are delegated administrators for a given service?
  - id: RegisterDelegatedAdministrator
    intent: Make a member account a delegated administrator
    question: How do I let a member account administer a service for the whole organization?
  phrasing_ops: 3
  slug: amazon-organizations-delegated-administrator-api
- baseURL: https://organizations.amazonaws.com
  baseurl_source: declared
  description: The Organizations Handshake API from Amazon Organizations — 5 operation(s) for organizations handshake.
  name: Amazon Organizations Organizations Handshake API
  phrasing_intents:
  - id: AcceptHandshake
    intent: Accept a handshake
    question: How do I accept an invitation to join an organization?
  - id: CancelHandshake
    intent: Cancel a handshake
    question: Can I cancel a handshake I sent?
  - id: DescribeHandshake
    intent: Describe a handshake
    question: What are the details of a handshake?
  - id: ListHandshakesForAccount
    intent: List handshakes received by an account
    question: Which handshakes have I received?
  - id: ListHandshakesForOrganization
    intent: List handshakes sent by the organization
    question: Which handshakes have I sent?
  phrasing_ops: 5
  slug: amazon-organizations-handshake-api
- baseURL: https://organizations.amazonaws.com
  baseurl_source: declared
  description: The Organizations Operations API from Amazon Organizations — 27 operation(s) for organizations operations.
  name: Amazon Organizations Organizations Operations API
  phrasing_intents:
  - id: CloseAccount
    intent: Close a member account
    question: How do I close a member account in my organization?
  - id: DeclineHandshake
    intent: Decline an invitation handshake
    question: How do I decline an invitation to join an organization?
  - id: InviteAccountToOrganization
    intent: Invite an account to join
    question: How do I invite another account to join my organization?
  - id: InviteOrganizationToTransferResponsibility
    intent: Invite another org to manage my responsibilities
    question: How do I hand over billing responsibility to another organization?
  - id: LeaveOrganization
    intent: Leave the organization as a member account
    question: How can a member account leave its parent organization on its own?
  - id: MoveAccount
    intent: Move an account between roots or OUs
    question: How do I move an account from one OU to another?
  - id: TerminateResponsibilityTransfer
    intent: End a responsibility transfer
    question: How do I end a transfer of responsibility between organizations?
  - id: CreateGovCloudAccount
    intent: Create a GovCloud account
    question: How do I create a new account in the GovCloud region?
  phrasing_ops: 27
  slug: amazon-organizations-operations-api
- baseURL: https://organizations.amazonaws.com
  baseurl_source: declared
  description: The Organizations Organizational Unit API from Amazon Organizations — 5 operation(s) for organizations organizational unit.
  name: Amazon Organizations Organizations Organizational Unit API
  phrasing_intents:
  - id: CreateOrganizationalUnit
    intent: Create an organizational unit
    question: How do I create a new OU to group accounts?
  - id: DeleteOrganizationalUnit
    intent: Delete an organizational unit
    question: How do I remove an OU I no longer need?
  - id: DescribeOrganizationalUnit
    intent: Describe an organizational unit
    question: What are the details of a specific OU?
  - id: ListOrganizationalUnitsForParent
    intent: List OUs under a parent
    question: Which OUs are in a root or parent OU?
  - id: UpdateOrganizationalUnit
    intent: Rename an organizational unit
    question: How do I rename an OU without changing its ID?
  phrasing_ops: 5
  slug: amazon-organizations-organizational-unit-api
- baseURL: https://organizations.amazonaws.com
  baseurl_source: declared
  description: The Organizations Policy API from Amazon Organizations — 8 operation(s) for organizations policy.
  name: Amazon Organizations Organizations Policy API
  phrasing_intents:
  - id: AttachPolicy
    intent: Attach a policy to an account or OU
    question: How do I apply a service control policy to an AWS account?
  - id: CreatePolicy
    intent: Create a policy
    question: How do I create a new service control policy?
  - id: DeletePolicy
    intent: Delete a policy
    question: How do I remove a policy from my organization?
  - id: DescribePolicy
    intent: Get details of a policy
    question: What type and content does a given policy have?
  - id: DetachPolicy
    intent: Detach a policy from an account or OU
    question: How do I remove a service control policy from an account?
  - id: ListPolicies
    intent: List policies of a type
    question: Which service control policies exist in my organization?
  - id: ListPoliciesForTarget
    intent: List policies attached to a target
    question: Which policies are attached to a particular account?
  - id: UpdatePolicy
    intent: Update a policy's name, description or content
    question: How do I change the description of an existing policy?
  phrasing_ops: 8
  slug: amazon-organizations-policy-api
- baseURL: https://organizations.amazonaws.com
  baseurl_source: declared
  description: The Organizations Resource Policy API from Amazon Organizations — 3 operation(s) for organizations resource policy.
  name: Amazon Organizations Organizations Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete the organization resource policy
    question: Can I remove the resource policy from my organization?
  - id: DescribeResourcePolicy
    intent: Get the organization resource policy
    question: What does the organization's resource policy currently allow?
  - id: PutResourcePolicy
    intent: Create or update the organization resource policy
    question: How do I set a resource policy on my organization?
  phrasing_ops: 3
  slug: amazon-organizations-resource-policy-api
arazzos:
- description: Create an organization with a caller-chosen feature set and branch on the result.
  name: Amazon Organizations Bootstrap Organization By Feature Set
  slug: amazon-organizations-bootstrap-organization-by-feature-set-workflow
- description: Create an organization and capture the management account identity from the response.
  name: Amazon Organizations Capture Management Account Identity
  slug: amazon-organizations-capture-management-account-identity-workflow
- description: Create a new AWS organization with the ALL feature set enabled.
  name: Amazon Organizations Create Organization With All Features
  slug: amazon-organizations-create-organization-all-features-workflow
- description: Create an AWS organization limited to the consolidated billing feature set.
  name: Amazon Organizations Create Consolidated Billing Organization
  slug: amazon-organizations-create-organization-consolidated-billing-workflow
- description: Create an organization and surface its organization and management account ARNs.
  name: Amazon Organizations Record Organization ARNs
  slug: amazon-organizations-record-organization-arns-workflow
- description: Create an organization and assert that it came back with the requested feature set.
  name: Amazon Organizations Verify Organization Feature Set
  slug: amazon-organizations-verify-organization-feature-set-workflow
artifact_total: 88
collections:
- collection_type: postman
  name: Amazon Organizations AWS Organizations API
  slug: postman-amazon-organizations
- collection_type: open
  name: Amazon AWS Organizations API
  slug: open-amazon-organizations-organizations-api
- collection_type: open
  name: Amazon Organizations AWS Organizations API
  slug: open-amazon-organizations
common:
- group: design
  href: https://artifacts.apis.io/amazon-organizations/rules/amazon-organizations-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-organizations-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/rules/amazon-organizations-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-organizations-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/rules/amazon-organizations-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-organizations-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/vocabulary/amazon-organizations-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-organizations-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/data-model/amazon-organizations-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-organizations-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-organizations/changelog/amazon-organizations-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-organizations-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/errors/amazon-organizations-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-organizations-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/errors/amazon-organizations-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-organizations-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/conformance/amazon-organizations-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-organizations-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-organizations/llms/amazon-organizations-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-organizations-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-organizations/mcp/amazon-organizations-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-organizations-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-organizations/well-known/amazon-organizations-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-organizations-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-organizations/well-known/amazon-organizations-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-organizations-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-organizations/hosts/amazon-organizations-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-organizations-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-organizations/vendors/amazon-organizations-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-organizations-vendors.yml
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
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/organizations/index.html
- group: other
  href: https://artifacts.apis.io/amazon-organizations/capabilities/amazon-organizations-capability-edges.yml
  title: Amazon Organizations Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-organizations-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-organizations/plans/amazon-organizations-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-organizations-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-organizations/rate-limits/amazon-organizations-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-organizations-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-organizations/finops/amazon-organizations-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-organizations-finops.yml
- group: agent
  href: https://artifacts.apis.io/amazon-organizations/agentic-access/amazon-organizations-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-organizations-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-organizations/security/amazon-organizations-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-organizations-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-organizations/security/amazon-organizations-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-organizations-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-organizations/security/amazon-organizations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-organizations-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-organizations/authentication/amazon-organizations-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-organizations-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-organizations/overview
- group: design
  href: https://artifacts.apis.io/amazon-organizations/arazzo/amazon-organizations-bootstrap-organization-by-feature-set-workflow.yml
  title: Amazon Organizations Bootstrap Organization By Feature Set
  type: Arazzo
  url: arazzo/amazon-organizations-bootstrap-organization-by-feature-set-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/arazzo/amazon-organizations-capture-management-account-identity-workflow.yml
  title: Amazon Organizations Capture Management Account Identity
  type: Arazzo
  url: arazzo/amazon-organizations-capture-management-account-identity-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/arazzo/amazon-organizations-create-organization-all-features-workflow.yml
  title: Amazon Organizations Create Organization With All Features
  type: Arazzo
  url: arazzo/amazon-organizations-create-organization-all-features-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/arazzo/amazon-organizations-create-organization-consolidated-billing-workflow.yml
  title: Amazon Organizations Create Consolidated Billing Organization
  type: Arazzo
  url: arazzo/amazon-organizations-create-organization-consolidated-billing-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/arazzo/amazon-organizations-record-organization-arns-workflow.yml
  title: Amazon Organizations Record Organization ARNs
  type: Arazzo
  url: arazzo/amazon-organizations-record-organization-arns-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/arazzo/amazon-organizations-verify-organization-feature-set-workflow.yml
  title: Amazon Organizations Verify Organization Feature Set
  type: Arazzo
  url: arazzo/amazon-organizations-verify-organization-feature-set-workflow.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/security/tag/aws-organizations/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/organizations/
- group: docs
  title: ''
  type: CLI Reference
  url: https://docs.aws.amazon.com/cli/latest/reference/organizations/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: operate
  title: ''
  type: Service Status
  url: https://status.aws.amazon.com/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/organizations/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/organizations/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/organizations/getting-started/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/organizations/faqs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-organizations
- group: build
  title: ''
  type: Code Examples
  url: https://docs.aws.amazon.com/code-library/latest/ug/organizations_code_examples.html
- group: design
  href: https://artifacts.apis.io/amazon-organizations/rules/amazon-organizations-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-organizations-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/vocabulary/amazon-organizations-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-organizations-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-organizations/json-ld/amazon-organizations-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-organizations-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-organizations/json-ld/amazon-organizations-openapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-organizations-openapi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-organizations/json-schema/amazon-organizations-schema.json
  title: Amazon Organizations
  type: JSONSchema
  url: json-schema/amazon-organizations-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-organizations/json-schema/openapi-account-schema.json
  title: Openapi Account
  type: JSONSchema
  url: json-schema/openapi-account-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-organizations/json-schema/openapi-organization-schema.json
  title: Openapi Organization
  type: JSONSchema
  url: json-schema/openapi-organization-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-organizations/json-schema/openapi-organizational-unit-schema.json
  title: Openapi Organizational Unit
  type: JSONSchema
  url: json-schema/openapi-organizational-unit-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-organizations/json-schema/openapi-policy-schema.json
  title: Openapi Policy
  type: JSONSchema
  url: json-schema/openapi-policy-schema.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-organizations/terms/amazon-organizations-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-organizations-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-organizations/privacy/amazon-organizations-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-organizations-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-organizations/compliance/amazon-organizations-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-organizations-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-organizations/eligibility/amazon-organizations-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-organizations-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-organizations/ai-preferences/amazon-organizations-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-organizations-ai-preferences.yml
created: '2024-01-15'
description: AWS Organizations is an account management service that enables you to consolidate multiple AWS accounts into an organization that you create and centrally manage.
examples:
- key_count: 11
  name: Amazon Organizations Example
  slug: amazon-organizations-example
- key_count: 7
  name: Openapi Account Example
  slug: openapi-account-example
- key_count: 6
  name: Openapi Organization Example
  slug: openapi-organization-example
- key_count: 3
  name: Openapi Organizational Unit Example
  slug: openapi-organizational-unit-example
- key_count: 2
  name: Openapi Policy Example
  slug: openapi-policy-example
finops:
- has_sources: true
  method: derived
  name: Amazon Organizations Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-organizations-finops
  template: true
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: AttachPolicyRequest
  property_count: 2
  slug: amazon-organizations-attach-policy-request
- name: CancelHandshakeRequest
  property_count: 1
  slug: amazon-organizations-cancel-handshake-request
- name: CreateAccountRequest
  property_count: 5
  slug: amazon-organizations-create-account-request
- name: CreateGovCloudAccountRequest
  property_count: 5
  slug: amazon-organizations-create-gov-cloud-account-request
- name: CreateOrganizationalUnitRequest
  property_count: 3
  slug: amazon-organizations-create-organizational-unit-request
- name: CreatePolicyRequest
  property_count: 5
  slug: amazon-organizations-create-policy-request
- name: DeleteOrganizationalUnitRequest
  property_count: 1
  slug: amazon-organizations-delete-organizational-unit-request
- name: DeregisterDelegatedAdministratorRequest
  property_count: 2
  slug: amazon-organizations-deregister-delegated-administrator-request
- name: DescribeHandshakeRequest
  property_count: 1
  slug: amazon-organizations-describe-handshake-request
- name: DescribeOrganizationalUnitRequest
  property_count: 1
  slug: amazon-organizations-describe-organizational-unit-request
- name: DescribeResourcePolicyResponse
  property_count: 1
  slug: amazon-organizations-describe-resource-policy-response
- name: DetachPolicyRequest
  property_count: 2
  slug: amazon-organizations-detach-policy-request
- name: DisableAWSServiceAccessRequest
  property_count: 1
  slug: amazon-organizations-disable-awsservice-access-request
- name: EnableAWSServiceAccessRequest
  property_count: 1
  slug: amazon-organizations-enable-awsservice-access-request
- name: InviteOrganizationToTransferResponsibilityRequest
  property_count: 6
  slug: amazon-organizations-invite-organization-to-transfer-responsibility-request
- name: ListAccountsForParentRequest
  property_count: 3
  slug: amazon-organizations-list-accounts-for-parent-request
- name: ListAccountsForParentResponse
  property_count: 2
  slug: amazon-organizations-list-accounts-for-parent-response
- name: ListAccountsResponse
  property_count: 2
  slug: amazon-organizations-list-accounts-response
- name: ListAccountsWithInvalidEffectivePolicyRequest
  property_count: 3
  slug: amazon-organizations-list-accounts-with-invalid-effective-policy-request
- name: ListAccountsWithInvalidEffectivePolicyResponse
  property_count: 3
  slug: amazon-organizations-list-accounts-with-invalid-effective-policy-response
- name: ListAWSServiceAccessForOrganizationRequest
  property_count: 2
  slug: amazon-organizations-list-awsservice-access-for-organization-request
- name: ListAWSServiceAccessForOrganizationResponse
  property_count: 2
  slug: amazon-organizations-list-awsservice-access-for-organization-response
- name: ListChildrenRequest
  property_count: 4
  slug: amazon-organizations-list-children-request
- name: ListDelegatedAdministratorsRequest
  property_count: 3
  slug: amazon-organizations-list-delegated-administrators-request
- name: ListDelegatedAdministratorsResponse
  property_count: 2
  slug: amazon-organizations-list-delegated-administrators-response
- name: ListEffectivePolicyValidationErrorsRequest
  property_count: 4
  slug: amazon-organizations-list-effective-policy-validation-errors-request
- name: ListEffectivePolicyValidationErrorsResponse
  property_count: 6
  slug: amazon-organizations-list-effective-policy-validation-errors-response
- name: ListHandshakesForAccountRequest
  property_count: 3
  slug: amazon-organizations-list-handshakes-for-account-request
- name: ListHandshakesForAccountResponse
  property_count: 2
  slug: amazon-organizations-list-handshakes-for-account-response
- name: ListHandshakesForOrganizationRequest
  property_count: 3
  slug: amazon-organizations-list-handshakes-for-organization-request
- name: ListHandshakesForOrganizationResponse
  property_count: 2
  slug: amazon-organizations-list-handshakes-for-organization-response
- name: ListOrganizationalUnitsForParentRequest
  property_count: 3
  slug: amazon-organizations-list-organizational-units-for-parent-request
- name: ListOrganizationalUnitsForParentResponse
  property_count: 2
  slug: amazon-organizations-list-organizational-units-for-parent-response
- name: ListPoliciesForTargetRequest
  property_count: 4
  slug: amazon-organizations-list-policies-for-target-request
- name: ListPoliciesRequest
  property_count: 3
  slug: amazon-organizations-list-policies-request
- name: MoveAccountRequest
  property_count: 3
  slug: amazon-organizations-move-account-request
- name: PutResourcePolicyRequest
  property_count: 2
  slug: amazon-organizations-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 1
  slug: amazon-organizations-put-resource-policy-response
- name: RegisterDelegatedAdministratorRequest
  property_count: 2
  slug: amazon-organizations-register-delegated-administrator-request
- name: AWS Organizations Definition
  property_count: 11
  slug: amazon-organizations
- name: UpdateOrganizationalUnitRequest
  property_count: 2
  slug: amazon-organizations-update-organizational-unit-request
- name: UpdatePolicyRequest
  property_count: 4
  slug: amazon-organizations-update-policy-request
- name: Account
  property_count: 7
  slug: openapi-account
- name: Organization
  property_count: 6
  slug: openapi-organization
- name: OrganizationalUnit
  property_count: 3
  slug: openapi-organizational-unit
- name: Policy
  property_count: 2
  slug: openapi-policy
json_structures:
- name: Amazon Organizations Structure
  property_count: 11
  slug: amazon-organizations-structure
- name: Openapi Account Structure
  property_count: 7
  slug: openapi-account-structure
- name: Openapi Organization Structure
  property_count: 6
  slug: openapi-organization-structure
- name: Openapi Organizational Unit Structure
  property_count: 3
  slug: openapi-organizational-unit-structure
- name: Openapi Policy Structure
  property_count: 2
  slug: openapi-policy-structure
jsonld:
- class_count: 0
  name: Amazon Organizations Context
  property_count: 5
  slug: amazon-organizations-context
- class_count: 4
  name: Amazon Organizations Openapi Context
  property_count: 14
  slug: amazon-organizations-openapi-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon Organizations MCP
  slug: amazon-organizations-mcp
modified: '2026-09-16'
name: Amazon Organizations
nav: Providers
network: true
overview: 'Amazon Organizations is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Organizations Account API, Organizations Aws Service Access API, and 7 more. Tagged areas include Account Management, Amazon Web Services, Consolidated Billing, Governance, and Multi-Account.


  The Amazon Organizations catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Organizations'' developer surface includes changelog, signup flow, API reference, authentication, engineering blog, support, developer console, and 61 more developer resources.'
plans:
- name: Amazon Organizations Plans Pricing
  plan_count: 1
  slug: amazon-organizations-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 9
  name: Amazon Organizations Rate Limits
  slug: amazon-organizations-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon Organizations — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: amazon-organizations-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon Organizations API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: amazon-organizations-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon Organizations API Rules
  rule_count: 25
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 14
  slug: amazon-organizations-spectral-rules
score:
  band: exemplar
  composite: 71.1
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
    base: 68.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.05
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.0
    catalog_earned_first_party: 20.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 80.8
    developer_ergonomics: 70.9
    discoverability: 80.0
    operational_transparency: 57.1
  previous_composite: 71.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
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
screenshot: https://apis.io/screenshots/amazon-organizations/amazon-organizations-2026-06-20T171753.png
security:
- kind: authentication
  name: Amazon Organizations Authentication
  slug: amazon-organizations-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Organizations Domain Security
  slug: amazon-organizations-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Organizations Vulnerability Disclosure
  slug: amazon-organizations-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Organizations Trust Center
  slug: amazon-organizations-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-organizations
tags:
- Account Management
- Amazon Web Services
- Consolidated Billing
- Governance
- Multi-Account
- Organization
- Policies
website: https://aws.amazon.com/organizations/
---
