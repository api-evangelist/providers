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
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Amazon Firewall Manager Agentic Access
  operation_count: 42
  slug: amazon-firewall-manager-agentic-access
  summary_line: 42 operations · 21 acting
api_count: 9
apis:
- baseURL: https://fms.amazonaws.com
  baseurl_source: declared
  description: Firewall Manager administrator account management
  name: Amazon Firewall Manager Admin Accounts API
  phrasing_intents:
  - id: AssociateAdminAccount
    intent: Make an account the default Firewall Manager admin
    question: How do I make a member account the default administrator for Firewall Manager?
  - id: DisassociateAdminAccount
    intent: Disassociate the Firewall Manager admin account
    question: How do I stop an account from being the default Firewall Manager administrator?
  - id: GetAdminAccount
    intent: Get the Firewall Manager default administrator
    question: Which Organizations account is set as the default administrator for Firewall Manager?
  - id: ListAdminAccountsForOrganization
    intent: List onboarded Firewall Manager administrators
    question: Which accounts have onboarded as Firewall Manager administrators?
  - id: PutAdminAccount
    intent: Create or update a Firewall Manager admin account
    question: How do I onboard a new administrator account for Firewall Manager?
  phrasing_ops: 5
  slug: amazon-firewall-manager-admin-accounts-api
- baseURL: https://fms.amazonaws.com
  baseurl_source: declared
  description: Compliance status and violations
  name: Amazon Firewall Manager Compliance API
  phrasing_intents:
  - id: GetComplianceDetail
    intent: Get compliance details for a member account
    question: Which resources in a member account are out of compliance with a Firewall Manager policy?
  phrasing_ops: 1
  slug: amazon-firewall-manager-compliance-api
- baseURL: https://fms.amazonaws.com
  baseurl_source: declared
  description: Member account association
  name: Amazon Firewall Manager Member Accounts API
  phrasing_intents:
  - id: ListMemberAccounts
    intent: List member accounts in the organization
    question: Which member accounts are in my organization?
  phrasing_ops: 1
  slug: amazon-firewall-manager-member-accounts-api
- baseURL: https://fms.amazonaws.com
  baseurl_source: declared
  description: Firewall Manager security policies
  name: Amazon Firewall Manager Policies API
  phrasing_intents:
  - id: DeletePolicy
    intent: Delete a Firewall Manager policy
    question: How do I permanently remove a WAF or Shield Advanced policy from Firewall Manager?
  - id: GetPolicy
    intent: Get a Firewall Manager policy
    question: What type and settings does a particular Firewall Manager policy have?
  - id: ListPolicies
    intent: List Firewall Manager policies
    question: Which Firewall Manager policies exist in my organization?
  - id: PutPolicy
    intent: Create a Firewall Manager policy
    question: How do I create a WAF or Shield Advanced policy in Firewall Manager?
  phrasing_ops: 4
  slug: amazon-firewall-manager-policies-api
- baseURL: https://fms.amazonaws.com
  baseurl_source: declared
  description: Resource sets and tags
  name: Amazon Firewall Manager Resources API
  phrasing_intents:
  - id: BatchAssociateResource
    intent: Add resources to a resource set
    question: How do I add several resources to a Firewall Manager resource set at once?
  - id: BatchDisassociateResource
    intent: Remove resources from a resource set
    question: How do I remove resources from a resource set in bulk?
  - id: TagResource
    intent: Tag a Firewall Manager resource
    question: How do I add tags to a Firewall Manager policy or application list?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove tags from a Firewall Manager resource?
  - id: ListResourceSets
    intent: List resource sets
    question: Which resource sets have I created in Firewall Manager?
  - id: PutResourceSet
    intent: Create a resource set
    question: How do I define a resource set that imports resources into a policy?
  - id: ListTagsForResource
    intent: List tags on a resource
    question: What tags are on a Firewall Manager resource?
  phrasing_ops: 7
  slug: amazon-firewall-manager-resources-api
- baseURL: https://fms.amazonaws.com
  baseurl_source: declared
  description: The Firewall Manager Apps List API from Amazon Firewall Manager — 4 operation(s) for firewall manager apps list.
  name: Amazon Firewall Manager Firewall Manager Apps List API
  phrasing_intents:
  - id: DeleteAppsList
    intent: Delete an applications list
    question: How do I permanently delete an applications list?
  - id: GetAppsList
    intent: Get an applications list
    question: What apps are in a given applications list?
  - id: ListAppsLists
    intent: List applications lists
    question: Which applications lists exist in Firewall Manager?
  - id: PutAppsList
    intent: Create an applications list
    question: How do I create a custom applications list?
  phrasing_ops: 4
  slug: amazon-firewall-manager-apps-list-api
- baseURL: https://fms.amazonaws.com
  baseurl_source: declared
  description: The Firewall Manager Notification Channel API from Amazon Firewall Manager — 3 operation(s) for firewall manager notification channel.
  name: Amazon Firewall Manager Firewall Manager Notification Channel API
  phrasing_intents:
  - id: DeleteNotificationChannel
    intent: Delete the Firewall Manager notification channel
    question: How do I stop Firewall Manager from recording its logs to an SNS topic?
  - id: GetNotificationChannel
    intent: Show the Firewall Manager notification channel
    question: Which SNS topic is Firewall Manager currently sending its logs to?
  - id: PutNotificationChannel
    intent: Set the SNS topic for Firewall Manager logs
    question: How do I start recording Firewall Manager activity in an SNS topic?
  phrasing_ops: 3
  slug: amazon-firewall-manager-notification-channel-api
- baseURL: https://fms.amazonaws.com
  baseurl_source: declared
  description: The Firewall Manager Operations API from Amazon Firewall Manager — 13 operation(s) for firewall manager operations.
  name: Amazon Firewall Manager Firewall Manager Operations API
  phrasing_intents:
  - id: AssociateThirdPartyFirewall
    intent: Associate a third-party firewall
    question: How do I let Firewall Manager manage a third-party firewall tenant?
  - id: DisassociateThirdPartyFirewall
    intent: Disassociate a third-party firewall
    question: How do I stop Firewall Manager from managing a third-party firewall?
  - id: DeleteResourceSet
    intent: Delete a resource set
    question: How do I delete a resource set I no longer use?
  - id: GetResourceSet
    intent: Get a resource set
    question: What resources are in a particular resource set?
  - id: GetAdminScope
    intent: Get an administrator's scope
    question: Which resources can a given administrator manage?
  - id: GetProtectionStatus
    intent: Get Shield Advanced attack protection status
    question: Is Shield Advanced protecting my account from DDoS attacks?
  - id: GetThirdPartyFirewallAssociationStatus
    intent: Check third-party firewall onboarding status
    question: Has my account been onboarded to a third-party firewall vendor?
  - id: GetViolationDetails
    intent: Get violations for a resource
    question: Why is a specific resource violating a Firewall Manager policy?
  phrasing_ops: 13
  slug: amazon-firewall-manager-operations-api
- baseURL: https://fms.amazonaws.com
  baseurl_source: declared
  description: The Firewall Manager Protocols List API from Amazon Firewall Manager — 4 operation(s) for firewall manager protocols list.
  name: Amazon Firewall Manager Firewall Manager Protocols List API
  phrasing_intents:
  - id: DeleteProtocolsList
    intent: Delete a Firewall Manager protocols list
    question: How do I permanently remove a custom protocols list from Firewall Manager?
  - id: GetProtocolsList
    intent: Get a Firewall Manager protocols list
    question: What protocols are in a given Firewall Manager protocols list?
  - id: ListProtocolsLists
    intent: List Firewall Manager protocols lists
    question: Which custom protocols lists exist in Firewall Manager?
  - id: PutProtocolsList
    intent: Create a Firewall Manager protocols list
    question: How do I create a custom protocols list for Firewall Manager?
  phrasing_ops: 4
  slug: amazon-firewall-manager-protocols-list-api
arazzos:
- description: Resolve a policy, enumerate member accounts, and pull compliance detail for a chosen account.
  name: Amazon Firewall Manager Audit Policy Compliance
  slug: amazon-firewall-manager-audit-policy-compliance-workflow
- description: Create or update a resource set and apply tags to the resulting resource set ARN.
  name: Amazon Firewall Manager Create And Tag Resource Set
  slug: amazon-firewall-manager-create-and-tag-resource-set-workflow
- description: Create or update a Firewall Manager policy and confirm it persisted by reading it back.
  name: Amazon Firewall Manager Create And Verify Policy
  slug: amazon-firewall-manager-create-and-verify-policy-workflow
- description: Confirm a policy exists, then delete it and all of its managed resources.
  name: Amazon Firewall Manager Decommission Policy
  slug: amazon-firewall-manager-decommission-policy-workflow
- description: Find a policy in the policy list and apply governance tags to its ARN when it exists.
  name: Amazon Firewall Manager Find And Tag Policy
  slug: amazon-firewall-manager-find-and-tag-policy-workflow
- description: List resource sets, read one back by id, and apply an ownership tag to it.
  name: Amazon Firewall Manager Inventory And Tag Resource Set
  slug: amazon-firewall-manager-inventory-and-tag-resource-set-workflow
- description: Set the Firewall Manager administrator account and confirm its association and role status.
  name: Amazon Firewall Manager Onboard Admin Account
  slug: amazon-firewall-manager-onboard-admin-account-workflow
- description: Create a resource set and then create a policy scoped to the same resource type.
  name: Amazon Firewall Manager Resource Set Driven Policy
  slug: amazon-firewall-manager-resource-set-driven-policy-workflow
artifact_total: 103
collections:
- collection_type: postman
  name: AWS Firewall Manager API
  slug: postman-amazon-firewall-manager
- collection_type: open
  name: AWS Firewall Manager Admin Accounts API
  slug: open-amazon-firewall-manager-admin-accounts-api
- collection_type: open
  name: AWS Firewall Manager Admin Accounts Compliance API
  slug: open-amazon-firewall-manager-compliance-api
- collection_type: open
  name: AWS Firewall Manager Admin Accounts Member Accounts API
  slug: open-amazon-firewall-manager-member-accounts-api
- collection_type: open
  name: AWS Firewall Manager Admin Accounts Policies API
  slug: open-amazon-firewall-manager-policies-api
- collection_type: open
  name: AWS Firewall Manager Admin Accounts Resources API
  slug: open-amazon-firewall-manager-resources-api
- collection_type: open
  name: AWS Firewall Manager API
  slug: open-amazon-firewall-manager
common:
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/rules/amazon-firewall-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-firewall-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/rules/amazon-firewall-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-firewall-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/rules/amazon-firewall-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-firewall-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/vocabulary/amazon-firewall-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-firewall-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/data-model/amazon-firewall-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-firewall-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-firewall-manager/cli/amazon-firewall-manager-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-firewall-manager-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/errors/amazon-firewall-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-firewall-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/conformance/amazon-firewall-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-firewall-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-firewall-manager/llms/amazon-firewall-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-firewall-manager-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-firewall-manager/well-known/amazon-firewall-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-firewall-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-firewall-manager/well-known/amazon-firewall-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-firewall-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-firewall-manager/hosts/amazon-firewall-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-firewall-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-firewall-manager/vendors/amazon-firewall-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-firewall-manager-vendors.yml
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
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-firewall-manager/plans/amazon-firewall-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-firewall-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-firewall-manager/rate-limits/amazon-firewall-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-firewall-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-firewall-manager/finops/amazon-firewall-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-firewall-manager-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-firewall-manager/capabilities/amazon-firewall-manager-capability-edges.yml
  title: Amazon Firewall Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-firewall-manager-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-firewall-manager/agentic-access/amazon-firewall-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-firewall-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-firewall-manager/security/amazon-firewall-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-firewall-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-firewall-manager/security/amazon-firewall-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-firewall-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-firewall-manager/security/amazon-firewall-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-firewall-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-firewall-manager/authentication/amazon-firewall-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-firewall-manager-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-firewall-manager/overview
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/arazzo/amazon-firewall-manager-audit-policy-compliance-workflow.yml
  title: Amazon Firewall Manager Audit Policy Compliance
  type: Arazzo
  url: arazzo/amazon-firewall-manager-audit-policy-compliance-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/arazzo/amazon-firewall-manager-create-and-tag-resource-set-workflow.yml
  title: Amazon Firewall Manager Create And Tag Resource Set
  type: Arazzo
  url: arazzo/amazon-firewall-manager-create-and-tag-resource-set-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/arazzo/amazon-firewall-manager-create-and-verify-policy-workflow.yml
  title: Amazon Firewall Manager Create And Verify Policy
  type: Arazzo
  url: arazzo/amazon-firewall-manager-create-and-verify-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/arazzo/amazon-firewall-manager-decommission-policy-workflow.yml
  title: Amazon Firewall Manager Decommission Policy
  type: Arazzo
  url: arazzo/amazon-firewall-manager-decommission-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/arazzo/amazon-firewall-manager-find-and-tag-policy-workflow.yml
  title: Amazon Firewall Manager Find And Tag Policy
  type: Arazzo
  url: arazzo/amazon-firewall-manager-find-and-tag-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/arazzo/amazon-firewall-manager-inventory-and-tag-resource-set-workflow.yml
  title: Amazon Firewall Manager Inventory And Tag Resource Set
  type: Arazzo
  url: arazzo/amazon-firewall-manager-inventory-and-tag-resource-set-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/arazzo/amazon-firewall-manager-onboard-admin-account-workflow.yml
  title: Amazon Firewall Manager Onboard Admin Account
  type: Arazzo
  url: arazzo/amazon-firewall-manager-onboard-admin-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/arazzo/amazon-firewall-manager-resource-set-driven-policy-workflow.yml
  title: Amazon Firewall Manager Resource Set Driven Policy
  type: Arazzo
  url: arazzo/amazon-firewall-manager-resource-set-driven-policy-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/firewall-manager/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/firewall-manager/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html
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
  url: https://aws.amazon.com/blogs/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/wafv2/fmsv2/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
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
  url: https://stackoverflow.com/questions/tagged/aws-firewall-manager
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/rules/amazon-firewall-manager-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-firewall-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/vocabulary/amazon-firewall-manager-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-firewall-manager-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-firewall-manager/json-ld/amazon-firewall-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-firewall-manager-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-firewall-manager/terms/amazon-firewall-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-firewall-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-firewall-manager/privacy/amazon-firewall-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-firewall-manager-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-firewall-manager/compliance/amazon-firewall-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-firewall-manager-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-firewall-manager/eligibility/amazon-firewall-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-firewall-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-firewall-manager/ai-preferences/amazon-firewall-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-firewall-manager-ai-preferences.yml
created: '2026-03-16'
description: AWS Firewall Manager is a security management service that allows you to centrally configure and manage firewall rules across your accounts and applications in AWS Organizations. It makes it easier to bring new applications and resources into compliance with security policies.
examples:
- key_count: 4
  name: Amazon Firewall Manager Compliance Violator Example
  slug: amazon-firewall-manager-compliance-violator-example
- key_count: 10
  name: Amazon Firewall Manager Policy Example
  slug: amazon-firewall-manager-policy-example
- key_count: 7
  name: Amazon Firewall Manager Resource Set Example
  slug: amazon-firewall-manager-resource-set-example
- key_count: 2
  name: Amazon Firewall Manager Security Service Policy Data Example
  slug: amazon-firewall-manager-security-service-policy-data-example
- key_count: 2
  name: Amazon Firewall Manager Tag Example
  slug: amazon-firewall-manager-tag-example
features:
- description: Define and enforce WAF, Shield Advanced, Network Firewall, and security group policies from a single pane of glass across all AWS accounts.
  name: Centralized Policy Management
- description: Automatically remediate non-compliant resources so that new accounts and resources are always protected.
  name: Automatic Remediation
- description: Manage security policies across hundreds of AWS accounts within an AWS Organization.
  name: Multi-Account Support
- description: View policy compliance status per account and resource with detailed violation reports.
  name: Compliance Visibility
- description: Group AWS resources by type for targeted policy application and management.
  name: Resource Sets
- description: Apply policies to resources based on AWS resource tags for fine-grained scope control.
  name: Tag-Based Targeting
- description: Deploy and manage third-party firewall appliances through AWS Marketplace with Firewall Manager.
  name: Third-Party Firewall Support
finops:
- has_sources: true
  method: derived
  name: Amazon Firewall Manager Finops
  primary_unit: policy per region
  service_category: ''
  slug: amazon-firewall-manager-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-firewall-manager.png
integrations:
- description: Manage Firewall Manager policies across all accounts in the organization hierarchy.
  name: AWS Organizations
- description: Centrally create and deploy WAF rule groups and web ACLs across accounts.
  name: AWS WAF
- description: Enable and manage Shield Advanced protection for all DDoS-sensitive resources.
  name: AWS Shield Advanced
- description: Deploy centrally managed network firewall policies across VPCs.
  name: AWS Network Firewall
- description: Manage DNS Firewall rule groups for Route 53 Resolver across accounts.
  name: Amazon Route 53 Resolver
- description: Monitor compliance metrics and set alarms for non-compliant resources.
  name: Amazon CloudWatch
- description: Send Firewall Manager compliance findings to Security Hub for centralized security posture management.
  name: AWS Security Hub
- description: Control who can create, modify, and view Firewall Manager policies using IAM permissions.
  name: AWS IAM
json_schemas:
- name: AssociateAdminAccountRequest
  property_count: 1
  slug: amazon-firewall-manager-associate-admin-account-request
- name: ComplianceViolator
  property_count: 3
  slug: amazon-firewall-manager-compliance-violator
- name: DeleteAppsListRequest
  property_count: 1
  slug: amazon-firewall-manager-delete-apps-list-request
- name: DeleteNotificationChannelRequest
  property_count: 0
  slug: amazon-firewall-manager-delete-notification-channel-request
- name: DeleteProtocolsListRequest
  property_count: 1
  slug: amazon-firewall-manager-delete-protocols-list-request
- name: DisassociateAdminAccountRequest
  property_count: 0
  slug: amazon-firewall-manager-disassociate-admin-account-request
- name: GetAdminAccountResponse
  property_count: 2
  slug: amazon-firewall-manager-get-admin-account-response
- name: GetAppsListRequest
  property_count: 2
  slug: amazon-firewall-manager-get-apps-list-request
- name: GetAppsListResponse
  property_count: 2
  slug: amazon-firewall-manager-get-apps-list-response
- name: GetNotificationChannelRequest
  property_count: 0
  slug: amazon-firewall-manager-get-notification-channel-request
- name: GetNotificationChannelResponse
  property_count: 2
  slug: amazon-firewall-manager-get-notification-channel-response
- name: GetProtectionStatusRequest
  property_count: 6
  slug: amazon-firewall-manager-get-protection-status-request
- name: GetProtectionStatusResponse
  property_count: 4
  slug: amazon-firewall-manager-get-protection-status-response
- name: GetProtocolsListRequest
  property_count: 2
  slug: amazon-firewall-manager-get-protocols-list-request
- name: GetProtocolsListResponse
  property_count: 2
  slug: amazon-firewall-manager-get-protocols-list-response
- name: GetThirdPartyFirewallAssociationStatusResponse
  property_count: 2
  slug: amazon-firewall-manager-get-third-party-firewall-association-status-response
- name: ListAdminAccountsForOrganizationRequest
  property_count: 2
  slug: amazon-firewall-manager-list-admin-accounts-for-organization-request
- name: ListAdminAccountsForOrganizationResponse
  property_count: 2
  slug: amazon-firewall-manager-list-admin-accounts-for-organization-response
- name: ListAppsListsRequest
  property_count: 3
  slug: amazon-firewall-manager-list-apps-lists-request
- name: ListAppsListsResponse
  property_count: 2
  slug: amazon-firewall-manager-list-apps-lists-response
- name: ListComplianceStatusRequest
  property_count: 3
  slug: amazon-firewall-manager-list-compliance-status-request
- name: ListDiscoveredResourcesRequest
  property_count: 4
  slug: amazon-firewall-manager-list-discovered-resources-request
- name: ListMemberAccountsRequest
  property_count: 2
  slug: amazon-firewall-manager-list-member-accounts-request
- name: ListMemberAccountsResponse
  property_count: 2
  slug: amazon-firewall-manager-list-member-accounts-response
- name: ListProtocolsListsRequest
  property_count: 3
  slug: amazon-firewall-manager-list-protocols-lists-request
- name: ListProtocolsListsResponse
  property_count: 2
  slug: amazon-firewall-manager-list-protocols-lists-response
- name: ListThirdPartyFirewallFirewallPoliciesRequest
  property_count: 3
  slug: amazon-firewall-manager-list-third-party-firewall-firewall-policies-request
- name: Policy
  property_count: 8
  slug: amazon-firewall-manager-policy
- name: PutAdminAccountRequest
  property_count: 2
  slug: amazon-firewall-manager-put-admin-account-request
- name: PutAppsListRequest
  property_count: 2
  slug: amazon-firewall-manager-put-apps-list-request
- name: PutNotificationChannelRequest
  property_count: 2
  slug: amazon-firewall-manager-put-notification-channel-request
- name: PutProtocolsListRequest
  property_count: 2
  slug: amazon-firewall-manager-put-protocols-list-request
- name: ResourceSet
  property_count: 6
  slug: amazon-firewall-manager-resource-set
- name: SecurityServicePolicyData
  property_count: 2
  slug: amazon-firewall-manager-security-service-policy-data
- name: Tag
  property_count: 2
  slug: amazon-firewall-manager-tag
json_structures:
- name: Amazon Firewall Manager Compliance Violator Structure
  property_count: 0
  slug: amazon-firewall-manager-compliance-violator-structure
- name: Amazon Firewall Manager Policy Structure
  property_count: 0
  slug: amazon-firewall-manager-policy-structure
- name: Amazon Firewall Manager Resource Set Structure
  property_count: 0
  slug: amazon-firewall-manager-resource-set-structure
- name: Amazon Firewall Manager Security Service Policy Data Structure
  property_count: 0
  slug: amazon-firewall-manager-security-service-policy-data-structure
- name: Amazon Firewall Manager Tag Structure
  property_count: 0
  slug: amazon-firewall-manager-tag-structure
jsonld:
- class_count: 5
  name: Amazon Firewall Manager Context
  property_count: 14
  slug: amazon-firewall-manager-context
layout: provider
modified: '2026-05-19'
name: Amazon Firewall Manager
nav: Providers
network: true
overview: 'Amazon Firewall Manager is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Admin Accounts API, Compliance API, Member Accounts API, and 6 more. Tagged areas include Amazon Web Services, Compliance, Firewall, Network Security, and Security.


  The Amazon Firewall Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Firewall Manager''s developer surface includes CLI, signup flow, getting-started guide, authentication, developer portal, documentation, support, and 51 more developer resources.'
plans:
- name: Amazon Firewall Manager Plans Pricing
  plan_count: 2
  slug: amazon-firewall-manager-plans-pricing
- name: Amazon Firewall Manager Price Estimates
  plan_count: 0
  slug: amazon-firewall-manager-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: Amazon Firewall Manager Rate Limits
  slug: amazon-firewall-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Firewall Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-firewall-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Firewall Manager API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-firewall-manager-rules
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Amazon Firewall Manager API Rules
  rule_count: 35
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 24
  slug: amazon-firewall-manager-spectral-rules
score:
  band: exemplar
  composite: 72.5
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
    base: 69.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.47
  coverage:
    artifact_dirs: 45
    catalog_earned: 83.0
    catalog_earned_first_party: 8.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 84.9
    developer_ergonomics: 66.3
    discoverability: 91.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 72.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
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
screenshot: https://apis.io/screenshots/amazon-firewall-manager/amazon-firewall-manager-2026-06-20T171659.png
security:
- kind: authentication
  name: Amazon Firewall Manager Authentication
  slug: amazon-firewall-manager-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Firewall Manager Domain Security
  slug: amazon-firewall-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Firewall Manager Vulnerability Disclosure
  slug: amazon-firewall-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Firewall Manager Trust Center
  slug: amazon-firewall-manager-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-firewall-manager
tags:
- Amazon Web Services
- Compliance
- Firewall
- Network Security
- Security
use_cases:
- description: Enforce standard WAF rule sets across all CloudFront distributions and ALBs organization-wide.
  name: WAF Rule Standardization
- description: Mandate Shield Advanced protection for all internet-facing resources across accounts.
  name: DDoS Protection Baseline
- description: Audit and remediate overly permissive security group rules across EC2 and VPC resources.
  name: Security Group Governance
- description: Deploy and manage AWS Network Firewall across VPCs in multiple accounts from a central policy.
  name: Network Firewall Deployment
- description: Monitor and report on firewall policy compliance for SOC 2, PCI DSS, and regulatory requirements.
  name: Compliance Reporting
- description: Automatically apply security policies to new AWS accounts as they join the organization.
  name: New Account Onboarding
website: https://aws.amazon.com/firewall-manager/
---
