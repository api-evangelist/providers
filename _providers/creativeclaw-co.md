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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CreativeClaw Agentic Access
  operation_count: 5
  slug: creativeclaw-co-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.creativeclaw.co
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated liveness
  name: CreativeClaw Health API
  slug: creativeclaw-co-health-api
- baseURL: https://app.creativeclaw.co
  baseurl_source: declared
  description: Streamable HTTP JSON-RPC transport
  name: CreativeClaw MCP API
  slug: creativeclaw-co-mcp-api
- baseURL: https://app.creativeclaw.co
  baseurl_source: declared
  conformant_ops: 0
  description: RFC 8414 / RFC 9728 discovery. Used by MCP clients before the first authenticated call.
  name: CreativeClaw OAuth API
  slug: creativeclaw-co-oauth-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/creativeclaw-co/capabilities/creativeclaw-co-capability-edges.yml
  title: CreativeClaw Business Capability Map
  type: CapabilityMap
  url: capabilities/creativeclaw-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/creativeclaw-co/agentic-access/creativeclaw-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creativeclaw-co-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/creativeclaw-co/plans/creativeclaw-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creativeclaw-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creativeclaw-co/rules/creativeclaw-co-rules.yml
  title: ''
  type: Spectral
  url: rules/creativeclaw-co-rules.yml
- group: design
  href: https://artifacts.apis.io/creativeclaw-co/json-ld/creativeclaw-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/creativeclaw-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/creativeclaw-co/vocabulary/creativeclaw-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/creativeclaw-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/creativeclaw-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/creativeclaw-co/data-model/creativeclaw-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creativeclaw-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/creativeclaw-co/conventions/creativeclaw-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creativeclaw-co-conventions.yml
- group: operate
  href: https://artifacts.apis.io/creativeclaw-co/lifecycle/creativeclaw-co-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/creativeclaw-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/creativeclaw-co/lifecycle/creativeclaw-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/creativeclaw-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/creativeclaw-co/errors/creativeclaw-co-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/creativeclaw-co-error-codes.yml
- group: design
  href: https://artifacts.apis.io/creativeclaw-co/errors/creativeclaw-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creativeclaw-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creativeclaw-co/conformance/creativeclaw-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creativeclaw-co-conformance.yml
- group: other
  href: https://artifacts.apis.io/creativeclaw-co/overlays/creativeclaw-co-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/creativeclaw-co-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/creativeclaw-co/llms/creativeclaw-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creativeclaw-co-llms.txt
- group: build
  href: https://artifacts.apis.io/creativeclaw-co/mcp/creativeclaw-co-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/creativeclaw-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/creativeclaw-co/mcp/creativeclaw-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creativeclaw-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/creativeclaw-co/well-known/creativeclaw-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creativeclaw-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/creativeclaw-co/hosts/creativeclaw-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creativeclaw-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/creativeclaw-co/integrations/creativeclaw-co-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/creativeclaw-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/creativeclaw-co/vendors/creativeclaw-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creativeclaw-co-vendors.yml
- group: build
  href: https://artifacts.apis.io/creativeclaw-co/packages/creativeclaw-co-packages.yml
  title: ''
  type: SDKs
  url: packages/creativeclaw-co-packages.yml
- group: build
  href: https://artifacts.apis.io/creativeclaw-co/packages/creativeclaw-co-packages.yml
  title: ''
  type: Packages
  url: packages/creativeclaw-co-packages.yml
- group: auth
  href: https://artifacts.apis.io/creativeclaw-co/scopes/creativeclaw-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/creativeclaw-co-scopes.yml
- group: auth
  href: https://artifacts.apis.io/creativeclaw-co/authentication/creativeclaw-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creativeclaw-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/creativeclaw-co/security/creativeclaw-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creativeclaw-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creativeclaw.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://creativeclaw.co/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://creativeclaw.co/methods/
- group: start
  title: ''
  type: GettingStarted
  url: https://creativeclaw.co/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://creativeclaw.co/help/
- group: company
  title: ''
  type: Blog
  url: https://creativeclaw.co/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://creativeclaw.co/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.creativeclaw.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creativeclaw.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creativeclaw.co/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.creativeclaw.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CreativeClawCo
- group: other
  title: ''
  type: X
  url: https://x.com/CreativeClawCo
- group: commercial
  href: https://artifacts.apis.io/creativeclaw-co/terms/creativeclaw-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/creativeclaw-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/creativeclaw-co/privacy/creativeclaw-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creativeclaw-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/creativeclaw-co/eligibility/creativeclaw-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/creativeclaw-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/creativeclaw-co/ai-preferences/creativeclaw-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/creativeclaw-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/creativeclaw-co/data-license/creativeclaw-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/creativeclaw-co-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/creativeclawco/creative-claw-marketplace
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://creativeclaw.co/.well-known/agent-skills/index.json
created: '2026-11-04'
description: CreativeClaw is an AI creative generation service that lets people create images, video ads, explainer videos, talking avatars, voiceovers and music from inside AI assistants such as ChatGPT, Claude, Claude Code, Codex, OpenClaw and Grok. It aggregates many third-party image, video and audio models behind one pay-as-you-go credit system (100 free credits to start), keeps generations on-brand with brand assets, and exposes a remote MCP server (Streamable HTTP at app.creativeclaw.co/mcp), OAuth and an OpenAPI description for developers.
image: https://creativeclaw.co/og-image.png
json_schemas:
- name: Health
  property_count: 5
  slug: creativeclaw-co-health
- name: JsonRpcRequest
  property_count: 4
  slug: creativeclaw-co-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: creativeclaw-co-json-rpc-response
jsonld:
- class_count: 8
  name: Creativeclaw Co Context
  property_count: 23
  slug: creativeclaw-co-context
layout: provider
mcp_servers:
- description: 'On-brand creative studio for AI agents: images, video, audio, and 3D.'
  name: Creative Claw MCP server
  slug: creative-claw-mcp-server
modified: '2026-11-04'
name: CreativeClaw
nav: Providers
network: true
overview: 'CreativeClaw publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, MCP API, and OAuth API. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Video Generation.


  The CreativeClaw catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CreativeClaw''s developer surface includes authentication, API reference, getting-started guide, support, engineering blog, pricing, and 41 more developer resources.'
plans:
- name: CreativeClaw Plans Pricing
  plan_count: 4
  slug: creativeclaw-co-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: CreativeClaw Rate Limits
  slug: creativeclaw-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: CreativeClaw API Rules
  rule_count: 71
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 1
  slug: creativeclaw-co-rules
scopes:
- name: CreativeClaw Scopes
  scope_count: 2
  slug: creativeclaw-co-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 17.9
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.68
  coverage:
    artifact_dirs: 36
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 69.8
    discoverability: 85.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CreativeClaw Authentication
  slug: creativeclaw-co-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: CreativeClaw Domain Security
  slug: creativeclaw-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 21
skills:
- name: creativeclaw-ad-variations
  slug: creativeclaw-ad-variations
- name: creativeclaw-budget-projects
  slug: creativeclaw-budget-projects
- name: creativeclaw-build-film
  slug: creativeclaw-build-film
- name: creativeclaw-clone-voice
  slug: creativeclaw-clone-voice
- name: creativeclaw-create-avatar
  slug: creativeclaw-create-avatar
- name: creativeclaw-create-character
  slug: creativeclaw-create-character
- name: creativeclaw-create-reels
  slug: creativeclaw-create-reels
- name: creativeclaw-create-ugc-ad
  slug: creativeclaw-create-ugc-ad
- name: creativeclaw-edit-media
  slug: creativeclaw-edit-media
- name: creativeclaw-generate-image
  slug: creativeclaw-generate-image
- name: creativeclaw-generate-music
  slug: creativeclaw-generate-music
- name: creativeclaw-generate-sound-effects
  slug: creativeclaw-generate-sound-effects
- name: creativeclaw-generate-video
  slug: creativeclaw-generate-video
- name: creativeclaw-generate-voiceover
  slug: creativeclaw-generate-voiceover
- name: creativeclaw-plan-video
  slug: creativeclaw-plan-video
- name: creativeclaw-product-photoshoot
  slug: creativeclaw-product-photoshoot
- name: creativeclaw-render-html
  slug: creativeclaw-render-html
- name: creativeclaw-setup
  slug: creativeclaw-setup
- name: creativeclaw-submit-feedback
  slug: creativeclaw-submit-feedback
- name: creativeclaw-swap-characters
  slug: creativeclaw-swap-characters
- name: creativeclaw
  slug: creativeclaw
slug: creativeclaw-co
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- Audio
- MCP
- Marketing
website: https://creativeclaw.co/
---
