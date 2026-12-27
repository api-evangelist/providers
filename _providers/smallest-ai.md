---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Smallest AI Agentic Access
  operation_count: 6
  slug: smallest-ai-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: The Atoms platform for building, testing, and deploying production voice agents - orchestrating Waves TTS and Pulse STT with LLM-driven conversation flows, exposed through a developer API and dashboar
  name: Smallest AI Atoms (Voice Agents)
  slug: atoms-voice-agents
- baseURL: https://waves-api.smallest.ai/api/v1
  baseurl_source: declared
  description: Realtime streaming speech synthesis.
  name: Smallest AI Streaming API
  slug: smallest-ai-streaming-api
- baseURL: https://waves-api.smallest.ai/api/v1
  baseurl_source: declared
  description: Synthesize speech from text.
  name: Smallest AI Text to Speech API
  slug: smallest-ai-text-to-speech-api
- baseURL: https://waves-api.smallest.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: List prebuilt voices and manage cloned voices.
  name: Smallest AI Voices API
  slug: smallest-ai-voices-api
artifact_total: 18
asyncapis:
- description: Realtime, bidirectional text-to-speech over WebSocket for the Smallest AI Waves Lightning v2 model. The client opens a WebSocket connection, sends one or more JSON text payloads, and the server stream
  name: Smallest AI Waves Realtime TTS (WebSocket)
  slug: smallest-ai-asyncapi
collections:
- collection_type: open
  name: Smallest AI Waves Streaming API
  slug: open-smallest-ai-streaming-api
- collection_type: open
  name: Smallest AI Waves Streaming Text to Speech API
  slug: open-smallest-ai-text-to-speech-api
- collection_type: open
  name: Smallest AI Waves Streaming Voices API
  slug: open-smallest-ai-voices-api
- collection_type: open
  name: Smallest AI Waves API
  slug: open-smallest-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://smallest.ai/pricing/agents
- group: company
  title: ''
  type: Blog
  url: https://smallest.ai/blog
- group: agent
  href: https://artifacts.apis.io/smallest-ai/agentic-access/smallest-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smallest-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smallest-ai/security/smallest-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smallest-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smallest-ai/security/smallest-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smallest-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smallest-ai/security/smallest-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smallest-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smallest-ai/authentication/smallest-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smallest-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smallest-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smallest
- group: company
  title: ''
  type: Website
  url: https://smallest.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.smallest.ai/
- group: commercial
  href: https://artifacts.apis.io/smallest-ai/plans/smallest-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smallest-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smallest-ai/rate-limits/smallest-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smallest-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smallest-ai/finops/smallest-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/smallest-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/smallest-ai/compliance/smallest-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smallest-ai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/smallest-inc/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/smallest-inc/smallest-ai-openclaw
created: '2026-06-21'
description: Smallest AI builds ultra-low-latency voice infrastructure - the Waves text-to-speech engine (Lightning / Lightning v2 models) for realtime speech synthesis and instant voice cloning, plus the Atoms platform for building and deploying production voice agents. The Waves REST API at https://waves-api.smallest.ai/api/v1 generates speech with sub-100ms latency, supports SSE and WebSocket streaming, and exposes voice listing and cloning via a Bearer-authenticated interface.
finops:
- has_sources: true
  method: generated
  name: Smallest AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: smallest-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smallest-ai.png
layout: provider
modified: '2026-10-06'
name: Smallest AI
nav: Providers
network: true
overview: 'Smallest AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Streaming API, Text to Speech API, Voices API, and 1 more. Tagged areas include Artificial Intelligence, Text-to-Speech, Voice, Real-Time, and Voice Agents.


  The Smallest AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Smallest AI''s developer surface includes pricing, engineering blog, authentication, documentation, and 13 more developer resources.'
plans:
- name: Smallest AI Plans Pricing
  plan_count: 2
  slug: smallest-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Smallest AI Rate Limits
  slug: smallest-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Smallest AI — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: smallest-ai-asyncapi-spectral-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 17.9
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.03
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 11.4
    contract_quality: 60.2
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smallest-ai/smallest-ai-2026-08-17T081930.png
security:
- kind: authentication
  name: Smallest AI Authentication
  slug: smallest-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Smallest AI Domain Security
  slug: smallest-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Smallest AI Vulnerability Disclosure
  slug: smallest-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Smallest AI Trust Center
  slug: smallest-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: smallest-ai
tags:
- Artificial Intelligence
- Text-to-Speech
- Voice
- Real-Time
- Voice Agents
website: https://smallest.ai/
---
