---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Unraster Agentic Access
  operation_count: 13
  slug: unraster-ai-agentic-access
  summary_line: 13 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote stateless Streamable HTTP MCP server that lets coding agents such as Claude Code, Cursor and Codex quote, convert and check image to editable PowerPoint and SVG conversions using the same Beare
  name: Unraster MCP Server
  slug: unraster-mcp-server
- baseURL: https://unraster.ai
  baseurl_source: declared
  description: Credit balance, pricing quotes, and usage.
  name: Unraster Account API
  slug: unraster-ai-account-api
- baseURL: https://unraster.ai
  baseurl_source: declared
  description: Multi-image batch conversion (available on eligible API packs and plans).
  name: Unraster Batches API
  slug: unraster-ai-batches-api
- baseURL: https://unraster.ai
  baseurl_source: declared
  description: Single-image conversion to editable PowerPoint (.pptx) and/or vector SVG.
  name: Unraster Conversions API
  slug: unraster-ai-conversions-api
- baseURL: https://unraster.ai
  baseurl_source: declared
  description: Multi-page image-only PDF to editable PowerPoint (.pptx).
  name: Unraster Decks API
  slug: unraster-ai-decks-api
- baseURL: https://unraster.ai
  baseurl_source: declared
  description: Unified status polling and cancellation for jobs.
  name: Unraster Jobs API
  slug: unraster-ai-jobs-api
artifact_total: 20
common:
- group: build
  href: https://artifacts.apis.io/unraster-ai/integrations/unraster-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unraster-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/unraster-ai/agentic-access/unraster-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unraster-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/unraster-ai/rate-limits/unraster-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unraster-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unraster-ai/plans/unraster-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unraster-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unraster-ai/rules/unraster-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/unraster-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/unraster-ai/json-ld/unraster-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unraster-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/unraster-ai/vocabulary/unraster-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unraster-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unraster-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unraster-ai/data-model/unraster-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unraster-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/unraster-ai/conventions/unraster-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unraster-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/unraster-ai/conventions/unraster-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unraster-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/unraster-ai/sandbox/unraster-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unraster-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unraster-ai/lifecycle/unraster-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unraster-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unraster-ai/errors/unraster-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unraster-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unraster-ai/conformance/unraster-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unraster-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unraster-ai/llms/unraster-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unraster-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/unraster-ai/mcp/unraster-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/unraster-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/unraster-ai/mcp/unraster-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unraster-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/unraster-ai/hosts/unraster-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unraster-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/unraster-ai/vendors/unraster-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unraster-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/unraster-ai/packages/unraster-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/unraster-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/unraster-ai/packages/unraster-ai-packages.yml
  title: ''
  type: Packages
  url: packages/unraster-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/unraster-ai/authentication/unraster-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unraster-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unraster-ai/security/unraster-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unraster-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unraster.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unraster.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://unraster.ai/docs/api
- group: company
  title: ''
  type: Blog
  url: https://unraster.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://unraster.ai/api
- group: operate
  title: ''
  type: Support
  url: https://unraster.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unraster.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unraster.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zane-labs
- group: start
  title: ''
  type: SignUp
  url: https://unraster.ai/developers/api-keys
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://unraster.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://unraster.ai/privacy
created: '2026-12-24'
description: Unraster, operated by Zane, converts flat slide images, screenshots, charts, diagrams, NotebookLM and Gemini exports, and image-only PDFs into native editable PowerPoint (.pptx) decks with real text boxes and DrawingML vector shapes, or into clean vector SVG. It offers a web app, a REST API authenticated with ur_live_ Bearer API keys and billed in never-expiring credits, asynchronous jobs with idempotency keys and signed webhooks, batch and PDF-deck endpoints, and a remote Streamable HTTP MCP server for Claude Code, Cursor and Codex.
image: https://unraster.ai/favicon.ico
json_schemas:
- name: ConversionView
  property_count: 8
  slug: unraster-ai-conversion-view
- name: JobResponse
  property_count: 14
  slug: unraster-ai-job-response
- name: QuoteResponse
  property_count: 7
  slug: unraster-ai-quote-response
jsonld:
- class_count: 4
  name: Unraster Ai Context
  property_count: 17
  slug: unraster-ai-context
layout: provider
mcp_servers:
- description: Unraster remote MCP server (Streamable HTTP, stateless) for converting images to editable PowerPoint and SVG. initialize and tools/list answered anonymously on 2026-12-24; tool calls need a Bearer API
  name: Unraster MCP Server
  slug: unraster
modified: '2026-12-24'
name: Unraster
nav: Providers
network: true
overview: 'Unraster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Batches API, Conversions API, and 3 more. Tagged areas include Company, Image Conversion, PowerPoint, SVG, and Document Conversion.


  The Unraster catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Unraster''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, support, signup flow, and 29 more developer resources.'
plans:
- name: Unraster Plans Pricing
  plan_count: 4
  slug: unraster-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 8
  name: Unraster Rate Limits
  slug: unraster-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Unraster API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 1
  slug: unraster-ai-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Unraster Authentication
  slug: unraster-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Unraster Domain Security
  slug: unraster-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: unraster-ai-batch-convert
  slug: unraster-ai-batch-convert
  url: https://artifacts.apis.io/unraster-ai/skills/unraster-ai-batch-convert.md
- name: unraster-ai-convert-image
  slug: unraster-ai-convert-image
  url: https://artifacts.apis.io/unraster-ai/skills/unraster-ai-convert-image.md
- name: unraster-ai-pdf-deck
  slug: unraster-ai-pdf-deck
  url: https://artifacts.apis.io/unraster-ai/skills/unraster-ai-pdf-deck.md
slug: unraster-ai
tags:
- Company
- Image Conversion
- PowerPoint
- SVG
- Document Conversion
- Artificial Intelligence
- MCP
- Presentations
- Vectorization
website: https://unraster.ai/
---
