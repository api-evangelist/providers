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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Speechify Agentic Access
  operation_count: 5
  slug: speechify-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.sws.speechify.com/v1
  baseurl_source: declared
  description: The Audio API from Speechify — 2 operation(s) for audio.
  name: Speechify Audio API
  slug: speechify-audio-api
- baseURL: https://api.sws.speechify.com/v1
  baseurl_source: declared
  description: The Voices API from Speechify — 2 operation(s) for voices.
  name: Speechify Voices API
  slug: speechify-voices-api
artifact_total: 12
collections:
- collection_type: open
  name: Speechify Voice Audio API
  slug: open-speechify-audio-api
- collection_type: open
  name: Speechify Voice Audio Voices API
  slug: open-speechify-voices-api
- collection_type: open
  name: Speechify Voice API
  slug: open-speechify
common:
- group: agent
  href: https://artifacts.apis.io/speechify/agentic-access/speechify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/speechify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/speechify/security/speechify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speechify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/speechify/authentication/speechify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/speechify-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpeechifyInc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/speechify
- group: company
  title: ''
  type: Website
  url: https://speechify.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sws.speechify.com
- group: commercial
  href: https://artifacts.apis.io/speechify/plans/speechify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speechify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/speechify/rate-limits/speechify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/speechify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/speechify/finops/speechify-finops.yml
  title: ''
  type: FinOps
  url: finops/speechify-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://speechify.com/blog
created: '2026-06-21'
description: Speechify is a text-to-speech platform whose Speechify Voice API (also surfaced through Speechify Studio) synthesizes lifelike speech in 30+ languages from plain text or SSML. The REST API at https://api.sws.speechify.com offers non-streaming and streaming text-to-speech, a voice catalog, and instant voice cloning, authenticated with a Bearer API key.
finops:
- has_sources: true
  method: generated
  name: Speechify Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: speechify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/speechify.png
layout: provider
modified: '2026-06-21'
name: Speechify
nav: Providers
network: true
overview: 'Speechify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Audio API and Voices API. Tagged areas include Artificial Intelligence, Text-to-Speech, Voice, Speech Synthesis, and Voice Cloning.


  The Speechify catalog on APIs.io includes 1 Spectral governance ruleset.


  Speechify''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Speechify Plans Pricing
  plan_count: 3
  slug: speechify-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: Speechify Rate Limits
  slug: speechify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Speechify API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: speechify-rules
score:
  band: thin
  composite: 30.1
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
    base: 32.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.07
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
    contract_quality: 57.4
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.1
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
screenshot: https://apis.io/screenshots/speechify/speechify-2026-09-02T160355.png
security:
- kind: authentication
  name: Speechify Authentication
  slug: speechify-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Speechify Domain Security
  slug: speechify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: speechify
tags:
- Artificial Intelligence
- Text-to-Speech
- Voice
- Speech Synthesis
- Voice Cloning
website: https://speechify.com
---
