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
- group: company
  title: ''
  type: Blog
  url: https://envariant.ai/blog/
- group: auth
  href: https://artifacts.apis.io/envariant/security/envariant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envariant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://envariant.ai/
created: '2026-07-17'
description: 'Envariant is building the control layer for foundation models — an AI interpretability SDK that lets teams inspect, steer, and control model behavior. The SDK exposes a compact set of primitives: detect and causally trace behaviors like hallucinations or invariant violations, reason inductively and steer outputs programmatically, extract human-readable domain principles, and synthesize targeted edge cases — moving verification upstream, directly into the model''s latent space, with no bespoke engineering required. Envariant is a Y Combinator (Winter 2026) company based in San Francisco. The SDK is in pre-release beta, so no public API, OpenAPI, or developer documentation is available yet; this profile captures the company identity ahead of a public developer surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/envariant.png
layout: provider
modified: '2026-10-06'
name: Envariant
nav: Providers
network: true
overview: 'Envariant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Interpretability, Foundation Models, and Machine Learning.


  Envariant''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 17.9
      score: 4.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.21
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/envariant/envariant-2026-07-25T213438.png
security:
- kind: domain-security
  name: Envariant Domain Security
  slug: envariant-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: envariant
tags:
- Company
- Artificial Intelligence
- Interpretability
- Foundation Models
- Machine Learning
- AI Safety
- Model Steering
- LLM
- Hallucination Detection
- Developer Tools
- SDK
website: https://envariant.ai/
---
