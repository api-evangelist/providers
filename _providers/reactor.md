---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.reactor.inc
  baseurl_source: declared
  description: 'Real-time generative video platform. A REST token endpoint mints session-scoped JWTs; a WebRTC data channel carries the command/event interface that controls model generation and streams video frames '
  name: Reactor Realtime Video API
  slug: reactor-realtime-video-api
artifact_total: 9
asyncapis:
- description: 'Real-time video generation control channel for Reactor''s Helios model, exchanged over a WebRTC data channel after a session reaches "ready". Clients send commands; the model emits state and lifecycle '
  name: Reactor Helios Realtime API
  slug: reactor-helios-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://reactor.inc
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.reactor.inc
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reactor.inc
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reactor.inc/model-api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reactor.inc/quickstart
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/tMcJM8N5N3
- group: company
  title: ''
  type: Blog
  url: https://www.reactor.inc/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reactor-team
- group: start
  title: ''
  type: SignUp
  url: https://www.reactor.inc/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reactor.inc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reactor.inc/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reactor.inc
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.reactor.inc/changelog
- group: agent
  href: https://artifacts.apis.io/reactor/llms/reactor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reactor-llms.txt
- group: build
  href: https://artifacts.apis.io/reactor/packages/reactor-packages.yml
  title: ''
  type: Packages
  url: packages/reactor-packages.yml
- group: build
  href: https://artifacts.apis.io/reactor/packages/reactor-packages.yml
  title: ''
  type: SDKs
  url: packages/reactor-packages.yml
- group: build
  href: https://artifacts.apis.io/reactor/cli/reactor-cli.yml
  title: ''
  type: CLI
  url: cli/reactor-cli.yml
- group: design
  href: https://artifacts.apis.io/reactor/components/reactor-components.yml
  title: ''
  type: Components
  url: components/reactor-components.yml
- group: agent
  href: https://artifacts.apis.io/reactor/mcp/reactor-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/reactor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reactor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/reactor/authentication/reactor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reactor-authentication.yml
- group: design
  href: https://artifacts.apis.io/reactor/conventions/reactor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reactor-conventions.yml
- group: design
  href: https://artifacts.apis.io/reactor/errors/reactor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reactor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reactor/lifecycle/reactor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reactor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reactor/conformance/reactor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reactor-conformance.yml
- group: start
  href: https://artifacts.apis.io/reactor/sandbox/reactor-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/reactor-sandbox.yml
- group: docs
  href: https://artifacts.apis.io/reactor/asyncapi/reactor-helios-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/reactor-helios-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/reactor/security/reactor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reactor-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/reactor/terms/reactor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reactor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reactor/privacy/reactor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reactor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reactor/eligibility/reactor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reactor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reactor/ai-preferences/reactor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reactor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reactor/data-license/reactor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reactor-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/reactor-team/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://reactor.inc/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Reactor is a real-time video AI platform that streams generative video from GPU-hosted models to web and mobile applications over WebRTC, with sub-second round-trip latency and no infrastructure to manage. Developers connect through a JavaScript/React SDK or an async Python SDK, mint short-lived session tokens from a long-lived account API key, and control generation with a command/event channel (set_prompt, start, pause, reset). Its model catalog includes Helios (interactive real-time generation), SANA-Streaming (video-to-video editing), LingBot and LingBot World 2 (navigable worlds), X2, LongLive-2.0 and HappyOyster. Reactor is backed by Amplify Partners and Lightspeed Venture Partners and is currently in public beta.
image: https://www.reactor.inc/icon.png
layout: provider
modified: '2026-07-20'
name: Reactor
nav: Providers
network: true
overview: 'Reactor is listed with 1 API on the [APIs.io](https://apis.io/) network: Realtime Video API. Tagged areas include Company, Artificial Intelligence, Video, Generative AI, and Real-Time.


  The Reactor catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Reactor''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 28 more developer resources.'
random_paper: 32
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 48.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.89
  coverage:
    artifact_dirs: 29
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 44.8
    developer_ergonomics: 81.4
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 48.9
  provenance:
    conformance: derived
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reactor/reactor-2026-08-17T081450.png
security:
- kind: authentication
  name: Reactor Authentication
  slug: reactor-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Reactor Domain Security
  slug: reactor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: helios-prompts
  slug: reactor-helios-prompts
  url: https://artifacts.apis.io/reactor/skills/reactor-helios-prompts.md
- name: lingbot-world-2-prompts
  slug: reactor-lingbot-world-2-prompts
  url: https://artifacts.apis.io/reactor/skills/reactor-lingbot-world-2-prompts.md
- name: lingbot-world
  slug: reactor-lingbot-world
  url: https://artifacts.apis.io/reactor/skills/reactor-lingbot-world.md
- name: reactor-sdk
  slug: reactor-reactor-sdk
  url: https://artifacts.apis.io/reactor/skills/reactor-reactor-sdk.md
- name: sana-streaming-prompts
  slug: reactor-sana-streaming-prompts
  url: https://artifacts.apis.io/reactor/skills/reactor-sana-streaming-prompts.md
slug: reactor
tags:
- Company
- Artificial Intelligence
- Video
- Generative AI
- Real-Time
- WebRTC
- Streaming
- SDK
- Media
website: https://reactor.inc
---
