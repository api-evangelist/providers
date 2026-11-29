---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Luma AI Agentic Access
  operation_count: 13
  slug: luma-labs-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- description: The Dream Machine API exposes Luma's Ray and Photon model families for programmatic image and video generation. It provides endpoints for creating, listing, retrieving, and deleting generations, gener
  name: Luma Dream Machine API
  slug: dream-machine-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Concepts API from Luma AI — 1 operation(s) for concepts.
  name: Luma AI Concepts API
  slug: luma-labs-concepts-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Credits API from Luma AI — 1 operation(s) for credits.
  name: Luma AI Credits API
  slug: luma-labs-credits-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Generations API from Luma AI — 4 operation(s) for generations.
  name: Luma AI Generations API
  slug: luma-labs-generations-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Image API from Luma AI — 2 operation(s) for image.
  name: Luma AI Image API
  slug: luma-labs-image-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The System API from Luma AI — 1 operation(s) for system.
  name: Luma AI System API
  slug: luma-labs-system-api
- baseURL: https://api.lumalabs.ai/dream-machine/v1
  baseurl_source: declared
  description: The Video API from Luma AI — 3 operation(s) for video.
  name: Luma AI Video API
  slug: luma-labs-video-api
- description: Agent-style image generation/editing with a reasoning endpoint and a generation endpoint. Uses /v1/generations submit and /v1/generations/{generation_id} polling pattern at https://agents.lumalabs.ai/
  name: Luma Agents API (uni-1)
  slug: agents-uni
artifact_total: 22
collections:
- collection_type: open
  name: Luma Dream Machine Concepts API
  slug: open-luma-labs-concepts-api
- collection_type: open
  name: Luma Dream Machine Concepts Credits API
  slug: open-luma-labs-credits-api
- collection_type: open
  name: Luma Dream Machine Concepts Generations API
  slug: open-luma-labs-generations-api
- collection_type: open
  name: Luma Dream Machine Concepts Image API
  slug: open-luma-labs-image-api
- collection_type: open
  name: Luma Dream Machine Concepts System API
  slug: open-luma-labs-system-api
- collection_type: open
  name: Luma Dream Machine Concepts Video API
  slug: open-luma-labs-video-api
- collection_type: open
  name: Luma Dream Machine API
  slug: open-luma-labs
common:
- group: commercial
  href: https://artifacts.apis.io/luma-labs/plans/luma-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/luma-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/luma-labs/rate-limits/luma-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/luma-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/luma-labs/finops/luma-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/luma-labs-finops.yml
- group: agent
  href: https://artifacts.apis.io/luma-labs/agentic-access/luma-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/luma-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/luma-labs/security/luma-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luma-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/luma-labs/authentication/luma-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luma-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://lumalabs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lumalabs.ai
- group: company
  title: ''
  type: Blog
  url: https://lumalabs.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lumalabs
- group: commercial
  title: ''
  type: Pricing
  url: https://lumalabs.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumalabs.ai/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumalabs.ai/legal/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/LumaLabsAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/luma-ai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/lumalabs
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.lumalabs.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/luma-labs/terms/luma-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/luma-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/luma-labs/privacy/luma-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luma-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/luma-labs/eligibility/luma-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/luma-labs-eligibility.yml
created: '2026-05-23'
description: Luma AI is a generative media company best known for Dream Machine, a family of image and video models including Ray (video), Photon and Photon Flash (image). The Dream Machine API gives developers access to text-to-video, image-to-video, image generation, upscaling, video modification with style transfer, reframing, audio attachment, and concept controls. Luma serves creators, agencies, and product teams building generative media features, and monetizes through consumer subscription tiers (Plus, Pro, Ultra), team and enterprise plans, and a credit-based developer API.
finops:
- has_sources: false
  method: generated
  name: Luma AI Finops
  primary_unit: ''
  service_category: API
  slug: luma-labs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/luma-labs.png
layout: provider
modified: '2026-05-23'
name: Luma AI
nav: Providers
network: true
overview: 'Luma AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Concepts API, Credits API, Generations API, and 5 more. Tagged areas include Artificial Intelligence, Generative AI, Video, Image, and Video Generation.


  The Luma AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Luma AI''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Luma AI Plans Pricing
  plan_count: 1
  slug: luma-labs-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Luma AI Rate Limits
  slug: luma-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Luma AI API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: luma-labs-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 17.9
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.27
  coverage:
    artifact_dirs: 23
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 47.6
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 41.3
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
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/luma-labs/luma-labs-2026-06-20T184752.png
security:
- kind: authentication
  name: Luma AI Authentication
  slug: luma-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Luma AI Domain Security
  slug: luma-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: luma-labs
tags:
- Artificial Intelligence
- Generative AI
- Video
- Image
- Video Generation
- Image-to-Video
- Upscaling
- Reframing
- Dream Machine
- Ray
- Photon
- Creative Tools
website: https://lumalabs.ai
---
