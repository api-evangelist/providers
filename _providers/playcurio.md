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
  href: https://artifacts.apis.io/playcurio/security/playcurio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playcurio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://play-curio.com
created: '2026-07-17'
description: PlayCurio is a Seoul-based educational technology company that builds AR (augmented reality) play-learning products for children, pairing physical educational tools with digital content. Its catalog includes AR titles such as Curio Safari, Phonics Pop, Dictionary Pop, and Math Mates, alongside a content-IP business spanning characters like Detective Pete, Dino Tales, and 100+ Curio Safari animals, plus B2B production services (character development, 2D/3D animation, UI/UX, and live-action video). PlayCurio is consumer- and partnership-facing and publishes no developer API, developer portal, SDKs, or API documentation. Surfaced via the 500 Global portfolio and enriched here; a domain-security probe of play-curio.com is the only technical artifact this pass produced.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/playcurio.png
layout: provider
modified: '2026-07-20'
name: Playcurio
nav: Providers
network: true
overview: Playcurio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Augmented Reality, EdTech, and Children.
random_paper: 24
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.23
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Playcurio Domain Security
  slug: playcurio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: playcurio
tags:
- Company
- Education
- Augmented Reality
- EdTech
- Children
- Content IP
- Animation
- South Korea
website: https://play-curio.com
---
