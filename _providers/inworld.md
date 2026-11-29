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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Inworld AI Agentic Access
  operation_count: 19
  slug: inworld-agentic-access
  summary_line: 19 operations · 13 acting
api_count: 1
apis:
- description: TTS-2 and TTS-1.5 (Max/Mini) models for character voice synthesis. Priced per 1M characters with plan-tier discounts.
  name: Inworld Text-to-Speech API
  slug: tts
- description: Multi-provider transcription API priced at $0.35/hour standard rate.
  name: Inworld Speech-to-Text API
  slug: stt
- description: Low-latency speech-to-speech voice API for natural conversation experiences. Included with all plans.
  name: Inworld Realtime API
  slug: realtime
- description: Routing layer over 220+ LLM models, billed at provider cost via Inworld's unified API.
  name: Inworld LLM Router API
  slug: llm-router
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Available models
  name: Inworld AI Models API
  slug: inworld-models-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Realtime speech-to-speech
  name: Inworld AI Realtime API
  slug: inworld-realtime-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: LLM Router configurations
  name: Inworld AI Router API
  slug: inworld-router-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Speech-to-Text transcription
  name: Inworld AI STT API
  slug: inworld-stt-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Text-to-Speech synthesis
  name: Inworld AI TTS API
  slug: inworld-tts-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Voice catalog and custom voice management
  name: Inworld AI Voices API
  slug: inworld-voices-api
artifact_total: 25
collections:
- collection_type: open
  name: Inworld AI Models API
  slug: open-inworld-models-api
- collection_type: open
  name: Inworld AI Models Realtime API
  slug: open-inworld-realtime-api
- collection_type: open
  name: Inworld AI Models Router API
  slug: open-inworld-router-api
- collection_type: open
  name: Inworld AI Models STT API
  slug: open-inworld-stt-api
- collection_type: open
  name: Inworld AI Models TTS API
  slug: open-inworld-tts-api
- collection_type: open
  name: Inworld AI Models Voices API
  slug: open-inworld-voices-api
- collection_type: open
  name: Inworld AI API
  slug: open-inworld
common:
- group: company
  title: ''
  type: Blog
  url: https://inworld.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://inworld.ai/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/inworld/a2a/inworld-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/inworld-a2a.yml
- group: agent
  href: https://artifacts.apis.io/inworld/agentic-access/inworld-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inworld-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/inworld/security/inworld-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inworld-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inworld/security/inworld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inworld-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inworld/authentication/inworld-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inworld-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inworld-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inworld-ai
- group: company
  title: ''
  type: Website
  url: https://inworld.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inworld.ai/
- group: commercial
  href: https://artifacts.apis.io/inworld/plans/inworld-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inworld-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inworld/rate-limits/inworld-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inworld-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inworld/finops/inworld-finops.yml
  title: ''
  type: FinOps
  url: finops/inworld-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.inworld.ai/llms.txt
- group: other
  href: https://artifacts.apis.io/inworld/compliance/inworld-compliance.yml
  title: ''
  type: Attestations
  url: compliance/inworld-compliance.yml
created: '2026-05-08'
description: Inworld AI provides voice and conversational AI building blocks for games and interactive media. Public APIs cover Text-to-Speech, Speech-to-Text, a Realtime speech-to-speech API, and an LLM Router that fronts 220+ third-party models with unified billing.
finops:
- has_sources: true
  method: generated
  name: Inworld AI Finops
  primary_unit: ''
  service_category: AI
  slug: inworld-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Inworld AI
nav: Providers
network: true
overview: 'Inworld AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Models API, Realtime API, Router API, and 7 more. Tagged areas include Artificial Intelligence, Voice, Characters, Games, and Conversational AI.


  The Inworld AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Inworld AI''s developer surface includes engineering blog, authentication, documentation, and 13 more developer resources.'
plans:
- name: Inworld AI Plans Pricing
  plan_count: 5
  slug: inworld-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Inworld AI Rate Limits
  slug: inworld-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Inworld AI API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 4
  slug: inworld-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.22
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 23.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 32.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inworld/inworld-2026-06-20T183534.png
security:
- kind: authentication
  name: Inworld AI Authentication
  slug: inworld-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Inworld AI Domain Security
  slug: inworld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Inworld AI Trust Center
  slug: inworld-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: inworld
tags:
- Artificial Intelligence
- Voice
- Characters
- Games
- Conversational AI
- A2A
website: https://inworld.ai/
---
