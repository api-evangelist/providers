---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: Kognitos Agentic Access
  operation_count: 102
  slug: kognitos-agentic-access
  summary_line: 102 operations · 30 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'The Kognitos MCP Server lets AI assistants (Claude Desktop, Claude Code, Claude.ai and other Model Context Protocol clients) list automations, start runs, inspect exceptions and manage schedules in a '
  name: Kognitos MCP Server
  slug: kognitos-mcp-server
- baseURL: https://app.us-1.kognitos.com/api/v1
  baseurl_source: declared
  description: Query dashboards, automation estimates, insights, and metrics.
  name: Kognitos Analytics API
  phrasing_intents:
  - id: ConfigureAutomationEstimates
    intent: Configure automation estimates for a dashboard
    question: How do I set the automation estimates for a dashboard?
  - id: QueryInsights
    intent: Query insights for a time window
    question: What insights exist for my automations over a date range?
  - id: QueryAutomationEstimates
    intent: Query automation estimates for a dashboard
    question: What automation estimates are configured for a dashboard?
  - id: QueryMetrics
    intent: Query time-series metrics for an organization
    question: How do I get time-series metric data for my organization?
  phrasing_ops: 4
  slug: kognitos-analytics-api
- baseURL: https://app.us-1.kognitos.com/api/v1
  baseurl_source: declared
  description: Create and configure automations, revisions, schedules, triggers, and connections.
  name: Kognitos Automations API
  phrasing_intents:
  - id: GetAutomation
    intent: Get an automation's definition
    question: What does a particular automation in my workspace look like?
  - id: QueryAutomation
    intent: Get an automation's draft or published version
    question: Can I fetch the latest draft of an automation instead of the published one?
  - id: GetAutomationRevision
    intent: Get one revision of an automation
    question: Can I see the exact state of an automation at a specific revision?
  - id: ListAutomationRevisions
    intent: List an automation's revisions
    question: Which revisions have been made to an automation over time?
  - id: ListAutomations
    intent: List automations in a workspace
    question: What automations exist in my workspace?
  - id: InvokeAutomation
    intent: Run an automation with inputs
    question: How do I trigger an automation with specific input values?
  - id: ListDefaultInputsHistory
    intent: List an automation's default input history
    question: What default inputs has an automation had over time?
  - id: CountConnectionUsage
    intent: Count how often connections are used across automations
    question: How many automations use each of a set of connections?
  phrasing_ops: 24
  slug: kognitos-automations-api
- baseURL: https://app.us-1.kognitos.com/api/v1
  baseurl_source: declared
  description: Browse and search books, concepts, procedures, connections, and triggers.
  name: Kognitos Books API
  phrasing_intents:
  - id: ListBooks
    intent: List all books in the library
    question: Which books are available to invoke procedures against?
  - id: GetBook
    intent: Get details of one book
    question: What does a specific book's description, author and authentication say?
  - id: ListBookProcedures
    intent: List a book's procedures
    question: Which functions can I invoke on a book?
  - id: ListTags
    intent: List all book tags
    question: What tags are used across the book library?
  - id: ListLatestBooks
    intent: List the latest books
    question: What are the newest books available right now?
  - id: ListBookVersions
    intent: List a book's versions
    question: Which versions of a book exist?
  - id: ListBookConcepts
    intent: List a book's concepts
    question: What concept descriptors does a book define?
  - id: ListWorkspaceBooks
    intent: List books in a workspace
    question: Which books can I invoke in a particular workspace?
  phrasing_ops: 32
  slug: kognitos-books-api
- baseURL: https://app.us-1.kognitos.com/api/v1
  baseurl_source: declared
  description: Track exceptions, view analytics, manage agent events, and access troubleshooting guides.
  name: Kognitos Exceptions API
  phrasing_intents:
  - id: GetException
    intent: Look up one exception
    question: How do I view a single exception in a workspace?
  - id: ListExceptions
    intent: List exceptions in a workspace
    question: Which exceptions have been raised in my workspace lately?
  - id: CreateEvent
    intent: Add an event to an agent's run
    question: How do I log a new event for an agent during a run?
  - id: ListEvents
    intent: List events of an agent in a run
    question: What did an agent say or think during a run?
  - id: GetEvent
    intent: Look up an event inside an automation run
    question: How do I read one event from an automation run?
  - id: StreamEvents
    intent: Stream an agent's events in real time
    question: Can I stream an agent's events as they happen during a run?
  - id: CancelGeneration
    intent: Cancel an agent's generation in a run
    question: How do I stop an agent from generating more messages in a run?
  - id: ListExceptionGroups
    intent: List exception groups in a workspace
    question: What exception groups exist in my workspace?
  phrasing_ops: 12
  slug: kognitos-exceptions-api
- baseURL: https://app.us-1.kognitos.com/api/v1
  baseurl_source: declared
  description: Upload, download, and manage files.
  name: Kognitos Files API
  phrasing_intents:
  - id: UploadFile
    intent: Upload a file to a workspace
    question: How do I upload a file into a Kognitos workspace?
  - id: DownloadFile
    intent: Download a file
    question: How do I download a file from a workspace?
  - id: GetFileMetadata
    intent: Get a file's metadata
    question: What is the size and upload date of a file?
  - id: DeleteFile
    intent: Delete a file
    question: How do I delete a file from a workspace?
  - id: GenerateUploadUrl
    intent: Generate an upload URL for a file
    question: Can I get a pre-signed URL to upload a file to a workspace?
  - id: GenerateDownloadUrl
    intent: Generate a download URL for a file
    question: Can I get a pre-signed URL to download a file?
  phrasing_ops: 6
  slug: kognitos-files-api
- baseURL: https://app.us-1.kognitos.com/api/v1
  baseurl_source: declared
  description: Manage organizations, users, roles, invitations, and preferences.
  name: Kognitos Organizations API
  phrasing_intents:
  - id: GetOrganization
    intent: Get an organization
    question: What details are stored for one organization?
  - id: CurrentUserOrganizations
    intent: List organizations I belong to
    question: Which organizations is my user a member of?
  - id: GetOrganizationPreferences
    intent: Get an organization's preferences
    question: What preferences are set for an organization?
  - id: GetInvitation
    intent: Get an organization invitation
    question: Has a specific invitation to an organization been sent?
  - id: ListOrganizationUserInvites
    intent: List user invitations for an organization
    question: Who has been invited to join an organization?
  - id: ListOrganizationRoles
    intent: List roles in an organization
    question: What roles exist in an organization?
  - id: ListOrganizationUsers
    intent: List users in an organization
    question: Who are the members of an organization?
  - id: GetUserBasicInfo
    intent: Get basic info for one organization user
    question: What basic information is stored for a single user in an organization?
  phrasing_ops: 8
  slug: kognitos-organizations-api
- baseURL: https://app.us-1.kognitos.com/api/v1
  baseurl_source: declared
  description: Execute automations and manage run lifecycle — start, pause, continue, and view events.
  name: Kognitos Runs API
  phrasing_intents:
  - id: GetRun
    intent: Get one automation run
    question: How do I see the details of a single automation run?
  - id: ListRuns
    intent: List runs of an automation
    question: Which runs have been executed for an automation?
  - id: PauseRun
    intent: Pause an automation run
    question: How do I pause a long-running automation run?
  - id: ContinueRun
    intent: Resume a paused automation run
    question: How do I resume a run I paused earlier?
  - id: QueryAutomationRunAggregates
    intent: Get aggregate totals for all automation runs
    question: What are the total numbers of automation runs across my whole workspace?
  - id: QueryDailyRunAggregates
    intent: Get daily totals of automation runs
    question: How many automation runs happened each day in my workspace over a date range?
  - id: GetExecutionOutputs
    intent: Get the outputs of an execution
    question: Where can I see what an execution produced?
  - id: ListRunEvents
    intent: List events of an automation run
    question: What steps happened during an automation run?
  phrasing_ops: 8
  slug: kognitos-runs-api
- baseURL: https://app.us-1.kognitos.com/api/v1
  baseurl_source: declared
  description: Manage workspaces, members, roles, invitations, and preferences.
  name: Kognitos Workspaces API
  phrasing_intents:
  - id: GetWorkspacePreferences
    intent: Get a workspace's preferences
    question: What preferences are set on a particular workspace?
  - id: ListWorkspaceUserInvites
    intent: List user invites to a workspace
    question: Who has been invited to a workspace?
  - id: ListWorkspaceRoles
    intent: List roles in a workspace
    question: What roles exist in a workspace?
  - id: ListWorkspaceUsers
    intent: List users in a workspace
    question: Who are the users in one of my workspaces?
  - id: CountWorkspaceUsers
    intent: Count users across workspaces
    question: How many users are in several workspaces?
  - id: GetWorkspace
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: ListWorkspaces
    intent: List workspaces in an organization
    question: Which workspaces exist in my organization?
  - id: CurrentUserOrganizationWorkspaces
    intent: List workspaces I belong to
    question: Which workspaces does the current user have access to?
  phrasing_ops: 8
  slug: kognitos-workspaces-api
artifact_total: 53
common:
- group: other
  href: https://artifacts.apis.io/kognitos/capabilities/kognitos-capability-edges.yml
  title: Kognitos Business Capability Map
  type: CapabilityMap
  url: capabilities/kognitos-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kognitos/agentic-access/kognitos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kognitos-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kognitos/plans/kognitos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kognitos-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kognitos/rules/kognitos-rules.yml
  title: ''
  type: Spectral
  url: rules/kognitos-rules.yml
- group: design
  href: https://artifacts.apis.io/kognitos/rules/kognitos-openapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kognitos-openapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/kognitos/json-ld/kognitos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kognitos-context.jsonld
- group: design
  href: https://artifacts.apis.io/kognitos/vocabulary/kognitos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kognitos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kognitos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kognitos/data-model/kognitos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kognitos-data-model.yml
- group: design
  href: https://artifacts.apis.io/kognitos/conventions/kognitos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kognitos-conventions.yml
- group: start
  href: https://artifacts.apis.io/kognitos/sandbox/kognitos-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kognitos-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kognitos.com/
- group: operate
  href: https://artifacts.apis.io/kognitos/lifecycle/kognitos-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kognitos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kognitos/lifecycle/kognitos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kognitos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kognitos/errors/kognitos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kognitos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kognitos/conformance/kognitos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kognitos-conformance.yml
- group: other
  href: https://artifacts.apis.io/kognitos/overlays/kognitos-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kognitos-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kognitos/llms/kognitos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kognitos-llms.txt
- group: build
  href: https://artifacts.apis.io/kognitos/mcp/kognitos-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kognitos-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kognitos/mcp/kognitos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kognitos-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kognitos/well-known/kognitos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kognitos-well-known.yml
- group: other
  href: https://artifacts.apis.io/kognitos/hosts/kognitos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kognitos-hosts.yml
- group: other
  href: https://artifacts.apis.io/kognitos/vendors/kognitos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kognitos-vendors.yml
- group: build
  href: https://artifacts.apis.io/kognitos/packages/kognitos-packages.yml
  title: ''
  type: SDKs
  url: packages/kognitos-packages.yml
- group: build
  href: https://artifacts.apis.io/kognitos/packages/kognitos-packages.yml
  title: ''
  type: Packages
  url: packages/kognitos-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kognitos.com/news/
- group: auth
  href: https://artifacts.apis.io/kognitos/authentication/kognitos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kognitos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kognitos/security/kognitos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kognitos-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kognitos/security/kognitos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kognitos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kognitos.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kognitos.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kognitos.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kognitos.com/guides/api-reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kognitos.com/guides/getting-started/quick-start
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.kognitos.com/llms.txt
- group: start
  title: ''
  type: Login
  url: https://app.us-1.kognitos.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kognitos.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kognitos.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kognitos.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.kognitos.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kognitos
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kognitos.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kognitos.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kognitos/
- group: other
  title: ''
  type: X
  url: https://x.com/kognitos_inc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@KognitosAutomation
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/kognitos
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/kognitos/openapi/blob/edf6b8b8988fd6aff8938039aaa1e96c2ec88b6b/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/kognitos/terms/kognitos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kognitos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kognitos/privacy/kognitos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kognitos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kognitos/eligibility/kognitos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kognitos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kognitos/ai-preferences/kognitos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kognitos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kognitos/data-license/kognitos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kognitos-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kognitos/kognitos-plugin
created: '2026-10-09'
description: Kognitos is a neurosymbolic agentic AI platform that automates finance, accounts payable, healthcare, and IT workflows in plain English ("English as code"), positioned as deterministic agentic AI for the enterprise with zero hallucinations and full audit compliance. The platform runs on AWS, offers integrations with SAP, Oracle Cloud ERP, Microsoft Dynamics 365 and Workday, and exposes a REST API (base https://app.us-1.kognitos.com/api/v1, Bearer personal access tokens) for managing organizations, workspaces, automations, runs, books, files, exceptions and analytics.
finops:
- has_sources: true
  method: derived
  name: Kognitos Finops
  primary_unit: ''
  service_category: ''
  slug: kognitos-finops
  template: true
image: https://www.kognitos.com/img/kognitos-og.png?v=cee38495
json_schemas:
- name: The book connection to add
  property_count: 5
  slug: kognitos-add-workspace-book-connection-body
- name: apiHttpBody
  property_count: 3
  slug: kognitos-api-http-body
- name: ConfigureAutomationEstimatesBody
  property_count: 1
  slug: kognitos-configure-automation-estimates-body
- name: CountWorkspaceUsersBody
  property_count: 1
  slug: kognitos-count-workspace-users-body
- name: dashboardsConfigureAutomationEstimatesResponse
  property_count: 1
  slug: kognitos-dashboards-configure-automation-estimates-response
- name: dashboardsQueryAutomationEstimatesResponse
  property_count: 1
  slug: kognitos-dashboards-query-automation-estimates-response
- name: dashboardsQueryInsightsResponse
  property_count: 4
  slug: kognitos-dashboards-query-insights-response
- name: Search for concepts across all available books in a workspace
  property_count: 3
  slug: kognitos-search-workspace-book-concepts-body
- name: Search for procedures across all available books in a connection
  property_count: 3
  slug: kognitos-search-workspace-book-connection-procedures-body
- name: Search for procedures across all available books in a workspace
  property_count: 3
  slug: kognitos-search-workspace-book-procedures-body
- name: Search for books across the library in a workspace
  property_count: 3
  slug: kognitos-search-workspace-books-body
- name: The book connection to update
  property_count: 5
  slug: kognitos-update-workspace-book-connection-body
- name: v1Automation
  property_count: 25
  slug: kognitos-v1-automation
- name: v1CurrentUserOrganizationWorkspacesResponse
  property_count: 2
  slug: kognitos-v1-current-user-organization-workspaces-response
- name: v1CurrentUserOrganizationsResponse
  property_count: 2
  slug: kognitos-v1-current-user-organizations-response
- name: v1Exception
  property_count: 16
  slug: kognitos-v1-exception
- name: A troubleshooting guide entry for an automation
  property_count: 15
  slug: kognitos-v1-guide-entry
- name: v1Invitation
  property_count: 8
  slug: kognitos-v1-invitation
- name: v1ListOrganizationUserInvitesResponse
  property_count: 2
  slug: kognitos-v1-list-organization-user-invites-response
- name: v1ListOrganizationUsersResponse
  property_count: 2
  slug: kognitos-v1-list-organization-users-response
- name: v1ListRunEventsResponse
  property_count: 2
  slug: kognitos-v1-list-run-events-response
- name: v1ListWorkspaceUserInvitesResponse
  property_count: 2
  slug: kognitos-v1-list-workspace-user-invites-response
- name: v1ListWorkspaceUsersResponse
  property_count: 2
  slug: kognitos-v1-list-workspace-users-response
- name: v1ListWorkspacesResponse
  property_count: 2
  slug: kognitos-v1-list-workspaces-response
- name: v1Organization
  property_count: 7
  slug: kognitos-v1-organization
- name: v1QueryMetricsResponse
  property_count: 2
  slug: kognitos-v1-query-metrics-response
- name: v1Run
  property_count: 10
  slug: kognitos-v1-run
- name: v1UserBasicInfo
  property_count: 3
  slug: kognitos-v1-user-basic-info
- name: v1Workspace
  property_count: 8
  slug: kognitos-v1-workspace
jsonld:
- class_count: 120
  name: Kognitos Context
  property_count: 211
  slug: kognitos-context
layout: provider
mcp_servers:
- description: Official hosted Kognitos MCP server. Lets MCP clients (Claude Desktop, Claude Code, Claude.ai, ChatGPT and others) list automations, start runs, inspect exceptions and manage schedules in a Kognitos w
  name: Kognitos MCP Server
  slug: kognitos-mcp-server
modified: '2026-10-09'
name: Kognitos
nav: Providers
network: true
overview: 'Kognitos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Analytics API, Automations API, Books API, and 6 more. Tagged areas include Company, AI Agents, Automation, Workflow Automation, and Finance Automation.


  The Kognitos catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Kognitos'' developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 47 more developer resources.'
plans:
- name: Kognitos Plans Pricing
  plan_count: 2
  slug: kognitos-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Kognitos Rate Limits
  slug: kognitos-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Kognitos — openapi rules
  rule_count: 0
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 1
  slug: kognitos-openapi-spectral-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Kognitos API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: kognitos-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.67
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.3
    catalog_earned_first_party: 8.0
    catalog_gap: 46.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 28.0
    contract_quality: 65.3
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 31.0
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kognitos/kognitos-2026-10-11T190428.png
security:
- kind: authentication
  name: Kognitos Authentication
  slug: kognitos-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Kognitos Domain Security
  slug: kognitos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kognitos Trust Center
  slug: kognitos-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: kognitos-run-an-automation
  slug: kognitos-run-an-automation
  url: https://artifacts.apis.io/kognitos/skills/kognitos-run-an-automation.md
- name: kognitos-schedule-an-automation
  slug: kognitos-schedule-an-automation
  url: https://artifacts.apis.io/kognitos/skills/kognitos-schedule-an-automation.md
- name: kognitos-triage-exceptions
  slug: kognitos-triage-exceptions
  url: https://artifacts.apis.io/kognitos/skills/kognitos-triage-exceptions.md
- name: kognitos-upload-file-input
  slug: kognitos-upload-file-input
  url: https://artifacts.apis.io/kognitos/skills/kognitos-upload-file-input.md
slug: kognitos
tags:
- Company
- AI Agents
- Automation
- Workflow Automation
- Finance Automation
- Accounts Payable
- Neuro-Symbolic AI
- Enterprise
website: https://www.kognitos.com
---
