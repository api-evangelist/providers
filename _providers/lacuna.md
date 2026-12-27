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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Lacuna Agentic Access
  operation_count: 3
  slug: lacuna-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 2
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP) at https://www.lacuna.fm/mcp, protocol 2025-06-18. initialize and tools/list answer anonymously and return real input schemas; tools/call require
  name: Lacuna MCP Server
  slug: lacuna-mcp-server
- description: Agent-to-Agent JSON-RPC endpoint at https://www.lacuna.fm/a2a advertising the "Lacuna Music" agent card at /.well-known/agent-card.json (protocolVersion 0.3.0). One skill, generate_music, which accept
  name: Lacuna A2A Agent
  slug: lacuna-a2a-agent
- baseURL: https://www.lacuna.fm/api
  baseurl_source: declared
  description: The outbound event surface of the Lacuna Music API. Lacuna publishes no AsyncAPI document; it describes its events natively in the OpenAPI 3.1 `webhooks` block — four events (job.completed, job.failed
  name: Lacuna Music API Events
  slug: lacuna-lacuna-music-api-api
- baseURL: https://www.lacuna.fm/api
  baseurl_source: declared
  description: Music generation endpoints.
  name: Lacuna Music API
  phrasing_intents:
  - id: createGeneration
    intent: Generate a song from lyrics and style
    question: How do I generate a pop song with a female vocal?
  - id: getGeneration
    intent: Check a music generation task
    question: Has my generated song finished?
  phrasing_ops: 2
  slug: lacuna-music-api
- baseURL: https://www.lacuna.fm/mcp
  baseurl_source: declared
  description: Account, plan and credential introspection.
  name: Lacuna Account API
  phrasing_intents:
  - id: getMe
    intent: Get my account details
    question: What plan am I on and how many credits do I have?
  phrasing_ops: 1
  slug: lacuna-account-api
arazzos:
- description: Submits a music generation task to the Lacuna Music API, polls it to a terminal state, and returns the hosted audio URL of the first rendered track. Both operationIds are verified against the provider
  name: Generate a Lacuna track and collect the audio
  slug: lacuna-generate-and-collect
artifact_total: 24
asyncapis:
- description: ''
  name: Lacuna Webhooks
  slug: lacuna-webhooks
collections:
- collection_type: open
  name: Lacuna Music Lacuna Music API API
  slug: open-lacuna-lacuna-music-api-api
- collection_type: open
  name: Lacuna Music API
  slug: open-lacuna-music-api
common:
- group: agent
  href: https://artifacts.apis.io/lacuna/skills/lacuna-preflight-and-budget.md
  title: ''
  type: AgentSkill
  url: skills/lacuna-preflight-and-budget.md
- group: company
  title: ''
  type: Website
  url: https://www.lacuna.fm/
- group: agent
  href: https://artifacts.apis.io/lacuna/agentic-access/lacuna-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lacuna-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lacuna.fm/docs
- group: start
  title: AI Music API overview
  type: Portal
  url: https://www.lacuna.fm/ai-music-api
- group: docs
  title: ''
  type: Documentation
  url: https://www.lacuna.fm/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.lacuna.fm/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lacuna.fm/docs
- group: operate
  title: ''
  type: Support
  url: https://www.lacuna.fm/contact
- group: company
  title: ''
  type: Blog
  url: https://www.lacuna.fm/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JOYLINK-LTD
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lacuna.fm/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.lacuna.fm/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lacuna.fm/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lacuna.fm/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.lacuna.fm/changelog
- group: operate
  href: https://artifacts.apis.io/lacuna/changelog/lacuna-changelog.yml
  title: Lacuna changelog (structured)
  type: ChangeLog
  url: changelog/lacuna-changelog.yml
- group: docs
  href: https://artifacts.apis.io/lacuna/openapi/_original/lacuna-music-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/lacuna-music-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/lacuna/llms/lacuna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lacuna-llms.txt
- group: agent
  href: https://artifacts.apis.io/lacuna/well-known/lacuna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lacuna-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lacuna/well-known/lacuna-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lacuna-security.txt
- group: other
  href: https://artifacts.apis.io/lacuna/well-known/lacuna-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/lacuna-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/lacuna/mcp/lacuna-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lacuna-mcp.yml
- group: build
  href: https://artifacts.apis.io/lacuna/mcp/lacuna-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lacuna-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/lacuna/a2a/lacuna-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lacuna-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lacuna/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/lacuna/packages/lacuna-packages.yml
  title: ''
  type: Packages
  url: packages/lacuna-packages.yml
- group: build
  href: https://artifacts.apis.io/lacuna/packages/lacuna-packages.yml
  title: ''
  type: SDKs
  url: packages/lacuna-packages.yml
- group: build
  href: https://artifacts.apis.io/lacuna/cli/lacuna-cli.yml
  title: ''
  type: CLI
  url: cli/lacuna-cli.yml
- group: auth
  href: https://artifacts.apis.io/lacuna/authentication/lacuna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lacuna-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lacuna/scopes/lacuna-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lacuna-scopes.yml
- group: design
  href: https://artifacts.apis.io/lacuna/conventions/lacuna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lacuna-conventions.yml
- group: design
  href: https://artifacts.apis.io/lacuna/errors/lacuna-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lacuna-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lacuna/asyncapi/lacuna-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lacuna-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lacuna/lifecycle/lacuna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lacuna-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lacuna/conformance/lacuna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lacuna-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lacuna/security/lacuna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lacuna-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lacuna/security/lacuna-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lacuna-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lacuna.fm/.well-known/security.txt
- group: operate
  href: https://artifacts.apis.io/lacuna/rate-limits/lacuna-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lacuna-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lacuna/plans/lacuna-plans.yml
  title: ''
  type: Plans
  url: plans/lacuna-plans.yml
- group: design
  href: https://artifacts.apis.io/lacuna/data-model/lacuna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lacuna-data-model.yml
- group: other
  href: https://artifacts.apis.io/lacuna/overlays/lacuna-music-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lacuna-music-overlay.yaml
- group: design
  href: https://artifacts.apis.io/lacuna/arazzo/lacuna-generate-and-collect.yml
  title: Generate a Lacuna track and collect the audio
  type: Arazzo
  url: arazzo/lacuna-generate-and-collect.yml
- group: commercial
  href: https://artifacts.apis.io/lacuna/terms/lacuna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lacuna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lacuna/privacy/lacuna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lacuna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lacuna/eligibility/lacuna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lacuna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lacuna/ai-preferences/lacuna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lacuna-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lacuna/data-license/lacuna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lacuna-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.lacuna.fm/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lacuna.fm/.well-known/agent-skills/index.json
created: '2026-08-02'
description: 'Lacuna (lacuna.fm), operated by JOYLINK LTD, is an AI music creation platform that turns lyrics or a plain-text style description into complete songs with vocals, alongside lyrics writing, word-level timed lyrics (LRC/SRT/VTT), lyric video export, AI mastering, mashups, stem separation, album-cover art, MIDI tooling and sheet-music conversion, plus long-form AI radio for focus, sleep and ambience. Developers get a documented REST music-generation API (OpenAPI 3.1 published at /api/openapi.json), an official TypeScript SDK, a `lacuna` CLI, and an unusually complete agent surface: a hosted Streamable-HTTP MCP server at /mcp with an anonymous tools/list, an A2A JSON-RPC agent endpoint at /a2a with a published agent card, an RFC 9727 api-catalog, RFC 8414 / RFC 9728 / RFC 7009 OAuth discovery and revocation, an agent-oriented auth.md, an llms.txt, and packaged Agent Skills. The REST contract carries three operations: submit a generation, poll it, and — added since August — a free
  GET /v1/me that returns the calling credential''s plan, credit balance, scopes, key expiry and effective rate limits, which is the only precondition check available on an API that offers no idempotency key, no dry run and no way to cancel or refund a generation once submitted. API access requires a Pro plan or above and is billed in credits per generation.'
finops:
- has_sources: true
  method: derived
  name: Lacuna Finops
  primary_unit: subscription
  service_category: ''
  slug: lacuna-finops
  template: false
image: https://www.lacuna.fm/favicon-192x192.png
layout: provider
mcp_servers:
- description: Generate AI music from a style description and optional lyrics. Submit a task, poll it, collect the rendered audio.
  name: Lacuna MCP Server
  slug: lacuna
modified: '2026-09-11'
name: Lacuna
nav: Providers
network: true
overview: 'Lacuna publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Music API Events, Music API, Account API, and 2 more. Tagged areas include AI Music, Music Generation, AI Song Generator, AI Lyrics Generator, and Audio.


  The Lacuna catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lacuna''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 44 more developer resources.'
plans:
- name: Lacuna Plans
  plan_count: 4
  slug: lacuna-plans
- name: Lacuna Price Estimates
  plan_count: 0
  slug: lacuna-price-estimates
random_paper: 28
rate_limits:
- limit_count: 3
  name: Lacuna Rate Limits
  slug: lacuna-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Lacuna API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: lacuna-rules
scopes:
- name: Lacuna Scopes
  scope_count: 5
  slug: lacuna-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 17.9
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.12
  coverage:
    artifact_dirs: 44
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 65.1
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 70.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lacuna/lacuna-2026-08-17T081024.png
security:
- kind: authentication
  name: Lacuna Authentication
  slug: lacuna-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Lacuna Domain Security
  slug: lacuna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lacuna Vulnerability Disclosure
  slug: lacuna-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: lacuna-agent-onboarding
  slug: lacuna-agent-onboarding
  url: https://artifacts.apis.io/lacuna/skills/lacuna-agent-onboarding.md
- name: lacuna-generate-and-collect
  slug: lacuna-generate-and-collect
  url: https://artifacts.apis.io/lacuna/skills/lacuna-generate-and-collect.md
- name: lacuna-music
  slug: lacuna-music
  url: https://artifacts.apis.io/lacuna/skills/lacuna-music.md
- name: lacuna-preflight-and-budget
  slug: lacuna-preflight-and-budget
  url: https://artifacts.apis.io/lacuna/skills/lacuna-preflight-and-budget.md
slug: lacuna
tags:
- AI Music
- Music Generation
- AI Song Generator
- AI Lyrics Generator
- Audio
- MIDI
- Songwriting
- Generative AI
- MCP Server
- Agent Skills
- A2A
- Developer Tools
- Account
- OAuth
- Authentication
website: https://www.lacuna.fm/
---
