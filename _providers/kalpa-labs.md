---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.kalpalabs.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Health checks and capability discovery.
  name: Kalpa Labs Meta API
  slug: kalpa-labs-meta-api
- baseURL: https://api.kalpalabs.ai
  baseurl_source: declared
  description: Text-to-speech and conversational generation.
  name: Kalpa Labs Speech API
  slug: kalpa-labs-speech-api
- baseURL: https://api.kalpalabs.ai
  baseurl_source: declared
  description: Per-key usage and metering.
  name: Kalpa Labs Usage API
  slug: kalpa-labs-usage-api
artifact_total: 12
collections:
- collection_type: open
  name: Kalpa Speech Meta API
  slug: open-kalpa-labs-meta-api
- collection_type: open
  name: Kalpa Meta Speech API
  slug: open-kalpa-labs-speech-api
- collection_type: open
  name: Kalpa Speech Meta Usage API
  slug: open-kalpa-labs-usage-api
common:
- group: company
  title: ''
  type: Website
  url: https://kalpalabs.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kalpalabs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kalpalabs.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kalpalabs.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kalpalabs.ai/quickstart
- group: start
  title: ''
  type: Sandbox
  url: https://studio.kalpalabs.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kalpalabs
- group: operate
  title: ''
  type: Support
  url: mailto:hello@kalpalabs.ai
- group: auth
  href: https://artifacts.apis.io/kalpa-labs/authentication/kalpa-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kalpa-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kalpa-labs/security/kalpa-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalpa-labs-domain-security.yml
- group: design
  href: https://artifacts.apis.io/kalpa-labs/errors/kalpa-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kalpa-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kalpa-labs/conventions/kalpa-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kalpa-labs-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kalpa-labs/rate-limits/kalpa-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kalpa-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kalpa-labs/lifecycle/kalpa-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kalpa-labs-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/kalpa-labs/mcp/kalpa-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kalpa-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kalpa-labs/llms/kalpa-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kalpa-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/kalpa-labs/overlays/kalpa-labs-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kalpa-labs-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/kalpa-labs/conformance/kalpa-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kalpa-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/kalpa-labs/data-model/kalpa-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kalpa-labs-data-model.yml
- group: build
  href: https://artifacts.apis.io/kalpa-labs/packages/kalpa-labs-packages.yml
  title: ''
  type: Packages
  url: packages/kalpa-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/kalpa-labs/packages/kalpa-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/kalpa-labs-packages.yml
- group: docs
  href: https://artifacts.apis.io/kalpa-labs/asyncapi/kalpa-labs-converse-stream-asyncapi.json
  title: ''
  type: AsyncAPI
  url: asyncapi/kalpa-labs-converse-stream-asyncapi.json
- group: agent
  href: https://artifacts.apis.io/kalpa-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Kalpa Labs is a San Francisco audio-research lab (Y Combinator Fall 2025) building generalist speech models that unify text-to-speech, multi-speaker conversation, voice cloning, and speech-in / speech-out reasoning behind one API — steerable with natural instructions and in-context learning the way a large language model is. Their Kalpa Speech API exposes stable public model ids over a clean REST interface: POST /v1/tts turns text into 24 kHz WAV audio, POST /v1/converse completes the open turn of a conversation (authored speech or contextual TTS), and a stateful WebSocket streams multi-speaker sessions. The developer surface ships a committed OpenAPI 3.1 contract, an AsyncAPI 3.0 WebSocket protocol, docs with a markdown twin per page, an llms.txt, and a browser Studio playground. Founded by Prashant Shishodia and Gautam Jha.'
image: https://kalpalabs.ai/og.png
layout: provider
modified: '2026-07-19'
name: Kalpa Labs
nav: Providers
network: true
overview: 'Kalpa Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Meta API, Speech API, and Usage API. Tagged areas include Company, Speech, Text-to-Speech, Voice, and Audio.


  The Kalpa Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Kalpa Labs'' developer surface includes documentation, API reference, getting-started guide, sandbox, support, authentication, and 17 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 0
  name: Kalpa Labs Rate Limits
  slug: kalpa-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Kalpa Labs API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 5
    warn: 1
  slug: kalpa-labs-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 17.9
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.99
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 59.7
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 36.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kalpa-labs/kalpa-labs-2026-07-25T223437.png
security:
- kind: authentication
  name: Kalpa Labs Authentication
  slug: kalpa-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kalpa Labs Domain Security
  slug: kalpa-labs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: Kalpa conversation completion
  slug: kalpa-labs-converse
  url: https://artifacts.apis.io/kalpa-labs/skills/kalpa-labs-converse.md
- name: Kalpa text-to-speech
  slug: kalpa-labs-text-to-speech
  url: https://artifacts.apis.io/kalpa-labs/skills/kalpa-labs-text-to-speech.md
slug: kalpa-labs
tags:
- Company
- Speech
- Text-to-Speech
- Voice
- Audio
- Conversational AI
- Machine Learning
- Artificial Intelligence
- Real-Time
website: https://kalpalabs.ai
---
