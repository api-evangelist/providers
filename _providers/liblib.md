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
api_count: 1
apis:
- description: API for LiblibAI platform (no machine-readable contract discovered).
  name: Liblib API
  slug: liblib-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/liblib/hosts/liblib-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liblib-hosts.yml
- group: auth
  href: https://artifacts.apis.io/liblib/security/liblib-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liblib-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liblib.art
coverage:
  checked: '2026-12-14'
  detail: Provider's documentation site renders content via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.liblib.art/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: LiblibAI is a Chinese AI art creation platform offering a community for sharing original AI-generated models, stable diffusion resources, and web-based drawing tools. Users can download thousands of free models, use online WebUI and ComfyUI interfaces, and even train models directly in the browser. The service emphasizes a vibrant creator community and provides extensive resources for AI image generation, model checkpoints, LoRA, and controlnet extensions.
layout: provider
modified: '2026-12-14'
name: LiblibAI
nav: Providers
network: true
overview: LiblibAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Art, Community, Image Generation, and Platform.
random_paper: 22
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 17.9
      score: 1.3
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LiblibAI Domain Security
  slug: liblib-domain-security
  summary_line: TLSv1.3 · HSTS
slug: liblib
tags:
- Artificial Intelligence
- Art
- Community
- Image Generation
- Platform
- Company
website: https://liblib.art
---
