---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Uberduck Agentic Access
  operation_count: 5
  slug: uberduck-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.uberduck.ai/v1
  baseurl_source: declared
  description: Mint LiveKit tokens for real-time conversational AI voice calls.
  name: Uberduck Conversational API
  slug: uberduck-conversational-api
- baseURL: https://api.uberduck.ai/v1
  baseurl_source: declared
  description: List available text-to-speech models by provider.
  name: Uberduck Models API
  slug: uberduck-models-api
- baseURL: https://api.uberduck.ai/v1
  baseurl_source: declared
  description: Synthesize speech from text using a chosen voice and model.
  name: Uberduck Text-to-Speech API
  slug: uberduck-text-to-speech-api
- baseURL: https://api.uberduck.ai/v1
  baseurl_source: declared
  description: List, filter, and clone voices.
  name: Uberduck Voices API
  slug: uberduck-voices-api
artifact_total: 16
collections:
- collection_type: open
  name: Uberduck Text To Speech Conversational API
  slug: open-uberduck-conversational-api
- collection_type: open
  name: Uberduck Text To Speech Conversational Models API
  slug: open-uberduck-models-api
- collection_type: open
  name: Uberduck Text To Speech Conversational Text-to-Speech API
  slug: open-uberduck-text-to-speech-api
- collection_type: open
  name: Uberduck Text To Speech Conversational Voices API
  slug: open-uberduck-voices-api
- collection_type: open
  name: Uberduck Text To Speech API
  slug: open-uberduck
common:
- group: company
  title: ''
  type: Blog
  url: https://www.uberduck.ai/blog
- group: agent
  href: https://artifacts.apis.io/uberduck/agentic-access/uberduck-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uberduck-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uberduck/security/uberduck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uberduck-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uberduck/authentication/uberduck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uberduck-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uberduck-ai
- group: company
  title: ''
  type: Website
  url: https://uberduck.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uberduck.ai
- group: docs
  title: ''
  type: APIReference
  url: https://api.uberduck.ai/docs
- group: commercial
  href: https://artifacts.apis.io/uberduck/plans/uberduck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uberduck-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uberduck/rate-limits/uberduck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uberduck-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uberduck/finops/uberduck-finops.yml
  title: ''
  type: FinOps
  url: finops/uberduck-finops.yml
created: '2026-07-11'
description: Uberduck is an AI voice platform whose public REST API converts text into natural-sounding speech across a catalog of voices and provider-backed models (AWS Polly, Google Cloud, Azure), lists and filters those voices, creates instant zero-shot voice clones from reference audio, and mints LiveKit tokens for real-time conversational AI voice calls. The API is HTTPS request/response with Bearer API-key authentication. It is self-serve but gated behind a paid plan - API access is a feature of the Creator plan and above. Uberduck's earlier AI music / rap-vocals API surface is no longer part of the published API; the current documented product (OpenAPI version 0.1.0) is focused on text-to-speech, voices, and conversational voice.
finops:
- has_sources: true
  method: generated
  name: Uberduck Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: uberduck-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uberduck.png
layout: provider
modified: '2026-10-06'
name: Uberduck
nav: Providers
network: true
overview: 'Uberduck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Conversational API, Models API, Text-to-Speech API, and 1 more. Tagged areas include Artificial Intelligence, Text-to-Speech, Voice, Voice Cloning, and Speech Synthesis.


  The Uberduck catalog on APIs.io includes 1 Spectral governance ruleset.


  Uberduck''s developer surface includes engineering blog, authentication, documentation, API reference, and 7 more developer resources.'
plans:
- name: Uberduck Plans Pricing
  plan_count: 4
  slug: uberduck-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 6
  name: Uberduck Rate Limits
  slug: uberduck-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Uberduck API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: uberduck-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.78
      facet: regulatory
      mean: 17.9
      score: 6.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 62.4
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uberduck/uberduck-2026-09-02T164706.png
security:
- kind: authentication
  name: Uberduck Authentication
  slug: uberduck-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Uberduck Domain Security
  slug: uberduck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uberduck
tags:
- Artificial Intelligence
- Text-to-Speech
- Voice
- Voice Cloning
- Speech Synthesis
- Conversational AI
website: https://uberduck.ai
---
