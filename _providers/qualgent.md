---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 42.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: QualGent Agentic Access
  operation_count: 33
  slug: qualgent-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: App upload operations for mobile applications (APK/IPA). Supports both single and chunked uploads.
  name: QualGent Apps API
  slug: qualgent-apps-api
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: Read your organization's bug reports, including the bugs QualGent has verified. Query them by app build.
  name: QualGent Bug Reports API
  slug: qualgent-bug-reports-api
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: Bug tracker for QualGent-MCP. List, file, attach to, and status-update bugs in your organization. Bugs filed via this surface carry `source = 'mcp'`.
  name: QualGent Bugs API
  slug: qualgent-bugs-api
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: Category management. List and organize test cases by category.
  name: QualGent Categories API
  slug: qualgent-categories-api
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: Credential management. List credentials stored in your organization.
  name: QualGent Credentials API
  slug: qualgent-credentials-api
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: Test run status and monitoring. Track execution progress and results.
  name: QualGent Jobs API
  slug: qualgent-jobs-api
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: Request runs for test cases against a build and follow their progress. Uses the same flow as the Run button in the QualGent dashboard.
  name: QualGent Missions API
  slug: qualgent-missions-api
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: System health and status endpoints.
  name: QualGent System API
  slug: qualgent-system-api
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: Test case management and execution. Queue and manage automated test runs.
  name: QualGent Test Cases API
  slug: qualgent-test-cases-api
- baseURL: https://api.qualgent.ai
  baseurl_source: declared
  description: The test-runs API from QualGent, for test-runs.
  name: QualGent Test Runs API
  slug: qualgent-test-runs-api
artifact_total: 29
common:
- group: build
  href: https://artifacts.apis.io/qualgent/mcp/qualgent-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/qualgent-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/qualgent/mcp/qualgent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qualgent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qualgent/agentic-access/qualgent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qualgent-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/qualgent/rate-limits/qualgent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qualgent-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/qualgent/rules/qualgent-rules.yml
  title: ''
  type: Spectral
  url: rules/qualgent-rules.yml
- group: design
  href: https://artifacts.apis.io/qualgent/json-ld/qualgent-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qualgent-context.jsonld
- group: design
  href: https://artifacts.apis.io/qualgent/vocabulary/qualgent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qualgent-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qualgent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qualgent/data-model/qualgent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qualgent-data-model.yml
- group: build
  href: https://artifacts.apis.io/qualgent/cli/qualgent-cli.yml
  title: ''
  type: CLI
  url: cli/qualgent-cli.yml
- group: operate
  href: https://artifacts.apis.io/qualgent/changelog/qualgent-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qualgent-changelog.yml
- group: design
  href: https://artifacts.apis.io/qualgent/conventions/qualgent-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/qualgent-conventions.yml
- group: design
  href: https://artifacts.apis.io/qualgent/conventions/qualgent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qualgent-conventions.yml
- group: auth
  href: https://artifacts.apis.io/qualgent/security/qualgent-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qualgent-trust-center.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://api.qualgent.ai/
- group: design
  href: https://artifacts.apis.io/qualgent/lifecycle/qualgent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qualgent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qualgent/errors/qualgent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qualgent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qualgent/conformance/qualgent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qualgent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qualgent/llms/qualgent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qualgent-llms.txt
- group: other
  href: https://artifacts.apis.io/qualgent/hosts/qualgent-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qualgent-hosts.yml
- group: build
  href: https://artifacts.apis.io/qualgent/integrations/qualgent-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/qualgent-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/qualgent/vendors/qualgent-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qualgent-vendors.yml
- group: build
  href: https://artifacts.apis.io/qualgent/packages/qualgent-packages.yml
  title: ''
  type: SDKs
  url: packages/qualgent-packages.yml
- group: build
  href: https://artifacts.apis.io/qualgent/packages/qualgent-packages.yml
  title: ''
  type: Packages
  url: packages/qualgent-packages.yml
- group: auth
  href: https://artifacts.apis.io/qualgent/authentication/qualgent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qualgent-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.qualgent.ai
- group: auth
  href: https://artifacts.apis.io/qualgent/security/qualgent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualgent-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.qualgent.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.qualgent.ai/redoc
- group: docs
  title: ''
  type: Documentation
  url: https://www.qualgent.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://www.qualgent.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.qualgent.ai/auth/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.qualgent.ai/auth/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qualgent.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qualgent.ai/terms-of-services
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QualGent
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qualgent
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Qual_Gent
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.qualgent.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@qualgent.ai
created: '2026-12-23'
description: 'QualGent, Inc. (Y Combinator) builds an autonomous, computer-vision-driven QA agent for iOS and Android teams: it generates and runs mobile UI tests on real devices without DOM or Appium locators, self-heals as the UI changes, and files verified bugs. Developers drive it through the QualGent REST API (upload builds, manage test cases, request runs via missions, read bug reports), the DevLoop MCP server for coding agents such as Claude Code and Cursor, and the qg CLI for building and signing mobile apps.'
image: https://qualgent.ai/website-template-OG.webp
json_schemas:
- name: CreateBugBody
  property_count: 8
  slug: qualgent-create-bug-body
- name: CreateTestCaseRequest
  property_count: 10
  slug: qualgent-create-test-case-request
- name: MissionSubmitRequest
  property_count: 5
  slug: qualgent-mission-submit-request
- name: TestRunDetailResponse
  property_count: 16
  slug: qualgent-test-run-detail-response
- name: TestRunStatusItem
  property_count: 9
  slug: qualgent-test-run-status-item
- name: UpdateTestCaseRequest
  property_count: 9
  slug: qualgent-update-test-case-request
jsonld:
- class_count: 44
  name: Qualgent Context
  property_count: 94
  slug: qualgent-context
layout: provider
mcp_servers:
- description: 'QualGent''s DevLoop MCP server gives coding agents (Claude Code, Cursor, Copilot Workspace and other MCP agents) access to real devices: upload builds, run tests, read traces, file bugs and replay rout'
  name: QualGent DevLoop MCP
  slug: qualgent-devloop-mcp
modified: '2026-12-23'
name: QualGent
nav: Providers
network: true
overview: 'QualGent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Apps API, Bug Reports API, Bugs API, and 7 more. Tagged areas include Company, Mobile Testing, Test Automation, Quality Assurance, and Artificial Intelligence.


  The QualGent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QualGent''s developer surface includes CLI, changelog, authentication, documentation, API reference, engineering blog, signup flow, and 33 more developer resources.'
plans:
- name: QualGent Plans Pricing
  plan_count: 0
  slug: qualgent-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: QualGent Rate Limits
  slug: qualgent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: QualGent API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 11
  slug: qualgent-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.5
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 52.9
    discoverability: 71.7
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QualGent Authentication
  slug: qualgent-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: QualGent Domain Security
  slug: qualgent-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: QualGent Trust Center
  slug: qualgent-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: qualgent-file-bug-with-run
  slug: qualgent-file-bug-with-run
  url: https://artifacts.apis.io/qualgent/skills/qualgent-file-bug-with-run.md
- name: qualgent-run-test-case
  slug: qualgent-run-test-case
  url: https://artifacts.apis.io/qualgent/skills/qualgent-run-test-case.md
- name: qualgent-submit-mission-workflow
  slug: qualgent-submit-mission-workflow
  url: https://artifacts.apis.io/qualgent/skills/qualgent-submit-mission-workflow.md
- name: qualgent-upload-and-list-apps
  slug: qualgent-upload-and-list-apps
  url: https://artifacts.apis.io/qualgent/skills/qualgent-upload-and-list-apps.md
slug: qualgent
tags:
- Company
- Mobile Testing
- Test Automation
- Quality Assurance
- Artificial Intelligence
- Computer Vision
- iOS
- Android
- Developer Tools
- MCP
website: https://www.qualgent.ai
---
