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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ManyMotions Agentic Access
  operation_count: 3
  slug: clipwave-io-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Hosted Streamable-HTTP MCP server exposing the model catalogue, Media Forge image and video generation, job polling and the Media Studio editor as tools, authenticated with a cw_live_ bearer key or OA
  name: ManyMotions MCP Server
  slug: manymotions-mcp-server
- baseURL: https://manymotions.com
  baseurl_source: declared
  description: The Account API from ManyMotions, for account.
  name: ManyMotions Account API
  slug: clipwave-io-account-api
- baseURL: https://manymotions.com
  baseurl_source: declared
  description: The Gpt API from ManyMotions, for gpt.
  name: ManyMotions Gpt API
  slug: clipwave-io-gpt-api
- baseURL: https://manymotions.com
  baseurl_source: declared
  description: The Image API from ManyMotions, for image.
  name: ManyMotions Image API
  slug: clipwave-io-image-api
- baseURL: https://manymotions.com
  baseurl_source: declared
  description: The Jobs API from ManyMotions, for jobs.
  name: ManyMotions Jobs API
  slug: clipwave-io-jobs-api
- baseURL: https://manymotions.com
  baseurl_source: declared
  description: The Media Studio API from ManyMotions, for media studio.
  name: ManyMotions Media Studio API
  slug: clipwave-io-media-studio-api
- baseURL: https://manymotions.com
  baseurl_source: declared
  description: The Models API from ManyMotions, for models.
  name: ManyMotions Models API
  slug: clipwave-io-models-api
- baseURL: https://manymotions.com
  baseurl_source: declared
  description: The Video API from ManyMotions, for video.
  name: ManyMotions Video API
  slug: clipwave-io-video-api
artifact_total: 28
asyncapis:
- description: ''
  name: Clipwave Io Webhooks
  slug: clipwave-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/clipwave-io/agentic-access/clipwave-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clipwave-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clipwave-io/rate-limits/clipwave-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clipwave-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clipwave-io/plans/clipwave-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clipwave-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clipwave-io/rules/clipwave-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clipwave-io-rules.yml
- group: design
  href: https://artifacts.apis.io/clipwave-io/json-ld/clipwave-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clipwave-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clipwave-io/vocabulary/clipwave-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clipwave-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clipwave-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clipwave-io/asyncapi/clipwave-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clipwave-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clipwave-io/data-model/clipwave-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clipwave-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/clipwave-io/conventions/clipwave-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clipwave-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clipwave-io/security/clipwave-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/clipwave-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clipwave-io/authentication/clipwave-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clipwave-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clipwave-io/scopes/clipwave-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clipwave-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/clipwave-io/lifecycle/clipwave-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clipwave-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clipwave-io/errors/clipwave-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clipwave-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clipwave-io/conformance/clipwave-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clipwave-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/clipwave-io/overlays/clipwave-io-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clipwave-io-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clipwave-io/llms/clipwave-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clipwave-io-llms.txt
- group: build
  href: https://artifacts.apis.io/clipwave-io/mcp/clipwave-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clipwave-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clipwave-io/mcp/clipwave-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clipwave-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clipwave-io/well-known/clipwave-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clipwave-io-security.txt
- group: auth
  href: https://artifacts.apis.io/clipwave-io/well-known/clipwave-io-clipwave-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clipwave-io-clipwave-security.txt
- group: agent
  href: https://artifacts.apis.io/clipwave-io/well-known/clipwave-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clipwave-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/clipwave-io/hosts/clipwave-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clipwave-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/clipwave-io/integrations/clipwave-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clipwave-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/clipwave-io/security/clipwave-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clipwave-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clipwave-io/security/clipwave-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clipwave-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manymotions.com/
- group: docs
  title: ''
  type: Documentation
  url: https://manymotions.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://manymotions.com/docs/api/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://manymotions.com/docs/api/quickstart
- group: company
  title: ''
  type: Blog
  url: https://manymotions.com/blog
- group: operate
  title: ''
  type: Support
  url: https://manymotions.com/support
- group: start
  title: ''
  type: Login
  url: https://manymotions.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manymotions.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manymotions.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://manymotions.com/#pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClipWave-io
- group: other
  title: ''
  type: NoticeAndAction
  url: https://manymotions.com/content-moderation
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://manymotions.com/privacy
created: '2026-12-24'
description: 'ManyMotions (manymotions.com), the platform formerly known as Clipwave (clipwave.io, which now redirects to manymotions.com), is a multi-model AI image and video studio: it runs third-party generative video and image models such as Seedance, Kling, Veo and Nano Banana on one credit balance, and adds Media Studio, a chat-driven multi-track timeline editor, plus a marketing agent for UGC-style video ads. Developers reach it through a REST API under manymotions.com/api/v1 with cw_live_ bearer keys, a hosted Streamable-HTTP MCP server with OAuth 2.0 dynamic client registration, single-purpose MCP apps for Claude, ChatGPT, Muse, Kimi, Manus and Perplexity, and per-key job webhooks signed with HMAC-SHA256.'
image: https://clipwave.io/apple-touch-icon.png
json_schemas:
- name: GetApiV1AccountResponse
  property_count: 4
  slug: clipwave-io-get-api-v1-account-response
- name: MediaForgeAdvancedParams
  property_count: 28
  slug: clipwave-io-media-forge-advanced-params
- name: PostApiV1MediaStudioProjectsIdExportRequest
  property_count: 2
  slug: clipwave-io-post-api-v1-media-studio-projects-id-export-request
- name: PostApiV1MediaStudioProjectsIdExportResponse
  property_count: 5
  slug: clipwave-io-post-api-v1-media-studio-projects-id-export-response
- name: PostApiV1MediaStudioProjectsIdInstructRequest
  property_count: 3
  slug: clipwave-io-post-api-v1-media-studio-projects-id-instruct-request
- name: PostApiV1MediaStudioProjectsIdInstructResponse
  property_count: 7
  slug: clipwave-io-post-api-v1-media-studio-projects-id-instruct-response
- name: PostApiV1MediaStudioProjectsRequest
  property_count: 3
  slug: clipwave-io-post-api-v1-media-studio-projects-request
jsonld:
- class_count: 21
  name: Clipwave Io Context
  property_count: 37
  slug: clipwave-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at manymotions.com over streamable HTTP requiring OAuth; 15 tools listed.
  name: ManyMotions MCP
  slug: manymotions-mcp
modified: '2026-12-24'
name: ManyMotions
nav: Providers
network: true
overview: 'ManyMotions publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Gpt API, Image API, and 5 more. Tagged areas include Company, Artificial Intelligence, Video Generation, Image Generation, and Video Editing.


  The ManyMotions catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ManyMotions'' developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 33 more developer resources.'
plans:
- name: ManyMotions Plans Pricing
  plan_count: 3
  slug: clipwave-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: ManyMotions Rate Limits
  slug: clipwave-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ManyMotions API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: clipwave-io-rules
scopes:
- name: ManyMotions Scopes
  scope_count: 10
  slug: clipwave-io-scopes
  summary_line: 10 scopes
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.11
      facet: regulatory
      mean: 17.9
      score: 45.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.98
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.7
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 45.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ManyMotions Authentication
  slug: clipwave-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ManyMotions Domain Security
  slug: clipwave-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ManyMotions Vulnerability Disclosure
  slug: clipwave-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: edit-video-project
  slug: clipwave-io-edit-video-project
  url: https://artifacts.apis.io/clipwave-io/skills/clipwave-io-edit-video-project.md
- name: generate-media
  slug: clipwave-io-generate-media
  url: https://artifacts.apis.io/clipwave-io/skills/clipwave-io-generate-media.md
slug: clipwave-io
tags:
- Company
- Artificial Intelligence
- Video Generation
- Image Generation
- Video Editing
- Generative Media
- MCP
- Marketing
website: https://manymotions.com/
---
