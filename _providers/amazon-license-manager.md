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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Amazon License Manager Agentic Access
  operation_count: 62
  slug: amazon-license-manager-agentic-access
  summary_line: 62 operations · 33 acting
api_count: 13
apis:
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: License configuration management
  name: Amazon License Manager License Configurations API
  phrasing_intents:
  - id: CreateLicenseConfiguration
    intent: Create a license configuration
    question: How do I create a license configuration for my software licenses?
  - id: DeleteLicenseConfiguration
    intent: Delete a license configuration
    question: Can I delete a license configuration that is still in use?
  - id: GetLicenseConfiguration
    intent: Get a license configuration
    question: What are the details of one license configuration?
  - id: ListLicenseConfigurations
    intent: List license configurations
    question: Which license configurations exist in my account?
  - id: ListLicenseConfigurationsForOrganization
    intent: List license configurations across an organization
    question: How do I see license configurations shared across my organization?
  - id: UpdateLicenseConfiguration
    intent: Update a license configuration
    question: Can I change the number of licenses in an existing configuration?
  phrasing_ops: 6
  slug: amazon-license-manager-license-configurations-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager Grant API from Amazon License Manager — 5 operation(s) for license manager grant.
  name: Amazon License Manager License Manager Grant API
  phrasing_intents:
  - id: AcceptGrant
    intent: Accept a grant
    question: How do I accept a license grant I was offered?
  - id: CreateGrant
    intent: Create a license grant
    question: How do I share license entitlements with another account?
  - id: DeleteGrant
    intent: Delete a license grant
    question: How do I revoke a license grant?
  - id: GetGrant
    intent: Get a license grant
    question: What are the details of a license grant?
  - id: RejectGrant
    intent: Reject a license grant
    question: How do I decline a license grant?
  phrasing_ops: 5
  slug: amazon-license-manager-grant-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager License API from Amazon License Manager — 4 operation(s) for license manager license.
  name: Amazon License Manager License Manager License API
  phrasing_intents:
  - id: CreateLicense
    intent: Create a license
    question: How do I create a license for a product I'm selling?
  - id: DeleteLicense
    intent: Delete a license
    question: How do I delete a license I no longer need?
  - id: GetLicense
    intent: Get a license's details
    question: What entitlements and status does a license have?
  - id: ListLicenses
    intent: List licenses in my account
    question: Which licenses have I created in License Manager?
  phrasing_ops: 4
  slug: amazon-license-manager-license-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager License Asset Group API from Amazon License Manager — 5 operation(s) for license manager license asset group.
  name: Amazon License Manager License Manager License Asset Group API
  phrasing_intents:
  - id: CreateLicenseAssetGroup
    intent: Create a license asset group
    question: How do I group license assets so they can be managed together?
  - id: DeleteLicenseAssetGroup
    intent: Delete a license asset group
    question: How do I remove a license asset group?
  - id: GetLicenseAssetGroup
    intent: Get a license asset group
    question: What configurations and rulesets does a license asset group have?
  - id: ListLicenseAssetGroups
    intent: List license asset groups
    question: Which license asset groups exist in my account?
  - id: UpdateLicenseAssetGroup
    intent: Update a license asset group
    question: How do I change the rulesets on an existing asset group?
  phrasing_ops: 5
  slug: amazon-license-manager-license-asset-group-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager License Asset Ruleset API from Amazon License Manager — 5 operation(s) for license manager license asset ruleset.
  name: Amazon License Manager License Manager License Asset Ruleset API
  phrasing_intents:
  - id: CreateLicenseAssetRuleset
    intent: Create a license asset ruleset
    question: How do I define which assets a license can be attached to?
  - id: DeleteLicenseAssetRuleset
    intent: Delete a license asset ruleset
    question: How do I remove a license asset ruleset I no longer use?
  - id: GetLicenseAssetRuleset
    intent: Get a license asset ruleset
    question: What rules does a license asset ruleset contain?
  - id: ListLicenseAssetRulesets
    intent: List license asset rulesets
    question: Which license asset rulesets exist?
  - id: UpdateLicenseAssetRuleset
    intent: Update a license asset ruleset
    question: How do I change the rules of an existing license asset ruleset?
  phrasing_ops: 5
  slug: amazon-license-manager-license-asset-ruleset-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager License Conversion Task API from Amazon License Manager — 3 operation(s) for license manager license conversion task.
  name: Amazon License Manager License Manager License Conversion Task API
  phrasing_intents:
  - id: CreateLicenseConversionTaskForResource
    intent: Convert a license type for a resource
    question: How do I convert a license type for a Windows Server instance?
  - id: GetLicenseConversionTask
    intent: Get a license conversion task
    question: Has my license conversion task finished?
  - id: ListLicenseConversionTasks
    intent: List license conversion tasks
    question: Which license type conversion tasks have I run?
  phrasing_ops: 3
  slug: amazon-license-manager-license-conversion-task-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager License Manager Report Generator API from Amazon License Manager — 5 operation(s) for license manager license manager report generator.
  name: Amazon License Manager License Manager License Manager Report Generator API
  phrasing_intents:
  - id: CreateLicenseManagerReportGenerator
    intent: Create a report generator
    question: How do I schedule regular license usage reports?
  - id: DeleteLicenseManagerReportGenerator
    intent: Delete a report generator
    question: Can I stop a report generator from running without deleting its reports?
  - id: GetLicenseManagerReportGenerator
    intent: Get a report generator
    question: What type and frequency does a report generator use?
  - id: ListLicenseManagerReportGenerators
    intent: List report generators
    question: Which report generators exist in my account?
  - id: UpdateLicenseManagerReportGenerator
    intent: Update a report generator
    question: How do I change the frequency of an existing report generator?
  phrasing_ops: 5
  slug: amazon-license-manager-license-manager-report-generator-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager Operations API from Amazon License Manager — 26 operation(s) for license manager operations.
  name: Amazon License Manager License Manager Operations API
  phrasing_intents:
  - id: CheckInLicense
    intent: Check in a license when it's no longer used
    question: How do I return a license back to the pool when a user stops using it?
  - id: CheckoutBorrowLicense
    intent: Check out a license for offline use
    question: How do I check out a license so a user can use it offline?
  - id: CheckoutLicense
    intent: Check out a license for a user or node
    question: How do I check out a license for a specific user or node?
  - id: ExtendLicenseConsumption
    intent: Extend a license's expiration date
    question: How do I extend the expiration of a license I'm still using?
  - id: CreateGrantVersion
    intent: Create a new version of a grant
    question: How do I create a new version of a grant?
  - id: CreateLicenseVersion
    intent: Create a new version of a license
    question: How do I create a new version of a license with a different validity period?
  - id: ListLicenseVersions
    intent: List all versions of a license
    question: What versions exist for a given license?
  - id: GetAccessToken
    intent: Get a temporary access token for AssumeRoleWithWebIdentity
    question: How do I get a temporary access token for assume-role-with-web-identity?
  phrasing_ops: 35
  slug: amazon-license-manager-operations-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager Token API from Amazon License Manager — 3 operation(s) for license manager token.
  name: Amazon License Manager License Manager Token API
  phrasing_intents:
  - id: CreateToken
    intent: Create a long-lived token for a license
    question: How do I get a long-lived JWT token for a license to call AssumeRoleWithWebIdentity?
  - id: DeleteToken
    intent: Delete a long-lived token
    question: How do I revoke a long-lived token I no longer need?
  - id: ListTokens
    intent: List my long-lived tokens
    question: Which long-lived tokens have I created for my licenses?
  phrasing_ops: 3
  slug: amazon-license-manager-token-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager Identity Provider API from Amazon License Manager — 4 operation(s) for license manager identity provider.
  name: Amazon License Manager License Manager Identity Provider API
  phrasing_intents:
  - id: DeregisterIdentityProvider
    intent: Deregister an identity provider
    question: How do I remove an Active Directory identity provider from user-based subscriptions?
  - id: ListIdentityProviders
    intent: List identity providers for user subscriptions
    question: Which Active Directory identity providers are configured for my user-based subscriptions?
  - id: RegisterIdentityProvider
    intent: Register an identity provider
    question: How do I register an Active Directory identity provider for user-based subscriptions?
  - id: UpdateIdentityProviderSettings
    intent: Update an identity provider's settings
    question: How do I change the configuration of a registered identity provider?
  phrasing_ops: 4
  slug: amazon-license-manager-identity-provider-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager License Server API from Amazon License Manager — 3 operation(s) for license manager license server.
  name: Amazon License Manager License Manager License Server API
  phrasing_intents:
  - id: CreateLicenseServerEndpoint
    intent: Create an RDS license server endpoint
    question: How do I create a network endpoint for a Remote Desktop Services license server?
  - id: DeleteLicenseServerEndpoint
    intent: Delete an RDS license server endpoint
    question: How do I remove a Remote Desktop Services license server endpoint?
  - id: ListLicenseServerEndpoints
    intent: List RDS license server endpoints
    question: Which Remote Desktop Services license server endpoints exist?
  phrasing_ops: 3
  slug: amazon-license-manager-license-server-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager Subscription API from Amazon License Manager — 6 operation(s) for license manager subscription.
  name: Amazon License Manager License Manager Subscription API
  phrasing_intents:
  - id: DeregisterSubscriptionProvider
    intent: Deregister a Bring Your License subscription provider
    question: How do I stop using a third-party subscription provider for my Bring Your Own License subscriptions?
  - id: GetRegisteredSubscriptionProvider
    intent: Get a registered Bring Your License subscription provider
    question: What details are stored for a Bring Your Own License subscription provider I registered?
  - id: GetServiceSettings
    intent: Get Linux subscriptions service settings
    question: Is Linux subscriptions discovery turned on for my account?
  - id: ListLinuxSubscriptionInstances
    intent: List EC2 instances with Linux subscriptions
    question: Which running EC2 instances have commercial Linux subscriptions?
  - id: ListLinuxSubscriptions
    intent: List discovered Linux subscriptions
    question: What Linux subscriptions have been discovered across my account?
  - id: ListRegisteredSubscriptionProviders
    intent: List registered Bring Your License providers
    question: Which third-party subscription providers are registered for BYOL?
  - id: RegisterSubscriptionProvider
    intent: Register a Bring Your License subscription provider
    question: How do I register a third-party subscription provider for Bring Your Own License?
  - id: UpdateServiceSettings
    intent: Update Linux subscriptions service settings
    question: How do I turn on Linux subscriptions discovery for my account?
  phrasing_ops: 8
  slug: amazon-license-manager-subscription-api
- baseURL: https://license-manager.amazonaws.com
  baseurl_source: declared
  description: The License Manager User API from Amazon License Manager — 6 operation(s) for license manager user.
  name: Amazon License Manager License Manager User API
  phrasing_intents:
  - id: AssociateUser
    intent: Associate a user with an instance
    question: How do I attach a user to an EC2 instance running a user-based subscription?
  - id: DisassociateUser
    intent: Disassociate a user from an instance
    question: How do I stop a user from using user-based subscriptions on an instance?
  - id: ListProductSubscriptions
    intent: List user-based subscription products
    question: Which user-based subscription products does my identity provider offer?
  - id: ListUserAssociations
    intent: List users associated with an instance
    question: Which users are currently associated with an instance for user-based subscriptions?
  - id: StartProductSubscription
    intent: Start a user-based subscription for a user
    question: How do I start a user-based subscription for a user on my identity provider?
  - id: StopProductSubscription
    intent: Stop a user-based subscription
    question: How do I stop a user-based subscription for a user?
  phrasing_ops: 6
  slug: amazon-license-manager-user-api
artifact_total: 115
collections:
- collection_type: postman
  name: Amazon License Manager License Configurations API
  slug: postman-amazon-license-manager-license-configurations-api
- collection_type: open
  name: Amazon License Manager License Configurations API
  slug: open-amazon-license-manager-license-configurations-api
- collection_type: open
  name: Amazon License Manager API
  slug: open-amazon-license-manager
common:
- group: other
  href: https://artifacts.apis.io/amazon-license-manager/capabilities/amazon-license-manager-capability-edges.yml
  title: Amazon License Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-license-manager-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/amazon-license-manager/rules/amazon-license-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-license-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-license-manager/rules/amazon-license-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-license-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-license-manager/rules/amazon-license-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-license-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-license-manager/vocabulary/amazon-license-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-license-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-license-manager/data-model/amazon-license-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-license-manager-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-license-manager/changelog/amazon-license-manager-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-license-manager-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-license-manager/errors/amazon-license-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-license-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-license-manager/conformance/amazon-license-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-license-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-license-manager/llms/amazon-license-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-license-manager-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-license-manager/mcp/amazon-license-manager-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-license-manager-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-license-manager/well-known/amazon-license-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-license-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-license-manager/well-known/amazon-license-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-license-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-license-manager/hosts/amazon-license-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-license-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-license-manager/vendors/amazon-license-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-license-manager-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-license-manager/packages/amazon-license-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-license-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-license-manager/packages/amazon-license-manager-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-license-manager-packages.yml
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
- group: commercial
  href: https://artifacts.apis.io/amazon-license-manager/plans/amazon-license-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-license-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-license-manager/rate-limits/amazon-license-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-license-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-license-manager/finops/amazon-license-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-license-manager-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/license-manager/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-license-manager/overview
- group: agent
  href: https://artifacts.apis.io/amazon-license-manager/agentic-access/amazon-license-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-license-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-license-manager/security/amazon-license-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-license-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-license-manager/security/amazon-license-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-license-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-license-manager/security/amazon-license-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-license-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-license-manager/authentication/amazon-license-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-license-manager-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/license-manager/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/license-manager/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/license-manager/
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
  url: https://aws.amazon.com/blogs/mt/tag/aws-license-manager/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/license-manager/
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
  href: https://artifacts.apis.io/amazon-license-manager/rules/amazon-license-manager-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-license-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-license-manager/vocabulary/amazon-license-manager-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-license-manager-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-license-manager/terms/amazon-license-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-license-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-license-manager/compliance/amazon-license-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-license-manager-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-license-manager/eligibility/amazon-license-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-license-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-license-manager/ai-preferences/amazon-license-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-license-manager-ai-preferences.yml
created: '2026-03-16'
description: AWS License Manager makes it easier to manage licenses in AWS and on-premises servers from software vendors such as Microsoft, SAP, Oracle, and IBM. It helps you control your licensing costs by letting you create rules that emulate the terms of your licensing agreements.
examples:
- key_count: 8
  name: Amazon License Manager License Configuration Example
  slug: amazon-license-manager-license-configuration-example
features:
- description: Define licensing rules based on software attributes and enforce them during instance launches.
  name: License Rule Enforcement
- description: Track license usage across AWS and on-premises environments from a central dashboard.
  name: License Tracking
- description: Discover software inventory across multiple AWS accounts in an AWS Organization.
  name: Cross-Account Discovery
- description: Generate license compliance reports for auditors and software vendors.
  name: Automated Compliance Reports
- description: Use existing on-premises software licenses on EC2 with BYOL programs.
  name: Bring Your Own License (BYOL)
finops:
- has_sources: true
  method: derived
  name: Amazon License Manager Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-license-manager-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-license-manager.png
integrations:
- description: Discover software inventory on EC2 instances using Systems Manager inventory.
  name: AWS Systems Manager
- description: Manage licenses across all accounts in an AWS Organization from a single pane.
  name: AWS Organizations
- description: Access software licenses purchased through AWS Marketplace.
  name: AWS Marketplace
json_schemas:
- name: AcceptGrantResponse
  property_count: 3
  slug: amazon-license-manager-accept-grant-response
- name: AssociateUserRequest
  property_count: 5
  slug: amazon-license-manager-associate-user-request
- name: CheckoutBorrowLicenseRequest
  property_count: 6
  slug: amazon-license-manager-checkout-borrow-license-request
- name: CheckoutBorrowLicenseResponse
  property_count: 8
  slug: amazon-license-manager-checkout-borrow-license-response
- name: CreateGrantRequest
  property_count: 9
  slug: amazon-license-manager-create-grant-request
- name: CreateGrantResponse
  property_count: 3
  slug: amazon-license-manager-create-grant-response
- name: CreateGrantVersionRequest
  property_count: 8
  slug: amazon-license-manager-create-grant-version-request
- name: CreateLicenseAssetGroupRequest
  property_count: 7
  slug: amazon-license-manager-create-license-asset-group-request
- name: CreateLicenseAssetGroupResponse
  property_count: 2
  slug: amazon-license-manager-create-license-asset-group-response
- name: CreateLicenseAssetRulesetRequest
  property_count: 5
  slug: amazon-license-manager-create-license-asset-ruleset-request
- name: CreateLicenseAssetRulesetResponse
  property_count: 1
  slug: amazon-license-manager-create-license-asset-ruleset-response
- name: CreateLicenseConversionTaskForResourceRequest
  property_count: 3
  slug: amazon-license-manager-create-license-conversion-task-for-resource-request
- name: CreateLicenseConversionTaskForResourceResponse
  property_count: 1
  slug: amazon-license-manager-create-license-conversion-task-for-resource-response
- name: CreateLicenseManagerReportGeneratorRequest
  property_count: 7
  slug: amazon-license-manager-create-license-manager-report-generator-request
- name: CreateLicenseRequest
  property_count: 12
  slug: amazon-license-manager-create-license-request
- name: CreateLicenseResponse
  property_count: 3
  slug: amazon-license-manager-create-license-response
- name: CreateLicenseServerEndpointRequest
  property_count: 3
  slug: amazon-license-manager-create-license-server-endpoint-request
- name: CreateLicenseServerEndpointResponse
  property_count: 2
  slug: amazon-license-manager-create-license-server-endpoint-response
- name: CreateLicenseVersionRequest
  property_count: 13
  slug: amazon-license-manager-create-license-version-request
- name: CreateTokenRequest
  property_count: 5
  slug: amazon-license-manager-create-token-request
- name: CreateTokenResponse
  property_count: 3
  slug: amazon-license-manager-create-token-response
- name: DeleteGrantRequest
  property_count: 3
  slug: amazon-license-manager-delete-grant-request
- name: DeleteGrantResponse
  property_count: 3
  slug: amazon-license-manager-delete-grant-response
- name: DeleteLicenseAssetRulesetRequest
  property_count: 1
  slug: amazon-license-manager-delete-license-asset-ruleset-request
- name: DeleteLicenseManagerReportGeneratorRequest
  property_count: 1
  slug: amazon-license-manager-delete-license-manager-report-generator-request
- name: DeleteLicenseRequest
  property_count: 2
  slug: amazon-license-manager-delete-license-request
- name: DeleteLicenseResponse
  property_count: 2
  slug: amazon-license-manager-delete-license-response
- name: DeleteLicenseServerEndpointRequest
  property_count: 2
  slug: amazon-license-manager-delete-license-server-endpoint-request
- name: DeleteLicenseServerEndpointResponse
  property_count: 1
  slug: amazon-license-manager-delete-license-server-endpoint-response
- name: DeleteTokenRequest
  property_count: 1
  slug: amazon-license-manager-delete-token-request
- name: DeleteTokenResponse
  property_count: 0
  slug: amazon-license-manager-delete-token-response
- name: DeregisterIdentityProviderRequest
  property_count: 3
  slug: amazon-license-manager-deregister-identity-provider-request
- name: DeregisterIdentityProviderResponse
  property_count: 1
  slug: amazon-license-manager-deregister-identity-provider-response
- name: DisassociateUserRequest
  property_count: 5
  slug: amazon-license-manager-disassociate-user-request
- name: GetLicenseConversionTaskRequest
  property_count: 1
  slug: amazon-license-manager-get-license-conversion-task-request
- name: GetLicenseConversionTaskResponse
  property_count: 9
  slug: amazon-license-manager-get-license-conversion-task-response
- name: GetLicenseManagerReportGeneratorRequest
  property_count: 1
  slug: amazon-license-manager-get-license-manager-report-generator-request
- name: GetRegisteredSubscriptionProviderResponse
  property_count: 6
  slug: amazon-license-manager-get-registered-subscription-provider-response
- name: GetServiceSettingsResponse
  property_count: 8
  slug: amazon-license-manager-get-service-settings-response
- name: LicenseConfiguration
  property_count: 8
  slug: amazon-license-manager-license-configuration
- name: ListIdentityProvidersRequest
  property_count: 3
  slug: amazon-license-manager-list-identity-providers-request
- name: ListIdentityProvidersResponse
  property_count: 2
  slug: amazon-license-manager-list-identity-providers-response
- name: ListLicenseAssetGroupsRequest
  property_count: 3
  slug: amazon-license-manager-list-license-asset-groups-request
- name: ListLicenseAssetGroupsResponse
  property_count: 2
  slug: amazon-license-manager-list-license-asset-groups-response
- name: ListLicenseAssetRulesetsRequest
  property_count: 4
  slug: amazon-license-manager-list-license-asset-rulesets-request
- name: ListLicenseAssetRulesetsResponse
  property_count: 2
  slug: amazon-license-manager-list-license-asset-rulesets-response
- name: ListLicenseConversionTasksRequest
  property_count: 3
  slug: amazon-license-manager-list-license-conversion-tasks-request
- name: ListLicenseConversionTasksResponse
  property_count: 2
  slug: amazon-license-manager-list-license-conversion-tasks-response
- name: ListLicenseManagerReportGeneratorsRequest
  property_count: 3
  slug: amazon-license-manager-list-license-manager-report-generators-request
- name: ListLicenseManagerReportGeneratorsResponse
  property_count: 2
  slug: amazon-license-manager-list-license-manager-report-generators-response
- name: ListLicenseServerEndpointsRequest
  property_count: 3
  slug: amazon-license-manager-list-license-server-endpoints-request
- name: ListLicenseServerEndpointsResponse
  property_count: 2
  slug: amazon-license-manager-list-license-server-endpoints-response
- name: ListLicensesRequest
  property_count: 4
  slug: amazon-license-manager-list-licenses-request
- name: ListLicensesResponse
  property_count: 2
  slug: amazon-license-manager-list-licenses-response
- name: ListLinuxSubscriptionInstancesRequest
  property_count: 3
  slug: amazon-license-manager-list-linux-subscription-instances-request
- name: ListLinuxSubscriptionsRequest
  property_count: 3
  slug: amazon-license-manager-list-linux-subscriptions-request
- name: ListProductSubscriptionsRequest
  property_count: 5
  slug: amazon-license-manager-list-product-subscriptions-request
- name: ListRegisteredSubscriptionProvidersResponse
  property_count: 2
  slug: amazon-license-manager-list-registered-subscription-providers-response
- name: ListResourceInventoryRequest
  property_count: 3
  slug: amazon-license-manager-list-resource-inventory-request
- name: ListTokensRequest
  property_count: 4
  slug: amazon-license-manager-list-tokens-request
- name: ListTokensResponse
  property_count: 2
  slug: amazon-license-manager-list-tokens-response
- name: ListUserAssociationsRequest
  property_count: 5
  slug: amazon-license-manager-list-user-associations-request
- name: RegisterIdentityProviderRequest
  property_count: 4
  slug: amazon-license-manager-register-identity-provider-request
- name: RegisterSubscriptionProviderRequest
  property_count: 3
  slug: amazon-license-manager-register-subscription-provider-request
- name: RegisterSubscriptionProviderResponse
  property_count: 3
  slug: amazon-license-manager-register-subscription-provider-response
- name: RejectGrantResponse
  property_count: 3
  slug: amazon-license-manager-reject-grant-response
- name: StartProductSubscriptionRequest
  property_count: 5
  slug: amazon-license-manager-start-product-subscription-request
- name: StopProductSubscriptionRequest
  property_count: 5
  slug: amazon-license-manager-stop-product-subscription-request
- name: UpdateIdentityProviderSettingsRequest
  property_count: 4
  slug: amazon-license-manager-update-identity-provider-settings-request
- name: UpdateLicenseAssetGroupRequest
  property_count: 8
  slug: amazon-license-manager-update-license-asset-group-request
- name: UpdateLicenseAssetGroupResponse
  property_count: 2
  slug: amazon-license-manager-update-license-asset-group-response
- name: UpdateLicenseAssetRulesetRequest
  property_count: 5
  slug: amazon-license-manager-update-license-asset-ruleset-request
- name: UpdateLicenseManagerReportGeneratorRequest
  property_count: 7
  slug: amazon-license-manager-update-license-manager-report-generator-request
json_structures:
- name: Amazon License Manager License Configuration Structure
  property_count: 8
  slug: amazon-license-manager-license-configuration-structure
jsonld:
- class_count: 1
  name: Amazon License Manager Context
  property_count: 7
  slug: amazon-license-manager-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon License Manager MCP
  slug: amazon-license-manager-mcp
modified: '2026-09-16'
name: Amazon License Manager
nav: Providers
network: true
overview: 'Amazon License Manager is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including License Configurations API, License Manager Grant API, License Manager License API, and 10 more. Tagged areas include Amazon Web Services, Compliance, Cost Management, License Management, and Software Licensing.


  The Amazon License Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon License Manager''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 44 more developer resources.'
plans:
- name: Amazon License Manager Plans Pricing
  plan_count: 1
  slug: amazon-license-manager-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Amazon License Manager Rate Limits
  slug: amazon-license-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon License Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-license-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon License Manager API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: amazon-license-manager-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon License Manager API Rules
  rule_count: 24
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 15
  slug: amazon-license-manager-spectral-rules
score:
  band: exemplar
  composite: 69.4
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
    base: 66.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.42
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.0
    catalog_earned_first_party: 8.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 76.8
    developer_ergonomics: 64.0
    discoverability: 88.3
    operational_transparency: 50.0
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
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
screenshot: https://apis.io/screenshots/amazon-license-manager/amazon-license-manager-2026-06-20T171724.png
security:
- kind: authentication
  name: Amazon License Manager Authentication
  slug: amazon-license-manager-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon License Manager Domain Security
  slug: amazon-license-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon License Manager Vulnerability Disclosure
  slug: amazon-license-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon License Manager Trust Center
  slug: amazon-license-manager-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-license-manager
tags:
- Amazon Web Services
- Compliance
- Cost Management
- License Management
- Software Licensing
use_cases:
- description: Ensure software deployments comply with license agreements across your AWS estate.
  name: License Compliance
- description: Track license usage to identify unused licenses and optimize software spend.
  name: Cost Optimization
- description: Generate detailed license reports for software vendor audits.
  name: Vendor Audit Preparation
website: https://aws.amazon.com/license-manager/
---
