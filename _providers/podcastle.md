---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://podcastle.ai'', ''status'': 308, ''note'': ''declared website redirects to https://async.com/ — a different registrable domain (podcastle.ai -> async.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Podcastle Agentic Access
  operation_count: 5
  slug: podcastle-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- description: Transcription and speech-to-text are Podcastle platform features (multi-language transcription with speaker identification) available in the product, console, and credit-based plans. A standalone tran
  name: Podcastle Transcription
  slug: transcription
- baseURL: https://api.async.com
  baseurl_source: declared
  description: Synthesize speech from text in batch, streaming, or with word timestamps.
  name: Podcastle Text to Speech API
  slug: podcastle-text-to-speech-api
- baseURL: https://api.async.com
  baseurl_source: declared
  description: Browse the voice library and create instant voice clones.
  name: Podcastle Voices API
  slug: podcastle-voices-api
artifact_total: 13
collections:
- collection_type: open
  name: Async (Podcastle) Voice Text to Speech API
  slug: open-podcastle-text-to-speech-api
- collection_type: open
  name: Async (Podcastle) Voice Text to Speech Voices API
  slug: open-podcastle-voices-api
- collection_type: open
  name: Async (Podcastle) Voice API
  slug: open-podcastle
common:
- group: agent
  href: https://artifacts.apis.io/podcastle/agentic-access/podcastle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/podcastle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/podcastle/security/podcastle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podcastle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/podcastle/authentication/podcastle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/podcastle-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://podcastle.ai/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/podcastle-ai
- group: company
  title: ''
  type: Website
  url: https://podcastle.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.async.com
- group: commercial
  href: https://artifacts.apis.io/podcastle/plans/podcastle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podcastle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podcastle/rate-limits/podcastle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podcastle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/podcastle/finops/podcastle-finops.yml
  title: ''
  type: FinOps
  url: finops/podcastle-finops.yml
created: '2026-06-21'
description: Podcastle is an AI audio and podcast creation platform whose developer engine, Async, exposes a low-latency Voice API for human-like text-to-speech, a browsable voice library, and instant voice cloning from a short audio sample. The API is served from https://api.async.com and authenticated with an x-api-key header plus a version header. Transcription is a Podcastle platform feature; no standalone transcription endpoint is documented in the public Voice API.
finops:
- has_sources: true
  method: generated
  name: Podcastle Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: podcastle-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podcastle.png
layout: provider
modified: '2026-06-21'
name: Podcastle
nav: Providers
network: true
overview: 'Podcastle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Text to Speech API, Voices API, and 1 more. Tagged areas include Artificial Intelligence, Audio, Text-to-Speech, Voice Cloning, and Podcasts.


  The Podcastle catalog on APIs.io includes 1 Spectral governance ruleset.


  Podcastle''s developer surface includes authentication, engineering blog, documentation, and 7 more developer resources.'
plans:
- name: Podcastle Plans Pricing
  plan_count: 6
  slug: podcastle-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Podcastle Rate Limits
  slug: podcastle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Podcastle API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: podcastle-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 17.9
      score: 7.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/podcastle/podcastle-2026-09-02T151614.png
security:
- kind: authentication
  name: Podcastle Authentication
  slug: podcastle-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Podcastle Domain Security
  slug: podcastle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: podcastle
tags:
- Artificial Intelligence
- Audio
- Text-to-Speech
- Voice Cloning
- Podcasts
website: https://podcastle.ai
---
