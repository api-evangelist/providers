---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: A2UI Atomic Catalog Agentic Access
  operation_count: 17
  slug: a2uicatalog-ai-agentic-access
  summary_line: 17 operations · 6 acting
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, JSON-RPC 2.0) where an agent lists catalogs, finds atoms, reads atom schemas and composes, renders and publishes A2UI surfaces, plus diagram, deck and reading tools
  name: A2UI Atomic Catalog MCP Server
  slug: a2ui-mcp-server
- description: Remote MCP server for querying the A2UI Atomic Catalog documentation, exposing search and list tools over JSON-RPC with no authentication.
  name: A2UI Atomic Catalog Documentation MCP Server
  slug: a2ui-docs-mcp-server
- baseURL: https://a2uicatalog.ai
  baseurl_source: declared
  description: Machine-readable atom vocabulary and discovery documents
  name: A2UI Atomic Catalog Catalog API
  slug: a2uicatalog-ai-catalog-api
- baseURL: https://a2uicatalog.ai
  baseurl_source: declared
  description: Natural language to atom blocks
  name: A2UI Atomic Catalog Compose API
  slug: a2uicatalog-ai-compose-api
- baseURL: https://a2uicatalog.ai
  baseurl_source: declared
  description: Declared, rate-limited data sources for live atoms
  name: A2UI Atomic Catalog Data API
  slug: a2uicatalog-ai-data-api
- baseURL: https://a2uicatalog.ai
  baseurl_source: declared
  description: Model Context Protocol server — the primary integration surface
  name: A2UI Atomic Catalog MCP API
  slug: a2uicatalog-ai-mcp-api
- baseURL: https://a2uicatalog.ai
  baseurl_source: declared
  description: The render API from A2UI Atomic Catalog, for render.
  name: A2UI Atomic Catalog Render API
  slug: a2uicatalog-ai-render-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/a2uicatalog-ai/agentic-access/a2uicatalog-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/a2uicatalog-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/a2uicatalog-ai/rate-limits/a2uicatalog-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/a2uicatalog-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/a2uicatalog-ai/plans/a2uicatalog-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a2uicatalog-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/rules/a2uicatalog-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/a2uicatalog-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/json-ld/a2uicatalog-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/a2uicatalog-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/vocabulary/a2uicatalog-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/a2uicatalog-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/a2uicatalog-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/data-model/a2uicatalog-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/a2uicatalog-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/a2uicatalog-ai/cli/a2uicatalog-ai-cli.yml
  title: ''
  type: CLI
  url: cli/a2uicatalog-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/conventions/a2uicatalog-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/a2uicatalog-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/conventions/a2uicatalog-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/a2uicatalog-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/a2uicatalog-ai/sandbox/a2uicatalog-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/a2uicatalog-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/a2uicatalog-ai/authentication/a2uicatalog-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/a2uicatalog-ai-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://a2uicatalog.ai/versioning/
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/lifecycle/a2uicatalog-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/a2uicatalog-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/errors/a2uicatalog-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/a2uicatalog-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/errors/a2uicatalog-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/a2uicatalog-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/a2uicatalog-ai/conformance/a2uicatalog-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a2uicatalog-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/a2uicatalog-ai/llms/a2uicatalog-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a2uicatalog-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/a2uicatalog-ai/a2a/a2uicatalog-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/a2uicatalog-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/a2uicatalog-ai/mcp/a2uicatalog-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/a2uicatalog-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/a2uicatalog-ai/well-known/a2uicatalog-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/a2uicatalog-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/a2uicatalog-ai/hosts/a2uicatalog-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/a2uicatalog-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/a2uicatalog-ai/integrations/a2uicatalog-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/a2uicatalog-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/a2uicatalog-ai/vendors/a2uicatalog-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/a2uicatalog-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/a2uicatalog-ai/packages/a2uicatalog-ai-packages.yml
  title: ''
  type: Packages
  url: packages/a2uicatalog-ai-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://a2uicatalog.ai/webhooks/
- group: build
  title: ''
  type: SDKs
  url: https://a2uicatalog.ai/sdks/
- group: auth
  href: https://artifacts.apis.io/a2uicatalog-ai/security/a2uicatalog-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a2uicatalog-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a2uicatalog.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://a2uicatalog.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://a2uicatalog.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://a2uicatalog.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://a2uicatalog.ai/what-is-a2ui/
- group: company
  title: ''
  type: Blog
  url: https://a2uicatalog.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/a2uicatalog
- group: commercial
  title: ''
  type: Pricing
  url: https://a2uicatalog.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a2uicatalog.ai/privacy/
- group: operate
  title: ''
  type: Support
  url: https://github.com/a2uicatalog/a2ui/issues
created: '2026-12-24'
description: 'A2UI Atomic Catalog is an open-source (MIT), typed UI vocabulary and rendering service for the A2UI protocol: an AI agent names components from a fixed catalog of atoms (charts, gauges, steppers, dashboards) and a renderer that already knows each component draws it across web, Google Meet, Apps Script, Google Chat and MCP Apps hosts, so the model never generates HTML. It is offered free with no API key through a remote MCP server, a documentation MCP server, and a REST API with render, compose, natural-language catalog search and render-job endpoints described by a published OpenAPI 3.1 contract.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: A2uiPayload
  property_count: 3
  slug: a2uicatalog-ai-a2ui-payload
- name: JsonRpcResponse
  property_count: 4
  slug: a2uicatalog-ai-json-rpc-response
- name: NLWebAskRequest
  property_count: 5
  slug: a2uicatalog-ai-nlweb-ask-request
- name: NLWebAskResponse
  property_count: 5
  slug: a2uicatalog-ai-nlweb-ask-response
- name: RenderJob
  property_count: 6
  slug: a2uicatalog-ai-render-job
- name: ServerDescriptor
  property_count: 9
  slug: a2uicatalog-ai-server-descriptor
jsonld:
- class_count: 11
  name: A2Uicatalog Ai Context
  property_count: 43
  slug: a2uicatalog-ai-context
layout: provider
mcp_servers:
- description: ''
  name: A2UI Atomic Catalog MCP Server
  slug: mcp
- description: ''
  name: A2UI Atomic Catalog MCP Server
  slug: mcp-docs
modified: '2026-12-24'
name: A2UI Atomic Catalog
nav: Providers
network: true
overview: 'A2UI Atomic Catalog publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Compose API, Data API, and 4 more. Tagged areas include Company, A2UI, Generative UI, MCP, and AI Agents.


  The A2UI Atomic Catalog catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  A2UI Atomic Catalog''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 32 more developer resources.'
plans:
- name: A2UI Atomic Catalog Plans Pricing
  plan_count: 1
  slug: a2uicatalog-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: A2UI Atomic Catalog Rate Limits
  slug: a2uicatalog-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: A2UI Atomic Catalog API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 2
  slug: a2uicatalog-ai-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.76
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 86.0
    discoverability: 85.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: A2UI Atomic Catalog Authentication
  slug: a2uicatalog-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: A2UI Atomic Catalog Domain Security
  slug: a2uicatalog-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: a2uicatalog-ai-async-render-job
  slug: a2uicatalog-ai-async-render-job
  url: https://artifacts.apis.io/a2uicatalog-ai/skills/a2uicatalog-ai-async-render-job.md
- name: a2uicatalog-ai-compose-from-text
  slug: a2uicatalog-ai-compose-from-text
  url: https://artifacts.apis.io/a2uicatalog-ai/skills/a2uicatalog-ai-compose-from-text.md
- name: a2uicatalog-ai-render-a-surface
  slug: a2uicatalog-ai-render-a-surface
  url: https://artifacts.apis.io/a2uicatalog-ai/skills/a2uicatalog-ai-render-a-surface.md
slug: a2uicatalog-ai
tags:
- Company
- A2UI
- Generative UI
- MCP
- AI Agents
- User Interface
- Rendering
- Open Source
website: https://a2uicatalog.ai/
---
