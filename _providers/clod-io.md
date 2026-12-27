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
  - sandbox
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: CLōD Agentic Access
  operation_count: 97
  slug: clod-io-agentic-access
  summary_line: 97 operations · 47 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP, stateless JSON) exposing CLōD models and account tools to AI agents and clients such as Claude, Codex, Cursor, Grok Bot and Meta Muse. Sign in with OAuth 2.1 (PKCE '
  name: CLōD MCP Server
  slug: clod-mcp-server
- description: fal-compatible queue and synchronous routes under /fal/queue and /fal/run with fal field names and error shapes, so existing fal JavaScript and Python clients run against CLōD by changing the host and
  name: CLōD fal-compatible API
  slug: clod-fal-compatible-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Async requests API from CLōD, for async requests.
  name: CLōD Async requests API
  slug: clod-io-async-requests-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Audio API from CLōD, for audio.
  name: CLōD Audio API
  slug: clod-io-audio-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Billing API from CLōD, for billing.
  name: CLōD Billing API
  slug: clod-io-billing-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Editor API from CLōD, for editor.
  name: CLōD Editor API
  slug: clod-io-editor-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Embeddings API from CLōD, for embeddings.
  name: CLōD Embeddings API
  slug: clod-io-embeddings-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Images API from CLōD, for images.
  name: CLōD Images API
  slug: clod-io-images-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Inference API from CLōD, for inference.
  name: CLōD Inference API
  slug: clod-io-inference-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Keys API from CLōD, for keys.
  name: CLōD Keys API
  slug: clod-io-keys-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Models API from CLōD, for models.
  name: CLōD Models API
  slug: clod-io-models-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The OpenAI-compatible API from CLōD, for openai-compatible.
  name: CLōD Open AI Compatible API
  slug: clod-io-openai-compatible-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Organizations API from CLōD, for organizations.
  name: CLōD Organizations API
  slug: clod-io-organizations-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Rerank API from CLōD, for rerank.
  name: CLōD Rerank API
  slug: clod-io-rerank-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Usage API from CLōD, for usage.
  name: CLōD Usage API
  slug: clod-io-usage-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Video Studio API from CLōD, for video studio.
  name: CLōD Video Studio API
  slug: clod-io-video-studio-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Videos API from CLōD, for videos.
  name: CLōD Videos API
  slug: clod-io-videos-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Webhooks API from CLōD, for webhooks.
  name: CLōD Webhooks API
  slug: clod-io-webhooks-api
- baseURL: https://api.clod.io
  baseurl_source: declared
  description: The Chat Completions API from CLōD, for chat completions.
  name: CLōD Chat Completions API
  slug: clod-io-chat-completions-api
artifact_total: 39
asyncapis:
- description: ''
  name: Clod Io Webhooks
  slug: clod-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/clod-io/agentic-access/clod-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clod-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clod-io/rate-limits/clod-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clod-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clod-io/plans/clod-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clod-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clod-io/rules/clod-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clod-io-rules.yml
- group: design
  href: https://artifacts.apis.io/clod-io/json-ld/clod-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clod-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clod-io/vocabulary/clod-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clod-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clod-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clod-io/asyncapi/clod-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clod-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clod-io/data-model/clod-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clod-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clod-io/changelog/clod-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clod-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/clod-io/conventions/clod-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clod-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/clod-io/conventions/clod-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clod-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/clod-io/sandbox/clod-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clod-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://clod.io/privacy
- group: auth
  href: https://artifacts.apis.io/clod-io/scopes/clod-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clod-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://clod.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://app.clod.io/status
- group: design
  href: https://artifacts.apis.io/clod-io/lifecycle/clod-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clod-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clod-io/errors/clod-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clod-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clod-io/conformance/clod-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clod-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clod-io/llms/clod-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clod-io-llms.txt
- group: build
  href: https://artifacts.apis.io/clod-io/mcp/clod-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clod-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clod-io/mcp/clod-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clod-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clod-io/well-known/clod-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clod-io-security.txt
- group: auth
  href: https://artifacts.apis.io/clod-io/well-known/clod-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clod-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/clod-io/well-known/clod-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clod-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/clod-io/well-known/clod-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clod-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/clod-io/hosts/clod-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clod-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/clod-io/integrations/clod-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clod-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clod-io/vendors/clod-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clod-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clod-io/authentication/clod-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clod-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clod-io/security/clod-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clod-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clod-io/security/clod-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clod-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clod.io/
- group: docs
  title: ''
  type: Documentation
  url: https://clod.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://clod.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://clod.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://clod.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://clod.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clod.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clod.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.clod.io/?ref=hero
- group: start
  title: ''
  type: Login
  url: https://app.clod.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clod-io
- group: company
  title: ''
  type: About
  url: https://clod.io/about
- group: company
  title: ''
  type: Twitter
  url: https://x.com/clod_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clodio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@clod_io
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/BzG9yjKSmj
- group: other
  title: ''
  type: APICatalog
  url: https://api.clod.io/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://clod.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://clod.io/privacy
created: '2026-12-24'
description: CLōD (LOD Technologies Inc., Vancouver, British Columbia) runs one OpenAI-compatible inference platform for LLMs, images, audio and video, built for apps and agents. A single API key and balance cover chat, completions, responses, embeddings, rerank, image generation and edits, asynchronous video generation and editing, speech, music, transcription, files, batches and fine-tuning, with automatic provider fallback, per-key budgets and rate limits, signed webhooks, a fal-compatible API and a remote MCP server for AI agents. Pricing is pay as you go with a daily free tier.
image: https://media.base44.com/images/public/69d1d3e1eda4a46222d6460a/6b2619d37_CLDLogo-NewColorffb9741.jpg
json_schemas:
- name: ApiKey
  property_count: 18
  slug: clod-io-api-key
- name: AsyncRequest
  property_count: 14
  slug: clod-io-async-request
- name: ImageGenerationRequest
  property_count: 23
  slug: clod-io-image-generation-request
- name: VideoEditRequest
  property_count: 12
  slug: clod-io-video-edit-request
- name: VideoRequest
  property_count: 35
  slug: clod-io-video-request
- name: Video
  property_count: 18
  slug: clod-io-video
jsonld:
- class_count: 110
  name: Clod Io Context
  property_count: 424
  slug: clod-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.clod.io requiring OAuth; 23 tools listed.
  name: CLōD MCP Server
  slug: cl-d-mcp-server
modified: '2026-12-24'
name: CLōD
nav: Providers
network: true
overview: 'CLōD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Async requests API, Audio API, Billing API, and 16 more. Tagged areas include Company, Artificial Intelligence, LLM, Inference, and Video Generation.


  The CLōD catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CLōD''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 45 more developer resources.'
plans:
- name: CLōD Plans Pricing
  plan_count: 3
  slug: clod-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: CLōD Rate Limits
  slug: clod-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: CLōD API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 9
  slug: clod-io-rules
scopes:
- name: CLōD Scopes
  scope_count: 1
  slug: clod-io-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 17.9
      score: 44.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.59
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 44.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CLōD Authentication
  slug: clod-io-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: CLōD Domain Security
  slug: clod-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CLōD Vulnerability Disclosure
  slug: clod-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: chat-completion
  slug: clod-io-chat-completion
  url: https://artifacts.apis.io/clod-io/skills/clod-io-chat-completion.md
- name: generate-video
  slug: clod-io-generate-video
  url: https://artifacts.apis.io/clod-io/skills/clod-io-generate-video.md
- name: manage-keys-and-usage
  slug: clod-io-manage-keys-and-usage
  url: https://artifacts.apis.io/clod-io/skills/clod-io-manage-keys-and-usage.md
slug: clod-io
tags:
- Company
- Artificial Intelligence
- LLM
- Inference
- Video Generation
- Image Generation
- Text-to-Speech
- Speech-to-Text
- Embeddings
- MCP
- OpenAI-Compatible
website: https://clod.io/
---
