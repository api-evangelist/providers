---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Rime Agentic Access
  operation_count: 3
  slug: rime-ai-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Realtime text-to-speech API supporting streaming HTTP, WebSocket, and SSE delivery for Arcana and Mist models. Authentication via API key. Audio formats include MP3, mu-law, OGG, and WAV. List voice a
  name: Rime TTS API
  slug: tts
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/rime-ai/llms/rime-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rime-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rime-ai/a2a/rime-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rime-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rime-ai/mcp/rime-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rime-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/rime-ai/hosts/rime-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rime-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/rime-ai/integrations/rime-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rime-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rime-ai/vendors/rime-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rime-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rime.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.rime.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rime.ai/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rime.ai/docs/stt/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.rime.ai/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rime.ai/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/rime-ai/security/rime-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rime-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rime-ai/authentication/rime-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rime-ai-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://rime.ai/resources/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rime-ai
- group: company
  title: ''
  type: Website
  url: https://rime.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rime.ai/
- group: commercial
  href: https://artifacts.apis.io/rime-ai/plans/rime-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rime-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rime-ai/rate-limits/rime-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rime-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rime-ai/finops/rime-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/rime-ai-finops.yml
created: '2026-05-08'
description: Rime is a realtime text-to-speech platform optimized for low-latency conversational agents. Models include Arcana v3, Arcana v2, Mist v3, and Mist v2. The TTS API supports streaming HTTP, WebSocket (binary and JSON), Server-Sent Events, and JSON envelopes for MP3, mu-law, OGG, and WAV audio.
finops:
- has_sources: true
  method: generated
  name: Rime Finops
  primary_unit: ''
  service_category: AI
  slug: rime-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rime-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rime.ai over HTTP; 6 tools listed.
  name: Rime MCP Server
  slug: rime-ai
modified: '2026-05-08'
name: Rime
nav: Providers
network: true
overview: 'Rime is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Voice, Text-to-Speech, Real-Time, and Conversational AI.


  The Rime catalog on APIs.io includes 1 Spectral governance ruleset.


  Rime''s developer surface includes getting-started guide, changelog, API reference, authentication, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: Rime Plans Pricing
  plan_count: 4
  slug: rime-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Rime Rate Limits
  slug: rime-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Rime API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: rime-ai-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 17.9
      score: 19.3
      weight: 0.15
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.13
  coverage:
    artifact_dirs: 24
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rime-ai/rime-ai-2026-06-20T193201.png
security:
- kind: authentication
  name: Rime Authentication
  slug: rime-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rime Domain Security
  slug: rime-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rime-ai
tags:
- Artificial Intelligence
- Voice
- Text-to-Speech
- Real-Time
- Conversational AI
website: https://rime.ai/
---
