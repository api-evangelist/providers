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
  - sandbox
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: Costory Agentic Access
  operation_count: 118
  slug: costory-io-agentic-access
  summary_line: 118 operations · 69 acting
api_count: 2
apis:
- description: Hosted remote MCP server that gives Claude, Claude Code, Cursor, VS Code (Copilot), Dust and other MCP clients structured tools to query allocated cloud, Kubernetes, data and LLM cost and to create al
  name: Costory FinOps MCP
  slug: costory-finops-mcp
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Access API from Costory, for access.
  name: Costory Access API
  slug: costory-io-access-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Admin API from Costory, for admin.
  name: Costory Admin API
  slug: costory-io-admin-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Admin Billing Datasources API from Costory, for admin billing datasources.
  name: Costory Admin Billing Datasources API
  slug: costory-io-admin-billing-datasources-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Admin Teams API from Costory, for admin teams.
  name: Costory Admin Teams API
  slug: costory-io-admin-teams-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Alerts V2 API from Costory, for alerts v2.
  name: Costory Alerts V2 API
  slug: costory-io-alerts-v2-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Budgets API from Costory, for budgets.
  name: Costory Budgets API
  slug: costory-io-budgets-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Custom Metrics API from Costory, for custom metrics.
  name: Costory Custom Metrics API
  slug: costory-io-custom-metrics-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Dashboards API from Costory, for dashboards.
  name: Costory Dashboards API
  slug: costory-io-dashboards-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Dimensions API from Costory, for dimensions.
  name: Costory Dimensions API
  slug: costory-io-dimensions-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Enrichments API from Costory, for enrichments.
  name: Costory Enrichments API
  slug: costory-io-enrichments-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Events API from Costory, for events.
  name: Costory Events API
  slug: costory-io-events-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Metrics API from Costory, for metrics.
  name: Costory Metrics API
  slug: costory-io-metrics-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Query Costs API from Costory, for query costs.
  name: Costory Query Costs API
  slug: costory-io-query-costs-api
- baseURL: https://app-api.costory.io
  baseurl_source: declared
  description: The Reports API from Costory, for reports.
  name: Costory Reports API
  slug: costory-io-reports-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/costory-io/agentic-access/costory-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/costory-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/costory-io/rate-limits/costory-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/costory-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/costory-io/plans/costory-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/costory-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/costory-io/rules/costory-io-rules.yml
  title: ''
  type: Spectral
  url: rules/costory-io-rules.yml
- group: design
  href: https://artifacts.apis.io/costory-io/json-ld/costory-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/costory-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/costory-io/vocabulary/costory-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/costory-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/costory-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/costory-io/data-model/costory-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/costory-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/costory-io/changelog/costory-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/costory-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/costory-io/conventions/costory-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/costory-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/costory-io/conventions/costory-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/costory-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/costory-io/sandbox/costory-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/costory-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/costory-io/scopes/costory-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/costory-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/costory-io/lifecycle/costory-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/costory-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/costory-io/lifecycle/costory-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/costory-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/costory-io/errors/costory-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/costory-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/costory-io/errors/costory-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/costory-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/costory-io/conformance/costory-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/costory-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/costory-io/overlays/costory-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/costory-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/costory-io/llms/costory-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/costory-io-llms.txt
- group: other
  href: https://artifacts.apis.io/costory-io/a2a/costory-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/costory-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/costory-io/mcp/costory-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/costory-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/costory-io/mcp/costory-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/costory-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/costory-io/well-known/costory-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/costory-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/costory-io/hosts/costory-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/costory-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/costory-io/integrations/costory-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/costory-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/costory-io/vendors/costory-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/costory-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/costory-io/packages/costory-io-packages.yml
  title: ''
  type: SDKs
  url: packages/costory-io-packages.yml
- group: build
  href: https://artifacts.apis.io/costory-io/packages/costory-io-packages.yml
  title: ''
  type: Packages
  url: packages/costory-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/costory-io/authentication/costory-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/costory-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/costory-io/security/costory-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/costory-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://costory.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.costory.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.costory.io/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.costory.io/get-started/welcome
- group: company
  title: ''
  type: Blog
  url: https://www.costory.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.costory.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/costory-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.costory.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.costory.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.costory.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.costory.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.costory.io/
- group: auth
  title: ''
  type: Security
  url: https://www.costory.io/security
- group: operate
  title: ''
  type: Roadmap
  url: https://app.costory.io/roadmap
- group: other
  title: ''
  type: Subprocessors
  url: https://docs.costory.io/docs/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.costory.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://docs.costory.io/docs/subprocessors
- group: other
  title: ''
  type: ExitAssistance
  url: https://docs.costory.io/docs/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://docs.costory.io/docs/security
created: '2026-12-24'
description: Costory (Costory SAS, Station F, Paris) is a FinOps platform that normalizes cloud, Kubernetes, data-cloud and LLM bills (AWS, Google Cloud, Azure, Snowflake, Datadog, OpenAI, Anthropic and more) into one cost model, allocates spend with rules versioned in git and with telemetry, and joins it with deploys and usage metrics. It exposes a public HTTP API at app-api.costory.io with a published OpenAPI document, a hosted remote FinOps MCP server with OAuth for Claude, Cursor, Copilot and other agents, a Terraform provider, and open-source agent skills. Data is hosted in the EU.
image: https://framerusercontent.com/images/zxpdx7Qe6oA0ZIzTuvnqTypjhmM.png
json_schemas:
- name: AlertTemplateResponse
  property_count: 9
  slug: costory-io-alert-template-response
- name: AlertTemplatesResponse
  property_count: 1
  slug: costory-io-alert-templates-response
- name: ReportDetailResponse
  property_count: 35
  slug: costory-io-report-detail-response
- name: ReportExecution
  property_count: 14
  slug: costory-io-report-execution
- name: ReportListItem
  property_count: 36
  slug: costory-io-report-list-item
- name: ReportWidgetPreview
  property_count: 5
  slug: costory-io-report-widget-preview
jsonld:
- class_count: 89
  name: Costory Io Context
  property_count: 212
  slug: costory-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app-api.costory.io requiring OAuth; 32 tools listed.
  name: Costory FinOps MCP
  slug: costory-finops-mcp
modified: '2026-12-24'
name: Costory
nav: Providers
network: true
overview: 'Costory publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Access API, Admin API, Admin Billing Datasources API, and 12 more. Tagged areas include Company, FinOps, Cloud Cost Management, Cost Allocation, and MCP.


  The Costory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Costory''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 43 more developer resources.'
plans:
- name: Costory Plans Pricing
  plan_count: 4
  slug: costory-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: Costory Rate Limits
  slug: costory-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Costory API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 8
  slug: costory-io-rules
scopes:
- name: Costory Scopes
  scope_count: 2
  slug: costory-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.88
      facet: regulatory
      mean: 15.1
      score: 54.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.78
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 44.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 9
      marker_coverage: 92.9
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 54.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Costory Authentication
  slug: costory-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Costory Domain Security
  slug: costory-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: costory-io-publish-enrichment
  slug: costory-io-publish-enrichment
  url: https://artifacts.apis.io/costory-io/skills/costory-io-publish-enrichment.md
- name: costory-io-query-costs
  slug: costory-io-query-costs
  url: https://artifacts.apis.io/costory-io/skills/costory-io-query-costs.md
- name: costory-io-schedule-cost-report
  slug: costory-io-schedule-cost-report
  url: https://artifacts.apis.io/costory-io/skills/costory-io-schedule-cost-report.md
- name: costory-io-sync-budget-from-git
  slug: costory-io-sync-budget-from-git
  url: https://artifacts.apis.io/costory-io/skills/costory-io-sync-budget-from-git.md
slug: costory-io
tags:
- Company
- FinOps
- Cloud Cost Management
- Cost Allocation
- MCP
- Budgets
- Alerts
- Kubernetes
- LLM Cost
website: https://costory.io/
---
