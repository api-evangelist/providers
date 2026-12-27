---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Third-party hosted access to Genmo''s Mochi 1 via Replicate''s predictions API (model identifier genmoai/mochi-1). Runs on Nvidia H100 hardware, ~$0.42 per run, typically completing within 5 minutes at '
  name: Mochi 1 on Replicate (Third-Party Hosted)
  provenance: modeled
  slug: genmo-ai-mochi-replicate-api
- description: Third-party hosted access to Mochi via fal.ai (model identifier fal-ai/mochi-v1), using fal's queue API - submit with prompt, negative_prompt, seed, enable_prompt_expansion, and num_frames, then check
  name: Mochi v1 on fal.ai (Third-Party Hosted)
  provenance: modeled
  slug: genmo-ai-mochi-fal-api
- description: The first-party access surface is the open-source model itself. The Mochi repo (Apache-2.0) ships a "simple composable API" in Python - MochiSingleGPUPipeline built from T5ModelFactory, DitModelFactor
  name: Genmo Mochi Pipeline (Self-Hosted OSS)
  provenance: modeled
  slug: genmo-ai-mochi-pipeline-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/genmo-ai/security/genmo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genmo-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genmoai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/genmoai
- group: company
  title: ''
  type: Website
  url: https://www.genmo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/genmoai/mochi
- group: other
  title: ''
  type: Playground
  url: https://www.genmo.ai/play
- group: commercial
  href: https://artifacts.apis.io/genmo-ai/plans/genmo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genmo-ai-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.genmo.ai/blog
created: '2026-07-11'
description: 'Genmo is a San Francisco research lab building open-source video generation models. Its flagship release, Mochi 1, is an Apache-2.0 licensed 10B-parameter text-to-video diffusion model (AsymmDiT architecture) with strong prompt adherence and high-fidelity motion. Genmo does NOT publish a first-party hosted developer REST API. Programmatic access to Mochi comes in three honest forms: (1) the open-source model itself, self-hosted via the repo''s Python pipeline ("simple composable API"), CLI, Gradio UI, or ComfyUI; (2) third-party hosted inference APIs from partners such as Replicate and fal.ai; and (3) a credit-based consumer web app and Playground at genmo.ai/play. The endpoints documented here for hosted access are modeled from partner documentation and are not operated by Genmo.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/genmo-ai.png
layout: provider
modified: '2026-07-25'
name: Genmo
nav: Providers
network: true
overview: 'Genmo is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video Generation, AI Video, Generative AI, Open Source, and Mochi.


  Genmo''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: Genmo Plans Pricing
  plan_count: 5
  slug: genmo-ai-plans-pricing
random_paper: 21
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 17.9
      score: 3.1
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genmo-ai/genmo-ai-2026-07-25T215625.png
security:
- kind: domain-security
  name: Genmo Domain Security
  slug: genmo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: genmo-ai
tags:
- Video Generation
- AI Video
- Generative AI
- Open Source
- Mochi
- Diffusion Model
website: https://www.genmo.ai
---
