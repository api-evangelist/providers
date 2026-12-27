---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 44.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.withhopper.com
  baseurl_source: declared
  description: 'OpenAI-compatible inference API for open-weight models: chat completions with streaming, tool calling and server-side web search, Anthropic-style messages and OpenAI responses endpoints, audio underst'
  name: Hopper API
  slug: hopper-api
- description: Remote Streamable HTTP MCP server that gives an AI app Hopper speech, transcription, model and voice lookup, tested integration guides and model generation; speech and transcription work without an ac
  name: Hopper MCP Server
  slug: hopper-mcp-server
artifact_total: 18
common:
- group: start
  title: ''
  type: Sandbox
  url: https://withhopper.com/console
- group: operate
  href: https://artifacts.apis.io/withhopper-com/rate-limits/withhopper-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/withhopper-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/withhopper-com/plans/withhopper-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withhopper-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/withhopper-com/rules/withhopper-com-rules.yml
  title: ''
  type: Spectral
  url: rules/withhopper-com-rules.yml
- group: design
  href: https://artifacts.apis.io/withhopper-com/json-ld/withhopper-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/withhopper-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/withhopper-com/vocabulary/withhopper-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/withhopper-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/withhopper-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/withhopper-com/data-model/withhopper-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/withhopper-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/withhopper-com/conventions/withhopper-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/withhopper-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/withhopper-com/authentication/withhopper-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/withhopper-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/withhopper-com/scopes/withhopper-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/withhopper-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/withhopper-com/errors/withhopper-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/withhopper-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/withhopper-com/conformance/withhopper-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withhopper-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/withhopper-com/llms/withhopper-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withhopper-com-llms.txt
- group: other
  href: https://artifacts.apis.io/withhopper-com/a2a/withhopper-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/withhopper-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/withhopper-com/mcp/withhopper-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/withhopper-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/withhopper-com/mcp/withhopper-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/withhopper-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/withhopper-com/well-known/withhopper-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withhopper-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/withhopper-com/hosts/withhopper-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withhopper-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/withhopper-com/integrations/withhopper-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/withhopper-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/withhopper-com/vendors/withhopper-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/withhopper-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/withhopper-com/packages/withhopper-com-packages.yml
  title: ''
  type: SDKs
  url: packages/withhopper-com-packages.yml
- group: build
  href: https://artifacts.apis.io/withhopper-com/packages/withhopper-com-packages.yml
  title: ''
  type: Packages
  url: packages/withhopper-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://withhopper.com/
- group: auth
  href: https://artifacts.apis.io/withhopper-com/security/withhopper-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/withhopper-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/withhopper-com/security/withhopper-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withhopper-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withhopper.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.withhopper.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.withhopper.com/models
- group: company
  title: ''
  type: Blog
  url: https://withhopper.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hopper-inc
- group: start
  title: ''
  type: SignUp
  url: https://withhopper.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withhopper.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withhopper.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://withhopper.com/talk-to-us
- group: company
  title: ''
  type: Careers
  url: https://withhopper.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hopper-inference/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://withhopper.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://withhopper.com/trust
created: '2026-12-24'
description: Hopper (Hopper Inference, Inc., San Francisco, backed by Y Combinator) is an inference cloud for voice. It serves open-weight language, speech-to-text, text-to-speech and audio-understanding models (Gemma 4 31B, DeepSeek V4.1 Flash, Audio Perception, Qwen 3 TTS, Nemotron ASR) behind an OpenAI-compatible API tuned for low time-to-first-token in real-time voice agents, with prepaid usage-based credits, a streaming transcription WebSocket, voice cloning, server-side web search, and a remote MCP server that gives AI apps speech, transcription, model lookup and integration guides.
image: https://withhopper.com/logo.svg
json_schemas:
- name: GetVoicesIdResponse
  property_count: 4
  slug: withhopper-com-get-voices-id-response
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: withhopper-com-post-v1-chat-completions-request
- name: PostV1MessagesRequest
  property_count: 4
  slug: withhopper-com-post-v1-messages-request
- name: PostV1MessagesResponse
  property_count: 3
  slug: withhopper-com-post-v1-messages-response
- name: PostVoicesCloneRequest
  property_count: 4
  slug: withhopper-com-post-voices-clone-request
- name: PostVoicesCloneResponse
  property_count: 4
  slug: withhopper-com-post-voices-clone-response
jsonld:
- class_count: 9
  name: Withhopper Com Context
  property_count: 14
  slug: withhopper-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at withhopper.com over streamable HTTP requiring OAuth; 8 tools listed.
  name: Hopper MCP Server
  slug: hopper
modified: '2026-12-24'
name: Hopper
nav: Providers
network: true
overview: 'Hopper is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Inference, Voice, and Speech-to-Text.


  The Hopper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hopper''s developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, and 32 more developer resources.'
plans:
- name: Hopper Plans Pricing
  plan_count: 1
  slug: withhopper-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Hopper Rate Limits
  slug: withhopper-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Hopper API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: withhopper-com-rules
scopes:
- name: Hopper Scopes
  scope_count: 4
  slug: withhopper-com-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 17.9
      score: 39.3
      weight: 0.15
    base: 46.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.66
  coverage:
    artifact_dirs: 25
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hopper Authentication
  slug: withhopper-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hopper Domain Security
  slug: withhopper-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hopper Trust Center
  slug: withhopper-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: withhopper-com-clone-voice
  slug: withhopper-com-clone-voice
  url: https://artifacts.apis.io/withhopper-com/skills/withhopper-com-clone-voice.md
slug: withhopper-com
tags:
- Company
- Artificial Intelligence
- Inference
- Voice
- Speech-to-Text
- Text-to-Speech
- LLM
- Voice Agents
- MCP
website: https://withhopper.com/
---
