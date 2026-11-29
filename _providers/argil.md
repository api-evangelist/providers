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
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Argil Agentic Access
  operation_count: 20
  slug: argil-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Upload and manage B-roll and media assets.
  name: Argil Assets API
  slug: argil-assets-api
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Create and list avatars and digital twins.
  name: Argil Avatars API
  slug: argil-avatars-api
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Create, render, and manage avatar videos.
  name: Argil Videos API
  slug: argil-videos-api
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Clone, list, and sync voices.
  name: Argil Voices API
  slug: argil-voices-api
- baseURL: https://api.argil.ai/v1
  baseurl_source: declared
  description: Register and manage render-event webhooks.
  name: Argil Webhooks API
  slug: argil-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: Argil Assets API
  slug: open-argil-assets-api
- collection_type: open
  name: Argil Assets Avatars API
  slug: open-argil-avatars-api
- collection_type: open
  name: Argil Assets Videos API
  slug: open-argil-videos-api
- collection_type: open
  name: Argil Assets Voices API
  slug: open-argil-voices-api
- collection_type: open
  name: Argil Assets Webhooks API
  slug: open-argil-webhooks-api
- collection_type: open
  name: Argil API
  slug: open-argil
common:
- group: other
  href: https://artifacts.apis.io/argil/capabilities/argil-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/argil-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/argil/agentic-access/argil-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/argil-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/argil/security/argil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argil-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/argil/authentication/argil-authentication.yml
  title: ''
  type: Authentication
  url: authentication/argil-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/argil-ai
- group: company
  title: ''
  type: Website
  url: https://www.argil.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.argil.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.argil.ai
- group: commercial
  href: https://artifacts.apis.io/argil/plans/argil-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/argil-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/argil/rate-limits/argil-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/argil-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/argil/finops/argil-finops.yml
  title: ''
  type: FinOps
  url: finops/argil-finops.yml
created: '2026-07-01'
description: Argil (Argil AI) is an AI avatar video generation platform for the creator economy. Its API programmatically produces talking-avatar videos from text or audio, clones custom avatars and voices, manages B-roll assets, and delivers render events via webhooks - turning a script into a finished, subtitled avatar video.
finops:
- has_sources: true
  method: generated
  name: Argil Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: argil-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/argil.png
layout: provider
modified: '2026-07-01'
name: Argil
nav: Providers
network: true
overview: 'Argil publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Assets API, Avatars API, Videos API, and 2 more. Tagged areas include Artificial Intelligence, Video Generation, Avatars, Voice Cloning, and Content Automation.


  The Argil catalog on APIs.io includes 1 Spectral governance ruleset.


  Argil''s developer surface includes authentication, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Argil Plans Pricing
  plan_count: 4
  slug: argil-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Argil Rate Limits
  slug: argil-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Argil API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 1
  slug: argil-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 17.9
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.9
    developer_ergonomics: 32.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/argil/argil-2026-07-25T201139.png
security:
- kind: authentication
  name: Argil Authentication
  slug: argil-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Argil Domain Security
  slug: argil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: argil
tags:
- Artificial Intelligence
- Video Generation
- Avatars
- Voice Cloning
- Content Automation
website: https://www.argil.ai/
---
