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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Compeller Agentic Access
  operation_count: 50
  slug: compeller-ai-agentic-access
  summary_line: 50 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://compeller.ai
  baseurl_source: declared
  description: Credential exchange for retrieving a user's API token.
  name: Compeller Auth API
  slug: compeller-ai-auth-api
- baseURL: https://compeller.ai
  baseurl_source: declared
  description: Create and track generation jobs.
  name: Compeller Compels API
  slug: compeller-ai-compels-api
- baseURL: https://compeller.ai
  baseurl_source: declared
  conformant_ops: 6
  description: Static capability, style, pricing, and format metadata.
  name: Compeller Discovery API
  slug: compeller-ai-discovery-api
- baseURL: https://compeller.ai
  baseurl_source: declared
  conformant_ops: 3
  description: The Lighting API from Compeller — 11 operation(s) for lighting.
  name: Compeller Lighting API
  slug: compeller-ai-lighting-api
- baseURL: https://compeller.ai
  baseurl_source: declared
  description: Upload and retrieve account-owned media (audio, image, video, text).
  name: Compeller Media API
  slug: compeller-ai-media-api
- baseURL: https://compeller.ai
  baseurl_source: declared
  description: The Music API from Compeller — 3 operation(s) for music.
  name: Compeller Music API
  slug: compeller-ai-music-api
- baseURL: https://compeller.ai
  baseurl_source: declared
  description: List, inspect, and download completed video renderings for a compel.
  name: Compeller Renderings API
  slug: compeller-ai-renderings-api
- baseURL: https://compeller.ai
  baseurl_source: declared
  description: Register HTTPS endpoints for signed push notifications on compel terminal events.
  name: Compeller Webhooks API
  slug: compeller-ai-webhooks-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/compeller-ai/capabilities/compeller-ai-capability-edges.yml
  title: Compeller Business Capability Map
  type: CapabilityMap
  url: capabilities/compeller-ai-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/compeller-ai/integrations/compeller-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/compeller-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/compeller-ai/vendors/compeller-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compeller-ai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/compeller-ai/agentic-access/compeller-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/compeller-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/compeller-ai/rate-limits/compeller-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/compeller-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/compeller-ai/plans/compeller-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compeller-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/compeller-ai/rules/compeller-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/compeller-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/compeller-ai/json-ld/compeller-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/compeller-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/compeller-ai/vocabulary/compeller-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/compeller-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/compeller-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/compeller-ai/data-model/compeller-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/compeller-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/compeller-ai/conventions/compeller-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/compeller-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/compeller-ai/conventions/compeller-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compeller-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/compeller-ai/lifecycle/compeller-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compeller-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compeller-ai/errors/compeller-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/compeller-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/compeller-ai/errors/compeller-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/compeller-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/compeller-ai/conformance/compeller-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compeller-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/compeller-ai/overlays/compeller-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/compeller-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/compeller-ai/llms/compeller-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compeller-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/compeller-ai/mcp/compeller-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/compeller-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/compeller-ai/mcp/compeller-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/compeller-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/compeller-ai/well-known/compeller-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compeller-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/compeller-ai/hosts/compeller-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compeller-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/compeller-ai/packages/compeller-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/compeller-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/compeller-ai/packages/compeller-ai-packages.yml
  title: ''
  type: Packages
  url: packages/compeller-ai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.twitch.tv/s/topic/0TO1U000000CjnWWAS/getting-started
- group: auth
  href: https://artifacts.apis.io/compeller-ai/authentication/compeller-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compeller-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/compeller-ai/security/compeller-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compeller-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compeller.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://compeller.ai/api/mcp/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://compeller.ai/for-agents
- group: agent
  title: ''
  type: LLMsTxt
  url: https://compeller.ai/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/compellerai
- group: commercial
  title: ''
  type: Pricing
  url: https://compeller.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://compeller.ai/signup
- group: operate
  title: ''
  type: Support
  url: https://compeller.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://compeller.ai/status
- group: company
  title: ''
  type: Newsroom
  url: https://compeller.ai/press
- group: other
  title: ''
  type: Leadership
  url: https://compeller.ai/team
- group: commercial
  title: ''
  type: TermsOfService
  url: https://compeller.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compeller.ai/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/bhnB2gKGxK
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/koob.compeller.ai
- group: other
  title: ''
  type: Twitch
  url: https://www.twitch.tv/compeller_react
- group: commercial
  href: https://artifacts.apis.io/compeller-ai/terms/compeller-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compeller-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compeller-ai/privacy/compeller-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compeller-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compeller-ai/eligibility/compeller-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compeller-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compeller-ai/ai-preferences/compeller-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compeller-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compeller-ai/data-license/compeller-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compeller-ai-data-license.yml
created: '2026-11-04'
description: Compeller (Compeller.AI) is an AI show pipeline for live music. Musicians, DJs, venues, production teams and agents use it to turn a track into release-ready, audio-reactive AI music videos for YouTube, Spotify Canvas, Reels and press, then perform the same visuals live through REACT, its free desktop live-visual system, driving streams, projectors, LED walls, NDI and DMX lighting. Compeller offers a REST API (OpenAPI 3.1) and an MCP server for automation and agent-driven workflows.
image: https://compeller.ai/media/brand/compeller_show_pipeline_og.png
json_schemas:
- name: AgentSignupRequest
  property_count: 7
  slug: compeller-ai-agent-signup-request
- name: AgentSignupResponse
  property_count: 7
  slug: compeller-ai-agent-signup-response
- name: AuthTokenResponse
  property_count: 5
  slug: compeller-ai-auth-token-response
- name: CapabilitiesResponse
  property_count: 4
  slug: compeller-ai-capabilities-response
- name: CompelPayload
  property_count: 12
  slug: compeller-ai-compel-payload
- name: InputFormatsResponse
  property_count: 3
  slug: compeller-ai-input-formats-response
- name: MediaUploadUrlRequest
  property_count: 11
  slug: compeller-ai-media-upload-url-request
- name: PricingResponse
  property_count: 3
  slug: compeller-ai-pricing-response
- name: RenderingEnvelope
  property_count: 1
  slug: compeller-ai-rendering-envelope
- name: RenderingFormatsResponse
  property_count: 3
  slug: compeller-ai-rendering-formats-response
- name: RenderingListResponse
  property_count: 2
  slug: compeller-ai-rendering-list-response
- name: StylesResponse
  property_count: 3
  slug: compeller-ai-styles-response
- name: WebhookTestResult
  property_count: 8
  slug: compeller-ai-webhook-test-result
jsonld:
- class_count: 48
  name: Compeller Ai Context
  property_count: 118
  slug: compeller-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at compeller.ai requiring an API key; 30 tools listed.
  name: Compeller MCP Server
  slug: compeller-mcp
modified: '2026-11-04'
name: Compeller
nav: Providers
network: true
overview: 'Compeller publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Compels API, Discovery API, and 5 more. Tagged areas include Company, Artificial Intelligence, Music, Video Generation, and Live-Performance.


  The Compeller catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Compeller''s developer surface includes getting-started guide, authentication, documentation, pricing, signup flow, support, and 43 more developer resources.'
plans:
- name: Compeller Plans Pricing
  plan_count: 5
  slug: compeller-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Compeller Rate Limits
  slug: compeller-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Compeller API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 8
  slug: compeller-ai-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 17.9
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.14
  coverage:
    artifact_dirs: 34
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 71.6
    developer_ergonomics: 55.2
    discoverability: 78.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Compeller Authentication
  slug: compeller-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Compeller Domain Security
  slug: compeller-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: create-music-video-from-song-search
  slug: compeller-ai-create-music-video-from-song-search
  url: https://artifacts.apis.io/compeller-ai/skills/compeller-ai-create-music-video-from-song-search.md
- name: create-music-video-from-upload
  slug: compeller-ai-create-music-video-from-upload
  url: https://artifacts.apis.io/compeller-ai/skills/compeller-ai-create-music-video-from-upload.md
- name: manage-compel-webhooks
  slug: compeller-ai-manage-compel-webhooks
  url: https://artifacts.apis.io/compeller-ai/skills/compeller-ai-manage-compel-webhooks.md
- name: run-live-lighting-cue
  slug: compeller-ai-run-live-lighting-cue
  url: https://artifacts.apis.io/compeller-ai/skills/compeller-ai-run-live-lighting-cue.md
slug: compeller-ai
tags:
- Company
- Artificial Intelligence
- Music
- Video Generation
- Live-Performance
- Audio Reactive Visuals
- MCP
website: https://compeller.ai/
---
