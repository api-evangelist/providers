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
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Stork.AI Agentic Access
  operation_count: 14
  slug: stork-ai-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP meta-server. The full endpoint exposes web search, page reading, library documentation, GitHub repository questions, MCP server discovery, install configs and proxied tool c
  name: Stork MCP Server
  slug: stork-mcp-server
- baseURL: https://api.stork.ai
  baseurl_source: declared
  description: The Live Avatars API from Stork.AI, for live avatars.
  name: Stork.AI Live Avatars API
  slug: stork-ai-live-avatars-api
- baseURL: https://api.stork.ai
  baseurl_source: declared
  description: The Singing Video API from Stork.AI, for singing video.
  name: Stork.AI Singing Video API
  slug: stork-ai-singing-video-api
- baseURL: https://api.stork.ai
  baseurl_source: declared
  description: The Speech API from Stork.AI, for speech.
  name: Stork.AI Speech API
  slug: stork-ai-speech-api
- baseURL: https://api.stork.ai
  baseurl_source: declared
  description: The Talking Photo API from Stork.AI, for talking photo.
  name: Stork.AI Talking Photo API
  slug: stork-ai-talking-photo-api
- baseURL: https://api.stork.ai
  baseurl_source: declared
  description: The Uploads API from Stork.AI, for uploads.
  name: Stork.AI Uploads API
  slug: stork-ai-uploads-api
- baseURL: https://api.stork.ai
  baseurl_source: declared
  description: The Voices API from Stork.AI, for voices.
  name: Stork.AI Voices API
  slug: stork-ai-voices-api
artifact_total: 21
asyncapis:
- description: ''
  name: Stork Ai Webhooks
  slug: stork-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/stork-ai/agentic-access/stork-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stork-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stork-ai/rate-limits/stork-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stork-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stork-ai/plans/stork-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stork-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/rules/stork-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/stork-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/json-ld/stork-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stork-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/stork-ai/vocabulary/stork-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stork-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stork-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/asyncapi/stork-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stork-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/data-model/stork-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stork-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/components/stork-ai-components.yml
  title: ''
  type: Components
  url: components/stork-ai-components.yml
- group: operate
  href: https://artifacts.apis.io/stork-ai/changelog/stork-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stork-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/conventions/stork-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stork-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/conventions/stork-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stork-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stork-ai/scopes/stork-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stork-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/lifecycle/stork-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stork-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/errors/stork-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/stork-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/errors/stork-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stork-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stork-ai/conformance/stork-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stork-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/stork-ai/overlays/stork-ai-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stork-ai-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/stork-ai/llms/stork-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stork-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/stork-ai/mcp/stork-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/stork-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/stork-ai/well-known/stork-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stork-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/stork-ai/hosts/stork-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stork-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/stork-ai/integrations/stork-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stork-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stork-ai/vendors/stork-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stork-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/stork-ai/packages/stork-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/stork-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/stork-ai/packages/stork-ai-packages.yml
  title: ''
  type: Packages
  url: packages/stork-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/stork-ai/authentication/stork-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stork-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stork-ai/security/stork-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stork-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stork.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.stork.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.stork.ai/developers.md
- group: docs
  title: ''
  type: APIReference
  url: https://api.stork.ai/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stork.ai/developers/talking-photo-api
- group: company
  title: ''
  type: Blog
  url: https://www.stork.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.stork.ai/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stork.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.stork.ai/dashboard/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stork.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stork.ai/privacy
- group: company
  title: ''
  type: About
  url: https://www.stork.ai/about
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/jupiterspins/n8n-nodes-storkai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/jupiterspins/stork-live
- group: operate
  title: ''
  type: Support
  url: mailto:support@stork.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.stork.ai/privacy
created: '2026-12-24'
description: Stork.AI is an independent software company in San Francisco that makes AI talking video - one photo plus a script, a voice recording or a song becomes a lip-synced video, and text becomes a downloadable voiceover - priced by the minute from prepaid credits, in the browser or through a REST API. It also runs a directory of AI tools, agents and MCP servers, and a hosted MCP meta-server whose tools search the web, read pages, look up library documentation, find and compare MCP servers, and call Stork's own video and voice APIs.
image: https://www.stork.ai/api/og/tool/talking-photo
json_schemas:
- name: TalkingPhoto
  property_count: 19
  slug: stork-ai-talking-photo
jsonld:
- class_count: 2
  name: Stork Ai Context
  property_count: 19
  slug: stork-ai-context
layout: provider
mcp_servers:
- description: Hosted Streamable HTTP MCP meta-server from Stork.AI. Listed in the official MCP registry as ai.stork/mcp (full) and ai.stork/mcp-directory (directory only).
  name: Stork MCP Server
  slug: stork-mcp-server
modified: '2026-12-24'
name: Stork.AI
nav: Providers
network: true
overview: 'Stork.AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Live Avatars API, Singing Video API, Speech API, and 4 more. Tagged areas include Company, Artificial Intelligence, Video Generation, Text-to-Speech, and Talking Avatars.


  The Stork.AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Stork.AI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Stork.AI Plans Pricing
  plan_count: 9
  slug: stork-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Stork.AI Rate Limits
  slug: stork-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Stork.AI API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: stork-ai-rules
scopes:
- name: Stork.AI Scopes
  scope_count: 1
  slug: stork-ai-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 17.9
      score: 31.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.13
  coverage:
    artifact_dirs: 30
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stork.AI Authentication
  slug: stork-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Stork.AI Domain Security
  slug: stork-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: create-voiceover
  slug: stork-ai-create-voiceover
  url: https://artifacts.apis.io/stork-ai/skills/stork-ai-create-voiceover.md
- name: make-singing-video
  slug: stork-ai-make-singing-video
  url: https://artifacts.apis.io/stork-ai/skills/stork-ai-make-singing-video.md
- name: make-talking-photo-video
  slug: stork-ai-make-talking-photo-video
  url: https://artifacts.apis.io/stork-ai/skills/stork-ai-make-talking-photo-video.md
slug: stork-ai
tags:
- Company
- Artificial Intelligence
- Video Generation
- Text-to-Speech
- Talking Avatars
- MCP
- Web Search
- Developer Tools
website: https://stork.ai/
---
