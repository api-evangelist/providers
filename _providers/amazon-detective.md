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
  band: agent-aware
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
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: Amazon Detective Agentic Access
  operation_count: 29
  slug: amazon-detective-agentic-access
  summary_line: 29 operations · 19 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api.detective.amazonaws.com
  baseurl_source: declared
  description: Behavior graph management operations
  name: Amazon Detective Graph API
  phrasing_intents:
  - id: BatchGetGraphMemberDatasources
    intent: Get data source package info for member accounts
    question: Which data source packages are enabled for the accounts in my behavior graph?
  - id: CreateGraph
    intent: Create a new behavior graph
    question: How do I enable Detective for my account by creating a behavior graph?
  - id: CreateMembers
    intent: Invite accounts as member accounts
    question: How do I invite other accounts to join my behavior graph?
  - id: DeleteGraph
    intent: Delete a behavior graph
    question: How do I delete a behavior graph I no longer use?
  - id: DeleteMembers
    intent: Remove member accounts from a graph
    question: How do I stop certain accounts from contributing data to my behavior graph?
  - id: GetMembers
    intent: Get membership details for accounts
    question: What is the status of specific member accounts in my behavior graph?
  - id: ListDatasourcePackages
    intent: List data source packages in a graph
    question: Which data source packages are available in my behavior graph?
  - id: ListGraphs
    intent: List behavior graphs I administer
    question: Which behavior graphs is my account the administrator of?
  phrasing_ops: 11
  slug: amazon-detective-graph-api
- baseURL: https://api.detective.amazonaws.com
  baseurl_source: declared
  description: Security investigation operations
  name: Amazon Detective Investigations API
  phrasing_intents:
  - id: GetInvestigation
    intent: Get the results of an IAM investigation
    question: What did Detective find in an investigation of a suspicious IAM user?
  - id: ListIndicators
    intent: List indicators from an investigation
    question: Which indicators of compromise were found in an investigation?
  - id: ListInvestigations
    intent: List active IAM investigations
    question: What active investigations are open on my behavior graph?
  - id: StartInvestigation
    intent: Start an investigation on an IAM entity
    question: How do I start an investigation into a suspicious IAM user?
  - id: UpdateInvestigationState
    intent: Close or archive an investigation
    question: How do I mark an investigation as completed?
  phrasing_ops: 5
  slug: amazon-detective-investigations-api
- baseURL: https://api.detective.amazonaws.com
  baseurl_source: declared
  description: Invitation management for member accounts
  name: Amazon Detective Invitations API
  phrasing_intents:
  - id: AcceptInvitation
    intent: Accept a Detective invitation
    question: How does a member account accept an invitation to contribute data to a behavior graph?
  - id: ListInvitations
    intent: List Detective invitations
    question: Which Detective behavior graphs have invited my account?
  - id: RejectInvitation
    intent: Reject a Detective invitation
    question: How do I decline an invitation to contribute to a Detective behavior graph?
  - id: DisassociateMembership
    intent: Remove a member from a Detective graph
    question: How do I stop contributing my data to a Detective behavior graph?
  phrasing_ops: 4
  slug: amazon-detective-invitations-api
- baseURL: https://api.detective.amazonaws.com
  baseurl_source: declared
  description: Member account management operations
  name: Amazon Detective Members API
  phrasing_intents:
  - id: CreateMembers
    intent: Invite accounts as member accounts
    question: How do I invite other AWS accounts to join my Detective behavior graph?
  - id: DeleteMembers
    intent: Remove member accounts from a graph
    question: How do I stop a member account from sending data to my Detective graph?
  - id: GetMembers
    intent: Get details of specific member accounts
    question: What is the status of a particular member account in my graph?
  - id: ListMembers
    intent: List member accounts in a graph
    question: Which accounts are currently members of my Detective behavior graph?
  - id: StartMonitoringMember
    intent: Enable data ingest for a disabled member
    question: How do I start collecting data from a member account that's accepted but disabled?
  phrasing_ops: 5
  slug: amazon-detective-members-api
- baseURL: https://api.detective.amazonaws.com
  baseurl_source: declared
  description: AWS Organizations integration operations
  name: Amazon Detective Organizations API
  phrasing_intents:
  - id: DescribeOrganizationConfiguration
    intent: Describe the organization behavior graph configuration
    question: Is automatic member account enablement turned on for my organization graph?
  - id: DisableOrganizationAdminAccount
    intent: Remove the Detective administrator account
    question: How do I remove the Detective administrator account for my organization?
  - id: EnableOrganizationAdminAccount
    intent: Designate a Detective administrator account
    question: How do I make a specific account the Detective administrator for my organization?
  - id: ListOrganizationAdminAccounts
    intent: List Detective administrator accounts
    question: Which accounts are currently Detective administrator accounts for my organization?
  - id: UpdateOrganizationConfiguration
    intent: Update the organization behavior graph configuration
    question: How do I turn on automatic member account enablement for my organization graph?
  phrasing_ops: 5
  slug: amazon-detective-organizations-api
- baseURL: https://api.detective.amazonaws.com
  baseurl_source: declared
  description: Resource tagging operations
  name: Amazon Detective Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a behavior graph
    question: What tags are assigned to a Detective behavior graph?
  - id: TagResource
    intent: Tag a behavior graph
    question: How do I tag a Detective behavior graph?
  - id: UntagResource
    intent: Untag a behavior graph
    question: How do I remove tags from a Detective behavior graph?
  phrasing_ops: 3
  slug: amazon-detective-tags-api
- baseURL: https://api.detective.amazonaws.com
  baseurl_source: declared
  description: Data source package management operations
  name: Amazon Detective Data Sources API
  phrasing_intents:
  - id: BatchGetGraphMemberDatasources
    intent: Get data source package info for accounts
    question: How do I see which data source packages are enabled for each member account of a behavior graph?
  - id: ListDatasourcePackages
    intent: List data source packages in a graph
    question: Which data source packages are available in my Detective behavior graph?
  - id: UpdateDatasourcePackages
    intent: Start data source packages in a graph
    question: How do I turn on a data source package for a Detective behavior graph?
  - id: BatchGetMembershipDatasources
    intent: Get data source history for an account
    question: How do I see the data source package history for an account that joined a graph?
  phrasing_ops: 4
  slug: amazon-detective-data-sources-api
arazzos:
- description: Find a behavior graph's investigations, inspect one, and archive it when it has succeeded.
  name: Amazon Detective Archive a Resolved Investigation
  slug: amazon-detective-archive-resolved-investigation-workflow
- description: Start a data source package on a behavior graph and verify its ingest state.
  name: Amazon Detective Enable a Data Source Package
  slug: amazon-detective-enable-datasource-package-workflow
- description: Create a new behavior graph and invite member accounts, then confirm their membership status.
  name: Amazon Detective Onboard a Behavior Graph with Member Accounts
  slug: amazon-detective-graph-onboard-members-workflow
- description: List open invitations for a member account, accept one, and confirm enrollment.
  name: Amazon Detective Member Accepts a Behavior Graph Invitation
  slug: amazon-detective-member-accept-invitation-workflow
- description: Start an investigation on an entity, poll until it completes, then list its indicators.
  name: Amazon Detective Run an Investigation and Collect Indicators
  slug: amazon-detective-run-investigation-workflow
- description: Invite a member account, enable data ingest for it, and confirm it is being monitored.
  name: Amazon Detective Start Monitoring a Member Account
  slug: amazon-detective-start-monitoring-member-workflow
- description: Discover behavior graphs, apply tag values to one, and read the tags back.
  name: Amazon Detective Tag a Behavior Graph
  slug: amazon-detective-tag-behavior-graph-workflow
artifact_total: 217
collections:
- collection_type: postman
  name: Amazon Detective
  slug: postman-amazon-detective
- collection_type: open
  name: Amazon Detective Datasources API
  slug: open-amazon-detective-datasources-api
- collection_type: open
  name: Amazon Detective Datasources Graph API
  slug: open-amazon-detective-graph-api
- collection_type: open
  name: Amazon Detective Datasources Investigations API
  slug: open-amazon-detective-investigations-api
- collection_type: open
  name: Amazon Detective Datasources Invitations API
  slug: open-amazon-detective-invitations-api
- collection_type: open
  name: Amazon Detective Datasources Members API
  slug: open-amazon-detective-members-api
- collection_type: open
  name: Amazon Detective Datasources Organizations API
  slug: open-amazon-detective-organizations-api
- collection_type: open
  name: Amazon Detective Datasources Tags API
  slug: open-amazon-detective-tags-api
- collection_type: open
  name: Amazon Detective
  slug: open-amazon-detective
common:
- group: design
  href: https://artifacts.apis.io/amazon-detective/conventions/amazon-detective-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-detective-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/rules/amazon-detective-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-detective-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/rules/amazon-detective-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-detective-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/rules/amazon-detective-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-detective-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/vocabulary/amazon-detective-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-detective-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/data-model/amazon-detective-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-detective-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-detective/errors/amazon-detective-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-detective-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/conformance/amazon-detective-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-detective-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-detective/llms/amazon-detective-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-detective-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-detective/well-known/amazon-detective-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-detective-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-detective/well-known/amazon-detective-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-detective-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-detective/hosts/amazon-detective-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-detective-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-detective/vendors/amazon-detective-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-detective-vendors.yml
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
  href: https://artifacts.apis.io/amazon-detective/plans/amazon-detective-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-detective-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-detective/rate-limits/amazon-detective-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-detective-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-detective/finops/amazon-detective-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-detective-finops.yml
- group: agent
  href: https://artifacts.apis.io/amazon-detective/agentic-access/amazon-detective-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-detective-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-detective/security/amazon-detective-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-detective-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-detective/security/amazon-detective-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-detective-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-detective/security/amazon-detective-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-detective-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-detective/authentication/amazon-detective-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-detective-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-detective/overview
- group: design
  href: https://artifacts.apis.io/amazon-detective/arazzo/amazon-detective-archive-resolved-investigation-workflow.yml
  title: Amazon Detective Archive a Resolved Investigation
  type: Arazzo
  url: arazzo/amazon-detective-archive-resolved-investigation-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/arazzo/amazon-detective-enable-datasource-package-workflow.yml
  title: Amazon Detective Enable a Data Source Package
  type: Arazzo
  url: arazzo/amazon-detective-enable-datasource-package-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/arazzo/amazon-detective-graph-onboard-members-workflow.yml
  title: Amazon Detective Onboard a Behavior Graph with Member Accounts
  type: Arazzo
  url: arazzo/amazon-detective-graph-onboard-members-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/arazzo/amazon-detective-member-accept-invitation-workflow.yml
  title: Amazon Detective Member Accepts a Behavior Graph Invitation
  type: Arazzo
  url: arazzo/amazon-detective-member-accept-invitation-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/arazzo/amazon-detective-run-investigation-workflow.yml
  title: Amazon Detective Run an Investigation and Collect Indicators
  type: Arazzo
  url: arazzo/amazon-detective-run-investigation-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/arazzo/amazon-detective-start-monitoring-member-workflow.yml
  title: Amazon Detective Start Monitoring a Member Account
  type: Arazzo
  url: arazzo/amazon-detective-start-monitoring-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/arazzo/amazon-detective-tag-behavior-graph-workflow.yml
  title: Amazon Detective Tag a Behavior Graph
  type: Arazzo
  url: arazzo/amazon-detective-tag-behavior-graph-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/detective/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/detective/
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/detective/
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
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/security/tag/amazon-detective/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.aws.amazon.com/detective/latest/userguide/release-notes.html
- group: design
  href: https://artifacts.apis.io/amazon-detective/rules/amazon-detective-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-detective-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-detective/vocabulary/amazon-detective-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-detective-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-detective/terms/amazon-detective-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-detective-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-detective/compliance/amazon-detective-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-detective-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-detective/eligibility/amazon-detective-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-detective-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-detective/ai-preferences/amazon-detective-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-detective-ai-preferences.yml
created: '2024-01-15'
description: Amazon Detective is a security investigation service that makes it easy to analyze, investigate, and quickly identify the root cause of potential security issues or suspicious activities. It automatically collects log data from your AWS resources and uses machine learning, statistical analysis, and graph theory to build interactive visualizations that help you conduct faster and more efficient security investigations.
examples:
- key_count: 1
  name: Amazon Detective Accept Invitation Request Example
  slug: amazon-detective-accept-invitation-request-example
- key_count: 2
  name: Amazon Detective Account Example
  slug: amazon-detective-account-example
- key_count: 3
  name: Amazon Detective Administrator Example
  slug: amazon-detective-administrator-example
- key_count: 2
  name: Amazon Detective Batch Get Graph Member Datasources Request Example
  slug: amazon-detective-batch-get-graph-member-datasources-request-example
- key_count: 2
  name: Amazon Detective Batch Get Graph Member Datasources Response Example
  slug: amazon-detective-batch-get-graph-member-datasources-response-example
- key_count: 1
  name: Amazon Detective Batch Get Membership Datasources Request Example
  slug: amazon-detective-batch-get-membership-datasources-request-example
- key_count: 2
  name: Amazon Detective Batch Get Membership Datasources Response Example
  slug: amazon-detective-batch-get-membership-datasources-response-example
- key_count: 1
  name: Amazon Detective Create Graph Request Example
  slug: amazon-detective-create-graph-request-example
- key_count: 1
  name: Amazon Detective Create Graph Response Example
  slug: amazon-detective-create-graph-response-example
- key_count: 4
  name: Amazon Detective Create Members Request Example
  slug: amazon-detective-create-members-request-example
- key_count: 2
  name: Amazon Detective Create Members Response Example
  slug: amazon-detective-create-members-response-example
- key_count: 2
  name: Amazon Detective Datasource Package Ingest Detail Example
  slug: amazon-detective-datasource-package-ingest-detail-example
- key_count: 1
  name: Amazon Detective Delete Graph Request Example
  slug: amazon-detective-delete-graph-request-example
- key_count: 2
  name: Amazon Detective Delete Members Request Example
  slug: amazon-detective-delete-members-request-example
- key_count: 2
  name: Amazon Detective Delete Members Response Example
  slug: amazon-detective-delete-members-response-example
- key_count: 1
  name: Amazon Detective Describe Organization Configuration Request Example
  slug: amazon-detective-describe-organization-configuration-request-example
- key_count: 1
  name: Amazon Detective Describe Organization Configuration Response Example
  slug: amazon-detective-describe-organization-configuration-response-example
- key_count: 1
  name: Amazon Detective Disassociate Membership Request Example
  slug: amazon-detective-disassociate-membership-request-example
- key_count: 1
  name: Amazon Detective Enable Organization Admin Account Request Example
  slug: amazon-detective-enable-organization-admin-account-request-example
- key_count: 2
  name: Amazon Detective Get Investigation Request Example
  slug: amazon-detective-get-investigation-request-example
- key_count: 10
  name: Amazon Detective Get Investigation Response Example
  slug: amazon-detective-get-investigation-response-example
- key_count: 2
  name: Amazon Detective Get Members Request Example
  slug: amazon-detective-get-members-request-example
- key_count: 2
  name: Amazon Detective Get Members Response Example
  slug: amazon-detective-get-members-response-example
- key_count: 2
  name: Amazon Detective Graph Example
  slug: amazon-detective-graph-example
- key_count: 2
  name: Amazon Detective Indicator Example
  slug: amazon-detective-indicator-example
- key_count: 7
  name: Amazon Detective Investigation Detail Example
  slug: amazon-detective-investigation-detail-example
- key_count: 3
  name: Amazon Detective List Datasource Packages Request Example
  slug: amazon-detective-list-datasource-packages-request-example
- key_count: 2
  name: Amazon Detective List Datasource Packages Response Example
  slug: amazon-detective-list-datasource-packages-response-example
- key_count: 2
  name: Amazon Detective List Graphs Request Example
  slug: amazon-detective-list-graphs-request-example
- key_count: 2
  name: Amazon Detective List Graphs Response Example
  slug: amazon-detective-list-graphs-response-example
- key_count: 5
  name: Amazon Detective List Indicators Request Example
  slug: amazon-detective-list-indicators-request-example
- key_count: 4
  name: Amazon Detective List Indicators Response Example
  slug: amazon-detective-list-indicators-response-example
- key_count: 5
  name: Amazon Detective List Investigations Request Example
  slug: amazon-detective-list-investigations-request-example
- key_count: 2
  name: Amazon Detective List Investigations Response Example
  slug: amazon-detective-list-investigations-response-example
- key_count: 2
  name: Amazon Detective List Invitations Request Example
  slug: amazon-detective-list-invitations-request-example
- key_count: 2
  name: Amazon Detective List Invitations Response Example
  slug: amazon-detective-list-invitations-response-example
- key_count: 3
  name: Amazon Detective List Members Request Example
  slug: amazon-detective-list-members-request-example
- key_count: 2
  name: Amazon Detective List Members Response Example
  slug: amazon-detective-list-members-response-example
- key_count: 2
  name: Amazon Detective List Organization Admin Accounts Request Example
  slug: amazon-detective-list-organization-admin-accounts-request-example
- key_count: 2
  name: Amazon Detective List Organization Admin Accounts Response Example
  slug: amazon-detective-list-organization-admin-accounts-response-example
- key_count: 1
  name: Amazon Detective List Tags For Resource Response Example
  slug: amazon-detective-list-tags-for-resource-response-example
- key_count: 12
  name: Amazon Detective Member Detail Example
  slug: amazon-detective-member-detail-example
- key_count: 3
  name: Amazon Detective Membership Datasources Example
  slug: amazon-detective-membership-datasources-example
- key_count: 1
  name: Amazon Detective Reject Invitation Request Example
  slug: amazon-detective-reject-invitation-request-example
- key_count: 4
  name: Amazon Detective Start Investigation Request Example
  slug: amazon-detective-start-investigation-request-example
- key_count: 1
  name: Amazon Detective Start Investigation Response Example
  slug: amazon-detective-start-investigation-response-example
- key_count: 2
  name: Amazon Detective Start Monitoring Member Request Example
  slug: amazon-detective-start-monitoring-member-request-example
- key_count: 1
  name: Amazon Detective Tag Resource Request Example
  slug: amazon-detective-tag-resource-request-example
- key_count: 1
  name: Amazon Detective Timestamp For Collection Example
  slug: amazon-detective-timestamp-for-collection-example
- key_count: 2
  name: Amazon Detective Unprocessed Account Example
  slug: amazon-detective-unprocessed-account-example
- key_count: 2
  name: Amazon Detective Unprocessed Graph Example
  slug: amazon-detective-unprocessed-graph-example
- key_count: 2
  name: Amazon Detective Update Datasource Packages Request Example
  slug: amazon-detective-update-datasource-packages-request-example
- key_count: 3
  name: Amazon Detective Update Investigation State Request Example
  slug: amazon-detective-update-investigation-state-request-example
- key_count: 2
  name: Amazon Detective Update Organization Configuration Request Example
  slug: amazon-detective-update-organization-configuration-request-example
features:
- description: Automatically builds a behavior graph from log data using machine learning and graph theory to visualize security issues.
  name: Behavior Graph Analysis
- description: Start and manage structured investigations on IAM users and roles with scoped time ranges and severity scoring.
  name: Security Investigations
- description: Automatically identifies indicators including impossible travel, flagged IP addresses, new geolocations, new user agents, and TTP observations.
  name: Indicators of Compromise
- description: Aggregate security data from multiple AWS accounts using an administrator account and member account model.
  name: Multi-Account Support
- description: Automatically enable new organization accounts as member accounts in the organization behavior graph.
  name: AWS Organizations Integration
- description: Ingest security telemetry from CloudTrail, VPC Flow Logs, GuardDuty findings, EKS audit logs, and Active Directory audit logs.
  name: Data Source Packages
- description: Provides interactive graph visualizations in the AWS console to explore entity relationships and security events.
  name: Interactive Visualizations
- description: Assigns severity levels (Informational, Low, Medium, High, Critical) based on likelihood and impact of compromise indicators.
  name: Investigation Severity Scoring
finops:
- has_sources: true
  method: derived
  name: Amazon Detective Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-detective-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Automatically ingests GuardDuty findings into the behavior graph for deeper investigation context.
  name: Amazon GuardDuty
- description: Ingests CloudTrail API call logs to track user and service activity across your AWS environment.
  name: AWS CloudTrail
- description: Analyzes VPC flow logs to identify network communication patterns and anomalies.
  name: Amazon VPC Flow Logs
- description: Optionally ingests EKS audit logs to monitor Kubernetes API server activity.
  name: Amazon EKS
- description: Integrates with AWS Organizations to manage multi-account behavior graphs and auto-enable new accounts.
  name: AWS Organizations
- description: Surfaces Detective investigation context within Security Hub for consolidated security findings.
  name: AWS Security Hub
json_schemas:
- name: AcceptInvitationRequest
  property_count: 1
  slug: amazon-detective-accept-invitation-request
- name: Account
  property_count: 2
  slug: amazon-detective-account
- name: Administrator
  property_count: 3
  slug: amazon-detective-administrator
- name: BatchGetGraphMemberDatasourcesRequest
  property_count: 2
  slug: amazon-detective-batch-get-graph-member-datasources-request
- name: BatchGetGraphMemberDatasourcesResponse
  property_count: 2
  slug: amazon-detective-batch-get-graph-member-datasources-response
- name: BatchGetMembershipDatasourcesRequest
  property_count: 1
  slug: amazon-detective-batch-get-membership-datasources-request
- name: BatchGetMembershipDatasourcesResponse
  property_count: 2
  slug: amazon-detective-batch-get-membership-datasources-response
- name: CreateGraphRequest
  property_count: 1
  slug: amazon-detective-create-graph-request
- name: CreateGraphResponse
  property_count: 1
  slug: amazon-detective-create-graph-response
- name: CreateMembersRequest
  property_count: 4
  slug: amazon-detective-create-members-request
- name: CreateMembersResponse
  property_count: 2
  slug: amazon-detective-create-members-response
- name: DatasourcePackageIngestDetail
  property_count: 2
  slug: amazon-detective-datasource-package-ingest-detail
- name: DeleteGraphRequest
  property_count: 1
  slug: amazon-detective-delete-graph-request
- name: DeleteMembersRequest
  property_count: 2
  slug: amazon-detective-delete-members-request
- name: DeleteMembersResponse
  property_count: 2
  slug: amazon-detective-delete-members-response
- name: DescribeOrganizationConfigurationRequest
  property_count: 1
  slug: amazon-detective-describe-organization-configuration-request
- name: DescribeOrganizationConfigurationResponse
  property_count: 1
  slug: amazon-detective-describe-organization-configuration-response
- name: DisassociateMembershipRequest
  property_count: 1
  slug: amazon-detective-disassociate-membership-request
- name: EnableOrganizationAdminAccountRequest
  property_count: 1
  slug: amazon-detective-enable-organization-admin-account-request
- name: GetInvestigationRequest
  property_count: 2
  slug: amazon-detective-get-investigation-request
- name: GetInvestigationResponse
  property_count: 10
  slug: amazon-detective-get-investigation-response
- name: GetMembersRequest
  property_count: 2
  slug: amazon-detective-get-members-request
- name: GetMembersResponse
  property_count: 2
  slug: amazon-detective-get-members-response
- name: Graph
  property_count: 2
  slug: amazon-detective-graph
- name: Indicator
  property_count: 2
  slug: amazon-detective-indicator
- name: InvestigationDetail
  property_count: 7
  slug: amazon-detective-investigation-detail
- name: ListDatasourcePackagesRequest
  property_count: 3
  slug: amazon-detective-list-datasource-packages-request
- name: ListDatasourcePackagesResponse
  property_count: 2
  slug: amazon-detective-list-datasource-packages-response
- name: ListGraphsRequest
  property_count: 2
  slug: amazon-detective-list-graphs-request
- name: ListGraphsResponse
  property_count: 2
  slug: amazon-detective-list-graphs-response
- name: ListIndicatorsRequest
  property_count: 5
  slug: amazon-detective-list-indicators-request
- name: ListIndicatorsResponse
  property_count: 4
  slug: amazon-detective-list-indicators-response
- name: ListInvestigationsRequest
  property_count: 5
  slug: amazon-detective-list-investigations-request
- name: ListInvestigationsResponse
  property_count: 2
  slug: amazon-detective-list-investigations-response
- name: ListInvitationsRequest
  property_count: 2
  slug: amazon-detective-list-invitations-request
- name: ListInvitationsResponse
  property_count: 2
  slug: amazon-detective-list-invitations-response
- name: ListMembersRequest
  property_count: 3
  slug: amazon-detective-list-members-request
- name: ListMembersResponse
  property_count: 2
  slug: amazon-detective-list-members-response
- name: ListOrganizationAdminAccountsRequest
  property_count: 2
  slug: amazon-detective-list-organization-admin-accounts-request
- name: ListOrganizationAdminAccountsResponse
  property_count: 2
  slug: amazon-detective-list-organization-admin-accounts-response
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-detective-list-tags-for-resource-response
- name: MemberDetail
  property_count: 12
  slug: amazon-detective-member-detail
- name: MembershipDatasources
  property_count: 3
  slug: amazon-detective-membership-datasources
- name: RejectInvitationRequest
  property_count: 1
  slug: amazon-detective-reject-invitation-request
- name: StartInvestigationRequest
  property_count: 4
  slug: amazon-detective-start-investigation-request
- name: StartInvestigationResponse
  property_count: 1
  slug: amazon-detective-start-investigation-response
- name: StartMonitoringMemberRequest
  property_count: 2
  slug: amazon-detective-start-monitoring-member-request
- name: TagResourceRequest
  property_count: 1
  slug: amazon-detective-tag-resource-request
- name: TimestampForCollection
  property_count: 1
  slug: amazon-detective-timestamp-for-collection
- name: UnprocessedAccount
  property_count: 2
  slug: amazon-detective-unprocessed-account
- name: UnprocessedGraph
  property_count: 2
  slug: amazon-detective-unprocessed-graph
- name: UpdateDatasourcePackagesRequest
  property_count: 2
  slug: amazon-detective-update-datasource-packages-request
- name: UpdateInvestigationStateRequest
  property_count: 3
  slug: amazon-detective-update-investigation-state-request
- name: UpdateOrganizationConfigurationRequest
  property_count: 2
  slug: amazon-detective-update-organization-configuration-request
json_structures:
- name: Amazon Detective Accept Invitation Request Structure
  property_count: 1
  slug: amazon-detective-accept-invitation-request-structure
- name: Amazon Detective Account Structure
  property_count: 2
  slug: amazon-detective-account-structure
- name: Amazon Detective Administrator Structure
  property_count: 3
  slug: amazon-detective-administrator-structure
- name: Amazon Detective Batch Get Graph Member Datasources Request Structure
  property_count: 2
  slug: amazon-detective-batch-get-graph-member-datasources-request-structure
- name: Amazon Detective Batch Get Graph Member Datasources Response Structure
  property_count: 2
  slug: amazon-detective-batch-get-graph-member-datasources-response-structure
- name: Amazon Detective Batch Get Membership Datasources Request Structure
  property_count: 1
  slug: amazon-detective-batch-get-membership-datasources-request-structure
- name: Amazon Detective Batch Get Membership Datasources Response Structure
  property_count: 2
  slug: amazon-detective-batch-get-membership-datasources-response-structure
- name: Amazon Detective Create Graph Request Structure
  property_count: 1
  slug: amazon-detective-create-graph-request-structure
- name: Amazon Detective Create Graph Response Structure
  property_count: 1
  slug: amazon-detective-create-graph-response-structure
- name: Amazon Detective Create Members Request Structure
  property_count: 4
  slug: amazon-detective-create-members-request-structure
- name: Amazon Detective Create Members Response Structure
  property_count: 2
  slug: amazon-detective-create-members-response-structure
- name: Amazon Detective Datasource Package Ingest Detail Structure
  property_count: 2
  slug: amazon-detective-datasource-package-ingest-detail-structure
- name: Amazon Detective Delete Graph Request Structure
  property_count: 1
  slug: amazon-detective-delete-graph-request-structure
- name: Amazon Detective Delete Members Request Structure
  property_count: 2
  slug: amazon-detective-delete-members-request-structure
- name: Amazon Detective Delete Members Response Structure
  property_count: 2
  slug: amazon-detective-delete-members-response-structure
- name: Amazon Detective Describe Organization Configuration Request Structure
  property_count: 1
  slug: amazon-detective-describe-organization-configuration-request-structure
- name: Amazon Detective Describe Organization Configuration Response Structure
  property_count: 1
  slug: amazon-detective-describe-organization-configuration-response-structure
- name: Amazon Detective Disassociate Membership Request Structure
  property_count: 1
  slug: amazon-detective-disassociate-membership-request-structure
- name: Amazon Detective Enable Organization Admin Account Request Structure
  property_count: 1
  slug: amazon-detective-enable-organization-admin-account-request-structure
- name: Amazon Detective Get Investigation Request Structure
  property_count: 2
  slug: amazon-detective-get-investigation-request-structure
- name: Amazon Detective Get Investigation Response Structure
  property_count: 10
  slug: amazon-detective-get-investigation-response-structure
- name: Amazon Detective Get Members Request Structure
  property_count: 2
  slug: amazon-detective-get-members-request-structure
- name: Amazon Detective Get Members Response Structure
  property_count: 2
  slug: amazon-detective-get-members-response-structure
- name: Amazon Detective Graph Structure
  property_count: 2
  slug: amazon-detective-graph-structure
- name: Amazon Detective Indicator Structure
  property_count: 2
  slug: amazon-detective-indicator-structure
- name: Amazon Detective Investigation Detail Structure
  property_count: 7
  slug: amazon-detective-investigation-detail-structure
- name: Amazon Detective List Datasource Packages Request Structure
  property_count: 3
  slug: amazon-detective-list-datasource-packages-request-structure
- name: Amazon Detective List Datasource Packages Response Structure
  property_count: 2
  slug: amazon-detective-list-datasource-packages-response-structure
- name: Amazon Detective List Graphs Request Structure
  property_count: 2
  slug: amazon-detective-list-graphs-request-structure
- name: Amazon Detective List Graphs Response Structure
  property_count: 2
  slug: amazon-detective-list-graphs-response-structure
- name: Amazon Detective List Indicators Request Structure
  property_count: 5
  slug: amazon-detective-list-indicators-request-structure
- name: Amazon Detective List Indicators Response Structure
  property_count: 4
  slug: amazon-detective-list-indicators-response-structure
- name: Amazon Detective List Investigations Request Structure
  property_count: 5
  slug: amazon-detective-list-investigations-request-structure
- name: Amazon Detective List Investigations Response Structure
  property_count: 2
  slug: amazon-detective-list-investigations-response-structure
- name: Amazon Detective List Invitations Request Structure
  property_count: 2
  slug: amazon-detective-list-invitations-request-structure
- name: Amazon Detective List Invitations Response Structure
  property_count: 2
  slug: amazon-detective-list-invitations-response-structure
- name: Amazon Detective List Members Request Structure
  property_count: 3
  slug: amazon-detective-list-members-request-structure
- name: Amazon Detective List Members Response Structure
  property_count: 2
  slug: amazon-detective-list-members-response-structure
- name: Amazon Detective List Organization Admin Accounts Request Structure
  property_count: 2
  slug: amazon-detective-list-organization-admin-accounts-request-structure
- name: Amazon Detective List Organization Admin Accounts Response Structure
  property_count: 2
  slug: amazon-detective-list-organization-admin-accounts-response-structure
- name: Amazon Detective List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-detective-list-tags-for-resource-response-structure
- name: Amazon Detective Member Detail Structure
  property_count: 12
  slug: amazon-detective-member-detail-structure
- name: Amazon Detective Membership Datasources Structure
  property_count: 3
  slug: amazon-detective-membership-datasources-structure
- name: Amazon Detective Reject Invitation Request Structure
  property_count: 1
  slug: amazon-detective-reject-invitation-request-structure
- name: Amazon Detective Start Investigation Request Structure
  property_count: 4
  slug: amazon-detective-start-investigation-request-structure
- name: Amazon Detective Start Investigation Response Structure
  property_count: 1
  slug: amazon-detective-start-investigation-response-structure
- name: Amazon Detective Start Monitoring Member Request Structure
  property_count: 2
  slug: amazon-detective-start-monitoring-member-request-structure
- name: Amazon Detective Tag Resource Request Structure
  property_count: 1
  slug: amazon-detective-tag-resource-request-structure
- name: Amazon Detective Timestamp For Collection Structure
  property_count: 1
  slug: amazon-detective-timestamp-for-collection-structure
- name: Amazon Detective Unprocessed Account Structure
  property_count: 2
  slug: amazon-detective-unprocessed-account-structure
- name: Amazon Detective Unprocessed Graph Structure
  property_count: 2
  slug: amazon-detective-unprocessed-graph-structure
- name: Amazon Detective Update Datasource Packages Request Structure
  property_count: 2
  slug: amazon-detective-update-datasource-packages-request-structure
- name: Amazon Detective Update Investigation State Request Structure
  property_count: 3
  slug: amazon-detective-update-investigation-state-request-structure
- name: Amazon Detective Update Organization Configuration Request Structure
  property_count: 2
  slug: amazon-detective-update-organization-configuration-request-structure
jsonld:
- class_count: 53
  name: Amazon Detective Context
  property_count: 55
  slug: amazon-detective-context
layout: provider
modified: '2026-05-19'
name: Amazon Detective
nav: Providers
network: true
overview: 'Amazon Detective is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Graph API, Investigations API, Invitations API, and 4 more. Tagged areas include Amazon Web Services, Forensics, Investigations, and Security.


  The Amazon Detective catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Detective''s developer surface includes getting-started guide, authentication, developer portal, documentation, support, developer console, signup flow, and 47 more developer resources.'
plans:
- name: Amazon Detective Plans Pricing
  plan_count: 5
  slug: amazon-detective-plans-pricing
- name: Amazon Detective Price Estimates
  plan_count: 0
  slug: amazon-detective-price-estimates
random_paper: 8
rate_limits:
- limit_count: 5
  name: Amazon Detective Rate Limits
  slug: amazon-detective-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Detective — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-detective-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon Detective API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: amazon-detective-rules
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Amazon Detective API Rules
  rule_count: 46
  severity_counts:
    error: 18
    hint: 0
    info: 9
    warn: 19
  slug: amazon-detective-spectral-rules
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
    base: 69.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.48
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.0
    catalog_earned_first_party: 12.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 57.0
    discoverability: 82.1
    operational_transparency: 50.0
  previous_composite: 72.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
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
screenshot: https://apis.io/screenshots/amazon-detective/amazon-detective-2026-06-20T171627.png
security:
- kind: authentication
  name: Amazon Detective Authentication
  slug: amazon-detective-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Detective Domain Security
  slug: amazon-detective-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Detective Vulnerability Disclosure
  slug: amazon-detective-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Detective Trust Center
  slug: amazon-detective-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-detective
tags:
- Amazon Web Services
- Forensics
- Investigations
- Security
use_cases:
- description: Rapidly investigate security incidents by analyzing entity behavior, network activity, and API call patterns across your AWS environment.
  name: Security Incident Investigation
- description: Proactively search for suspicious activity and potential threats using behavior analysis and machine learning across your AWS accounts.
  name: Threat Hunting
- description: Identify the root cause of security issues by exploring the relationships between resources, users, and events in a behavior graph.
  name: Root Cause Analysis
- description: Collect and preserve forensic evidence for compliance investigations using structured investigations with defined scope and time ranges.
  name: Compliance Forensics
- description: Centrally manage security investigations across an AWS Organization from a single administrator account.
  name: Multi-Account Security Operations
website: https://aws.amazon.com/detective/
---
