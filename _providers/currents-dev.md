---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 2
  name: Currents Agentic Access
  operation_count: 70
  slug: currents-dev-agentic-access
  summary_line: 70 operations · 23 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: 'Manage test actions (rules) that automatically modify test behavior. Actions allow you to: - **Skip** tests that match certain conditions - **Quarantine** flaky tests so their failures don''t fail the '
  name: Currents Actions API
  slug: currents-dev-actions-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Animation API from Currents — 1 operation(s) for animation.
  name: Currents Animation API
  slug: currents-dev-animation-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Animations API from Currents — 1 operation(s) for animations.
  name: Currents Animations API
  slug: currents-dev-animations-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Attachments API from Currents — 2 operation(s) for attachments.
  name: Currents Attachments API
  slug: currents-dev-attachments-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: Retrieve structured test failure context for AI debugging. The Context endpoint provides test failure data in JSON or Markdown format, suitable for feeding into AI tools and MCP integrations. It suppo
  name: Currents Context API
  slug: currents-dev-context-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Currents Trace API API from Currents — 1 operation(s) for currents trace api.
  name: Currents Currents Trace API
  slug: currents-dev-currents-trace-api-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Digest API from Currents — 1 operation(s) for digest.
  name: Currents Digest API
  slug: currents-dev-digest-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Download API from Currents — 1 operation(s) for download.
  name: Currents Download API
  slug: currents-dev-download-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: 'Query and filter errors from the Error Explorer. Returns aggregated error metrics for a project within a date range, with optional filters for error target, message, category, action, tags, branches, '
  name: Currents Errors Explorer API
  slug: currents-dev-errors-explorer-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Filmstrip API from Currents — 1 operation(s) for filmstrip.
  name: Currents Filmstrip API
  slug: currents-dev-filmstrip-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Frames API from Currents — 3 operation(s) for frames.
  name: Currents Frames API
  slug: currents-dev-frames-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: Query spec file execution instances. An instance represents a single spec file execution within a run. It contains detailed information about test results, duration, and machine that executed the spec
  name: Currents Instances API
  slug: currents-dev-instances-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: Manage third-party integrations such as Jira.
  name: Currents Integrations API
  slug: currents-dev-integrations-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: The organizations the authenticated user belongs to. Answers for the person an OAuth access token or personal access token was issued to, not for the organization. Organization API keys identify no us
  name: Currents Organizations API
  slug: currents-dev-organizations-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: Manage and query projects in your organization. Projects are the top-level containers for test runs, specs, and test results. Each project has a unique project ID and can be configured with various se
  name: Currents Projects API
  slug: currents-dev-projects-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Requests API from Currents — 4 operation(s) for requests.
  name: Currents Requests API
  slug: currents-dev-requests-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: 'Query and manage test runs. A run represents a single execution of your test suite. Runs contain spec files which are executed across multiple instances. You can query run details, cancel runs, reset '
  name: Currents Runs API
  slug: currents-dev-runs-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: 'Browser sessions an agent recorded: a title, how it ended, the git commit and pull request, and attachments such as a trace, screenshots and a video. A session is not a run. It does not appear in run '
  name: Currents Sessions API
  slug: currents-dev-sessions-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: Generate test signatures. Test signatures are unique identifiers for tests based on project, spec file path, and test title. They are used to track tests across multiple runs.
  name: Currents Signature API
  slug: currents-dev-signature-api
- baseURL: https://t.crts.sh
  baseurl_source: declared
  description: The Snapshots API from Currents — 3 operation(s) for snapshots.
  name: Currents Snapshots API
  slug: currents-dev-snapshots-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: Query spec file metrics and statistics. Get aggregated metrics for spec files within a project, including execution counts, failure rates, flakiness rates, and duration statistics.
  name: Currents Spec Files API
  slug: currents-dev-spec-files-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: Query historical test execution results. Test results provide detailed information about individual test executions across multiple runs. You can filter by date range, branch, tags, git author, and ou
  name: Currents Test Results API
  slug: currents-dev-test-results-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: The Tests API from Currents — 1 operation(s) for tests.
  name: Currents Tests API
  slug: currents-dev-tests-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: Explore and analyze test metrics. The Tests Explorer provides aggregated metrics for tests within a project, including execution counts, failure rates, flakiness rates, and duration statistics. Outcom
  name: Currents Tests Explorer API
  slug: currents-dev-tests-explorer-api
- baseURL: https://api.currents.dev/v1
  baseurl_source: declared
  description: 'Manage HTTP webhooks for projects. Webhooks allow you to receive HTTP POST notifications when certain events occur in your test runs: - **RUN_FINISH**: Run completed (passed or failed) - **RUN_START**'
  name: Currents Webhooks API
  slug: currents-dev-webhooks-api
artifact_total: 66
asyncapis:
- description: ''
  name: Currents Dev Webhooks
  slug: currents-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/currents-dev/capabilities/currents-dev-capability-edges.yml
  title: Currents Business Capability Map
  type: CapabilityMap
  url: capabilities/currents-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/currents-dev/agentic-access/currents-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/currents-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/currents-dev/rate-limits/currents-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/currents-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/currents-dev/plans/currents-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/currents-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/currents-dev/rules/currents-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/currents-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/currents-dev/json-ld/currents-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/currents-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/currents-dev/vocabulary/currents-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/currents-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/currents-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/currents-dev/asyncapi/currents-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/currents-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/currents-dev/data-model/currents-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/currents-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/currents-dev/cli/currents-dev-cli.yml
  title: ''
  type: CLI
  url: cli/currents-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/currents-dev/changelog/currents-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/currents-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/currents-dev/conventions/currents-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/currents-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://currents.dev/security
- group: operate
  href: https://artifacts.apis.io/currents-dev/lifecycle/currents-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/currents-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/currents-dev/lifecycle/currents-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/currents-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/currents-dev/errors/currents-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/currents-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/currents-dev/conformance/currents-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/currents-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/currents-dev/overlays/currents-dev-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/currents-dev-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/currents-dev/llms/currents-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/currents-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/currents-dev/mcp/currents-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/currents-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/currents-dev/mcp/currents-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/currents-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/currents-dev/well-known/currents-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/currents-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/currents-dev/well-known/currents-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/currents-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/currents-dev/hosts/currents-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/currents-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/currents-dev/integrations/currents-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/currents-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/currents-dev/vendors/currents-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/currents-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/currents-dev/packages/currents-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/currents-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/currents-dev/packages/currents-dev-packages.yml
  title: ''
  type: Packages
  url: packages/currents-dev-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.currents.dev\
- group: auth
  href: https://artifacts.apis.io/currents-dev/authentication/currents-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/currents-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/currents-dev/scopes/currents-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/currents-dev-scopes.yml
- group: auth
  href: https://artifacts.apis.io/currents-dev/security/currents-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/currents-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/currents-dev/security/currents-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/currents-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/currents-dev/security/currents-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/currents-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://currents.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.currents.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.currents.dev/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.currents.dev/getting-started/your-first-playwright-run
- group: operate
  title: ''
  type: Support
  url: https://docs.currents.dev/resources/support
- group: company
  title: ''
  type: Blog
  url: https://currents.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://currents.dev/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/currents-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://currents.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.currents.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://currents.dev/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://currents.dev/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://currents.dev/security
- group: operate
  title: ''
  type: StatusPage
  url: https://currents.instatus.com/
- group: agent
  title: ''
  type: LlmsTxt
  url: https://docs.currents.dev/llms.txt
- group: operate
  title: ''
  type: Contact
  url: https://currents.dev/contact
- group: other
  title: ''
  type: X
  url: https://x.com/currents_dev
- group: commercial
  href: https://artifacts.apis.io/currents-dev/terms/currents-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/currents-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/currents-dev/privacy/currents-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/currents-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/currents-dev/compliance/currents-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/currents-dev-compliance.yml
- group: other
  href: https://artifacts.apis.io/currents-dev/eligibility/currents-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/currents-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/currents-dev/ai-preferences/currents-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/currents-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/currents-dev/data-license/currents-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/currents-dev-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/currents-dev/playwright-best-practices-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/currents-dev/currents-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/currents-dev/currents-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://currents.dev/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Currents (Currents Software Inc., currents.dev) is a Playwright-focused test reporter, cloud dashboard and test orchestrator that helps teams scale Playwright tests in CI and optimize complex test suites for health, reliability and performance. It also supports Cypress and other frameworks, and offers a REST API, the @currents/cmd command line tool, a trace API, an MCP server for AI agents, and integrations with GitHub, GitLab, Bitbucket, Jira, Linear, Slack and Microsoft Teams.
image: https://currents.dev/img/og-card-v3.jpg
json_schemas:
- name: ActionDeleteResponse
  property_count: 2
  slug: currents-dev-action-delete-response
- name: ActionsListResponse
  property_count: 2
  slug: currents-dev-actions-list-response
- name: AffectedTestExecutionsResponse
  property_count: 2
  slug: currents-dev-affected-test-executions-response
- name: AffectedTestsListResponse
  property_count: 2
  slug: currents-dev-affected-tests-list-response
- name: ContextResponse
  property_count: 2
  slug: currents-dev-context-response
- name: CreateActionRequest
  property_count: 5
  slug: currents-dev-create-action-request
- name: CreateJiraIssueFromRunTestRequest
  property_count: 6
  slug: currents-dev-create-jira-issue-from-run-test-request
- name: CreateRunContextLinksResponse
  property_count: 2
  slug: currents-dev-create-run-context-links-response
- name: CreateSessionRequest
  property_count: 10
  slug: currents-dev-create-session-request
- name: CreateWebhookRequest
  property_count: 4
  slug: currents-dev-create-webhook-request
- name: ErrorsExplorerResponse
  property_count: 2
  slug: currents-dev-errors-explorer-response
- name: InstanceResponse
  property_count: 2
  slug: currents-dev-instance-response
- name: LinkJiraIssueFromRunTestRequest
  property_count: 7
  slug: currents-dev-link-jira-issue-from-run-test-request
- name: MetricsSummary
  property_count: 5
  slug: currents-dev-metrics-summary
- name: MyOrganizationsResponse
  property_count: 2
  slug: currents-dev-my-organizations-response
- name: ProjectInsightsResponse
  property_count: 2
  slug: currents-dev-project-insights-response
- name: SessionListItem
  property_count: 12
  slug: currents-dev-session-list-item
- name: SpecFilesResponse
  property_count: 2
  slug: currents-dev-spec-files-response
- name: TestResultsResponse
  property_count: 3
  slug: currents-dev-test-results-response
- name: TestSignatureRequest
  property_count: 3
  slug: currents-dev-test-signature-request
- name: TestSignatureResponse
  property_count: 2
  slug: currents-dev-test-signature-response
- name: TestsExplorerResponse
  property_count: 2
  slug: currents-dev-tests-explorer-response
- name: UpdateActionRequest
  property_count: 5
  slug: currents-dev-update-action-request
- name: UpdateWebhookRequest
  property_count: 4
  slug: currents-dev-update-webhook-request
- name: WebhookDeleteResponse
  property_count: 2
  slug: currents-dev-webhook-delete-response
- name: WebhookListResponse
  property_count: 2
  slug: currents-dev-webhook-list-response
- name: WebhookResponse
  property_count: 2
  slug: currents-dev-webhook-response
jsonld:
- class_count: 107
  name: Currents Dev Context
  property_count: 216
  slug: currents-dev-context
layout: provider
mcp_servers:
- description: Official Currents MCP server giving AI agents Currents CI test results (runs, failures, traces, analytics), actions, webhooks, Jira issues, sessions and share links. Hosted at https://mcp.currents.dev
  name: Currents MCP Server
  slug: currents-mcp-server
modified: '2026-11-04'
name: Currents
nav: Providers
network: true
overview: 'Currents publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Actions API, Animation API, Animations API, and 22 more. Tagged areas include Company, Testing, Playwright, Test Automation, and CI/CD.


  The Currents catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Currents'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 55 more developer resources.'
plans:
- name: Currents Plans Pricing
  plan_count: 3
  slug: currents-dev-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Currents Rate Limits
  slug: currents-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Currents API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 12
  slug: currents-dev-rules
scopes:
- name: Currents Scopes
  scope_count: 11
  slug: currents-dev-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.32
  coverage:
    artifact_dirs: 40
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 76.6
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 74.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Currents Authentication
  slug: currents-dev-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Currents Domain Security
  slug: currents-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Currents Vulnerability Disclosure
  slug: currents-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Currents Trust Center
  slug: currents-dev-trust-center
  summary_line: SOC 2, GDPR, CSA STAR
skill_count: 2
skills:
- name: collect-evidence
  slug: collect-evidence
- name: fix-failing-tests
  slug: fix-failing-tests
slug: currents-dev
tags:
- Company
- Testing
- Playwright
- Test Automation
- CI/CD
- Test Orchestration
- Developer Tools
- MCP
website: https://currents.dev/
---
