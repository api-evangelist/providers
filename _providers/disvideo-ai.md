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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: DisVideoAI Agentic Access
  operation_count: 49
  slug: disvideo-ai-agentic-access
  summary_line: 49 operations · 26 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server for a DisVideoAI account, advertised by the provider server card. Its Canvas Studio tools are documented as twins of the /v1/canvas REST operations; clients authentic
  name: DisVideoAI MCP Server
  slug: disvideo-ai-mcp
- baseURL: https://disvideo.ai/v1
  baseurl_source: declared
  description: The Canvas API from DisVideoAI, for canvas.
  name: DisVideoAI Canvas API
  slug: disvideo-ai-canvas-api
- baseURL: https://disvideo.ai/v1
  baseurl_source: declared
  description: The Capabilities API from DisVideoAI, for capabilities.
  name: DisVideoAI Capabilities API
  slug: disvideo-ai-capabilities-api
- baseURL: https://disvideo.ai/v1
  baseurl_source: declared
  description: The Generate API from DisVideoAI, for generate.
  name: DisVideoAI Generate API
  slug: disvideo-ai-generate-api
- baseURL: https://disvideo.ai/v1
  baseurl_source: declared
  description: The Health API from DisVideoAI, for health.
  name: DisVideoAI Health API
  slug: disvideo-ai-health-api
- baseURL: https://disvideo.ai/v1
  baseurl_source: declared
  description: The Me API from DisVideoAI, for me.
  name: DisVideoAI Me API
  slug: disvideo-ai-me-api
- baseURL: https://disvideo.ai/v1
  baseurl_source: declared
  description: The Quote API from DisVideoAI, for quote.
  name: DisVideoAI Quote API
  slug: disvideo-ai-quote-api
- baseURL: https://disvideo.ai/v1
  baseurl_source: declared
  description: The Workflows API from DisVideoAI, for workflows.
  name: DisVideoAI Workflows API
  slug: disvideo-ai-workflows-api
artifact_total: 21
asyncapis:
- description: ''
  name: Disvideo Ai Webhooks
  slug: disvideo-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/disvideo-ai/agentic-access/disvideo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/disvideo-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/disvideo-ai/rate-limits/disvideo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/disvideo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/disvideo-ai/plans/disvideo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/disvideo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/rules/disvideo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/disvideo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/json-ld/disvideo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/disvideo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/disvideo-ai/vocabulary/disvideo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/disvideo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/disvideo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/asyncapi/disvideo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/disvideo-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/data-model/disvideo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/disvideo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/conventions/disvideo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/disvideo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/conventions/disvideo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/disvideo-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/disvideo-ai/lifecycle/disvideo-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/disvideo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/lifecycle/disvideo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/disvideo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/errors/disvideo-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/disvideo-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/errors/disvideo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/disvideo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/disvideo-ai/conformance/disvideo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disvideo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/disvideo-ai/llms/disvideo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/disvideo-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/disvideo-ai/mcp/disvideo-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/disvideo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/disvideo-ai/mcp/disvideo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/disvideo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/disvideo-ai/well-known/disvideo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/disvideo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/disvideo-ai/hosts/disvideo-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/disvideo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/disvideo-ai/vendors/disvideo-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/disvideo-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/disvideo-ai/scopes/disvideo-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/disvideo-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/disvideo-ai/authentication/disvideo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/disvideo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/disvideo-ai/security/disvideo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disvideo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://disvideo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://disvideo.ai/v1/docs
- group: docs
  title: ''
  type: APIReference
  url: https://disvideo.ai/v1/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://disvideo.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://disvideo.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://disvideo.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://disvideo.ai/privacy-policy
- group: other
  title: ''
  type: APICatalog
  url: https://disvideo.ai/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://disvideo.ai/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://disvideo.ai/terms-of-service
created: '2026-12-24'
description: DisVideoAI is an AI video generator that turns a text prompt or a still photo into a short cinematic clip using current text-to-video and image-to-video models, billed from a single credit balance. Its public REST API at disvideo.ai/v1 lets API-key or OAuth 2.1 clients quote and start generations, poll workflows, and read, edit and run Canvas Studio boards, with signed run webhooks and a remote MCP server mirroring the canvas operations.
image: https://disvideo.ai/preview.png
json_schemas:
- name: GenerationRequest
  property_count: 7
  slug: disvideo-ai-generation-request
jsonld:
- class_count: 2
  name: Disvideo Ai Context
  property_count: 9
  slug: disvideo-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at disvideo.ai over streamable HTTP requiring OAuth; 39 tools listed.
  name: DisVideoAI MCP server
  slug: ai-disvideo-disvideo
modified: '2026-12-24'
name: DisVideoAI
nav: Providers
network: true
overview: 'DisVideoAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Canvas API, Capabilities API, Generate API, and 5 more. Tagged areas include AI Video, Video Generation, Image-to-Video, Generative AI, and MCP.


  The DisVideoAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DisVideoAI''s developer surface includes authentication, documentation, API reference, pricing, support, and 30 more developer resources.'
plans:
- name: DisVideoAI Plans Pricing
  plan_count: 10
  slug: disvideo-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: DisVideoAI Rate Limits
  slug: disvideo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: DisVideoAI API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 10
  slug: disvideo-ai-rules
scopes:
- name: DisVideoAI Scopes
  scope_count: 2
  slug: disvideo-ai-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DisVideoAI Authentication
  slug: disvideo-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: DisVideoAI Domain Security
  slug: disvideo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: disvideo-ai-canvas-run-webhooks
  slug: disvideo-ai-canvas-run-webhooks
  url: https://artifacts.apis.io/disvideo-ai/skills/disvideo-ai-canvas-run-webhooks.md
- name: disvideo-ai-quote-and-generate
  slug: disvideo-ai-quote-and-generate
  url: https://artifacts.apis.io/disvideo-ai/skills/disvideo-ai-quote-and-generate.md
slug: disvideo-ai
tags:
- AI Video
- Video Generation
- Image-to-Video
- Generative AI
- MCP
- Company
website: https://disvideo.ai
---
