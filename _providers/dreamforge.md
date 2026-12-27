---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/dreamforge/security/dreamforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreamforge-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://dreamforge.ai/blog/
- group: company
  title: ''
  type: Website
  url: https://dreamforge.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dreamforge.ai/learn/
- group: commercial
  title: ''
  type: Pricing
  url: https://dreamforge.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dreamforge.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dreamforge.ai/privacy/
- group: operate
  title: ''
  type: Support
  url: https://dreamforge.ai/contact/
- group: agent
  href: https://artifacts.apis.io/dreamforge/llms/dreamforge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreamforge-llms.txt
created: '2026-07-17'
description: DreamForge.ai is an AI-powered game creation platform for building, iterating on, and publishing 2D and stylized 3D games directly in the browser. Creators use AI to generate gameplay systems, game-ready art and textures, animation, and playable web builds, then share public play pages under dreamforge.ai/play. The platform pairs a creator-facing web studio (including an Asset Studio) with a consumer application distributed on Steam, iOS, and Android. Founded in 2025 and based in Miami, Florida, DreamForge is backed by Andreessen Horowitz (a16z). DreamForge supports stylized 3D world generation, textures, voxels, and billboarding workflows; native 3D model generation is not currently provided. No public developer API, SDK, or developer portal is published at this time.
image: https://dreamforge.ai/og.png
layout: provider
modified: '2026-10-06'
name: Dreamforge
nav: Providers
network: true
overview: 'Dreamforge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Game Development, Artificial Intelligence, Generative AI, and Game Engine.


  Dreamforge''s developer surface includes engineering blog, documentation, pricing, support, and 5 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 13.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dreamforge/dreamforge-2026-07-25T212359.png
security:
- kind: domain-security
  name: Dreamforge Domain Security
  slug: dreamforge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dreamforge
tags:
- Company
- Game Development
- Artificial Intelligence
- Generative AI
- Game Engine
- Content Creation
- Gaming
- 3D
website: https://dreamforge.ai/
---
