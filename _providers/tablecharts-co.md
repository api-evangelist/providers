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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 34.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://xsbzchiryhqatvrzgyxm.supabase.co/functions/v1
  baseurl_source: declared
  description: REST API that accepts tabular data as JSON rows, a CSV string or a public Notion, Google Sheets, CSV or Salesforce source URL and returns a live dashboard URL, embed URL and iframe snippet, with autom
  name: TableCharts Agent API
  slug: tablecharts-agent-api
- description: Model Context Protocol server for TableCharts, offered both as a hosted remote endpoint for Grok custom connectors (tools list_charts, get_chart, create_chart) and as the open-source @tablecharts/mcp-
  name: TableCharts MCP Server
  slug: tablecharts-mcp-server
- description: Agent-to-Agent (A2A v0.3.0) interface exposing the generate_dashboard and record_referral skills, discoverable through the agent card served from www.tablecharts.co/.well-known/agent-card.json and the
  name: TableCharts A2A Agent
  slug: tablecharts-a2a-agent
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/tablecharts-co/mcp/tablecharts-co-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tablecharts-co-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/tablecharts-co/integrations/tablecharts-co-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tablecharts-co-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/tablecharts-co/rate-limits/tablecharts-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tablecharts-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tablecharts-co/plans/tablecharts-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tablecharts-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tablecharts-co/rules/tablecharts-co-rules.yml
  title: ''
  type: Spectral
  url: rules/tablecharts-co-rules.yml
- group: design
  href: https://artifacts.apis.io/tablecharts-co/json-ld/tablecharts-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tablecharts-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/tablecharts-co/vocabulary/tablecharts-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tablecharts-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tablecharts-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tablecharts-co/data-model/tablecharts-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tablecharts-co-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tablecharts-co/changelog/tablecharts-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tablecharts-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/tablecharts-co/conventions/tablecharts-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tablecharts-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/tablecharts-co/conventions/tablecharts-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tablecharts-co-conventions.yml
- group: start
  href: https://artifacts.apis.io/tablecharts-co/sandbox/tablecharts-co-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tablecharts-co-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tablecharts-co/security/tablecharts-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tablecharts-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tablecharts-co/security/tablecharts-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tablecharts-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tablecharts-co/authentication/tablecharts-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tablecharts-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/tablecharts-co/lifecycle/tablecharts-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tablecharts-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tablecharts-co/errors/tablecharts-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tablecharts-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tablecharts-co/conformance/tablecharts-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tablecharts-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tablecharts-co/llms/tablecharts-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tablecharts-co-llms.txt
- group: other
  href: https://artifacts.apis.io/tablecharts-co/a2a/tablecharts-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tablecharts-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tablecharts-co/mcp/tablecharts-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tablecharts-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/tablecharts-co/hosts/tablecharts-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tablecharts-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/tablecharts-co/vendors/tablecharts-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tablecharts-co-vendors.yml
- group: build
  href: https://artifacts.apis.io/tablecharts-co/packages/tablecharts-co-packages.yml
  title: ''
  type: SDKs
  url: packages/tablecharts-co-packages.yml
- group: build
  href: https://artifacts.apis.io/tablecharts-co/packages/tablecharts-co-packages.yml
  title: ''
  type: Packages
  url: packages/tablecharts-co-packages.yml
- group: auth
  href: https://artifacts.apis.io/tablecharts-co/security/tablecharts-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tablecharts-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tablecharts.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tablecharts.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.tablecharts.co/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tablecharts.co/try
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tablecharts.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.tablecharts.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Browncabinet
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tablecharts.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tablecharts.co/privacy
- group: company
  title: ''
  type: About
  url: https://www.tablecharts.co/about
- group: auth
  title: ''
  type: Security
  url: https://www.tablecharts.co/gemini-enterprise/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tablecharts.co/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.tablecharts.co/gemini-enterprise/security
- group: other
  title: ''
  type: DataResidency
  url: https://www.tablecharts.co/gemini-enterprise/security
created: '2026-12-24'
description: 'TableCharts (tablecharts.co) turns tabular data from Notion databases, Google Sheets, CSV, JSON and Salesforce into live, auto-updating, embeddable charts and dashboards. It is positioned as a chart-generation service built for AI agents: agents call a single REST endpoint, its A2A agent card, a remote or npm-distributed MCP server, or an inbound email address, and receive a dashboard URL and embed iframe back, paying from prepaid credits, monthly subscriptions or per chart over the x402 rail in USDC on Base.'
image: https://raw.githubusercontent.com/Browncabinet/tablecharts-mcp-server/main/assets/logo.png
json_schemas:
- name: PostApiGenerateDashboardResponse
  property_count: 11
  slug: tablecharts-co-post-api-generate-dashboard-response
- name: PostFunctionsV1GenerateDashboardRequest
  property_count: 2
  slug: tablecharts-co-post-functions-v1-generate-dashboard-request
- name: PostFunctionsV1McpGrokRequest
  property_count: 2
  slug: tablecharts-co-post-functions-v1-mcp-grok-request
- name: PostFunctionsV1McpGrokResponse
  property_count: 5
  slug: tablecharts-co-post-functions-v1-mcp-grok-response
- name: PostGenerateDashboardRequest
  property_count: 6
  slug: tablecharts-co-post-generate-dashboard-request
- name: PostGenerateDashboardResponse
  property_count: 7
  slug: tablecharts-co-post-generate-dashboard-response
jsonld:
- class_count: 8
  name: Tablecharts Co Context
  property_count: 21
  slug: tablecharts-co-context
layout: provider
mcp_servers:
- description: TableCharts ships two MCP surfaces. A hosted remote endpoint for Grok custom connectors is documented on the API docs page (initialize and tools/list probed 2026-12-24, HTTP 200, serverInfo tablechart
  name: TableCharts MCP Server
  slug: tablecharts-mcp-server
modified: '2026-12-24'
name: TableCharts
nav: Providers
network: true
overview: 'TableCharts is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Agent API, and 2 more. Tagged areas include Company, Charts, Data Visualization, Dashboards, and AI Agents.


  The TableCharts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TableCharts'' developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: TableCharts Plans Pricing
  plan_count: 10
  slug: tablecharts-co-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: TableCharts Rate Limits
  slug: tablecharts-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: TableCharts API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: tablecharts-co-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.74
      facet: regulatory
      mean: 15.1
      score: 46.7
      weight: 0.15
    base: 48.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TableCharts Authentication
  slug: tablecharts-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TableCharts Domain Security
  slug: tablecharts-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TableCharts Vulnerability Disclosure
  slug: tablecharts-co-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: TableCharts Trust Center
  slug: tablecharts-co-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: tablecharts-generate-dashboard
  slug: tablecharts-co-generate-dashboard
  url: https://artifacts.apis.io/tablecharts-co/skills/tablecharts-co-generate-dashboard.md
slug: tablecharts-co
tags:
- Company
- Charts
- Data Visualization
- Dashboards
- AI Agents
- MCP
- A2A
- x402
- Embed
website: https://www.tablecharts.co/
---
