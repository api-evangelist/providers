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
  - scopes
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
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: PromptLoop Agentic Access
  operation_count: 31
  slug: promptloop-agentic-access
  summary_line: 31 operations · 17 acting
api_count: 3
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, OAuth 2.1 with PKCE and Dynamic Client Registration) that lets MCP clients such as Claude, ChatGPT, Cursor and Codex run research tasks, launch b
  name: PromptLoop MCP Server
  slug: promptloop-mcp
- baseURL: https://api.promptloop.com
  baseurl_source: declared
  description: Run and manage asynchronous JSONL workloads.
  name: PromptLoop Batches API
  slug: promptloop-batches-api
- baseURL: https://api.promptloop.com
  baseurl_source: declared
  description: Search for companies and create downloadable dataset exports.
  name: PromptLoop Company Lists API
  slug: promptloop-company-lists-api
- baseURL: https://api.promptloop.com
  baseurl_source: declared
  description: Create, inspect, test, and run research tasks.
  name: PromptLoop Tasks API
  slug: promptloop-tasks-api
- baseURL: https://api.promptloop.com
  baseurl_source: declared
  description: Inspect team usage and plan limits.
  name: PromptLoop Team API
  slug: promptloop-team-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/promptloop/agentic-access/promptloop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/promptloop-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/promptloop/rate-limits/promptloop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/promptloop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/promptloop/plans/promptloop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptloop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/promptloop/rules/promptloop-rules.yml
  title: ''
  type: Spectral
  url: rules/promptloop-rules.yml
- group: design
  href: https://artifacts.apis.io/promptloop/json-ld/promptloop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/promptloop-context.jsonld
- group: design
  href: https://artifacts.apis.io/promptloop/vocabulary/promptloop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promptloop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/promptloop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/promptloop/data-model/promptloop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/promptloop-data-model.yml
- group: build
  href: https://artifacts.apis.io/promptloop/cli/promptloop-cli.yml
  title: ''
  type: CLI
  url: cli/promptloop-cli.yml
- group: operate
  href: https://artifacts.apis.io/promptloop/changelog/promptloop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/promptloop-changelog.yml
- group: design
  href: https://artifacts.apis.io/promptloop/conventions/promptloop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/promptloop-conventions.yml
- group: auth
  href: https://artifacts.apis.io/promptloop/security/promptloop-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/promptloop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/promptloop/authentication/promptloop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptloop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/promptloop/scopes/promptloop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/promptloop-scopes.yml
- group: design
  href: https://artifacts.apis.io/promptloop/lifecycle/promptloop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/promptloop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/promptloop/errors/promptloop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/promptloop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/promptloop/conformance/promptloop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptloop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promptloop/llms/promptloop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptloop-llms.txt
- group: other
  href: https://artifacts.apis.io/promptloop/a2a/promptloop-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/promptloop-a2a.yml
- group: build
  href: https://artifacts.apis.io/promptloop/mcp/promptloop-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/promptloop-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/promptloop/mcp/promptloop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promptloop-mcp.yml
- group: auth
  href: https://artifacts.apis.io/promptloop/well-known/promptloop-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/promptloop-www-security.txt
- group: auth
  href: https://artifacts.apis.io/promptloop/well-known/promptloop-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/promptloop-security.txt
- group: agent
  href: https://artifacts.apis.io/promptloop/well-known/promptloop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptloop-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptloop/hosts/promptloop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/promptloop-hosts.yml
- group: build
  href: https://artifacts.apis.io/promptloop/integrations/promptloop-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/promptloop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/promptloop/vendors/promptloop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/promptloop-vendors.yml
- group: build
  href: https://artifacts.apis.io/promptloop/packages/promptloop-packages.yml
  title: ''
  type: SDKs
  url: packages/promptloop-packages.yml
- group: build
  href: https://artifacts.apis.io/promptloop/packages/promptloop-packages.yml
  title: ''
  type: Packages
  url: packages/promptloop-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.promptloop.com/playground
- group: auth
  href: https://artifacts.apis.io/promptloop/security/promptloop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/promptloop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/promptloop/security/promptloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptloop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promptloop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.promptloop.com/get-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.promptloop.com/v0.1/tasks/get-all-tasks
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.promptloop.com/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.promptloop.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.promptloop.com/docs/Changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptloop.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promptloop.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promptloop.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.promptloop.com/help
- group: start
  title: ''
  type: Login
  url: https://www.promptloop.com/welcome
- group: start
  title: ''
  type: SignUp
  url: https://www.promptloop.com/account/custom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/promptloop
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC41YCDDC2OcKgn3RJz_eDlA
created: '2026-12-23'
description: 'PromptLoop (operated by Kiter Inc., Y Combinator-backed) is an AI research and go-to-market data platform: teams upload or generate company datasets, then run PromptLoop-managed or custom AI tasks that browse websites to extract structured data, qualify prospects, find work emails and enrich CRM records in HubSpot and Salesforce. Developers reach it through a REST API at api.promptloop.com authenticated with an x-api-key header, a first-party npm CLI, and a remote OAuth-protected MCP server at promptloop.com/mcp.'
image: https://www.promptloop.com/favicon.ico
json_schemas:
- name: BatchLaunchEndpointDataDto
  property_count: 5
  slug: promptloop-batch-launch-endpoint-data-dto
- name: BatchValidateJobDataDto
  property_count: 2
  slug: promptloop-batch-validate-job-data-dto
- name: CompanyListExportRequestDto
  property_count: 7
  slug: promptloop-company-list-export-request-dto
- name: DynamicTaskRequestDto
  property_count: 3
  slug: promptloop-dynamic-task-request-dto
- name: GetBatchesResponseDto
  property_count: 5
  slug: promptloop-get-batches-response-dto
- name: GetResultResponseDto
  property_count: 5
  slug: promptloop-get-result-response-dto
- name: GetResultResponseDtoV01
  property_count: 6
  slug: promptloop-get-result-response-dto-v01
- name: TaskLaunchBodyDto
  property_count: 3
  slug: promptloop-task-launch-body-dto
- name: TasksResponseDto
  property_count: 5
  slug: promptloop-tasks-response-dto
- name: ValidateBatchDataResponseDto
  property_count: 4
  slug: promptloop-validate-batch-data-response-dto
jsonld:
- class_count: 61
  name: Promptloop Context
  property_count: 97
  slug: promptloop-context
layout: provider
mcp_servers:
- description: 'PromptLoop ships a remote Model Context Protocol server so any MCP-capable AI client can run research tasks, launch batches, search for companies, find work emails and check usage, authenticated with '
  name: PromptLoop MCP server
  slug: promptloop-mcp-server
modified: '2026-12-23'
name: PromptLoop
nav: Providers
network: true
overview: 'PromptLoop publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Batches API, Company Lists API, Tasks API, and 2 more. Tagged areas include Company, Artificial Intelligence, Data Enrichment, Sales Intelligence, and Web Scraping.


  The PromptLoop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PromptLoop''s developer surface includes CLI, changelog, authentication, sandbox, documentation, API reference, getting-started guide, and 39 more developer resources.'
plans:
- name: PromptLoop Plans Pricing
  plan_count: 3
  slug: promptloop-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 9
  name: PromptLoop Rate Limits
  slug: promptloop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PromptLoop API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: promptloop-rules
scopes:
- name: PromptLoop Scopes
  scope_count: 1
  slug: promptloop-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 15.1
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.25
  coverage:
    artifact_dirs: 29
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 71.5
    discoverability: 90.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PromptLoop Authentication
  slug: promptloop-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PromptLoop Domain Security
  slug: promptloop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PromptLoop Vulnerability Disclosure
  slug: promptloop-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: promptloop-batch-research
  slug: promptloop-batch-research
  url: https://artifacts.apis.io/promptloop/skills/promptloop-batch-research.md
- name: promptloop-check-usage
  slug: promptloop-check-usage
  url: https://artifacts.apis.io/promptloop/skills/promptloop-check-usage.md
- name: promptloop-run-research-task
  slug: promptloop-run-research-task
  url: https://artifacts.apis.io/promptloop/skills/promptloop-run-research-task.md
slug: promptloop
tags:
- Company
- Artificial Intelligence
- Data Enrichment
- Sales Intelligence
- Web Scraping
- Go-To-Market
- Batch Processing
- MCP
website: https://www.promptloop.com/
---
