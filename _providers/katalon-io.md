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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 2
  name: Katalon True Platform MCP Agentic Access
  operation_count: 252
  slug: katalon-io-agentic-access
  summary_line: 252 operations · 115 acting · 2 human-in-the-loop
api_count: 8
apis:
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: 'Legacy v1 REST API for Katalon True Platform (formerly TestOps), served on the shared v1 host https://testops.katalon.io (the legacy file-handle and visual-checkpoint operations are served at /api/v1 '
  name: Katalon True Platform API (v1)
  slug: true-platform-api-v1
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Agent API from Katalon True Platform MCP, for agent.
  name: Katalon True Platform MCP Agent API
  slug: katalon-io-agent-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Download provider attachment content.
  name: Katalon True Platform MCP ALM attachments API
  slug: katalon-io-alm-attachments-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Add comments to external issues.
  name: Katalon True Platform MCP ALM comments API
  slug: katalon-io-alm-comments-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read issues from an existing ALM integration.
  name: Katalon True Platform MCP ALM issues API
  slug: katalon-io-alm-issues-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Manage the environments of an application under test (AUT) and read their TrueTest status.
  name: Katalon True Platform MCP AUT environments API
  slug: katalon-io-aut-environments-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Link applications under test (AUTs) to projects.
  name: Katalon True Platform MCP AUT project links API
  slug: katalon-io-aut-project-links-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Manage applications under test (AUTs) in your account, and list AUT choices for manual runs.
  name: Katalon True Platform MCP AUTs API
  slug: katalon-io-auts-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Build API from Katalon True Platform MCP, for build.
  name: Katalon True Platform MCP Build API
  slug: katalon-io-build-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Register uploaded CI test report files.
  name: Katalon True Platform MCP CI result import API
  slug: katalon-io-ci-result-import-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Manage account custom-field definitions. Set values on test cases with the Test management API.
  name: Katalon True Platform MCP Custom fields API
  slug: katalon-io-custom-fields-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Create and manage datasets used by test cases.
  name: Katalon True Platform MCP Datasets API
  slug: katalon-io-datasets-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Find defects from an ALM integration.
  name: Katalon True Platform MCP Defects API
  slug: katalon-io-defects-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Execution Test Result API from Katalon True Platform MCP, for execution test result.
  name: Katalon True Platform MCP Execution Test Result API
  slug: katalon-io-execution-test-result-api
- baseURL: https://testops.katalon.io/api/v1/external-issue
  baseurl_source: declared
  description: The External Issue Api API from Katalon True Platform MCP, for external issue api.
  name: Katalon True Platform MCP External Issue API
  slug: katalon-io-external-issue-api-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Link and find issues synchronized from ALM.
  name: Katalon True Platform MCP External issues API
  slug: katalon-io-external-issues-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read file handles and allocate upload destinations.
  name: Katalon True Platform MCP File handling API
  slug: katalon-io-file-handling-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Find release and sprint selectors for insights.
  name: Katalon True Platform MCP Iterations API
  slug: katalon-io-iterations-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Job logs and report file export for a test run.
  name: Katalon True Platform MCP Logs and reports API
  slug: katalon-io-logs-and-reports-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read and update data-bound iterations.
  name: Katalon True Platform MCP Manual iterations API
  slug: katalon-io-manual-iterations-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Comments and status changes on manual runs.
  name: Katalon True Platform MCP Manual run activity API
  slug: katalon-io-manual-run-activity-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: The test cases in a manual run and their saved content.
  name: Katalon True Platform MCP Manual run test cases API
  slug: katalon-io-manual-run-test-cases-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Find manual runs, update results, and end runs.
  name: Katalon True Platform MCP Manual runs API
  slug: katalon-io-manual-runs-api
- baseURL: https://testcloud.katalon.com/ees/
  baseurl_source: declared
  description: The Mobile App Resource API from Katalon True Platform MCP, for mobile app resource.
  name: Katalon True Platform MCP Mobile App Resource API
  slug: katalon-io-mobile-app-resource-api
- baseURL: https://testcloud.katalon.com/ees/
  baseurl_source: declared
  description: The Mobile Device Resource API from Katalon True Platform MCP, for mobile device resource.
  name: Katalon True Platform MCP Mobile Device Resource API
  slug: katalon-io-mobile-device-resource-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read organizations and update their names or logo values.
  name: Katalon True Platform MCP Organizations API
  slug: katalon-io-organizations-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Project API from Katalon True Platform MCP, for project.
  name: Katalon True Platform MCP Project API
  slug: katalon-io-project-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Find indexed test data variables and cases.
  name: Katalon True Platform MCP Project variables API
  slug: katalon-io-project-variables-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Find projects and read their identifying information.
  name: Katalon True Platform MCP Projects API
  slug: katalon-io-projects-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Query coverage and failures in a project.
  name: Katalon True Platform MCP Quality insights API
  slug: katalon-io-quality-insights-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Release API from Katalon True Platform MCP, for release.
  name: Katalon True Platform MCP Release API
  slug: katalon-io-release-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Find releases and manage releases created in True Platform.
  name: Katalon True Platform MCP Releases API
  slug: katalon-io-releases-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Discover report metadata.
  name: Katalon True Platform MCP Reports API
  slug: katalon-io-reports-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Discover repositories and publish test-asset changes.
  name: Katalon True Platform MCP Repositories API
  slug: katalon-io-repositories-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read requirements and manage test-case coverage links.
  name: Katalon True Platform MCP Requirements API
  slug: katalon-io-requirements-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Schedule API from Katalon True Platform MCP, for schedule.
  name: Katalon True Platform MCP Schedule API
  slug: katalon-io-schedule-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: List, get and run saved schedules.
  name: Katalon True Platform MCP Schedules API
  slug: katalon-io-schedules-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Search API from Katalon True Platform MCP, for search.
  name: Katalon True Platform MCP Search API
  slug: katalon-io-search-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Create, list, read, and delete the secrets and variables of a project.
  name: Katalon True Platform MCP Secrets and variables API
  slug: katalon-io-secrets-and-variables-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read sprints synchronized from ALM integrations.
  name: Katalon True Platform MCP Sprints API
  slug: katalon-io-sprints-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: List metadata for files in a project.
  name: Katalon True Platform MCP Stored files API
  slug: katalon-io-stored-files-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Manage project options for system fields.
  name: Katalon True Platform MCP System field options API
  slug: katalon-io-system-field-options-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Assign tags to project assets and manage tag names.
  name: Katalon True Platform MCP Tags API
  slug: katalon-io-tags-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read and cancel tasks created by the current user.
  name: Katalon True Platform MCP Tasks API
  slug: katalon-io-tasks-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Test Case API from Katalon True Platform MCP, for test case.
  name: Katalon True Platform MCP Test Case API
  slug: katalon-io-test-case-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Find and read test cases.
  name: Katalon True Platform MCP Test cases API
  slug: katalon-io-test-cases-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read the latest test plan from an ALM integration.
  name: Katalon True Platform MCP Test plans API
  slug: katalon-io-test-plans-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Test Project API from Katalon True Platform MCP, for test project.
  name: Katalon True Platform MCP Test Project API
  slug: katalon-io-test-project-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Results of the test cases in a test run.
  name: Katalon True Platform MCP Test results API
  slug: katalon-io-test-results-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Test Run API from Katalon True Platform MCP, for test run.
  name: Katalon True Platform MCP Test Run API
  slug: katalon-io-test-run-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Start, follow, list, cancel and rerun test runs.
  name: Katalon True Platform MCP Test runs API
  slug: katalon-io-test-runs-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Analyze flakiness and stability.
  name: Katalon True Platform MCP Test stability API
  slug: katalon-io-test-stability-api
- baseURL: https://testops.katalon.io
  baseurl_source: declared
  description: The Test Suite API from Katalon True Platform MCP, for test suite.
  name: Katalon True Platform MCP Test Suite API
  slug: katalon-io-test-suite-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: List test suite collections and their entries.
  name: Katalon True Platform MCP Test suite collections API
  slug: katalon-io-test-suite-collections-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Find suites and their membership.
  name: Katalon True Platform MCP Test suites API
  slug: katalon-io-test-suites-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: List, get, update, and delete self-hosted agents.
  name: Katalon True Platform MCP TestCloud agents API
  slug: katalon-io-testcloud-agents-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Upload, list, and download mobile app inputs.
  name: Katalon True Platform MCP TestCloud apps API
  slug: katalon-io-testcloud-apps-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: The shared TestCloud environment catalog.
  name: Katalon True Platform MCP TestCloud environments API
  slug: katalon-io-testcloud-environments-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: List TestCloud executions for an organization.
  name: Katalon True Platform MCP TestCloud executions API
  slug: katalon-io-testcloud-executions-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read available TestCloud execution features.
  name: Katalon True Platform MCP TestCloud features API
  slug: katalon-io-testcloud-features-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Create a desktop live-session record.
  name: Katalon True Platform MCP TestCloud live sessions API
  slug: katalon-io-testcloud-live-sessions-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: List and get TestCloud session outputs and their download links.
  name: Katalon True Platform MCP TestCloud session outputs (v1 path) API
  slug: katalon-io-testcloud-session-outputs-v1-path-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: List, get, and delete private-network tunnels.
  name: Katalon True Platform MCP TestCloud tunnels API
  slug: katalon-io-testcloud-tunnels-api
- baseURL: https://{tenant}.katalon.io
  baseurl_source: declared
  description: Read checkpoint details and update checkpoint review status.
  name: Katalon True Platform MCP Visual checkpoints API
  slug: katalon-io-visual-checkpoints-api
artifact_total: 91
common:
- group: agent
  href: https://artifacts.apis.io/katalon-io/agentic-access/katalon-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/katalon-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/katalon-io/rate-limits/katalon-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/katalon-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/katalon-io/plans/katalon-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/katalon-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/katalon-io/rules/katalon-io-rules.yml
  title: ''
  type: Spectral
  url: rules/katalon-io-rules.yml
- group: design
  href: https://artifacts.apis.io/katalon-io/json-ld/katalon-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/katalon-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/katalon-io/vocabulary/katalon-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/katalon-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/katalon-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/katalon-io/data-model/katalon-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/katalon-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/katalon-io/cli/katalon-io-cli.yml
  title: ''
  type: CLI
  url: cli/katalon-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/katalon-io/changelog/katalon-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/katalon-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/katalon-io/conventions/katalon-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/katalon-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/katalon-io/conventions/katalon-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/katalon-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.katalon.com/
- group: operate
  href: https://artifacts.apis.io/katalon-io/lifecycle/katalon-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/katalon-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/katalon-io/lifecycle/katalon-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/katalon-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/katalon-io/errors/katalon-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/katalon-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/katalon-io/conformance/katalon-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/katalon-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/katalon-io/overlays/katalon-io-true-platform-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/katalon-io-true-platform-api-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/katalon-io/llms/katalon-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/katalon-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/katalon-io/llms/katalon-io-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/katalon-io-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/katalon-io/a2a/katalon-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/katalon-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/katalon-io/mcp/katalon-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/katalon-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/katalon-io/mcp/katalon-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/katalon-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/katalon-io/well-known/katalon-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/katalon-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/katalon-io/hosts/katalon-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/katalon-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/katalon-io/integrations/katalon-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/katalon-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/katalon-io/vendors/katalon-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/katalon-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/katalon-io/packages/katalon-io-packages.yml
  title: ''
  type: SDKs
  url: packages/katalon-io-packages.yml
- group: build
  href: https://artifacts.apis.io/katalon-io/packages/katalon-io-packages.yml
  title: ''
  type: Packages
  url: packages/katalon-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.katalon.com/
- group: auth
  title: ''
  type: Security
  url: https://katalon.com/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.katalon.com/recipes
- group: docs
  title: ''
  type: APIReference
  url: https://developers.katalon.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.katalon.com/docs/v2-admin-assets-quick-start
- group: auth
  href: https://artifacts.apis.io/katalon-io/authentication/katalon-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/katalon-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/katalon-io/security/katalon-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/katalon-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/katalon-io/security/katalon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/katalon-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://katalon.com/katalon-mcp
- group: docs
  title: ''
  type: Documentation
  url: https://docs.katalon.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://katalon.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://katalon.com/resources-center/blog
- group: start
  title: ''
  type: SignUp
  url: https://katalon.com/get-started
- group: start
  title: ''
  type: Login
  url: https://katalon.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://support.katalon.com/
- group: operate
  title: ''
  type: Forum
  url: https://forum.katalon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/katalon-studio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://katalon.com/terms#terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://katalon.com/terms#privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.katalon.com/katalon-platform/release-notes/katalon-testops-release-notes
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.katalon.com/
created: '2026-12-25'
description: Katalon True Platform MCP (marketed as Katalon MCP) is the remote Model Context Protocol server for Katalon's True Platform, the AI testing platform made up of TestOps, Katalon Studio, TestCloud and TrueTest. It connects AI agents and IDEs such as Claude, Cursor, VS Code and GitHub Copilot to Katalon so developers can design tests, run them with AI, upload reports and assess release readiness from inside their editor. The server is published in the MCP registry as io.github.katalon-studio/testops-mcp with a streamable-HTTP remote at https://platform.katalon.io/mcp.
image: https://katalon.com/images/og/katalon-true-og.jpg
json_schemas:
- name: BasicBaselineCollectionGroup
  property_count: 6
  slug: katalon-io-basic-baseline-collection-group
- name: CheckpointPixel
  property_count: 7
  slug: katalon-io-checkpoint-pixel
- name: ContentReference
  property_count: 5
  slug: katalon-io-content-reference
- name: FileUploadMetadata
  property_count: 3
  slug: katalon-io-file-upload-metadata
- name: Iteration
  property_count: 23
  slug: katalon-io-iteration
- name: MobileApp
  property_count: 17
  slug: katalon-io-mobile-app
- name: RenameBaselineCollectionGroup
  property_count: 1
  slug: katalon-io-rename-baseline-collection-group
- name: TestCaseResultDTO
  property_count: 20
  slug: katalon-io-test-case-result-dto
- name: TestFlakiness
  property_count: 37
  slug: katalon-io-test-flakiness
- name: TMCaseVersion
  property_count: 32
  slug: katalon-io-tmcase-version
- name: UploadBatchFile
  property_count: 6
  slug: katalon-io-upload-batch-file
- name: UploadBatchResource
  property_count: 3
  slug: katalon-io-upload-batch-resource
jsonld:
- class_count: 120
  name: Katalon Io Context
  property_count: 441
  slug: katalon-io-context
layout: provider
mcp_servers:
- description: Katalon's official hosted remote MCP server for Katalon True Platform (TestOps, TestCloud, TrueTest). Published in the MCP registry as io.github.katalon-studio/testops-mcp v1.0.0 (streamable-http remo
  name: Katalon True Platform MCP
  slug: katalon-true-platform-mcp
modified: '2026-12-25'
name: Katalon True Platform MCP
nav: Providers
network: true
overview: 'Katalon True Platform MCP publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Katalon True Platform API (v1), Agent API, ALM attachments API, and 61 more. Tagged areas include Company, MCP, Software Testing, Test Automation, and Quality Assurance.


  The Katalon True Platform MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Katalon True Platform MCP''s developer surface includes CLI, changelog, API reference, getting-started guide, authentication, documentation, pricing, and 43 more developer resources.'
plans:
- name: Katalon True Platform MCP Plans Pricing
  plan_count: 3
  slug: katalon-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Katalon True Platform MCP Rate Limits
  slug: katalon-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Katalon True Platform MCP API Rules
  rule_count: 53
  severity_counts:
    error: 31
    hint: 0
    info: 5
    warn: 17
  slug: katalon-io-rules
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 69.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.51
  coverage:
    artifact_dirs: 30
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 73.8
    discoverability: 80.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 64
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Katalon True Platform MCP Authentication
  slug: katalon-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Katalon True Platform MCP Domain Security
  slug: katalon-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Katalon True Platform MCP Trust Center
  slug: katalon-io-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, GDPR
skill_count: 6
skills:
- name: katalon-io-find-and-read-test-cases
  slug: katalon-io-find-and-read-test-cases
  url: https://artifacts.apis.io/katalon-io/skills/katalon-io-find-and-read-test-cases.md
- name: katalon-io-release-quality-insights
  slug: katalon-io-release-quality-insights
  url: https://artifacts.apis.io/katalon-io/skills/katalon-io-release-quality-insights.md
- name: katalon-io-requirement-traceability
  slug: katalon-io-requirement-traceability
  url: https://artifacts.apis.io/katalon-io/skills/katalon-io-requirement-traceability.md
- name: katalon-io-run-and-inspect-test-run
  slug: katalon-io-run-and-inspect-test-run
  url: https://artifacts.apis.io/katalon-io/skills/katalon-io-run-and-inspect-test-run.md
- name: katalon-io-testcloud-mobile-app
  slug: katalon-io-testcloud-mobile-app
  url: https://artifacts.apis.io/katalon-io/skills/katalon-io-testcloud-mobile-app.md
- name: katalon-io-upload-ci-test-report
  slug: katalon-io-upload-ci-test-report
  url: https://artifacts.apis.io/katalon-io/skills/katalon-io-upload-ci-test-report.md
slug: katalon-io
tags:
- Company
- MCP
- Software Testing
- Test Automation
- Quality Assurance
- AI Agents
- Test Management
website: https://katalon.com/katalon-mcp
---
