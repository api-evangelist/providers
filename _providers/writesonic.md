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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Writesonic Agentic Access
  operation_count: 100
  slug: writesonic-agentic-access
  summary_line: 100 operations · 50 acting
api_count: 2
apis:
- description: Hosted remote MCP servers that connect Writesonic GEO data (MCP v2 at mcp.platform.writesonic.com, with the v1 server still running) and Writesonic Agents (mcp.agents.writesonic.com) to Claude, ChatGP
  name: Writesonic MCP Server
  slug: writesonic-mcp-server
- baseURL: https://api.writesonic.com/
  baseurl_source: declared
  description: The Business API API from Writesonic, for business api.
  name: Writesonic Business API
  slug: writesonic-business-api-api
- baseURL: https://api.agents.writesonic.com
  baseurl_source: declared
  description: The business API from Writesonic, for business.
  name: Writesonic Business API
  slug: writesonic-business-api
- baseURL: https://api.writesonic.com
  baseurl_source: declared
  description: The Content Refresh Export API from Writesonic, for content refresh export.
  name: Writesonic Content Refresh Export API
  slug: writesonic-content-refresh-export-api
- baseURL: https://api.writesonic.com
  baseurl_source: declared
  description: The Generic API from Writesonic, for generic.
  name: Writesonic Generic API
  slug: writesonic-generic-api
- baseURL: https://api.writesonic.com
  baseurl_source: declared
  description: The Geo Presence Export API from Writesonic, for geo presence export.
  name: Writesonic Geo Presence Export API
  slug: writesonic-geo-presence-export-api
- baseURL: https://api.writesonic.com
  baseurl_source: declared
  description: The Reports API from Writesonic, for reports.
  name: Writesonic Reports API
  slug: writesonic-reports-api
- baseURL: https://api.writesonic.com
  baseurl_source: declared
  description: The SEO Auditor Export API from Writesonic, for seo auditor export.
  name: Writesonic SEO Auditor Export API
  slug: writesonic-seo-auditor-export-api
artifact_total: 46
common:
- group: agent
  href: https://artifacts.apis.io/writesonic/agentic-access/writesonic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/writesonic-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/writesonic/plans/writesonic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/writesonic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/writesonic/rules/writesonic-rules.yml
  title: ''
  type: Spectral
  url: rules/writesonic-rules.yml
- group: design
  href: https://artifacts.apis.io/writesonic/json-ld/writesonic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/writesonic-context.jsonld
- group: design
  href: https://artifacts.apis.io/writesonic/vocabulary/writesonic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/writesonic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/writesonic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/writesonic/data-model/writesonic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/writesonic-data-model.yml
- group: operate
  href: https://artifacts.apis.io/writesonic/changelog/writesonic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/writesonic-changelog.yml
- group: design
  href: https://artifacts.apis.io/writesonic/conventions/writesonic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/writesonic-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.writesonic.com/
- group: auth
  title: ''
  type: Security
  url: https://writesonic.trust.site/
- group: auth
  href: https://artifacts.apis.io/writesonic/scopes/writesonic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/writesonic-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://apidocs.writesonic.com/mcp-v2/upgrade
- group: design
  href: https://artifacts.apis.io/writesonic/lifecycle/writesonic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/writesonic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/writesonic/errors/writesonic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/writesonic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/writesonic/conformance/writesonic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/writesonic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/writesonic/llms/writesonic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/writesonic-llms.txt
- group: agent
  href: https://artifacts.apis.io/writesonic/llms/writesonic-apidocs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/writesonic-apidocs-llms.txt
- group: other
  href: https://artifacts.apis.io/writesonic/a2a/writesonic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/writesonic-a2a.yml
- group: build
  href: https://artifacts.apis.io/writesonic/mcp/writesonic-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/writesonic-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/writesonic/mcp/writesonic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/writesonic-mcp.yml
- group: auth
  href: https://artifacts.apis.io/writesonic/well-known/writesonic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/writesonic-security.txt
- group: agent
  href: https://artifacts.apis.io/writesonic/well-known/writesonic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/writesonic-well-known.yml
- group: other
  href: https://artifacts.apis.io/writesonic/hosts/writesonic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/writesonic-hosts.yml
- group: build
  href: https://artifacts.apis.io/writesonic/integrations/writesonic-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/writesonic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/writesonic/vendors/writesonic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/writesonic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/writesonic/authentication/writesonic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/writesonic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/writesonic/security/writesonic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/writesonic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/writesonic/security/writesonic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/writesonic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/writesonic/security/writesonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/writesonic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://writesonic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.writesonic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.writesonic.com/docs/what-is-writesonic
- group: docs
  title: ''
  type: APIReference
  url: https://docs.writesonic.com/reference
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.writesonic.com/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.writesonic.com/docs/geo-getting-started
- group: company
  title: ''
  type: Blog
  url: https://writesonic.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.writesonic.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://writesonic.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.writesonic.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.writesonic.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://writesonic.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://writesonic.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.writesonic.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/writesonic
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://writesonic.com/legal/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://writesonic.com/legal/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://writesonic.com/legal/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://writesonic.com/legal/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://writesonic.com/legal/dpa
created: '2026-12-24'
description: Writesonic is a San Francisco based, Y Combinator backed AI marketing platform built for the AI-search era. Its GEO (generative engine optimization) product tracks how brands are cited and mentioned across ChatGPT, Gemini, Claude, Perplexity and other AI search platforms, while its AI writer, SEO suite and Writesonic Agents create and optimize content. Developers get a GEO reporting API, an Agents REST API, a legacy content generation API, and hosted MCP servers for connecting Writesonic data to AI assistants.
image: https://writesonic.com/opengraph-image
json_schemas:
- name: AdsReportRequest
  property_count: 16
  slug: writesonic-ads-report-request
- name: CiDashboardArgs
  property_count: 13
  slug: writesonic-ci-dashboard-args
- name: CitationExportItem
  property_count: 9
  slug: writesonic-citation-export-item
- name: CitationReportRequest
  property_count: 16
  slug: writesonic-citation-report-request
- name: ContentOptimizeIssuesResponse
  property_count: 11
  slug: writesonic-content-optimize-issues-response
- name: DownloadActionItemsArgs
  property_count: 15
  slug: writesonic-download-action-items-args
- name: ExportIssuesResponse
  property_count: 2
  slug: writesonic-export-issues-response
- name: GenerateContentOptimizeFixesRequest
  property_count: 3
  slug: writesonic-generate-content-optimize-fixes-request
- name: GetAllCitationsRequest
  property_count: 13
  slug: writesonic-get-all-citations-request
- name: GridDataArgs
  property_count: 13
  slug: writesonic-grid-data-args
- name: GridListArgs
  property_count: 12
  slug: writesonic-grid-list-args
- name: InputGrowthIdea
  property_count: 4
  slug: writesonic-input-growth-idea
- name: InputLandingPage
  property_count: 5
  slug: writesonic-input-landing-page
- name: KeywordExportItem
  property_count: 8
  slug: writesonic-keyword-export-item
- name: OutputBlogOutline
  property_count: 1
  slug: writesonic-output-blog-outline
- name: OutputLandingPage
  property_count: 12
  slug: writesonic-output-landing-page
- name: OutputProductDescription
  property_count: 1
  slug: writesonic-output-product-description
- name: OutputSummary
  property_count: 9
  slug: writesonic-output-summary
- name: PageReportArgs
  property_count: 14
  slug: writesonic-page-report-args
- name: PaginatedPerformanceSummary
  property_count: 6
  slug: writesonic-paginated-performance-summary
- name: PerformanceReportRequest
  property_count: 16
  slug: writesonic-performance-report-request
- name: SentimentReportRequest
  property_count: 16
  slug: writesonic-sentiment-report-request
- name: ShoppingReportRequest
  property_count: 16
  slug: writesonic-shopping-report-request
- name: WorkflowGetArgs
  property_count: 14
  slug: writesonic-workflow-get-args
jsonld:
- class_count: 120
  name: Writesonic Context
  property_count: 181
  slug: writesonic-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.platform.writesonic.com over streamable HTTP requiring OAuth; 171 tools listed.
  name: Writesonic MCP (v2)
  slug: writesonic-mcp-v2
modified: '2026-12-24'
name: Writesonic
nav: Providers
network: true
overview: 'Writesonic publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Business API, Content Refresh Export API, and 6 more. Tagged areas include Company, Artificial Intelligence, Generative Engine Optimization, SEO, and Content Generation.


  The Writesonic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Writesonic''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: Writesonic Plans Pricing
  plan_count: 5
  slug: writesonic-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Writesonic Rate Limits
  slug: writesonic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Writesonic API Rules
  rule_count: 55
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 13
  slug: writesonic-rules
scopes:
- name: Writesonic Scopes
  scope_count: 4
  slug: writesonic-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.89
      facet: regulatory
      mean: 15.1
      score: 61.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.06
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 30.9
    developer_ergonomics: 58.1
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 61.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Writesonic Authentication
  slug: writesonic-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Writesonic Domain Security
  slug: writesonic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Writesonic Vulnerability Disclosure
  slug: writesonic-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Writesonic Trust Center
  slug: writesonic-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: writesonic-business-content-generation
  slug: writesonic-business-content-generation
  url: https://artifacts.apis.io/writesonic/skills/writesonic-business-content-generation.md
- name: writesonic-business-create-task
  slug: writesonic-business-create-task
  url: https://artifacts.apis.io/writesonic/skills/writesonic-business-create-task.md
- name: writesonic-reports-batch
  slug: writesonic-reports-batch
  url: https://artifacts.apis.io/writesonic/skills/writesonic-reports-batch.md
slug: writesonic
tags:
- Company
- Artificial Intelligence
- Generative Engine Optimization
- SEO
- Content Generation
- Marketing
- MCP
- AI Agents
website: https://writesonic.com/
---
