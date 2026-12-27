---
access_model:
  confidence: high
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
  - rate-limits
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
    dry_run_mode: false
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
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Amazon Managed Grafana Agentic Access
  operation_count: 25
  slug: amazon-managed-grafana-agentic-access
  summary_line: 25 operations · 16 acting
api_count: 5
apis:
- baseURL: https://grafana.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Managed Grafana — 2 operation(s) for tags.
  name: Amazon Managed Grafana Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Grafana workspace
    question: Which tags are attached to my Grafana workspace?
  - id: TagResource
    intent: Tag a Grafana workspace
    question: How do I add a tag to a Grafana workspace?
  - id: UntagResource
    intent: Remove tags from a Grafana workspace
    question: Can I remove a tag from a Grafana workspace?
  phrasing_ops: 3
  slug: amazon-managed-grafana-tags-api
- baseURL: https://grafana.amazonaws.com
  baseurl_source: declared
  description: The Versions API from Amazon Managed Grafana — 1 operation(s) for versions.
  name: Amazon Managed Grafana Versions API
  phrasing_intents:
  - id: ListVersions
    intent: List Grafana versions available for workspaces
    question: Which Grafana versions can I create a workspace with?
  phrasing_ops: 1
  slug: amazon-managed-grafana-versions-api
- baseURL: https://grafana.amazonaws.com
  baseurl_source: declared
  description: The Workspaces API from Amazon Managed Grafana — 8 operation(s) for workspaces.
  name: Amazon Managed Grafana Workspaces API
  phrasing_intents:
  - id: CreateWorkspace
    intent: Create a Managed Grafana workspace
    question: How do I spin up a new Grafana workspace without managing servers?
  - id: ListWorkspaces
    intent: List Managed Grafana workspaces
    question: Which Amazon Managed Grafana workspaces exist in my account?
  - id: DescribeWorkspace
    intent: Describe a Managed Grafana workspace
    question: What are the details of one Grafana workspace?
  - id: UpdateWorkspace
    intent: Update a Managed Grafana workspace
    question: How do I rename an existing Grafana workspace?
  - id: DeleteWorkspace
    intent: Delete a Managed Grafana workspace
    question: How do I delete a Grafana workspace I no longer use?
  - id: CreateWorkspaceApiKey
    intent: Create a Grafana API key for a workspace
    question: How do I generate an API key to call a Grafana workspace's HTTP API?
  - id: DeleteWorkspaceApiKey
    intent: Delete a Grafana API key from a workspace
    question: How do I revoke an API key from a Grafana workspace?
  - id: DescribeWorkspaceAuthentication
    intent: Describe a workspace's SSO authentication
    question: Which SSO identity provider does my Grafana workspace use?
  phrasing_ops: 15
  slug: amazon-managed-grafana-workspaces-api
- baseURL: https://grafana.amazonaws.com
  baseurl_source: declared
  description: The Managed Grafana Serviceaccounts API from Amazon Managed Grafana — 2 operation(s) for managed grafana serviceaccounts.
  name: Amazon Managed Grafana Managed Grafana Serviceaccounts API
  phrasing_intents:
  - id: CreateWorkspaceServiceAccount
    intent: Create a service account in a workspace
    question: How do I create a service account for automated Grafana API calls?
  - id: ListWorkspaceServiceAccounts
    intent: List a workspace's service accounts
    question: Which service accounts exist in my Grafana workspace?
  - id: DeleteWorkspaceServiceAccount
    intent: Delete a workspace service account
    question: Can I delete a service account from a workspace?
  phrasing_ops: 3
  slug: amazon-managed-grafana-serviceaccounts-api
- baseURL: https://grafana.amazonaws.com
  baseurl_source: declared
  description: The Managed Grafana Tokens API from Amazon Managed Grafana — 2 operation(s) for managed grafana tokens.
  name: Amazon Managed Grafana Managed Grafana Tokens API
  phrasing_intents:
  - id: CreateWorkspaceServiceAccountToken
    intent: Create a token for a service account
    question: How do I generate a key for a workspace service account?
  - id: ListWorkspaceServiceAccountTokens
    intent: List a service account's API tokens
    question: Which API tokens exist for a workspace service account?
  - id: DeleteWorkspaceServiceAccountToken
    intent: Delete a service account token
    question: Can I revoke a service account's API token?
  phrasing_ops: 3
  slug: amazon-managed-grafana-tokens-api
artifact_total: 429
collections:
- collection_type: postman
  name: Amazon Managed Grafana Tags API
  slug: postman-amazon-managed-grafana-tags-api
- collection_type: postman
  name: Amazon Managed Grafana Tags Versions API
  slug: postman-amazon-managed-grafana-versions-api
- collection_type: postman
  name: Amazon Managed Grafana Tags Workspaces API
  slug: postman-amazon-managed-grafana-workspaces-api
- collection_type: open
  name: Amazon Managed Grafana Tags API
  slug: open-amazon-managed-grafana-tags-api
- collection_type: open
  name: Amazon Managed Grafana Tags Versions API
  slug: open-amazon-managed-grafana-versions-api
- collection_type: open
  name: Amazon Managed Grafana Tags Workspaces API
  slug: open-amazon-managed-grafana-workspaces-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/rules/amazon-managed-grafana-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-grafana-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/rules/amazon-managed-grafana-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-grafana-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/rules/amazon-managed-grafana-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-grafana-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/vocabulary/amazon-managed-grafana-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-managed-grafana-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/data-model/amazon-managed-grafana-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-managed-grafana-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-grafana/cli/amazon-managed-grafana-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-managed-grafana-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-managed-grafana/changelog/amazon-managed-grafana-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-managed-grafana-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/conventions/amazon-managed-grafana-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-managed-grafana-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/conventions/amazon-managed-grafana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-managed-grafana-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/grafana/latest/userguide/doc-history.html
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/lifecycle/amazon-managed-grafana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-managed-grafana-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/errors/amazon-managed-grafana-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-managed-grafana-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/errors/amazon-managed-grafana-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-managed-grafana-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/conformance/amazon-managed-grafana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-managed-grafana-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-managed-grafana/llms/amazon-managed-grafana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-managed-grafana-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-managed-grafana/mcp/amazon-managed-grafana-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-managed-grafana-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-grafana/well-known/amazon-managed-grafana-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-managed-grafana-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-managed-grafana/well-known/amazon-managed-grafana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-managed-grafana-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-grafana/hosts/amazon-managed-grafana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-managed-grafana-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-grafana/vendors/amazon-managed-grafana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-managed-grafana-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-grafana/packages/amazon-managed-grafana-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-managed-grafana-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-grafana/packages/amazon-managed-grafana-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-managed-grafana-packages.yml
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
  href: https://artifacts.apis.io/amazon-managed-grafana/plans/amazon-managed-grafana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-managed-grafana-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-managed-grafana/rate-limits/amazon-managed-grafana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-managed-grafana-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-grafana/finops/amazon-managed-grafana-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-managed-grafana-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-grafana/capabilities/amazon-managed-grafana-capability-edges.yml
  title: Amazon Managed Grafana Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-managed-grafana-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/grafana/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-managed-grafana/overview
- group: agent
  href: https://artifacts.apis.io/amazon-managed-grafana/agentic-access/amazon-managed-grafana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-managed-grafana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-grafana/security/amazon-managed-grafana-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-managed-grafana-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-grafana/security/amazon-managed-grafana-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-managed-grafana-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-grafana/security/amazon-managed-grafana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-managed-grafana-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-grafana/authentication/amazon-managed-grafana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-managed-grafana-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/grafana/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/grafana/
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
  url: https://aws.amazon.com/blogs/mt/tag/amazon-managed-grafana/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/grafana/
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
  href: https://artifacts.apis.io/amazon-managed-grafana/rules/amazon-managed-grafana-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-managed-grafana-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-grafana/vocabulary/amazon-managed-grafana-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-managed-grafana-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-grafana/terms/amazon-managed-grafana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-managed-grafana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-grafana/privacy/amazon-managed-grafana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-managed-grafana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-grafana/compliance/amazon-managed-grafana-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-managed-grafana-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-grafana/eligibility/amazon-managed-grafana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-managed-grafana-eligibility.yml
created: '2026-03-16'
description: Amazon Managed Grafana is a fully managed service for open source Grafana developed in collaboration with Grafana Labs. It enables interactive data visualizations and dashboards for operational metrics, logs, and traces from multiple sources including AWS services, third-party ISVs, and on-premises data. The service handles provisioning, setup, scaling, and maintenance of Grafana, allowing teams to focus on creating dashboards and analyzing data.
examples:
- key_count: 0
  name: Amazon Managed Grafana Access Denied Exception Example
  slug: amazon-managed-grafana-access-denied-exception-example
- key_count: 0
  name: Amazon Managed Grafana Account Access Type Example
  slug: amazon-managed-grafana-account-access-type-example
- key_count: 0
  name: Amazon Managed Grafana Allowed Organization Example
  slug: amazon-managed-grafana-allowed-organization-example
- key_count: 0
  name: Amazon Managed Grafana Allowed Organizations Example
  slug: amazon-managed-grafana-allowed-organizations-example
- key_count: 0
  name: Amazon Managed Grafana Api Key Name Example
  slug: amazon-managed-grafana-api-key-name-example
- key_count: 0
  name: Amazon Managed Grafana Api Key Token Example
  slug: amazon-managed-grafana-api-key-token-example
- key_count: 0
  name: Amazon Managed Grafana Assertion Attribute Example
  slug: amazon-managed-grafana-assertion-attribute-example
- key_count: 6
  name: Amazon Managed Grafana Assertion Attributes Example
  slug: amazon-managed-grafana-assertion-attributes-example
- key_count: 0
  name: Amazon Managed Grafana Associate License Request Example
  slug: amazon-managed-grafana-associate-license-request-example
- key_count: 1
  name: Amazon Managed Grafana Associate License Response Example
  slug: amazon-managed-grafana-associate-license-response-example
- key_count: 3
  name: Amazon Managed Grafana Authentication Description Example
  slug: amazon-managed-grafana-authentication-description-example
- key_count: 0
  name: Amazon Managed Grafana Authentication Provider Types Example
  slug: amazon-managed-grafana-authentication-provider-types-example
- key_count: 0
  name: Amazon Managed Grafana Authentication Providers Example
  slug: amazon-managed-grafana-authentication-providers-example
- key_count: 2
  name: Amazon Managed Grafana Authentication Summary Example
  slug: amazon-managed-grafana-authentication-summary-example
- key_count: 1
  name: Amazon Managed Grafana Aws Sso Authentication Example
  slug: amazon-managed-grafana-aws-sso-authentication-example
- key_count: 0
  name: Amazon Managed Grafana Boolean Example
  slug: amazon-managed-grafana-boolean-example
- key_count: 0
  name: Amazon Managed Grafana Client Token Example
  slug: amazon-managed-grafana-client-token-example
- key_count: 0
  name: Amazon Managed Grafana Conflict Exception Example
  slug: amazon-managed-grafana-conflict-exception-example
- key_count: 3
  name: Amazon Managed Grafana Create Workspace Api Key Request Example
  slug: amazon-managed-grafana-create-workspace-api-key-request-example
- key_count: 0
  name: Amazon Managed Grafana Create Workspace Api Key Request Seconds To Live Integer Example
  slug: amazon-managed-grafana-create-workspace-api-key-request-seconds-to-live-integer-example
- key_count: 3
  name: Amazon Managed Grafana Create Workspace Api Key Response Example
  slug: amazon-managed-grafana-create-workspace-api-key-response-example
- key_count: 17
  name: Amazon Managed Grafana Create Workspace Request Example
  slug: amazon-managed-grafana-create-workspace-request-example
- key_count: 1
  name: Amazon Managed Grafana Create Workspace Response Example
  slug: amazon-managed-grafana-create-workspace-response-example
- key_count: 0
  name: Amazon Managed Grafana Data Source Type Example
  slug: amazon-managed-grafana-data-source-type-example
- key_count: 0
  name: Amazon Managed Grafana Data Source Types List Example
  slug: amazon-managed-grafana-data-source-types-list-example
- key_count: 0
  name: Amazon Managed Grafana Delete Workspace Api Key Request Example
  slug: amazon-managed-grafana-delete-workspace-api-key-request-example
- key_count: 2
  name: Amazon Managed Grafana Delete Workspace Api Key Response Example
  slug: amazon-managed-grafana-delete-workspace-api-key-response-example
- key_count: 0
  name: Amazon Managed Grafana Delete Workspace Request Example
  slug: amazon-managed-grafana-delete-workspace-request-example
- key_count: 1
  name: Amazon Managed Grafana Delete Workspace Response Example
  slug: amazon-managed-grafana-delete-workspace-response-example
- key_count: 0
  name: Amazon Managed Grafana Describe Workspace Authentication Request Example
  slug: amazon-managed-grafana-describe-workspace-authentication-request-example
- key_count: 1
  name: Amazon Managed Grafana Describe Workspace Authentication Response Example
  slug: amazon-managed-grafana-describe-workspace-authentication-response-example
- key_count: 0
  name: Amazon Managed Grafana Describe Workspace Configuration Request Example
  slug: amazon-managed-grafana-describe-workspace-configuration-request-example
- key_count: 2
  name: Amazon Managed Grafana Describe Workspace Configuration Response Example
  slug: amazon-managed-grafana-describe-workspace-configuration-response-example
- key_count: 0
  name: Amazon Managed Grafana Describe Workspace Request Example
  slug: amazon-managed-grafana-describe-workspace-request-example
- key_count: 1
  name: Amazon Managed Grafana Describe Workspace Response Example
  slug: amazon-managed-grafana-describe-workspace-response-example
- key_count: 0
  name: Amazon Managed Grafana Description Example
  slug: amazon-managed-grafana-description-example
- key_count: 0
  name: Amazon Managed Grafana Disassociate License Request Example
  slug: amazon-managed-grafana-disassociate-license-request-example
- key_count: 1
  name: Amazon Managed Grafana Disassociate License Response Example
  slug: amazon-managed-grafana-disassociate-license-response-example
- key_count: 0
  name: Amazon Managed Grafana Endpoint Example
  slug: amazon-managed-grafana-endpoint-example
- key_count: 0
  name: Amazon Managed Grafana Grafana Version Example
  slug: amazon-managed-grafana-grafana-version-example
- key_count: 0
  name: Amazon Managed Grafana Grafana Version List Example
  slug: amazon-managed-grafana-grafana-version-list-example
- key_count: 0
  name: Amazon Managed Grafana Iam Role Arn Example
  slug: amazon-managed-grafana-iam-role-arn-example
- key_count: 2
  name: Amazon Managed Grafana Idp Metadata Example
  slug: amazon-managed-grafana-idp-metadata-example
- key_count: 0
  name: Amazon Managed Grafana Idp Metadata Url Example
  slug: amazon-managed-grafana-idp-metadata-url-example
- key_count: 0
  name: Amazon Managed Grafana Internal Server Exception Example
  slug: amazon-managed-grafana-internal-server-exception-example
- key_count: 0
  name: Amazon Managed Grafana License Type Example
  slug: amazon-managed-grafana-license-type-example
- key_count: 0
  name: Amazon Managed Grafana List Permissions Request Example
  slug: amazon-managed-grafana-list-permissions-request-example
- key_count: 0
  name: Amazon Managed Grafana List Permissions Request Max Results Integer Example
  slug: amazon-managed-grafana-list-permissions-request-max-results-integer-example
- key_count: 2
  name: Amazon Managed Grafana List Permissions Response Example
  slug: amazon-managed-grafana-list-permissions-response-example
- key_count: 0
  name: Amazon Managed Grafana List Tags For Resource Request Example
  slug: amazon-managed-grafana-list-tags-for-resource-request-example
- key_count: 1
  name: Amazon Managed Grafana List Tags For Resource Response Example
  slug: amazon-managed-grafana-list-tags-for-resource-response-example
- key_count: 0
  name: Amazon Managed Grafana List Versions Request Example
  slug: amazon-managed-grafana-list-versions-request-example
- key_count: 0
  name: Amazon Managed Grafana List Versions Request Max Results Integer Example
  slug: amazon-managed-grafana-list-versions-request-max-results-integer-example
- key_count: 2
  name: Amazon Managed Grafana List Versions Response Example
  slug: amazon-managed-grafana-list-versions-response-example
- key_count: 0
  name: Amazon Managed Grafana List Workspaces Request Example
  slug: amazon-managed-grafana-list-workspaces-request-example
- key_count: 0
  name: Amazon Managed Grafana List Workspaces Request Max Results Integer Example
  slug: amazon-managed-grafana-list-workspaces-request-max-results-integer-example
- key_count: 2
  name: Amazon Managed Grafana List Workspaces Response Example
  slug: amazon-managed-grafana-list-workspaces-response-example
- key_count: 0
  name: Amazon Managed Grafana Login Validity Duration Example
  slug: amazon-managed-grafana-login-validity-duration-example
- key_count: 2
  name: Amazon Managed Grafana Network Access Configuration Example
  slug: amazon-managed-grafana-network-access-configuration-example
- key_count: 0
  name: Amazon Managed Grafana Notification Destination Type Example
  slug: amazon-managed-grafana-notification-destination-type-example
- key_count: 0
  name: Amazon Managed Grafana Notification Destinations List Example
  slug: amazon-managed-grafana-notification-destinations-list-example
- key_count: 0
  name: Amazon Managed Grafana Organization Role Name Example
  slug: amazon-managed-grafana-organization-role-name-example
- key_count: 0
  name: Amazon Managed Grafana Organizational Unit Example
  slug: amazon-managed-grafana-organizational-unit-example
- key_count: 0
  name: Amazon Managed Grafana Organizational Unit List Example
  slug: amazon-managed-grafana-organizational-unit-list-example
- key_count: 0
  name: Amazon Managed Grafana Overridable Configuration Json Example
  slug: amazon-managed-grafana-overridable-configuration-json-example
- key_count: 0
  name: Amazon Managed Grafana Pagination Token Example
  slug: amazon-managed-grafana-pagination-token-example
- key_count: 2
  name: Amazon Managed Grafana Permission Entry Example
  slug: amazon-managed-grafana-permission-entry-example
- key_count: 0
  name: Amazon Managed Grafana Permission Entry List Example
  slug: amazon-managed-grafana-permission-entry-list-example
- key_count: 0
  name: Amazon Managed Grafana Permission Type Example
  slug: amazon-managed-grafana-permission-type-example
- key_count: 0
  name: Amazon Managed Grafana Prefix List Id Example
  slug: amazon-managed-grafana-prefix-list-id-example
- key_count: 0
  name: Amazon Managed Grafana Prefix List Ids Example
  slug: amazon-managed-grafana-prefix-list-ids-example
- key_count: 0
  name: Amazon Managed Grafana Resource Not Found Exception Example
  slug: amazon-managed-grafana-resource-not-found-exception-example
- key_count: 0
  name: Amazon Managed Grafana Role Example
  slug: amazon-managed-grafana-role-example
- key_count: 0
  name: Amazon Managed Grafana Role Value Example
  slug: amazon-managed-grafana-role-value-example
- key_count: 0
  name: Amazon Managed Grafana Role Value List Example
  slug: amazon-managed-grafana-role-value-list-example
- key_count: 2
  name: Amazon Managed Grafana Role Values Example
  slug: amazon-managed-grafana-role-values-example
- key_count: 2
  name: Amazon Managed Grafana Saml Authentication Example
  slug: amazon-managed-grafana-saml-authentication-example
- key_count: 5
  name: Amazon Managed Grafana Saml Configuration Example
  slug: amazon-managed-grafana-saml-configuration-example
- key_count: 0
  name: Amazon Managed Grafana Saml Configuration Status Example
  slug: amazon-managed-grafana-saml-configuration-status-example
- key_count: 0
  name: Amazon Managed Grafana Security Group Id Example
  slug: amazon-managed-grafana-security-group-id-example
- key_count: 0
  name: Amazon Managed Grafana Security Group Ids Example
  slug: amazon-managed-grafana-security-group-ids-example
- key_count: 0
  name: Amazon Managed Grafana Service Quota Exceeded Exception Example
  slug: amazon-managed-grafana-service-quota-exceeded-exception-example
- key_count: 0
  name: Amazon Managed Grafana Sso Client Id Example
  slug: amazon-managed-grafana-sso-client-id-example
- key_count: 0
  name: Amazon Managed Grafana Sso Id Example
  slug: amazon-managed-grafana-sso-id-example
- key_count: 0
  name: Amazon Managed Grafana Stack Set Name Example
  slug: amazon-managed-grafana-stack-set-name-example
- key_count: 0
  name: Amazon Managed Grafana String Example
  slug: amazon-managed-grafana-string-example
- key_count: 0
  name: Amazon Managed Grafana Subnet Id Example
  slug: amazon-managed-grafana-subnet-id-example
- key_count: 0
  name: Amazon Managed Grafana Subnet Ids Example
  slug: amazon-managed-grafana-subnet-ids-example
- key_count: 0
  name: Amazon Managed Grafana Tag Key Example
  slug: amazon-managed-grafana-tag-key-example
- key_count: 0
  name: Amazon Managed Grafana Tag Keys Example
  slug: amazon-managed-grafana-tag-keys-example
- key_count: 0
  name: Amazon Managed Grafana Tag Map Example
  slug: amazon-managed-grafana-tag-map-example
- key_count: 1
  name: Amazon Managed Grafana Tag Resource Request Example
  slug: amazon-managed-grafana-tag-resource-request-example
- key_count: 0
  name: Amazon Managed Grafana Tag Resource Response Example
  slug: amazon-managed-grafana-tag-resource-response-example
- key_count: 0
  name: Amazon Managed Grafana Tag Value Example
  slug: amazon-managed-grafana-tag-value-example
- key_count: 0
  name: Amazon Managed Grafana Throttling Exception Example
  slug: amazon-managed-grafana-throttling-exception-example
- key_count: 0
  name: Amazon Managed Grafana Timestamp Example
  slug: amazon-managed-grafana-timestamp-example
- key_count: 0
  name: Amazon Managed Grafana Untag Resource Request Example
  slug: amazon-managed-grafana-untag-resource-request-example
- key_count: 0
  name: Amazon Managed Grafana Untag Resource Response Example
  slug: amazon-managed-grafana-untag-resource-response-example
- key_count: 0
  name: Amazon Managed Grafana Update Action Example
  slug: amazon-managed-grafana-update-action-example
- key_count: 0
  name: Amazon Managed Grafana Update Error Code Integer Example
  slug: amazon-managed-grafana-update-error-code-integer-example
- key_count: 3
  name: Amazon Managed Grafana Update Error Example
  slug: amazon-managed-grafana-update-error-example
- key_count: 0
  name: Amazon Managed Grafana Update Error List Example
  slug: amazon-managed-grafana-update-error-list-example
- key_count: 0
  name: Amazon Managed Grafana Update Instruction Batch Example
  slug: amazon-managed-grafana-update-instruction-batch-example
- key_count: 3
  name: Amazon Managed Grafana Update Instruction Example
  slug: amazon-managed-grafana-update-instruction-example
- key_count: 1
  name: Amazon Managed Grafana Update Permissions Request Example
  slug: amazon-managed-grafana-update-permissions-request-example
- key_count: 1
  name: Amazon Managed Grafana Update Permissions Response Example
  slug: amazon-managed-grafana-update-permissions-response-example
- key_count: 2
  name: Amazon Managed Grafana Update Workspace Authentication Request Example
  slug: amazon-managed-grafana-update-workspace-authentication-request-example
- key_count: 1
  name: Amazon Managed Grafana Update Workspace Authentication Response Example
  slug: amazon-managed-grafana-update-workspace-authentication-response-example
- key_count: 2
  name: Amazon Managed Grafana Update Workspace Configuration Request Example
  slug: amazon-managed-grafana-update-workspace-configuration-request-example
- key_count: 0
  name: Amazon Managed Grafana Update Workspace Configuration Response Example
  slug: amazon-managed-grafana-update-workspace-configuration-response-example
- key_count: 14
  name: Amazon Managed Grafana Update Workspace Request Example
  slug: amazon-managed-grafana-update-workspace-request-example
- key_count: 1
  name: Amazon Managed Grafana Update Workspace Response Example
  slug: amazon-managed-grafana-update-workspace-response-example
- key_count: 2
  name: Amazon Managed Grafana User Example
  slug: amazon-managed-grafana-user-example
- key_count: 0
  name: Amazon Managed Grafana User List Example
  slug: amazon-managed-grafana-user-list-example
- key_count: 0
  name: Amazon Managed Grafana User Type Example
  slug: amazon-managed-grafana-user-type-example
- key_count: 0
  name: Amazon Managed Grafana Validation Exception Example
  slug: amazon-managed-grafana-validation-exception-example
- key_count: 2
  name: Amazon Managed Grafana Vpc Configuration Example
  slug: amazon-managed-grafana-vpc-configuration-example
- key_count: 0
  name: Amazon Managed Grafana Vpce Id Example
  slug: amazon-managed-grafana-vpce-id-example
- key_count: 0
  name: Amazon Managed Grafana Vpce Ids Example
  slug: amazon-managed-grafana-vpce-ids-example
- key_count: 24
  name: Amazon Managed Grafana Workspace Description Example
  slug: amazon-managed-grafana-workspace-description-example
- key_count: 0
  name: Amazon Managed Grafana Workspace Id Example
  slug: amazon-managed-grafana-workspace-id-example
- key_count: 0
  name: Amazon Managed Grafana Workspace List Example
  slug: amazon-managed-grafana-workspace-list-example
- key_count: 0
  name: Amazon Managed Grafana Workspace Name Example
  slug: amazon-managed-grafana-workspace-name-example
- key_count: 0
  name: Amazon Managed Grafana Workspace Status Example
  slug: amazon-managed-grafana-workspace-status-example
- key_count: 11
  name: Amazon Managed Grafana Workspace Summary Example
  slug: amazon-managed-grafana-workspace-summary-example
features:
- description: Provision and manage Grafana workspaces without infrastructure setup, patching, or scaling.
  name: Fully Managed Grafana
- description: Configure SAML-based single sign-on for workspace authentication and user management.
  name: SSO and SAML Integration
- description: Connect to AWS services, third-party ISVs, and on-premises data sources in a single dashboard.
  name: Multi-Source Data Visualization
- description: Create and manage API keys for programmatic access to Grafana workspace resources.
  name: Workspace API Keys
- description: Associate and manage Grafana Enterprise licenses for advanced features.
  name: License Management
- description: Deploy workspaces within a VPC for secure private access to data sources.
  name: VPC Integration
- description: Manage user and group permissions within Grafana workspaces using role assignments.
  name: Role-Based Access Control
finops:
- has_sources: true
  method: derived
  name: Amazon Managed Grafana Finops
  primary_unit: active user per workspace
  service_category: ''
  slug: amazon-managed-grafana-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-managed-grafana.png
integrations:
- description: Visualize CloudWatch metrics and logs natively in Grafana dashboards.
  name: Amazon CloudWatch
- description: Query Prometheus metrics from AMP workspaces as a Grafana data source.
  name: Amazon Managed Service for Prometheus
- description: Trace application requests and visualize distributed tracing data in Grafana.
  name: AWS X-Ray
- description: Query OpenSearch indices for log analytics and visualization.
  name: Amazon OpenSearch Service
- description: Visualize time-series data stored in Amazon Timestream.
  name: Amazon Timestream
- description: Integrate with IAM Identity Center for centralized user authentication.
  name: AWS IAM Identity Center
json_schemas:
- name: AccessDeniedException
  property_count: 0
  slug: amazon-managed-grafana-access-denied-exception
- name: AccountAccessType
  property_count: 0
  slug: amazon-managed-grafana-account-access-type
- name: AllowedOrganization
  property_count: 0
  slug: amazon-managed-grafana-allowed-organization
- name: AllowedOrganizations
  property_count: 0
  slug: amazon-managed-grafana-allowed-organizations
- name: ApiKeyName
  property_count: 0
  slug: amazon-managed-grafana-api-key-name
- name: ApiKeyToken
  property_count: 0
  slug: amazon-managed-grafana-api-key-token
- name: AssertionAttribute
  property_count: 0
  slug: amazon-managed-grafana-assertion-attribute
- name: AssertionAttributes
  property_count: 6
  slug: amazon-managed-grafana-assertion-attributes
- name: AssociateLicenseRequest
  property_count: 0
  slug: amazon-managed-grafana-associate-license-request
- name: AssociateLicenseResponse
  property_count: 1
  slug: amazon-managed-grafana-associate-license-response
- name: AuthenticationDescription
  property_count: 3
  slug: amazon-managed-grafana-authentication-description
- name: AuthenticationProviderTypes
  property_count: 0
  slug: amazon-managed-grafana-authentication-provider-types
- name: AuthenticationProviders
  property_count: 0
  slug: amazon-managed-grafana-authentication-providers
- name: AuthenticationSummary
  property_count: 2
  slug: amazon-managed-grafana-authentication-summary
- name: AwsSsoAuthentication
  property_count: 1
  slug: amazon-managed-grafana-aws-sso-authentication
- name: Boolean
  property_count: 0
  slug: amazon-managed-grafana-boolean
- name: ClientToken
  property_count: 0
  slug: amazon-managed-grafana-client-token
- name: ConflictException
  property_count: 0
  slug: amazon-managed-grafana-conflict-exception
- name: CreateWorkspaceApiKeyRequest
  property_count: 3
  slug: amazon-managed-grafana-create-workspace-api-key-request
- name: CreateWorkspaceApiKeyRequestSecondsToLiveInteger
  property_count: 0
  slug: amazon-managed-grafana-create-workspace-api-key-request-seconds-to-live-integer
- name: CreateWorkspaceApiKeyResponse
  property_count: 3
  slug: amazon-managed-grafana-create-workspace-api-key-response
- name: CreateWorkspaceRequest
  property_count: 17
  slug: amazon-managed-grafana-create-workspace-request
- name: CreateWorkspaceResponse
  property_count: 1
  slug: amazon-managed-grafana-create-workspace-response
- name: CreateWorkspaceServiceAccountRequest
  property_count: 3
  slug: amazon-managed-grafana-create-workspace-service-account-request
- name: CreateWorkspaceServiceAccountResponse
  property_count: 4
  slug: amazon-managed-grafana-create-workspace-service-account-response
- name: CreateWorkspaceServiceAccountTokenRequest
  property_count: 4
  slug: amazon-managed-grafana-create-workspace-service-account-token-request
- name: CreateWorkspaceServiceAccountTokenResponse
  property_count: 3
  slug: amazon-managed-grafana-create-workspace-service-account-token-response
- name: DataSourceType
  property_count: 0
  slug: amazon-managed-grafana-data-source-type
- name: DataSourceTypesList
  property_count: 0
  slug: amazon-managed-grafana-data-source-types-list
- name: DeleteWorkspaceApiKeyRequest
  property_count: 0
  slug: amazon-managed-grafana-delete-workspace-api-key-request
- name: DeleteWorkspaceApiKeyResponse
  property_count: 2
  slug: amazon-managed-grafana-delete-workspace-api-key-response
- name: DeleteWorkspaceRequest
  property_count: 0
  slug: amazon-managed-grafana-delete-workspace-request
- name: DeleteWorkspaceResponse
  property_count: 1
  slug: amazon-managed-grafana-delete-workspace-response
- name: DeleteWorkspaceServiceAccountRequest
  property_count: 2
  slug: amazon-managed-grafana-delete-workspace-service-account-request
- name: DeleteWorkspaceServiceAccountResponse
  property_count: 2
  slug: amazon-managed-grafana-delete-workspace-service-account-response
- name: DeleteWorkspaceServiceAccountTokenRequest
  property_count: 3
  slug: amazon-managed-grafana-delete-workspace-service-account-token-request
- name: DeleteWorkspaceServiceAccountTokenResponse
  property_count: 3
  slug: amazon-managed-grafana-delete-workspace-service-account-token-response
- name: DescribeWorkspaceAuthenticationRequest
  property_count: 0
  slug: amazon-managed-grafana-describe-workspace-authentication-request
- name: DescribeWorkspaceAuthenticationResponse
  property_count: 1
  slug: amazon-managed-grafana-describe-workspace-authentication-response
- name: DescribeWorkspaceConfigurationRequest
  property_count: 0
  slug: amazon-managed-grafana-describe-workspace-configuration-request
- name: DescribeWorkspaceConfigurationResponse
  property_count: 2
  slug: amazon-managed-grafana-describe-workspace-configuration-response
- name: DescribeWorkspaceRequest
  property_count: 0
  slug: amazon-managed-grafana-describe-workspace-request
- name: DescribeWorkspaceResponse
  property_count: 1
  slug: amazon-managed-grafana-describe-workspace-response
- name: Description
  property_count: 0
  slug: amazon-managed-grafana-description
- name: DisassociateLicenseRequest
  property_count: 0
  slug: amazon-managed-grafana-disassociate-license-request
- name: DisassociateLicenseResponse
  property_count: 1
  slug: amazon-managed-grafana-disassociate-license-response
- name: Endpoint
  property_count: 0
  slug: amazon-managed-grafana-endpoint
- name: GrafanaVersionList
  property_count: 0
  slug: amazon-managed-grafana-grafana-version-list
- name: GrafanaVersion
  property_count: 0
  slug: amazon-managed-grafana-grafana-version
- name: IamRoleArn
  property_count: 0
  slug: amazon-managed-grafana-iam-role-arn
- name: IdpMetadata
  property_count: 2
  slug: amazon-managed-grafana-idp-metadata
- name: IdpMetadataUrl
  property_count: 0
  slug: amazon-managed-grafana-idp-metadata-url
- name: InternalServerException
  property_count: 0
  slug: amazon-managed-grafana-internal-server-exception
- name: LicenseType
  property_count: 0
  slug: amazon-managed-grafana-license-type
- name: ListPermissionsRequestMaxResultsInteger
  property_count: 0
  slug: amazon-managed-grafana-list-permissions-request-max-results-integer
- name: ListPermissionsRequest
  property_count: 0
  slug: amazon-managed-grafana-list-permissions-request
- name: ListPermissionsResponse
  property_count: 2
  slug: amazon-managed-grafana-list-permissions-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: amazon-managed-grafana-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-managed-grafana-list-tags-for-resource-response
- name: ListVersionsRequestMaxResultsInteger
  property_count: 0
  slug: amazon-managed-grafana-list-versions-request-max-results-integer
- name: ListVersionsRequest
  property_count: 0
  slug: amazon-managed-grafana-list-versions-request
- name: ListVersionsResponse
  property_count: 2
  slug: amazon-managed-grafana-list-versions-response
- name: ListWorkspaceServiceAccountTokensRequest
  property_count: 4
  slug: amazon-managed-grafana-list-workspace-service-account-tokens-request
- name: ListWorkspaceServiceAccountTokensResponse
  property_count: 4
  slug: amazon-managed-grafana-list-workspace-service-account-tokens-response
- name: ListWorkspaceServiceAccountsRequest
  property_count: 3
  slug: amazon-managed-grafana-list-workspace-service-accounts-request
- name: ListWorkspaceServiceAccountsResponse
  property_count: 3
  slug: amazon-managed-grafana-list-workspace-service-accounts-response
- name: ListWorkspacesRequestMaxResultsInteger
  property_count: 0
  slug: amazon-managed-grafana-list-workspaces-request-max-results-integer
- name: ListWorkspacesRequest
  property_count: 0
  slug: amazon-managed-grafana-list-workspaces-request
- name: ListWorkspacesResponse
  property_count: 2
  slug: amazon-managed-grafana-list-workspaces-response
- name: LoginValidityDuration
  property_count: 0
  slug: amazon-managed-grafana-login-validity-duration
- name: NetworkAccessConfiguration
  property_count: 2
  slug: amazon-managed-grafana-network-access-configuration
- name: NotificationDestinationType
  property_count: 0
  slug: amazon-managed-grafana-notification-destination-type
- name: NotificationDestinationsList
  property_count: 0
  slug: amazon-managed-grafana-notification-destinations-list
- name: OrganizationRoleName
  property_count: 0
  slug: amazon-managed-grafana-organization-role-name
- name: OrganizationalUnitList
  property_count: 0
  slug: amazon-managed-grafana-organizational-unit-list
- name: OrganizationalUnit
  property_count: 0
  slug: amazon-managed-grafana-organizational-unit
- name: OverridableConfigurationJson
  property_count: 0
  slug: amazon-managed-grafana-overridable-configuration-json
- name: PaginationToken
  property_count: 0
  slug: amazon-managed-grafana-pagination-token
- name: PermissionEntryList
  property_count: 0
  slug: amazon-managed-grafana-permission-entry-list
- name: PermissionEntry
  property_count: 2
  slug: amazon-managed-grafana-permission-entry
- name: PermissionType
  property_count: 0
  slug: amazon-managed-grafana-permission-type
- name: PrefixListId
  property_count: 0
  slug: amazon-managed-grafana-prefix-list-id
- name: PrefixListIds
  property_count: 0
  slug: amazon-managed-grafana-prefix-list-ids
- name: ResourceNotFoundException
  property_count: 0
  slug: amazon-managed-grafana-resource-not-found-exception
- name: Role
  property_count: 0
  slug: amazon-managed-grafana-role
- name: RoleValueList
  property_count: 0
  slug: amazon-managed-grafana-role-value-list
- name: RoleValue
  property_count: 0
  slug: amazon-managed-grafana-role-value
- name: RoleValues
  property_count: 2
  slug: amazon-managed-grafana-role-values
- name: SamlAuthentication
  property_count: 2
  slug: amazon-managed-grafana-saml-authentication
- name: SamlConfiguration
  property_count: 5
  slug: amazon-managed-grafana-saml-configuration
- name: SamlConfigurationStatus
  property_count: 0
  slug: amazon-managed-grafana-saml-configuration-status
- name: SecurityGroupId
  property_count: 0
  slug: amazon-managed-grafana-security-group-id
- name: SecurityGroupIds
  property_count: 0
  slug: amazon-managed-grafana-security-group-ids
- name: ServiceQuotaExceededException
  property_count: 0
  slug: amazon-managed-grafana-service-quota-exceeded-exception
- name: SSOClientId
  property_count: 0
  slug: amazon-managed-grafana-sso-client-id
- name: SsoId
  property_count: 0
  slug: amazon-managed-grafana-sso-id
- name: StackSetName
  property_count: 0
  slug: amazon-managed-grafana-stack-set-name
- name: String
  property_count: 0
  slug: amazon-managed-grafana-string
- name: SubnetId
  property_count: 0
  slug: amazon-managed-grafana-subnet-id
- name: SubnetIds
  property_count: 0
  slug: amazon-managed-grafana-subnet-ids
- name: TagKey
  property_count: 0
  slug: amazon-managed-grafana-tag-key
- name: TagKeys
  property_count: 0
  slug: amazon-managed-grafana-tag-keys
- name: TagMap
  property_count: 0
  slug: amazon-managed-grafana-tag-map
- name: TagResourceRequest
  property_count: 1
  slug: amazon-managed-grafana-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-managed-grafana-tag-resource-response
- name: TagValue
  property_count: 0
  slug: amazon-managed-grafana-tag-value
- name: ThrottlingException
  property_count: 0
  slug: amazon-managed-grafana-throttling-exception
- name: Timestamp
  property_count: 0
  slug: amazon-managed-grafana-timestamp
- name: UntagResourceRequest
  property_count: 0
  slug: amazon-managed-grafana-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-managed-grafana-untag-resource-response
- name: UpdateAction
  property_count: 0
  slug: amazon-managed-grafana-update-action
- name: UpdateErrorCodeInteger
  property_count: 0
  slug: amazon-managed-grafana-update-error-code-integer
- name: UpdateErrorList
  property_count: 0
  slug: amazon-managed-grafana-update-error-list
- name: UpdateError
  property_count: 3
  slug: amazon-managed-grafana-update-error
- name: UpdateInstructionBatch
  property_count: 0
  slug: amazon-managed-grafana-update-instruction-batch
- name: UpdateInstruction
  property_count: 3
  slug: amazon-managed-grafana-update-instruction
- name: UpdatePermissionsRequest
  property_count: 1
  slug: amazon-managed-grafana-update-permissions-request
- name: UpdatePermissionsResponse
  property_count: 1
  slug: amazon-managed-grafana-update-permissions-response
- name: UpdateWorkspaceAuthenticationRequest
  property_count: 2
  slug: amazon-managed-grafana-update-workspace-authentication-request
- name: UpdateWorkspaceAuthenticationResponse
  property_count: 1
  slug: amazon-managed-grafana-update-workspace-authentication-response
- name: UpdateWorkspaceConfigurationRequest
  property_count: 2
  slug: amazon-managed-grafana-update-workspace-configuration-request
- name: UpdateWorkspaceConfigurationResponse
  property_count: 0
  slug: amazon-managed-grafana-update-workspace-configuration-response
- name: UpdateWorkspaceRequest
  property_count: 14
  slug: amazon-managed-grafana-update-workspace-request
- name: UpdateWorkspaceResponse
  property_count: 1
  slug: amazon-managed-grafana-update-workspace-response
- name: UserList
  property_count: 0
  slug: amazon-managed-grafana-user-list
- name: User
  property_count: 2
  slug: amazon-managed-grafana-user
- name: UserType
  property_count: 0
  slug: amazon-managed-grafana-user-type
- name: ValidationException
  property_count: 0
  slug: amazon-managed-grafana-validation-exception
- name: VpcConfiguration
  property_count: 2
  slug: amazon-managed-grafana-vpc-configuration
- name: VpceId
  property_count: 0
  slug: amazon-managed-grafana-vpce-id
- name: VpceIds
  property_count: 0
  slug: amazon-managed-grafana-vpce-ids
- name: WorkspaceDescription
  property_count: 24
  slug: amazon-managed-grafana-workspace-description
- name: WorkspaceId
  property_count: 0
  slug: amazon-managed-grafana-workspace-id
- name: WorkspaceList
  property_count: 0
  slug: amazon-managed-grafana-workspace-list
- name: WorkspaceName
  property_count: 0
  slug: amazon-managed-grafana-workspace-name
- name: WorkspaceStatus
  property_count: 0
  slug: amazon-managed-grafana-workspace-status
- name: WorkspaceSummary
  property_count: 11
  slug: amazon-managed-grafana-workspace-summary
json_structures:
- name: Amazon Managed Grafana Access Denied Exception Structure
  property_count: 0
  slug: amazon-managed-grafana-access-denied-exception-structure
- name: Amazon Managed Grafana Account Access Type Structure
  property_count: 0
  slug: amazon-managed-grafana-account-access-type-structure
- name: Amazon Managed Grafana Allowed Organization Structure
  property_count: 0
  slug: amazon-managed-grafana-allowed-organization-structure
- name: Amazon Managed Grafana Allowed Organizations Structure
  property_count: 0
  slug: amazon-managed-grafana-allowed-organizations-structure
- name: Amazon Managed Grafana Api Key Name Structure
  property_count: 0
  slug: amazon-managed-grafana-api-key-name-structure
- name: Amazon Managed Grafana Api Key Token Structure
  property_count: 0
  slug: amazon-managed-grafana-api-key-token-structure
- name: Amazon Managed Grafana Assertion Attribute Structure
  property_count: 0
  slug: amazon-managed-grafana-assertion-attribute-structure
- name: Amazon Managed Grafana Assertion Attributes Structure
  property_count: 6
  slug: amazon-managed-grafana-assertion-attributes-structure
- name: Amazon Managed Grafana Associate License Request Structure
  property_count: 0
  slug: amazon-managed-grafana-associate-license-request-structure
- name: Amazon Managed Grafana Associate License Response Structure
  property_count: 1
  slug: amazon-managed-grafana-associate-license-response-structure
- name: Amazon Managed Grafana Authentication Description Structure
  property_count: 3
  slug: amazon-managed-grafana-authentication-description-structure
- name: Amazon Managed Grafana Authentication Provider Types Structure
  property_count: 0
  slug: amazon-managed-grafana-authentication-provider-types-structure
- name: Amazon Managed Grafana Authentication Providers Structure
  property_count: 0
  slug: amazon-managed-grafana-authentication-providers-structure
- name: Amazon Managed Grafana Authentication Summary Structure
  property_count: 2
  slug: amazon-managed-grafana-authentication-summary-structure
- name: Amazon Managed Grafana Aws Sso Authentication Structure
  property_count: 1
  slug: amazon-managed-grafana-aws-sso-authentication-structure
- name: Amazon Managed Grafana Boolean Structure
  property_count: 0
  slug: amazon-managed-grafana-boolean-structure
- name: Amazon Managed Grafana Client Token Structure
  property_count: 0
  slug: amazon-managed-grafana-client-token-structure
- name: Amazon Managed Grafana Conflict Exception Structure
  property_count: 0
  slug: amazon-managed-grafana-conflict-exception-structure
- name: Amazon Managed Grafana Create Workspace Api Key Request Seconds To Live Integer Structure
  property_count: 0
  slug: amazon-managed-grafana-create-workspace-api-key-request-seconds-to-live-integer-structure
- name: Amazon Managed Grafana Create Workspace Api Key Request Structure
  property_count: 3
  slug: amazon-managed-grafana-create-workspace-api-key-request-structure
- name: Amazon Managed Grafana Create Workspace Api Key Response Structure
  property_count: 3
  slug: amazon-managed-grafana-create-workspace-api-key-response-structure
- name: Amazon Managed Grafana Create Workspace Request Structure
  property_count: 17
  slug: amazon-managed-grafana-create-workspace-request-structure
- name: Amazon Managed Grafana Create Workspace Response Structure
  property_count: 1
  slug: amazon-managed-grafana-create-workspace-response-structure
- name: Amazon Managed Grafana Data Source Type Structure
  property_count: 0
  slug: amazon-managed-grafana-data-source-type-structure
- name: Amazon Managed Grafana Data Source Types List Structure
  property_count: 0
  slug: amazon-managed-grafana-data-source-types-list-structure
- name: Amazon Managed Grafana Delete Workspace Api Key Request Structure
  property_count: 0
  slug: amazon-managed-grafana-delete-workspace-api-key-request-structure
- name: Amazon Managed Grafana Delete Workspace Api Key Response Structure
  property_count: 2
  slug: amazon-managed-grafana-delete-workspace-api-key-response-structure
- name: Amazon Managed Grafana Delete Workspace Request Structure
  property_count: 0
  slug: amazon-managed-grafana-delete-workspace-request-structure
- name: Amazon Managed Grafana Delete Workspace Response Structure
  property_count: 1
  slug: amazon-managed-grafana-delete-workspace-response-structure
- name: Amazon Managed Grafana Describe Workspace Authentication Request Structure
  property_count: 0
  slug: amazon-managed-grafana-describe-workspace-authentication-request-structure
- name: Amazon Managed Grafana Describe Workspace Authentication Response Structure
  property_count: 1
  slug: amazon-managed-grafana-describe-workspace-authentication-response-structure
- name: Amazon Managed Grafana Describe Workspace Configuration Request Structure
  property_count: 0
  slug: amazon-managed-grafana-describe-workspace-configuration-request-structure
- name: Amazon Managed Grafana Describe Workspace Configuration Response Structure
  property_count: 2
  slug: amazon-managed-grafana-describe-workspace-configuration-response-structure
- name: Amazon Managed Grafana Describe Workspace Request Structure
  property_count: 0
  slug: amazon-managed-grafana-describe-workspace-request-structure
- name: Amazon Managed Grafana Describe Workspace Response Structure
  property_count: 1
  slug: amazon-managed-grafana-describe-workspace-response-structure
- name: Amazon Managed Grafana Description Structure
  property_count: 0
  slug: amazon-managed-grafana-description-structure
- name: Amazon Managed Grafana Disassociate License Request Structure
  property_count: 0
  slug: amazon-managed-grafana-disassociate-license-request-structure
- name: Amazon Managed Grafana Disassociate License Response Structure
  property_count: 1
  slug: amazon-managed-grafana-disassociate-license-response-structure
- name: Amazon Managed Grafana Endpoint Structure
  property_count: 0
  slug: amazon-managed-grafana-endpoint-structure
- name: Amazon Managed Grafana Grafana Version List Structure
  property_count: 0
  slug: amazon-managed-grafana-grafana-version-list-structure
- name: Amazon Managed Grafana Grafana Version Structure
  property_count: 0
  slug: amazon-managed-grafana-grafana-version-structure
- name: Amazon Managed Grafana Iam Role Arn Structure
  property_count: 0
  slug: amazon-managed-grafana-iam-role-arn-structure
- name: Amazon Managed Grafana Idp Metadata Structure
  property_count: 2
  slug: amazon-managed-grafana-idp-metadata-structure
- name: Amazon Managed Grafana Idp Metadata Url Structure
  property_count: 0
  slug: amazon-managed-grafana-idp-metadata-url-structure
- name: Amazon Managed Grafana Internal Server Exception Structure
  property_count: 0
  slug: amazon-managed-grafana-internal-server-exception-structure
- name: Amazon Managed Grafana License Type Structure
  property_count: 0
  slug: amazon-managed-grafana-license-type-structure
- name: Amazon Managed Grafana List Permissions Request Max Results Integer Structure
  property_count: 0
  slug: amazon-managed-grafana-list-permissions-request-max-results-integer-structure
- name: Amazon Managed Grafana List Permissions Request Structure
  property_count: 0
  slug: amazon-managed-grafana-list-permissions-request-structure
- name: Amazon Managed Grafana List Permissions Response Structure
  property_count: 2
  slug: amazon-managed-grafana-list-permissions-response-structure
- name: Amazon Managed Grafana List Tags For Resource Request Structure
  property_count: 0
  slug: amazon-managed-grafana-list-tags-for-resource-request-structure
- name: Amazon Managed Grafana List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-managed-grafana-list-tags-for-resource-response-structure
- name: Amazon Managed Grafana List Versions Request Max Results Integer Structure
  property_count: 0
  slug: amazon-managed-grafana-list-versions-request-max-results-integer-structure
- name: Amazon Managed Grafana List Versions Request Structure
  property_count: 0
  slug: amazon-managed-grafana-list-versions-request-structure
- name: Amazon Managed Grafana List Versions Response Structure
  property_count: 2
  slug: amazon-managed-grafana-list-versions-response-structure
- name: Amazon Managed Grafana List Workspaces Request Max Results Integer Structure
  property_count: 0
  slug: amazon-managed-grafana-list-workspaces-request-max-results-integer-structure
- name: Amazon Managed Grafana List Workspaces Request Structure
  property_count: 0
  slug: amazon-managed-grafana-list-workspaces-request-structure
- name: Amazon Managed Grafana List Workspaces Response Structure
  property_count: 2
  slug: amazon-managed-grafana-list-workspaces-response-structure
- name: Amazon Managed Grafana Login Validity Duration Structure
  property_count: 0
  slug: amazon-managed-grafana-login-validity-duration-structure
- name: Amazon Managed Grafana Network Access Configuration Structure
  property_count: 2
  slug: amazon-managed-grafana-network-access-configuration-structure
- name: Amazon Managed Grafana Notification Destination Type Structure
  property_count: 0
  slug: amazon-managed-grafana-notification-destination-type-structure
- name: Amazon Managed Grafana Notification Destinations List Structure
  property_count: 0
  slug: amazon-managed-grafana-notification-destinations-list-structure
- name: Amazon Managed Grafana Organization Role Name Structure
  property_count: 0
  slug: amazon-managed-grafana-organization-role-name-structure
- name: Amazon Managed Grafana Organizational Unit List Structure
  property_count: 0
  slug: amazon-managed-grafana-organizational-unit-list-structure
- name: Amazon Managed Grafana Organizational Unit Structure
  property_count: 0
  slug: amazon-managed-grafana-organizational-unit-structure
- name: Amazon Managed Grafana Overridable Configuration Json Structure
  property_count: 0
  slug: amazon-managed-grafana-overridable-configuration-json-structure
- name: Amazon Managed Grafana Pagination Token Structure
  property_count: 0
  slug: amazon-managed-grafana-pagination-token-structure
- name: Amazon Managed Grafana Permission Entry List Structure
  property_count: 0
  slug: amazon-managed-grafana-permission-entry-list-structure
- name: Amazon Managed Grafana Permission Entry Structure
  property_count: 2
  slug: amazon-managed-grafana-permission-entry-structure
- name: Amazon Managed Grafana Permission Type Structure
  property_count: 0
  slug: amazon-managed-grafana-permission-type-structure
- name: Amazon Managed Grafana Prefix List Id Structure
  property_count: 0
  slug: amazon-managed-grafana-prefix-list-id-structure
- name: Amazon Managed Grafana Prefix List Ids Structure
  property_count: 0
  slug: amazon-managed-grafana-prefix-list-ids-structure
- name: Amazon Managed Grafana Resource Not Found Exception Structure
  property_count: 0
  slug: amazon-managed-grafana-resource-not-found-exception-structure
- name: Amazon Managed Grafana Role Structure
  property_count: 0
  slug: amazon-managed-grafana-role-structure
- name: Amazon Managed Grafana Role Value List Structure
  property_count: 0
  slug: amazon-managed-grafana-role-value-list-structure
- name: Amazon Managed Grafana Role Value Structure
  property_count: 0
  slug: amazon-managed-grafana-role-value-structure
- name: Amazon Managed Grafana Role Values Structure
  property_count: 2
  slug: amazon-managed-grafana-role-values-structure
- name: Amazon Managed Grafana Saml Authentication Structure
  property_count: 2
  slug: amazon-managed-grafana-saml-authentication-structure
- name: Amazon Managed Grafana Saml Configuration Status Structure
  property_count: 0
  slug: amazon-managed-grafana-saml-configuration-status-structure
- name: Amazon Managed Grafana Saml Configuration Structure
  property_count: 5
  slug: amazon-managed-grafana-saml-configuration-structure
- name: Amazon Managed Grafana Security Group Id Structure
  property_count: 0
  slug: amazon-managed-grafana-security-group-id-structure
- name: Amazon Managed Grafana Security Group Ids Structure
  property_count: 0
  slug: amazon-managed-grafana-security-group-ids-structure
- name: Amazon Managed Grafana Service Quota Exceeded Exception Structure
  property_count: 0
  slug: amazon-managed-grafana-service-quota-exceeded-exception-structure
- name: Amazon Managed Grafana Sso Client Id Structure
  property_count: 0
  slug: amazon-managed-grafana-sso-client-id-structure
- name: Amazon Managed Grafana Sso Id Structure
  property_count: 0
  slug: amazon-managed-grafana-sso-id-structure
- name: Amazon Managed Grafana Stack Set Name Structure
  property_count: 0
  slug: amazon-managed-grafana-stack-set-name-structure
- name: Amazon Managed Grafana String Structure
  property_count: 0
  slug: amazon-managed-grafana-string-structure
- name: Amazon Managed Grafana Subnet Id Structure
  property_count: 0
  slug: amazon-managed-grafana-subnet-id-structure
- name: Amazon Managed Grafana Subnet Ids Structure
  property_count: 0
  slug: amazon-managed-grafana-subnet-ids-structure
- name: Amazon Managed Grafana Tag Key Structure
  property_count: 0
  slug: amazon-managed-grafana-tag-key-structure
- name: Amazon Managed Grafana Tag Keys Structure
  property_count: 0
  slug: amazon-managed-grafana-tag-keys-structure
- name: Amazon Managed Grafana Tag Map Structure
  property_count: 0
  slug: amazon-managed-grafana-tag-map-structure
- name: Amazon Managed Grafana Tag Resource Request Structure
  property_count: 1
  slug: amazon-managed-grafana-tag-resource-request-structure
- name: Amazon Managed Grafana Tag Resource Response Structure
  property_count: 0
  slug: amazon-managed-grafana-tag-resource-response-structure
- name: Amazon Managed Grafana Tag Value Structure
  property_count: 0
  slug: amazon-managed-grafana-tag-value-structure
- name: Amazon Managed Grafana Throttling Exception Structure
  property_count: 0
  slug: amazon-managed-grafana-throttling-exception-structure
- name: Amazon Managed Grafana Timestamp Structure
  property_count: 0
  slug: amazon-managed-grafana-timestamp-structure
- name: Amazon Managed Grafana Untag Resource Request Structure
  property_count: 0
  slug: amazon-managed-grafana-untag-resource-request-structure
- name: Amazon Managed Grafana Untag Resource Response Structure
  property_count: 0
  slug: amazon-managed-grafana-untag-resource-response-structure
- name: Amazon Managed Grafana Update Action Structure
  property_count: 0
  slug: amazon-managed-grafana-update-action-structure
- name: Amazon Managed Grafana Update Error Code Integer Structure
  property_count: 0
  slug: amazon-managed-grafana-update-error-code-integer-structure
- name: Amazon Managed Grafana Update Error List Structure
  property_count: 0
  slug: amazon-managed-grafana-update-error-list-structure
- name: Amazon Managed Grafana Update Error Structure
  property_count: 3
  slug: amazon-managed-grafana-update-error-structure
- name: Amazon Managed Grafana Update Instruction Batch Structure
  property_count: 0
  slug: amazon-managed-grafana-update-instruction-batch-structure
- name: Amazon Managed Grafana Update Instruction Structure
  property_count: 3
  slug: amazon-managed-grafana-update-instruction-structure
- name: Amazon Managed Grafana Update Permissions Request Structure
  property_count: 1
  slug: amazon-managed-grafana-update-permissions-request-structure
- name: Amazon Managed Grafana Update Permissions Response Structure
  property_count: 1
  slug: amazon-managed-grafana-update-permissions-response-structure
- name: Amazon Managed Grafana Update Workspace Authentication Request Structure
  property_count: 2
  slug: amazon-managed-grafana-update-workspace-authentication-request-structure
- name: Amazon Managed Grafana Update Workspace Authentication Response Structure
  property_count: 1
  slug: amazon-managed-grafana-update-workspace-authentication-response-structure
- name: Amazon Managed Grafana Update Workspace Configuration Request Structure
  property_count: 2
  slug: amazon-managed-grafana-update-workspace-configuration-request-structure
- name: Amazon Managed Grafana Update Workspace Configuration Response Structure
  property_count: 0
  slug: amazon-managed-grafana-update-workspace-configuration-response-structure
- name: Amazon Managed Grafana Update Workspace Request Structure
  property_count: 14
  slug: amazon-managed-grafana-update-workspace-request-structure
- name: Amazon Managed Grafana Update Workspace Response Structure
  property_count: 1
  slug: amazon-managed-grafana-update-workspace-response-structure
- name: Amazon Managed Grafana User List Structure
  property_count: 0
  slug: amazon-managed-grafana-user-list-structure
- name: Amazon Managed Grafana User Structure
  property_count: 2
  slug: amazon-managed-grafana-user-structure
- name: Amazon Managed Grafana User Type Structure
  property_count: 0
  slug: amazon-managed-grafana-user-type-structure
- name: Amazon Managed Grafana Validation Exception Structure
  property_count: 0
  slug: amazon-managed-grafana-validation-exception-structure
- name: Amazon Managed Grafana Vpc Configuration Structure
  property_count: 2
  slug: amazon-managed-grafana-vpc-configuration-structure
- name: Amazon Managed Grafana Vpce Id Structure
  property_count: 0
  slug: amazon-managed-grafana-vpce-id-structure
- name: Amazon Managed Grafana Vpce Ids Structure
  property_count: 0
  slug: amazon-managed-grafana-vpce-ids-structure
- name: Amazon Managed Grafana Workspace Description Structure
  property_count: 24
  slug: amazon-managed-grafana-workspace-description-structure
- name: Amazon Managed Grafana Workspace Id Structure
  property_count: 0
  slug: amazon-managed-grafana-workspace-id-structure
- name: Amazon Managed Grafana Workspace List Structure
  property_count: 0
  slug: amazon-managed-grafana-workspace-list-structure
- name: Amazon Managed Grafana Workspace Name Structure
  property_count: 0
  slug: amazon-managed-grafana-workspace-name-structure
- name: Amazon Managed Grafana Workspace Status Structure
  property_count: 0
  slug: amazon-managed-grafana-workspace-status-structure
- name: Amazon Managed Grafana Workspace Summary Structure
  property_count: 11
  slug: amazon-managed-grafana-workspace-summary-structure
jsonld:
- class_count: 55
  name: Amazon Managed Grafana Context
  property_count: 77
  slug: amazon-managed-grafana-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon Managed Grafana MCP
  slug: amazon-managed-grafana-mcp
modified: '2026-09-16'
name: Amazon Managed Grafana
nav: Providers
network: true
overview: 'Amazon Managed Grafana is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Tags API, Versions API, Workspaces API, and 2 more. Tagged areas include Amazon Web Services, Dashboards, Monitoring, Observability, and Visualization.


  The Amazon Managed Grafana catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Managed Grafana''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 48 more developer resources.'
plans:
- name: Amazon Managed Grafana Plans Pricing
  plan_count: 4
  slug: amazon-managed-grafana-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 19
  name: Amazon Managed Grafana Rate Limits
  slug: amazon-managed-grafana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Managed Grafana — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-managed-grafana-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Managed Grafana API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: amazon-managed-grafana-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Managed Grafana API Rules
  rule_count: 23
  severity_counts:
    error: 7
    hint: 0
    info: 5
    warn: 11
  slug: amazon-managed-grafana-spectral-rules
score:
  band: exemplar
  composite: 80.5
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
    base: 77.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.5
  coverage:
    artifact_dirs: 46
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 73.3
    discoverability: 88.3
    operational_transparency: 78.6
  previous_composite: 80.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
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
screenshot: https://apis.io/screenshots/amazon-managed-grafana/amazon-managed-grafana-2026-06-20T171733.png
security:
- kind: authentication
  name: Amazon Managed Grafana Authentication
  slug: amazon-managed-grafana-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Managed Grafana Domain Security
  slug: amazon-managed-grafana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Managed Grafana Vulnerability Disclosure
  slug: amazon-managed-grafana-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Managed Grafana Trust Center
  slug: amazon-managed-grafana-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-managed-grafana
tags:
- Amazon Web Services
- Dashboards
- Monitoring
- Observability
- Visualization
- Data Visualization
use_cases:
- description: Visualize AWS infrastructure metrics from CloudWatch, EC2, RDS, and other services in unified dashboards.
  name: Infrastructure Monitoring
- description: Monitor Kubernetes and ECS workloads using Prometheus and CloudWatch Container Insights data sources.
  name: Container Observability
- description: Track application latency, error rates, and throughput with custom dashboards and alerting.
  name: Application Performance Monitoring
- description: Build executive dashboards combining operational and business metrics from multiple data sources.
  name: Business Metrics Dashboards
- description: Visualize security findings and compliance metrics from AWS Security Hub and GuardDuty.
  name: Security and Compliance Monitoring
website: https://aws.amazon.com/grafana/
---
