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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 28.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Akool Agentic Access
  operation_count: 13
  slug: akool-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 7
apis:
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Mint a Bearer token from a clientId / clientSecret pair.
  name: Akool Authentication API
  slug: akool-authentication-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Swap a source face onto a target image or video.
  name: Akool Face Swap API
  slug: akool-face-swap-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Text-to-image and image-to-image generation.
  name: Akool Image Generation API
  slug: akool-image-generation-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  conformant_ops: 1
  description: Real-time streaming avatar sessions over WebRTC (Agora / LiveKit / TRTC).
  name: Akool Live Avatar API
  slug: akool-live-avatar-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Generate a speaking avatar video from text or audio.
  name: Akool Talking Avatar API
  slug: akool-talking-avatar-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Animate a still portrait into a talking video.
  name: Akool Talking Photo API
  slug: akool-talking-photo-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  conformant_ops: 1
  description: Translate a video into other languages with optional lip-sync.
  name: Akool Video Translation API
  slug: akool-video-translation-api
artifact_total: 22
collections:
- collection_type: open
  name: Akool Open Authentication API
  slug: open-akool-authentication-api
- collection_type: open
  name: Akool Open Authentication Face Swap API
  slug: open-akool-face-swap-api
- collection_type: open
  name: Akool Open Authentication Image Generation API
  slug: open-akool-image-generation-api
- collection_type: open
  name: Akool Open Authentication Live Avatar API
  slug: open-akool-live-avatar-api
- collection_type: open
  name: Akool Open Authentication Talking Avatar API
  slug: open-akool-talking-avatar-api
- collection_type: open
  name: Akool Open Authentication Talking Photo API
  slug: open-akool-talking-photo-api
- collection_type: open
  name: Akool Open Authentication Video Translation API
  slug: open-akool-video-translation-api
- collection_type: open
  name: Akool OpenAPI
  slug: open-akool
common:
- group: agent
  href: https://artifacts.apis.io/akool/agentic-access/akool-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/akool-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/akool/authentication/akool-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akool-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AKOOL-Official
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akoolai
- group: company
  title: ''
  type: Website
  url: https://akool.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.akool.com
- group: commercial
  href: https://artifacts.apis.io/akool/plans/akool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akool-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/akool/rate-limits/akool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akool-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akool/finops/akool-finops.yml
  title: ''
  type: FinOps
  url: finops/akool-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://akool.com/blog
created: '2026-07-11'
description: Akool is a generative AI platform for video and imagery - talking avatars, talking photos, face swap, video translation with lip-sync, background change, image generation, and a real-time streaming (live) avatar product. The Akool OpenAPI exposes these tools as an HTTPS REST API under https://openapi.akool.com, authenticated with a Bearer token minted from a clientId / clientSecret pair (or a direct x-api-key). Generation is asynchronous - callers create a task, then poll by id or receive an encrypted webhook callback when the task completes. The Live Avatar product opens a real-time session whose media is carried over a third-party WebRTC transport (Agora, LiveKit, or TRTC).
finops:
- has_sources: true
  method: generated
  name: Akool Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: akool-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akool.png
layout: provider
mcp_servers:
- description: Remote MCP server at openapi.akool.com over HTTP; 25 tools listed.
  name: Akool MCP Server
  slug: akool
modified: '2026-07-11'
name: Akool
nav: Providers
network: true
overview: 'Akool is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Authentication API, Face Swap API, Image Generation API, and 4 more. Tagged areas include AI Avatars, Video Generation, AI Video, Face Swap, and Generative AI.


  The Akool catalog on APIs.io includes 1 Spectral governance ruleset.


  Akool''s developer surface includes authentication, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Akool Plans Pricing
  plan_count: 5
  slug: akool-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Akool Rate Limits
  slug: akool-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Akool API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: akool-rules
score:
  band: emerging
  composite: 20.4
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
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 16.3
    developer_ergonomics: 32.1
    discoverability: 80.0
    operational_transparency: 11.9
  previous_composite: 20.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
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
screenshot: https://apis.io/screenshots/akool/akool-2026-07-25T195517.png
security:
- kind: authentication
  name: Akool Authentication
  slug: akool-authentication
  summary_line: http/apiKey · 2 schemes
slug: akool
tags:
- AI Avatars
- Video Generation
- AI Video
- Face Swap
- Generative AI
- Talking Avatar
- Video Translation
- Live Avatar
website: https://akool.com
---
