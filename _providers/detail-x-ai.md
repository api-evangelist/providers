---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Detail-X Agentic Access
  operation_count: 29
  slug: detail-x-ai-agentic-access
  summary_line: 29 operations · 13 acting
api_count: 1
apis:
- baseURL: https://www.detail-x.ai/api/v1
  baseurl_source: declared
  description: REST API for submitting AI video enhancement (super-resolution and frame interpolation) tasks from a public video URL or an uploaded asset, estimating credit cost, managing multipart upload sessions a
  name: Detail-X Public API
  slug: detail-x-public-api
- description: Official remote Streamable HTTP MCP server that lets MCP clients (Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode) quote, upload, enhance and track videos and read account credits aft
  name: Detail-X MCP Server
  slug: detail-x-mcp-server
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/detail-x-ai/agentic-access/detail-x-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/detail-x-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/detail-x-ai/rate-limits/detail-x-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/detail-x-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/detail-x-ai/plans/detail-x-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/detail-x-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/detail-x-ai/rules/detail-x-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/detail-x-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/detail-x-ai/json-ld/detail-x-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/detail-x-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/detail-x-ai/vocabulary/detail-x-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/detail-x-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/detail-x-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/detail-x-ai/data-model/detail-x-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/detail-x-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/detail-x-ai/conventions/detail-x-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/detail-x-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/detail-x-ai/conventions/detail-x-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/detail-x-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/detail-x-ai/scopes/detail-x-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/detail-x-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/detail-x-ai/lifecycle/detail-x-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/detail-x-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/detail-x-ai/errors/detail-x-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/detail-x-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/detail-x-ai/conformance/detail-x-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/detail-x-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/detail-x-ai/overlays/detail-x-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/detail-x-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/detail-x-ai/llms/detail-x-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/detail-x-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/detail-x-ai/mcp/detail-x-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/detail-x-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/detail-x-ai/mcp/detail-x-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/detail-x-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/detail-x-ai/well-known/detail-x-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/detail-x-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/detail-x-ai/hosts/detail-x-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/detail-x-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/detail-x-ai/integrations/detail-x-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/detail-x-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/detail-x-ai/vendors/detail-x-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/detail-x-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/detail-x-ai/authentication/detail-x-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/detail-x-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.detail-x.ai/
- group: auth
  href: https://artifacts.apis.io/detail-x-ai/security/detail-x-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/detail-x-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.detail-x.ai/api-mcp/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.detail-x.ai/help/api/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://www.detail-x.ai/help/website
- group: commercial
  title: ''
  type: Pricing
  url: https://www.detail-x.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.detail-x.ai/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.detail-x.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.detail-x.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DetailX-Video-Upscale
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/detailx-video-upscale-1309706/detailx-public-api/overview
created: '2026-12-24'
description: Detail-X (DetailX Video Upscaler), operated by WELL-LINK TECH PTE. LTD. in Singapore, is an AI video super-resolution, 4K-12K upscaling and 60fps frame interpolation service offered through a web studio, Windows and macOS desktop clients, a Bearer-key REST API for submitting and tracking enhancement tasks, uploads and credit billing, and an official remote Streamable HTTP MCP server secured with OAuth 2.1 PKCE. Usage is pay-as-you-go in credits shared across every surface.
image: https://www.detail-x.ai/mcp-icon.png
json_schemas:
- name: ApiGenerationRequest
  property_count: 11
  slug: detail-x-ai-api-generation-request
- name: CreateGeneration
  property_count: 12
  slug: detail-x-ai-create-generation
- name: GenerationResponse
  property_count: 34
  slug: detail-x-ai-generation-response
- name: MediaVideo
  property_count: 30
  slug: detail-x-ai-media-video
- name: UploadPolicyResponse
  property_count: 27
  slug: detail-x-ai-upload-policy-response
- name: User
  property_count: 32
  slug: detail-x-ai-user
jsonld:
- class_count: 35
  name: Detail X Ai Context
  property_count: 168
  slug: detail-x-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.detail-x.ai over streamable HTTP requiring OAuth; 22 tools listed.
  name: Detail-X MCP Server
  slug: io-github-detailx-video-upscale-detailx-video-upscaler
modified: '2026-12-24'
name: Detail-X
nav: Providers
network: true
overview: 'Detail-X publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Company, Video, Video Upscaling, Artificial Intelligence, and Super Resolution.


  The Detail-X catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Detail-X''s developer surface includes authentication, getting-started guide, documentation, pricing, support, and 29 more developer resources.'
plans:
- name: Detail-X Plans Pricing
  plan_count: 2
  slug: detail-x-ai-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Detail-X Rate Limits
  slug: detail-x-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Detail-X API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: detail-x-ai-rules
scopes:
- name: Detail-X Scopes
  scope_count: 5
  slug: detail-x-ai-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.19
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Detail-X Authentication
  slug: detail-x-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Detail-X Domain Security
  slug: detail-x-ai-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: check-credits
  slug: detail-x-ai-check-credits
  url: https://artifacts.apis.io/detail-x-ai/skills/detail-x-ai-check-credits.md
- name: enhance-video-from-url
  slug: detail-x-ai-enhance-video-from-url
  url: https://artifacts.apis.io/detail-x-ai/skills/detail-x-ai-enhance-video-from-url.md
- name: upload-local-video
  slug: detail-x-ai-upload-local-video
  url: https://artifacts.apis.io/detail-x-ai/skills/detail-x-ai-upload-local-video.md
slug: detail-x-ai
tags:
- Company
- Video
- Video Upscaling
- Artificial Intelligence
- Super Resolution
- Frame Interpolation
- Media Processing
- MCP
website: https://www.detail-x.ai/
---
