---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.coast.io
  baseurl_source: declared
  description: REST API, JSON over HTTPS, for Coast templates, demos, proposals, comments, captures, runs and demo analytics. Authenticated with a Bearer API key carrying a read or write scope; errors are RFC 9457 p
  name: Coast API
  slug: coast-api
- description: Remote MCP server (streamable HTTP) at https://api.coast.io/mcp, signed in with OAuth through auth.coast.io, that lets Claude, ChatGPT, Claude Code, Codex, Cursor and other agents build templates, mak
  name: Coast MCP Server
  slug: coast-mcp
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/trycoast-com/llms/trycoast-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trycoast-com-llms.txt
- group: operate
  href: https://artifacts.apis.io/trycoast-com/rate-limits/trycoast-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trycoast-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/trycoast-com/rules/trycoast-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trycoast-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trycoast-com/json-ld/trycoast-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trycoast-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trycoast-com/vocabulary/trycoast-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trycoast-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trycoast-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trycoast-com/data-model/trycoast-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trycoast-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trycoast-com/changelog/trycoast-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trycoast-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/trycoast-com/conventions/trycoast-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trycoast-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/trycoast-com/conventions/trycoast-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trycoast-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/trycoast-com/sandbox/trycoast-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trycoast-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/trycoast-com/security/trycoast-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trycoast-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trycoast-com/security/trycoast-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trycoast-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trycoast-com/authentication/trycoast-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trycoast-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trycoast-com/scopes/trycoast-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trycoast-com-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.coast.io/api-reference/versioning#deprecation
- group: design
  href: https://artifacts.apis.io/trycoast-com/lifecycle/trycoast-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trycoast-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trycoast-com/errors/trycoast-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trycoast-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trycoast-com/conformance/trycoast-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trycoast-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/trycoast-com/mcp/trycoast-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trycoast-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trycoast-com/mcp/trycoast-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trycoast-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trycoast-com/well-known/trycoast-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trycoast-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trycoast-com/hosts/trycoast-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trycoast-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/trycoast-com/integrations/trycoast-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trycoast-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trycoast-com/vendors/trycoast-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trycoast-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.trycoast.com/
- group: auth
  href: https://artifacts.apis.io/trycoast-com/security/trycoast-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trycoast-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trycoast.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coast.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coast.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coast.io/api-guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://trycoast.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coast-io
- group: start
  title: ''
  type: Login
  url: https://app.coast.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trycoast.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trycoast.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://trycoast.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coastapi/
- group: company
  title: ''
  type: About
  url: https://trycoast.com/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trycoast.com/privacy
created: '2026-12-24'
description: 'Coast (trycoast.com, also coast.io) is a Y Combinator-backed demo operations platform for API and infrastructure companies: it turns product knowledge, OpenAPI specs and Postman collections into interactive, personalized product demos, with a shared demo catalog, a builder, analytics on how prospects use each demo, and Coast Agent to build and maintain them. Coast publishes a REST API (api.coast.io/v1) for templates, demos, proposals and analytics, and a remote MCP server (api.coast.io/mcp) with OAuth so outside agents such as Claude, ChatGPT, Cursor and Codex can run Coast.'
image: https://trycoast.com/og-image@2x.png?v=2
json_schemas:
- name: GetV1ModulesModuleidTabsTabkeyResponse
  property_count: 12
  slug: trycoast-com-get-v1-modules-moduleid-tabs-tabkey-response
- name: GetV1TemplatesTemplateidTabsTabkeyResponse
  property_count: 12
  slug: trycoast-com-get-v1-templates-templateid-tabs-tabkey-response
- name: GetV1ViewsViewidResponse
  property_count: 16
  slug: trycoast-com-get-v1-views-viewid-response
- name: PatchV1ViewsViewidRequest
  property_count: 10
  slug: trycoast-com-patch-v1-views-viewid-request
- name: PatchV1ViewsViewidResponse
  property_count: 16
  slug: trycoast-com-patch-v1-views-viewid-response
- name: PostV1BrowsersResponse
  property_count: 18
  slug: trycoast-com-post-v1-browsers-response
jsonld:
- class_count: 120
  name: Trycoast Com Context
  property_count: 157
  slug: trycoast-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.coast.io requiring OAuth; 125 tools listed.
  name: Coast MCP Server
  slug: coast-mcp-server
modified: '2026-12-24'
name: Coast
nav: Providers
network: true
overview: 'Coast is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Demos, Sales Enablement, Developer Tools, and MCP.


  The Coast catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coast''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: Coast Plans Pricing
  plan_count: 0
  slug: trycoast-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 7
  name: Coast Rate Limits
  slug: trycoast-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Coast API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: trycoast-com-rules
scopes:
- name: Coast Scopes
  scope_count: 6
  slug: trycoast-com-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 15.1
      score: 49.6
      weight: 0.15
    base: 45.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coast Authentication
  slug: trycoast-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Coast Domain Security
  slug: trycoast-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coast Vulnerability Disclosure
  slug: trycoast-com-vulnerability-disclosure
  summary_line: contact published
skill_count: 8
skills:
- name: coast-analytics
  slug: trycoast-com-coast-analytics
  url: https://artifacts.apis.io/trycoast-com/skills/trycoast-com-coast-analytics.md
- name: coast-build
  slug: trycoast-com-coast-build
  url: https://artifacts.apis.io/trycoast-com/skills/trycoast-com-coast-build.md
- name: coast-builder
  slug: trycoast-com-coast-builder
  url: https://artifacts.apis.io/trycoast-com/skills/trycoast-com-coast-builder.md
- name: coast-demo
  slug: trycoast-com-coast-demo
  url: https://artifacts.apis.io/trycoast-com/skills/trycoast-com-coast-demo.md
- name: coast-edit
  slug: trycoast-com-coast-edit
  url: https://artifacts.apis.io/trycoast-com/skills/trycoast-com-coast-edit.md
- name: coast-guide
  slug: trycoast-com-coast-guide
  url: https://artifacts.apis.io/trycoast-com/skills/trycoast-com-coast-guide.md
- name: coast-repair
  slug: trycoast-com-coast-repair
  url: https://artifacts.apis.io/trycoast-com/skills/trycoast-com-coast-repair.md
- name: coast-review
  slug: trycoast-com-coast-review
  url: https://artifacts.apis.io/trycoast-com/skills/trycoast-com-coast-review.md
slug: trycoast-com
tags:
- Company
- Demos
- Sales Enablement
- Developer Tools
- MCP
- AI Agents
- API Demos
website: https://trycoast.com
---
