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
  - rate-limits
  - security
  trial: false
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
    markdown_negotiation: na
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Unreal Speech Agentic Access
  operation_count: 4
  slug: unrealspeech-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.v7.unrealspeech.com
  baseurl_source: declared
  description: Synchronous text-to-speech returning an MP3 and timestamp URLs.
  name: Unreal Speech API
  slug: unrealspeech-speech-api
- baseURL: https://api.v7.unrealspeech.com
  baseurl_source: declared
  description: Low-latency HTTP streaming synthesis returning audio bytes.
  name: Unreal Speech Stream API
  slug: unrealspeech-stream-api
- baseURL: https://api.v7.unrealspeech.com
  baseurl_source: declared
  description: Asynchronous synthesis for long-form audio via submit-and-poll.
  name: Unreal Speech Synthesis Tasks API
  slug: unrealspeech-synthesis-tasks-api
artifact_total: 14
collections:
- collection_type: open
  name: Unreal Speech API
  slug: open-unrealspeech-speech-api
- collection_type: open
  name: Unreal Speech Stream API
  slug: open-unrealspeech-stream-api
- collection_type: open
  name: Unreal Speech Synthesis Tasks API
  slug: open-unrealspeech-synthesis-tasks-api
- collection_type: open
  name: Unreal Speech API
  slug: open-unrealspeech
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://unrealspeech.com/pricing
- group: agent
  href: https://artifacts.apis.io/unrealspeech/agentic-access/unrealspeech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unrealspeech-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unrealspeech/security/unrealspeech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unrealspeech-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unrealspeech/authentication/unrealspeech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unrealspeech-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unrealspeech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unrealspeech
- group: company
  title: ''
  type: Website
  url: https://unrealspeech.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unrealspeech.com
- group: commercial
  href: https://artifacts.apis.io/unrealspeech/plans/unrealspeech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unrealspeech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unrealspeech/rate-limits/unrealspeech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unrealspeech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unrealspeech/finops/unrealspeech-finops.yml
  title: ''
  type: FinOps
  url: finops/unrealspeech-finops.yml
created: '2026-07-11'
description: Unreal Speech is a low-cost, high-scale text-to-speech (TTS) API for turning text into natural-sounding speech. It exposes a small REST surface - a low-latency HTTP streaming endpoint, a synchronous speech endpoint that returns an MP3 plus per-word or per-sentence timestamps, and an asynchronous synthesis tasks endpoint for long-form audio up to 500,000 characters. Requests are authenticated with a Bearer API key issued from the dashboard, and pricing is metered per character with a free monthly allowance.
finops:
- has_sources: true
  method: generated
  name: Unreal Speech Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: unrealspeech-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unrealspeech.png
layout: provider
modified: '2026-09-16'
name: Unreal Speech
nav: Providers
network: true
overview: 'Unreal Speech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Stream API, Synthesis Tasks API, and 1 more. Tagged areas include Text-to-Speech, Speech Synthesis, Audio, Voice, and Artificial Intelligence.


  The Unreal Speech catalog on APIs.io includes 1 Spectral governance ruleset.


  Unreal Speech''s developer surface includes pricing, authentication, documentation, and 8 more developer resources.'
plans:
- name: Unreal Speech Plans Pricing
  plan_count: 6
  slug: unrealspeech-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Unreal Speech Rate Limits
  slug: unrealspeech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Unreal Speech API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: unrealspeech-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 17.9
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 56.9
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 37.0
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
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unrealspeech/unrealspeech-2026-09-02T164954.png
security:
- kind: authentication
  name: Unreal Speech Authentication
  slug: unrealspeech-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Unreal Speech Domain Security
  slug: unrealspeech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unrealspeech
tags:
- Text-to-Speech
- Speech Synthesis
- Audio
- Voice
- Artificial Intelligence
website: https://unrealspeech.com
---
