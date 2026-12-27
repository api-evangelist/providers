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
    agent_skills: documented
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 1
  name: Binarly Agentic Access
  operation_count: 109
  slug: binarly-agentic-access
  summary_line: 109 operations · 64 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Assistant API from Binarly — 5 operation(s) for assistant.
  name: Binarly Assistant API
  phrasing_intents:
  - id: ListChats
    intent: List my Assistant chats
    question: What Assistant chats have I started?
  - id: CreateChat
    intent: Start a new Assistant chat
    question: How do I start a new chat with the code assistant?
  - id: DeleteChat
    intent: Delete an Assistant chat
    question: How do I delete an Assistant chat I no longer need?
  - id: ListChatDialogs
    intent: Get the history of an Assistant chat
    question: What has been said in one of my Assistant chats?
  - id: SendCommandToChat
    intent: Send a command to an Assistant chat
    question: How do I ask the code assistant to analyze a finding?
  - id: ListSuggestions
    intent: Get suggestions for a finding
    question: What suggestions does the assistant have for a finding?
  phrasing_ops: 6
  slug: binarly-assistant-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Chart API from Binarly — 7 operation(s) for chart.
  name: Binarly Chart API
  phrasing_intents:
  - id: ChartListComponents
    intent: List components in a chart
    question: Which components make up a given chart?
  - id: ChartListDependencies
    intent: List dependencies in a chart
    question: What dependencies does a chart have?
  - id: ChartListFindings
    intent: List findings in a chart
    question: What findings are reported for a chart?
  - id: ChartListFindingsTrend
    intent: Show a trend of findings over time
    question: How has the number of findings in a chart changed over time?
  - id: ChartListCryptographicAssets
    intent: List cryptographic assets in a chart
    question: Which cryptographic assets are in a chart?
  - id: ChartListJiraIssues
    intent: List Jira issues linked to a chart
    question: Which Jira issues are linked to a chart?
  - id: ChartListProvenances
    intent: List provenance records for a chart
    question: Where did the components of a chart come from?
  phrasing_ops: 7
  slug: binarly-chart-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Escalation API from Binarly — 1 operation(s) for escalation.
  name: Binarly Escalation API
  phrasing_intents:
  - id: ListProductFindingEscalations
    intent: List escalation requests for a product's findings
    question: Which vulnerability escalations have been filed for a product's findings?
  phrasing_ops: 1
  slug: binarly-escalation-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The File API from Binarly — 4 operation(s) for file.
  name: Binarly File API
  phrasing_intents:
  - id: GetFile
    intent: Get a file attached to an image
    question: How do I download a single file attached to an image?
  - id: ListFiles
    intent: List files attached to an image
    question: Which files are attached to an image?
  - id: CreateFile
    intent: Attach a file to an image
    question: How do I attach a new file to an image?
  - id: BulkDownloadFiles
    intent: Download several files attached to an image
    question: Can I download multiple image attachments in one request?
  - id: BulkDeleteFiles
    intent: Delete several files attached to an image
    question: Can I remove multiple image attachments at once?
  phrasing_ops: 5
  slug: binarly-file-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Finding API from Binarly — 4 operation(s) for finding.
  name: Binarly Finding API
  phrasing_intents:
  - id: CreateFindingState
    intent: Set a finding's state
    question: How do I mark a finding as resolved or open?
  - id: FindingDetailReportPdf
    intent: Download a finding's detail report as PDF
    question: Can I get a PDF report of a finding's details?
  - id: GetFinding
    intent: Get a finding's details
    question: What are the details of a specific finding?
  - id: FindingAdvisory
    intent: Get a finding's advisory
    question: Where can I read the advisory for a finding?
  phrasing_ops: 4
  slug: binarly-finding-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Grid API from Binarly — 12 operation(s) for grid.
  name: Binarly Grid API
  phrasing_intents:
  - id: GridListProducts
    intent: List products in the Grid
    question: Which products are available in the Grid?
  - id: GridListImages
    intent: List images in the Grid
    question: What images are in the Grid?
  - id: GridListScans
    intent: List scans in the Grid
    question: Which scans have been run in the Grid?
  - id: GridListFiles
    intent: List files in the Grid
    question: Which files are in the Grid?
  - id: GridListFindings
    intent: List findings in the Grid
    question: What findings were found in the Grid?
  - id: GridListDependencies
    intent: List dependencies in the Grid
    question: Which dependencies are in the Grid?
  - id: GridListComponents
    intent: List components in the Grid
    question: Which components are in the Grid?
  - id: GridListCryptographicAssets
    intent: List cryptographic assets in the Grid
    question: Which cryptographic assets are in the Grid?
  phrasing_ops: 12
  slug: binarly-grid-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Group API from Binarly — 5 operation(s) for group.
  name: Binarly Group API
  phrasing_intents:
  - id: ListGroups
    intent: List user groups
    question: Which user groups exist in my Binarly account?
  - id: CreateGroup
    intent: Create a user group
    question: How do I create a new group for my users?
  - id: UpdateGroup
    intent: Rename a user group
    question: Can I rename an existing group?
  - id: BulkDeleteGroups
    intent: Delete several user groups at once
    question: Can I delete multiple groups in one request?
  - id: ListGroupMembers
    intent: List members of a group
    question: Who belongs to a particular group?
  - id: AddGroupMember
    intent: Add a user to a group
    question: How do I add a user to a group?
  - id: BulkDeleteGroupMembers
    intent: Remove several members from a group
    question: Can I remove many users from a group at once?
  phrasing_ops: 7
  slug: binarly-group-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Image API from Binarly — 15 operation(s) for image.
  name: Binarly Image API
  phrasing_intents:
  - id: UploadImage
    intent: Upload an image to a product
    question: How do I upload a container image to a product?
  - id: GetImage
    intent: Get an image by ID
    question: What version and name does a stored image have?
  - id: UpdateImage
    intent: Rename or reversion an image
    question: How do I rename an image I already uploaded?
  - id: ListImages
    intent: List images in a product
    question: Which images are stored in a product?
  - id: BulkArchiveImages
    intent: Archive several images at once
    question: How do I archive multiple images in one call?
  - id: BulkUnarchiveImages
    intent: Restore several archived images at once
    question: How do I unarchive several images I archived earlier?
  - id: GetSbomReportCycloneDX
    intent: Get an image's CycloneDX SBOM report
    question: What CycloneDX SBOM does an image have?
  - id: GetSbomReportSPDX
    intent: Get an image's SPDX SBOM report
    question: What SPDX SBOM does an image have?
  phrasing_ops: 16
  slug: binarly-image-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Integration API from Binarly — 10 operation(s) for integration.
  name: Binarly Integration API
  phrasing_intents:
  - id: ListProviders
    intent: List active integrations for all providers
    question: Which integrations are active across all my providers?
  - id: CreateIntegration
    intent: Create an integration for a provider
    question: How do I connect a new integration to a provider?
  - id: UpdateIntegration
    intent: Update an integration's settings
    question: Can I deactivate an existing integration?
  - id: GetIntegrationSession
    intent: Get the session for an integration
    question: What session details does an integration have?
  - id: ListJiraProjects
    intent: List Jira projects and issue types for an integration
    question: What Jira projects are connected to a given integration?
  - id: CreateJiraIssue
    intent: Create a Jira issue for a finding
    question: How do I raise a Jira issue from a finding?
  - id: GetJiraIssue
    intent: Get the Jira issue for a finding
    question: Has a finding already been raised as a Jira issue?
  - id: AttachToJiraIssue
    intent: Attach a file to a Jira issue for a finding
    question: Can I attach a file to the Jira issue a finding is linked to?
  phrasing_ops: 12
  slug: binarly-integration-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Notification API from Binarly — 1 operation(s) for notification.
  name: Binarly Notification API
  phrasing_intents:
  - id: SetNotificationSettings
    intent: Set my notification settings
    question: How do I change how often I get email and Slack notifications?
  - id: GetNotificationSettings
    intent: Get my notification settings
    question: How often am I getting email and Slack notifications?
  phrasing_ops: 2
  slug: binarly-notification-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Product API from Binarly — 4 operation(s) for product.
  name: Binarly Product API
  phrasing_intents:
  - id: ListProducts
    intent: List products
    question: Which products are available in Binarly?
  - id: CreateProduct
    intent: Create a product
    question: How do I add a new product to Binarly?
  - id: BulkArchiveProducts
    intent: Archive several products at once
    question: Can I archive multiple products in one request?
  - id: BulkUnarchiveProducts
    intent: Restore several archived products at once
    question: Can I restore a batch of archived products together?
  - id: GetProduct
    intent: Get a product by ID
    question: What are the details of one product?
  - id: UpdateProduct
    intent: Update a product
    question: How do I rename an existing product?
  phrasing_ops: 6
  slug: binarly-product-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The RoleBinding API from Binarly — 3 operation(s) for rolebinding.
  name: Binarly RoleBinding API
  phrasing_intents:
  - id: ListRoles
    intent: List roles available for binding
    question: Which roles can I bind identities to?
  - id: ListRoleBindings
    intent: List role bindings for a resource
    question: Who is bound to what role on a given resource?
  - id: CreateRoleBinding
    intent: Bind an identity to a role on a resource
    question: How do I give a user a role on a resource?
  - id: DeleteRoleBinding
    intent: Remove a role binding
    question: How do I revoke a role binding?
  - id: UpdateRoleBinding
    intent: Change the role on an existing binding
    question: Can I change the role on a binding that already exists?
  phrasing_ops: 5
  slug: binarly-rolebinding-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Scan API from Binarly — 5 operation(s) for scan.
  name: Binarly Scan API
  phrasing_intents:
  - id: ListScans
    intent: List the scans on an image
    question: What vulnerability scans have already run on a container image?
  - id: CreateScan
    intent: Start a new scan on an image
    question: How do I kick off a fresh vulnerability scan on a container image?
  - id: GetScan
    intent: Get one scan result
    question: What did a specific scan on an image find?
  - id: CreateScanState
    intent: Record a state change on a scan
    question: How do I record a new state for a scan, like paused or resumed?
  - id: GetComponent
    intent: Get one component in a scan
    question: What are the details of a single component found in a scan?
  - id: ListComponents
    intent: List components found in a scan
    question: Which components were found in a scan?
  phrasing_ops: 6
  slug: binarly-scan-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Search API from Binarly — 2 operation(s) for search.
  name: Binarly Search API
  phrasing_intents:
  - id: GetSearch
    intent: Search code for a pattern
    question: How do I search a codebase for a specific pattern?
  - id: GetSearchTokens
    intent: Search tokens in code
    question: Can I search only the tokens of a codebase?
  phrasing_ops: 2
  slug: binarly-search-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Subscription API from Binarly — 2 operation(s) for subscription.
  name: Binarly Subscription API
  phrasing_intents:
  - id: CreateSubscription
    intent: Subscribe to a resource
    question: How do I subscribe to a resource?
  - id: ListSubscriptions
    intent: List my subscriptions
    question: Which subscriptions do I have on my account?
  - id: DeleteSubscription
    intent: Delete a subscription
    question: How do I cancel a subscription?
  phrasing_ops: 3
  slug: binarly-subscription-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The TempFile API from Binarly — 1 operation(s) for tempfile.
  name: Binarly TempFile API
  phrasing_intents:
  - id: GenerateTempFileUploadURL
    intent: Get a temporary upload URL for a product
    question: How do I upload a file to a product without a permanent storage link?
  phrasing_ops: 1
  slug: binarly-tempfile-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The User API from Binarly — 3 operation(s) for user.
  name: Binarly User API
  phrasing_intents:
  - id: ListUsers
    intent: List users
    question: Who are the users in my Binarly account?
  - id: CreateUser
    intent: Create a user
    question: How do I add a new user to my account?
  - id: BulkDeleteUsers
    intent: Delete several users at once
    question: Can I delete many users in one request?
  - id: GetCurrentUser
    intent: Get the current user
    question: Which user am I signed in as?
  phrasing_ops: 4
  slug: binarly-user-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The UserStorage API from Binarly — 2 operation(s) for userstorage.
  name: Binarly UserStorage API
  phrasing_intents:
  - id: CreateUserStorageRecord
    intent: Store a key-value record for a user
    question: How do I save a user's data under a key?
  - id: GetUserStorageRecord
    intent: Get a user's stored record by key
    question: How do I read a value stored under a key for a user?
  - id: UpdateUserStorageRecord
    intent: Update a user's stored record
    question: How do I change the value of an existing user record?
  - id: DeleteUserStorageRecord
    intent: Delete a user's stored record
    question: How do I remove a user's stored record?
  phrasing_ops: 4
  slug: binarly-userstorage-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Vulnerability API from Binarly — 2 operation(s) for vulnerability.
  name: Binarly Vulnerability API
  phrasing_intents:
  - id: ListVulnerabilities
    intent: List vulnerabilities
    question: Which known vulnerabilities are in my images?
  - id: GetVulnerability
    intent: Get a vulnerability
    question: What are the details of one vulnerability?
  phrasing_ops: 2
  slug: binarly-vulnerability-api
- baseURL: https://dashboard-{slug}.binarly.cloud/api/v4
  baseurl_source: declared
  description: The Custom Rules API from Binarly — 4 operation(s) for custom rules.
  name: Binarly Custom Rules API
  phrasing_intents:
  - id: UpdateRules
    intent: Upload or update custom rules
    question: How do I upload a new custom rule file?
  - id: BulkDisableRules
    intent: Disable several custom rules at once
    question: Can I disable a batch of custom rules in one call?
  - id: BulkEnableRules
    intent: Enable several custom rules at once
    question: Can I enable a batch of custom rules in one call?
  - id: GetRule
    intent: Get a custom rule
    question: What does one custom rule contain?
  phrasing_ops: 4
  slug: binarly-custom-rules-api
arazzos:
- description: For a scanned image, export the full set of supply-chain assurance artifacts — CycloneDX and SPDX SBOMs, an OpenVEX VEX, a CBOM, and a findings report — for procurement and regulatory evidence.
  name: Generate supply-chain compliance artifacts with Binarly
  slug: binarly-compliance-artifacts
- description: Create (or reuse) a product, upload a firmware/binary image, run a scan, poll until it completes, then list the findings and pull a PDF report — the core CI/CD gate flow for the Binarly Transparency P
  name: Scan firmware in CI/CD with Binarly
  slug: binarly-scan-firmware
artifact_total: 52
collections:
- collection_type: open
  name: Binarly Assistant API
  slug: open-binarly-assistant-api
- collection_type: open
  name: Binarly Assistant Chart API
  slug: open-binarly-chart-api
- collection_type: open
  name: Binarly Assistant CustomRules API
  slug: open-binarly-customrules-api
- collection_type: open
  name: Binarly Assistant Escalation API
  slug: open-binarly-escalation-api
- collection_type: open
  name: Binarly Assistant File API
  slug: open-binarly-file-api
- collection_type: open
  name: Binarly Assistant Finding API
  slug: open-binarly-finding-api
- collection_type: open
  name: Binarly Assistant Grid API
  slug: open-binarly-grid-api
- collection_type: open
  name: Binarly Assistant Group API
  slug: open-binarly-group-api
- collection_type: open
  name: Binarly Assistant Image API
  slug: open-binarly-image-api
- collection_type: open
  name: Binarly Assistant Integration API
  slug: open-binarly-integration-api
- collection_type: open
  name: Binarly Assistant Notification API
  slug: open-binarly-notification-api
- collection_type: open
  name: Binarly Assistant Product API
  slug: open-binarly-product-api
- collection_type: open
  name: Binarly Assistant RoleBinding API
  slug: open-binarly-rolebinding-api
- collection_type: open
  name: Binarly Assistant Scan API
  slug: open-binarly-scan-api
- collection_type: open
  name: Binarly Assistant Search API
  slug: open-binarly-search-api
- collection_type: open
  name: Binarly Assistant Subscription API
  slug: open-binarly-subscription-api
- collection_type: open
  name: Binarly Assistant TempFile API
  slug: open-binarly-tempfile-api
- collection_type: open
  name: Binarly Assistant User API
  slug: open-binarly-user-api
- collection_type: open
  name: Binarly Assistant UserStorage API
  slug: open-binarly-userstorage-api
- collection_type: open
  name: Binarly Assistant Vulnerability API
  slug: open-binarly-vulnerability-api
common:
- group: commercial
  href: https://artifacts.apis.io/binarly/plans/binarly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/binarly-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.binarly.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/binarly/capabilities/binarly-capability-edges.yml
  title: Binarly Business Capability Map
  type: CapabilityMap
  url: capabilities/binarly-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.binarly.io/
- group: agent
  href: https://artifacts.apis.io/binarly/mcp/binarly-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/binarly-mcp.yml
- group: other
  href: https://artifacts.apis.io/binarly/overlays/binarly-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/binarly-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/binarly/security/binarly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/binarly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/binarly/security/binarly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binarly-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.binarly.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.binarly.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.binarly.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.binarly.io/user-guides/get-started/first-scan
- group: auth
  href: https://artifacts.apis.io/binarly/authentication/binarly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/binarly-authentication.yml
- group: operate
  href: https://artifacts.apis.io/binarly/changelog/binarly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/binarly-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.binarly.io/release-notes/release-cadence
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.binarly.io/release-notes/release-cadence
- group: agent
  href: https://artifacts.apis.io/binarly/llms/binarly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/binarly-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.binarly.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.binarly.io/resource-center/finding-classes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/binarly-io
- group: operate
  title: ''
  type: Support
  url: https://docs.binarly.io/user-guides/about/customer-support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.binarly.io/packages
- group: start
  title: ''
  type: SignUp
  url: https://www.binarly.io/book-demo
- group: start
  title: ''
  type: Login
  url: https://docs.binarly.io/user-guides/get-started/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.binarly.io/legal-and-compliance
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.binarly.io/legal-and-compliance
- group: auth
  title: ''
  type: Compliance
  url: https://trust.binarly.io/
- group: build
  href: https://artifacts.apis.io/binarly/packages/binarly-packages.yml
  title: ''
  type: Packages
  url: packages/binarly-packages.yml
- group: agent
  href: https://artifacts.apis.io/binarly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/binarly/arazzo/binarly-scan-firmware.yml
  title: Scan firmware in CI/CD
  type: Arazzo
  url: arazzo/binarly-scan-firmware.yml
- group: design
  href: https://artifacts.apis.io/binarly/arazzo/binarly-compliance-artifacts.yml
  title: Generate supply-chain compliance artifacts
  type: Arazzo
  url: arazzo/binarly-compliance-artifacts.yml
- group: commercial
  href: https://artifacts.apis.io/binarly/terms/binarly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/binarly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/binarly/privacy/binarly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/binarly-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/binarly/deprecation/binarly-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/binarly-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/binarly/compliance/binarly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/binarly-compliance.yml
- group: other
  href: https://artifacts.apis.io/binarly/eligibility/binarly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/binarly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/binarly/data-license/binarly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/binarly-data-license.yml
created: '2026-07-17'
description: Binarly is a firmware and software supply-chain security company whose Binarly Transparency Platform performs binary-native analysis of compiled software, firmware, and container images without requiring source code. It detects known and unknown vulnerabilities, hardcoded secrets, cryptographic materials, malicious code, and missing hardening mitigations across UEFI, bootloaders, Linux packages, and application binaries, then generates SBOM, VEX, CBOM, and PQC-compliance artifacts for supply-chain assurance. The platform exposes a REST API (v4, Keycloak/OIDC-authenticated) so producers can automate firmware scanning inside CI/CD pipelines and enterprise buyers can programmatically assess vendor software. Binarly also maintains open firmware-research tooling such as the FwHunt rule format and fwhunt-scan. The company was surfaced as a portfolio company of Canaan Partners.
finops:
- has_sources: true
  method: derived
  name: Binarly Finops
  primary_unit: ''
  service_category: ''
  slug: binarly-finops
  template: true
image: https://www.binarly.io/logo.svg
layout: provider
modified: '2026-10-06'
name: Binarly
nav: Providers
network: true
overview: 'Binarly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Assistant API, Chart API, Escalation API, and 17 more. Tagged areas include Company, Security, Firmware Security, Supply Chain Security, and Vulnerability Management.


  The Binarly catalog on APIs.io includes 1 Spectral governance ruleset.


  Binarly''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, support, and 30 more developer resources.'
plans:
- name: Binarly Plans Pricing
  plan_count: 3
  slug: binarly-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Binarly API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 8
  slug: binarly-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.04
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 47.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/binarly/binarly-2026-07-25T202957.png
security:
- kind: authentication
  name: Binarly Authentication
  slug: binarly-authentication
  summary_line: http/openIdConnect · 1 scheme
- kind: domain-security
  name: Binarly Domain Security
  slug: binarly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Binarly Trust Center
  slug: binarly-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: Generate SBOM/VEX/CBOM compliance artifacts
  slug: binarly-generate-compliance-artifacts
  url: https://artifacts.apis.io/binarly/skills/binarly-generate-compliance-artifacts.md
- name: Scan firmware in a CI/CD pipeline
  slug: binarly-scan-firmware-cicd
  url: https://artifacts.apis.io/binarly/skills/binarly-scan-firmware-cicd.md
- name: Triage and prioritize findings
  slug: binarly-triage-findings
  url: https://artifacts.apis.io/binarly/skills/binarly-triage-findings.md
slug: binarly
tags:
- Company
- Security
- Firmware Security
- Supply Chain Security
- Vulnerability Management
- SBOM
- Binary Analysis
- Post-Quantum Cryptography
- UEFI
- DevSecOps
website: https://www.binarly.io/
---
