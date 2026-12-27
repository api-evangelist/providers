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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Sunfield Agentic Access
  operation_count: 57
  slug: sunfield-dev-agentic-access
  summary_line: 57 operations · 32 acting
api_count: 1
apis:
- baseURL: https://sunfield.dev
  baseurl_source: declared
  description: Self-serve $1.00 free trial API key signup, double-entry micro-USD balance, Stripe Checkout credit packs & monthly subscriptions, artifacts, and feedback.
  name: Sunfield Account & Billing API
  slug: sunfield-dev-account-billing-api
- baseURL: https://sunfield.dev
  baseurl_source: declared
  description: Public 225-asset CC0 Poly Haven library plus mounted 4K/8K assets (HDRIs, PBR materials, 3D models) with VLM visual contact sheets and zero-egress session staging.
  name: Sunfield CC0 Assets API
  slug: sunfield-dev-cc0-assets-api
- baseURL: https://sunfield.dev
  baseurl_source: declared
  description: Sub-second multi-view EEVEE/Cycles visual inspection, BVHTree spatial telemetry, reference-image alignment, and multi-engine .blend/.glb/Unreal .fbx/Isaac .usdz export.
  name: Sunfield Inspection & Export API
  slug: sunfield-dev-inspection-export-api
- baseURL: https://sunfield.dev
  baseurl_source: declared
  description: Hosted Streamable HTTP Remote Model Context Protocol (MCP) JSON-RPC 2.0 endpoint.
  name: Sunfield MCP API
  slug: sunfield-dev-mcp-api
- baseURL: https://sunfield.dev
  baseurl_source: declared
  description: Two-point differential Cycles OptiX cost probes, multi-GPU frame-sharded async rendering, archive.zip, and H.264 video.mp4.
  name: Sunfield Rendering & Jobs API
  slug: sunfield-dev-rendering-jobs-api
- baseURL: https://sunfield.dev
  baseurl_source: declared
  description: Upload or fetch custom .glb, .blend, HDRI, texture, and font files directly into isolated sandboxes.
  name: Sunfield Session Files API
  slug: sunfield-dev-session-files-api
- baseURL: https://sunfield.dev
  baseurl_source: declared
  description: Warm, isolated headless Blender 5.2.5 LTS GPU sandboxes with persistent Python state, in-memory checkpoints, and fork() branching.
  name: Sunfield Sessions API
  slug: sunfield-dev-sessions-api
- baseURL: https://sunfield.dev
  baseurl_source: declared
  description: Live control-plane health and connected GPU worker capacity.
  name: Sunfield System API
  slug: sunfield-dev-system-api
artifact_total: 27
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://sunfield.dev/mcp
- group: agent
  href: https://artifacts.apis.io/sunfield-dev/agentic-access/sunfield-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sunfield-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sunfield-dev/rate-limits/sunfield-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sunfield-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sunfield-dev/plans/sunfield-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sunfield-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sunfield-dev/rules/sunfield-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sunfield-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/sunfield-dev/json-ld/sunfield-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sunfield-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/sunfield-dev/vocabulary/sunfield-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sunfield-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sunfield-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sunfield-dev/data-model/sunfield-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sunfield-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/sunfield-dev/conventions/sunfield-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sunfield-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sunfield.dev/security
- group: design
  href: https://artifacts.apis.io/sunfield-dev/lifecycle/sunfield-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sunfield-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sunfield-dev/errors/sunfield-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sunfield-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sunfield-dev/conformance/sunfield-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunfield-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/sunfield-dev/overlays/sunfield-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sunfield-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sunfield-dev/llms/sunfield-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunfield-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/sunfield-dev/a2a/sunfield-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sunfield-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/sunfield-dev/mcp/sunfield-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sunfield-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sunfield-dev/well-known/sunfield-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sunfield-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sunfield-dev/hosts/sunfield-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sunfield-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/sunfield-dev/integrations/sunfield-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sunfield-dev-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/sunfield-dev/packages/sunfield-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/sunfield-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/sunfield-dev/packages/sunfield-dev-packages.yml
  title: ''
  type: Packages
  url: packages/sunfield-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/sunfield-dev/authentication/sunfield-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sunfield-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://sunfield.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://sunfield.dev/docs
- group: docs
  title: ''
  type: Documentation
  url: https://sunfield.dev/skill.md
- group: start
  title: ''
  type: GettingStarted
  url: https://sunfield.dev/quickstart.txt
- group: company
  title: ''
  type: Blog
  url: https://sunfield.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sunfield.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://sunfield.dev/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Strange-Metal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sunfield.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunfield.dev/privacy
- group: auth
  title: ''
  type: Security
  url: https://sunfield.dev/security
- group: auth
  href: https://artifacts.apis.io/sunfield-dev/security/sunfield-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sunfield-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sunfield-dev/security/sunfield-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunfield-dev-domain-security.yml
created: '2026-12-24'
description: Sunfield, operated by Strange Metal, Inc., runs headless Blender 5.2 LTS sandboxes on cloud RTX GPUs for AI agents and Python developers, with no local Blender install. Agents send bpy code over a REST API or a hosted Blender MCP server, keep the same scene session alive between calls, inspect scenes with multi-view EEVEE renders and spatial telemetry, fork scenes, stage CC0 Poly Haven assets, export .blend, .glb, Unreal .fbx and Isaac Sim .usdz files, and burst Cycles OptiX GPU renders behind hard max_cost_usd spending caps.
image: https://sunfield.dev/hero/rangefinder-og.jpg
json_schemas:
- name: ControlPlaneRenderResponse
  property_count: 34
  slug: sunfield-dev-control-plane-render-response
- name: InspectRequest
  property_count: 14
  slug: sunfield-dev-inspect-request
- name: RenderRequest
  property_count: 18
  slug: sunfield-dev-render-request
- name: SessionCreateRequest
  property_count: 7
  slug: sunfield-dev-session-create-request
- name: SessionFileOut
  property_count: 24
  slug: sunfield-dev-session-file-out
- name: SessionOut
  property_count: 30
  slug: sunfield-dev-session-out
jsonld:
- class_count: 32
  name: Sunfield Dev Context
  property_count: 170
  slug: sunfield-dev-context
layout: provider
mcp_servers:
- description: ''
  name: Sunfield MCP Server
  slug: mcp
modified: '2026-12-24'
name: Sunfield
nav: Providers
network: true
overview: 'Sunfield publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account & Billing API, CC0 Assets API, Inspection & Export API, and 5 more. Tagged areas include Company, Blender, 3D Rendering, GPU Compute, and Sandbox.


  The Sunfield catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sunfield''s developer surface includes authentication, API reference, documentation, getting-started guide, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Sunfield Plans Pricing
  plan_count: 7
  slug: sunfield-dev-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Sunfield Rate Limits
  slug: sunfield-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Sunfield API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 4
    warn: 4
  slug: sunfield-dev-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.05
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 80.6
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sunfield Authentication
  slug: sunfield-dev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Sunfield Domain Security
  slug: sunfield-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Sunfield Trust Center
  slug: sunfield-dev-trust-center
  summary_line: PCI DSS
skill_count: 4
skills:
- name: sunfield-dev-branch-and-checkpoint
  slug: sunfield-dev-branch-and-checkpoint
  url: https://artifacts.apis.io/sunfield-dev/skills/sunfield-dev-branch-and-checkpoint.md
- name: sunfield-dev-create-and-render-a-scene
  slug: sunfield-dev-create-and-render-a-scene
  url: https://artifacts.apis.io/sunfield-dev/skills/sunfield-dev-create-and-render-a-scene.md
- name: sunfield-dev-export-a-scene
  slug: sunfield-dev-export-a-scene
  url: https://artifacts.apis.io/sunfield-dev/skills/sunfield-dev-export-a-scene.md
- name: sunfield-dev-stage-cc0-assets
  slug: sunfield-dev-stage-cc0-assets
  url: https://artifacts.apis.io/sunfield-dev/skills/sunfield-dev-stage-cc0-assets.md
slug: sunfield-dev
tags:
- Company
- Blender
- 3D Rendering
- GPU Compute
- Sandbox
- MCP
- AI Agents
- Synthetic Data
website: https://sunfield.dev/
---
