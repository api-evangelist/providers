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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Wondercraft Agentic Access
  operation_count: 7
  slug: wondercraft-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.wondercraft.ai/v1
  baseurl_source: declared
  description: The Account API from Wondercraft — 1 operation(s) for account.
  name: Wondercraft Account API
  slug: wondercraft-account-api
- baseURL: https://api.wondercraft.ai/v1
  baseurl_source: declared
  description: The Audio Generation API from Wondercraft — 2 operation(s) for audio generation.
  name: Wondercraft Audio Generation API
  slug: wondercraft-audio-generation-api
- baseURL: https://api.wondercraft.ai/v1
  baseurl_source: declared
  description: The Convo Mode API from Wondercraft — 2 operation(s) for convo mode.
  name: Wondercraft Convo Mode API
  slug: wondercraft-convo-mode-api
- baseURL: https://api.wondercraft.ai/v1
  baseurl_source: declared
  description: The Jobs API from Wondercraft — 2 operation(s) for jobs.
  name: Wondercraft Jobs API
  slug: wondercraft-jobs-api
artifact_total: 16
collections:
- collection_type: open
  name: Wondercraft Public Account API
  slug: open-wondercraft-account-api
- collection_type: open
  name: Wondercraft Public Account Audio Generation API
  slug: open-wondercraft-audio-generation-api
- collection_type: open
  name: Wondercraft Public Account Convo Mode API
  slug: open-wondercraft-convo-mode-api
- collection_type: open
  name: Wondercraft Public Account Jobs API
  slug: open-wondercraft-jobs-api
- collection_type: open
  name: Wondercraft Public API
  slug: open-wondercraft
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wondercraft.ai/pricing
- group: other
  href: https://artifacts.apis.io/wondercraft/capabilities/wondercraft-capability-edges.yml
  title: Wondercraft Business Capability Map
  type: CapabilityMap
  url: capabilities/wondercraft-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wondercraft/agentic-access/wondercraft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wondercraft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wondercraft/security/wondercraft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wondercraft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wondercraft/authentication/wondercraft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wondercraft-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://wondercraft.ai/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wondercraftai
- group: company
  title: ''
  type: Website
  url: https://www.wondercraft.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wondercraft.ai
- group: commercial
  href: https://artifacts.apis.io/wondercraft/plans/wondercraft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wondercraft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wondercraft/rate-limits/wondercraft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wondercraft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wondercraft/finops/wondercraft-finops.yml
  title: ''
  type: FinOps
  url: finops/wondercraft-finops.yml
created: '2026-06-21'
description: Wondercraft is an AI audio creation platform for producing podcasts, audio ads, meditations, and audiobooks. Its public REST API generates audio content from an AI-written or user-supplied script, supports a two-host Convo Mode, lets callers attach platform voices and background music by ID, and exposes asynchronous jobs that are polled for status and a finished MP3 download URL.
finops:
- has_sources: true
  method: generated
  name: Wondercraft Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: wondercraft-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wondercraft.png
layout: provider
modified: '2026-06-21'
name: Wondercraft
nav: Providers
network: true
overview: 'Wondercraft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Audio Generation API, Convo Mode API, and 1 more. Tagged areas include Artificial Intelligence, Audio, Podcasts, Text-to-Speech, and Generative Audio.


  The Wondercraft catalog on APIs.io includes 1 Spectral governance ruleset.


  Wondercraft''s developer surface includes pricing, authentication, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Wondercraft Plans Pricing
  plan_count: 4
  slug: wondercraft-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Wondercraft Rate Limits
  slug: wondercraft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Wondercraft API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: wondercraft-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 17.9
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wondercraft/wondercraft-2026-09-02T170915.png
security:
- kind: authentication
  name: Wondercraft Authentication
  slug: wondercraft-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Wondercraft Domain Security
  slug: wondercraft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wondercraft
tags:
- Artificial Intelligence
- Audio
- Podcasts
- Text-to-Speech
- Generative Audio
website: https://www.wondercraft.ai
---
