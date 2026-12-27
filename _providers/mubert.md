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
    agent_card: false
    agent_skills: partial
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Mubert Agentic Access
  operation_count: 50
  slug: mubert-agentic-access
  summary_line: 50 operations · 23 acting
api_count: 1
apis:
- baseURL: https://music-api.mubert.com
  baseurl_source: declared
  conformant_ops: 1
  description: Price
  name: Mubert Price API
  slug: mubert-price-api
- baseURL: https://music-api.mubert.com
  baseurl_source: declared
  conformant_ops: 1
  description: Public
  name: Mubert Public API
  slug: mubert-public-api
- baseURL: https://music-api.mubert.com
  baseurl_source: declared
  description: Public Service
  name: Mubert Public Service API
  slug: mubert-public-service-api
- baseURL: https://music-api.mubert.com
  baseurl_source: declared
  description: Service
  name: Mubert Service API
  slug: mubert-service-api
- baseURL: https://music-api.mubert.com
  baseurl_source: declared
  description: Stripe
  name: Mubert Stripe API
  slug: mubert-stripe-api
- baseURL: https://music-api.mubert.com
  baseurl_source: declared
  description: Subscription
  name: Mubert Subscription API
  slug: mubert-subscription-api
artifact_total: 61
collections:
- collection_type: open
  name: Mubert AI Music API v3
  slug: open-mubert-music-api
- collection_type: open
  name: Mubert AI Music API v3 Price API
  slug: open-mubert-price-api
- collection_type: open
  name: Mubert AI Music API v3 Price Public API
  slug: open-mubert-public-api
- collection_type: open
  name: Mubert AI Music API v3 Price Public Service API
  slug: open-mubert-public-service-api
- collection_type: open
  name: Mubert AI Music API v3 Price Service API
  slug: open-mubert-service-api
- collection_type: open
  name: Mubert AI Music API v3 Price Stripe API
  slug: open-mubert-stripe-api
- collection_type: open
  name: Mubert AI Music API v3 Price Subscription API
  slug: open-mubert-subscription-api
common:
- group: other
  href: https://artifacts.apis.io/mubert/capabilities/mubert-capability-edges.yml
  title: Mubert Business Capability Map
  type: CapabilityMap
  url: capabilities/mubert-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mubert/agentic-access/mubert-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mubert-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mubert/security/mubert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mubert-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mubert/authentication/mubert-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mubert-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mubert.com/
- group: other
  title: ''
  type: ProductPage
  url: https://mubert.com/api
- group: other
  title: ''
  type: ProductPage
  url: https://mubert.com/render
- group: other
  title: ''
  type: ProductPage
  url: https://mubert.com/play
- group: other
  title: ''
  type: ProductPage
  url: https://mubert.com/business
- group: other
  title: ''
  type: ProductPage
  url: https://mubert.com/studio
- group: docs
  title: ''
  type: Documentation
  url: https://mubert.com/api
- group: docs
  title: ''
  type: SwaggerUI
  url: https://music-api.mubert.com/api/v3/swagger
- group: docs
  title: ''
  type: AIDocumentation
  url: https://music-api.mubert.com/swagger-doc/llms.txt
- group: docs
  title: ''
  type: AIDocumentation
  url: https://music-api.mubert.com/swagger-doc/llms-full.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MubertAI
- group: build
  title: Mubert Text-to-Music notebook
  type: Examples
  url: https://github.com/MubertAI/Mubert-Text-to-Music
- group: agent
  title: Mubert Agent Skills for AI assistants
  type: AgentSkills
  url: https://github.com/MubertAI/skills
- group: other
  title: ''
  type: UseCases
  url: https://mubert.com/use-cases/developers
- group: company
  title: ''
  type: Blog
  url: https://mubert.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mubert.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mubert.com/legal/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://mubert.com/contact
- group: commercial
  href: https://artifacts.apis.io/mubert/plans/mubert-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mubert-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mubert/rate-limits/mubert-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mubert-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mubert/finops/mubert-finops.yml
  title: ''
  type: FinOps
  url: finops/mubert-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mubertai/skills
created: '2026-05-23'
description: Mubert is a generative AI music platform that composes royalty-free, DMCA-free music in real time from millions of artist-contributed loops, samples, and stems. The B2B Mubert AI Music API (v3) powers track generation, continuous HTTP / WebRTC streaming, browse access to a pre-generated music library, and service-tier customer + license + Stripe subscription administration. Mubert is used by apps, games, video tools, health and fitness products, and AI-content pipelines (including integrations with Picsart, Canva, and Restream) to embed adaptive generative music inside their experiences.
examples:
- key_count: 2
  name: Mubert Create Customer Example
  slug: mubert-create-customer-example
- key_count: 2
  name: Mubert Create Track Example
  slug: mubert-create-track-example
- key_count: 2
  name: Mubert Edit Track Example
  slug: mubert-edit-track-example
- key_count: 2
  name: Mubert Get Streaming Link Example
  slug: mubert-get-streaming-link-example
features:
- Generative track creation from text prompts, image prompts, or playlist taxonomy
- Live streaming over HTTP and WebRTC with sub-second latency
- Continuous stream control — restart, set-intensity, set-loop-state
- 150+ genres, 50+ moods, 200+ million unique tracks per the provider
- Stem-level editing (drums, bass, leads, vocals) and 12+ part replacement (drums, percs, hats, claps, bass, mids, leads, fx, vocals, pads, riser, impact)
- Track durations 15-1500 seconds, modes track or loop, intensities low/medium/high
- Pre-generated music library browsable by genre, mood, BPM range, key, activity
- Track-store cache for re-issuing previously generated tracks
- Generate-similar endpoint to create variations of an existing track
- Record a live stream session into a fixed track asset
- Service-tier customer CRUD with custom_id for mapping back to your users
- Service-tier license management exposing features, bitrates, intensities, formats, modes, and per-customer quotas
- Stripe-backed subscription buy / cancel / billing portal flows
- License-level webhooks for billing and generation lifecycle events
- All output is royalty-free, DMCA-free, and cleared for commercial use and monetization
- AI-optimized documentation: llms.txt and llms-full.txt published alongside Swagger UI
- Official MubertAI/skills repo of Agent Skills (setup, generate, streaming, library, manage)
finops:
- has_sources: false
  method: generated
  name: Mubert Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: mubert-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mubert.png
integrations:
- Picsart — generative music in UGC content tooling
- Canva — music inside the design surface
- Restream — live-stream background music
- Stripe — subscription billing
json_schemas:
- name: Mubert Customer
  property_count: 6
  slug: mubert-customer
- name: Mubert License
  property_count: 13
  slug: mubert-license
- name: Mubert Playlist
  property_count: 5
  slug: mubert-playlist
- name: Mubert Streaming Link
  property_count: 7
  slug: mubert-streaming-link
- name: Mubert Track
  property_count: 12
  slug: mubert-track
json_structures:
- name: Mubert License Structure
  property_count: 13
  slug: mubert-license-structure
- name: Mubert Track Structure
  property_count: 12
  slug: mubert-track-structure
jsonld:
- class_count: 6
  name: Mubert Context
  property_count: 30
  slug: mubert-context
layout: provider
modified: '2026-05-25'
name: Mubert
nav: Providers
network: true
overview: 'Mubert publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Price API, Public API, Public Service API, and 3 more. Tagged areas include AI Music, Generative, Royalty-Free, Streaming, and Text-to-Music.


  The Mubert catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mubert''s developer surface includes authentication, documentation, code examples, engineering blog, and 22 more developer resources.'
plans:
- name: Mubert Plans Pricing
  plan_count: 4
  slug: mubert-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Mubert Rate Limits
  slug: mubert-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mubert — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mubert-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Mubert API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 2
  slug: mubert-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.82
      facet: regulatory
      mean: 17.9
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 83.2
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mubert/mubert-2026-06-20T185853.png
security:
- kind: authentication
  name: Mubert Authentication
  slug: mubert-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Mubert Domain Security
  slug: mubert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mubert
tags:
- AI Music
- Generative
- Royalty-Free
- Streaming
- Text-to-Music
- Image-to-Music
- Stems
- B2B
use_cases:
- Apps embedding adaptive background music
- Games with dynamic, progression-aware soundscapes
- Health, fitness, and wellness apps with BPM/heart-rate mapped music
- Video editors and podcast tools needing royalty-free score generation
- AI content pipelines pairing image / text generation with matching music
- User-generated content platforms offering safe-to-publish music
- Marketing, advertising, and brand audio for retail and OOH
website: https://mubert.com/
---
