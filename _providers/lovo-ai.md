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
    pagination_ratio: partial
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
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: LOVO AI Agentic Access
  operation_count: 5
  slug: lovo-ai-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.genny.lovo.ai/api/v1
  baseurl_source: declared
  description: Retrieve the catalog of speakers/voices and their styles.
  name: LOVO AI Speakers API
  slug: lovo-ai-speakers-api
- baseURL: https://api.genny.lovo.ai/api/v1
  baseurl_source: declared
  description: Read team billing and usage information for the API key's account.
  name: LOVO AI Teams API
  slug: lovo-ai-teams-api
- baseURL: https://api.genny.lovo.ai/api/v1
  baseurl_source: declared
  description: Convert text to speech synchronously or asynchronously and retrieve job results.
  name: LOVO AI Text-to-Speech API
  slug: lovo-ai-text-to-speech-api
artifact_total: 14
collections:
- collection_type: open
  name: LOVO AI Genny Speakers API
  slug: open-lovo-ai-speakers-api
- collection_type: open
  name: LOVO AI Genny Speakers Teams API
  slug: open-lovo-ai-teams-api
- collection_type: open
  name: LOVO AI Genny Speakers Text-to-Speech API
  slug: open-lovo-ai-text-to-speech-api
- collection_type: open
  name: LOVO AI Genny API
  slug: open-lovo-ai
common:
- group: agent
  href: https://artifacts.apis.io/lovo-ai/agentic-access/lovo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lovo-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lovo-ai/security/lovo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovo-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lovo-ai/authentication/lovo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lovo-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lovo-ai
- group: company
  title: ''
  type: Website
  url: https://lovo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genny.lovo.ai
- group: commercial
  href: https://artifacts.apis.io/lovo-ai/plans/lovo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lovo-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lovo-ai/rate-limits/lovo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lovo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lovo-ai/finops/lovo-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/lovo-ai-finops.yml
created: '2026-07-11'
description: LOVO AI is an AI text-to-speech and voice generation platform whose flagship product, Genny, turns text into natural-sounding speech across a large library of speakers, locales, and speaker styles, plus AI voice cloning and voiceover tooling. The Genny API is a REST API (base https://api.genny.lovo.ai) authenticated with an X-API-KEY header. It exposes synchronous and asynchronous text-to-speech conversions, a speakers/voices catalog with styles, per-conversion pronunciation, pause, and emphasis controls, and a team billing/usage endpoint. TTS credits are deducted from the account tied to the API key, and generated audio URLs are valid for 24 hours.
finops:
- has_sources: true
  method: generated
  name: LOVO AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: lovo-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lovo-ai.png
layout: provider
modified: '2026-07-11'
name: LOVO AI
nav: Providers
network: true
overview: 'LOVO AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Speakers API, Teams API, and Text-to-Speech API. Tagged areas include Artificial Intelligence, Text-to-Speech, Voice Generation, Voice Cloning, and Speech Synthesis.


  The LOVO AI catalog on APIs.io includes 1 Spectral governance ruleset.


  LOVO AI''s developer surface includes authentication, documentation, and 7 more developer resources.'
plans:
- name: LOVO AI Plans Pricing
  plan_count: 5
  slug: lovo-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: LOVO AI Rate Limits
  slug: lovo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: LOVO AI API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 1
  slug: lovo-ai-rules
score:
  band: emerging
  composite: 26.3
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
    base: 28.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.2
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.3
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
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lovo-ai/lovo-ai-2026-07-25T225613.png
security:
- kind: authentication
  name: LOVO AI Authentication
  slug: lovo-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LOVO AI Domain Security
  slug: lovo-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lovo-ai
tags:
- Artificial Intelligence
- Text-to-Speech
- Voice Generation
- Voice Cloning
- Speech Synthesis
- Voiceover
website: https://lovo.ai
---
