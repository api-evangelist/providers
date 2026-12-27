---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/bioorbit/security/bioorbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bioorbit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bioorbit.space/
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/bioorbit
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/bioorbit
created: '2026-07-17'
description: BioOrbit is a London-based in-space manufacturing company, founded in 2023, that uses microgravity to crystallise protein-based biologic drugs at scale. Its autonomous BOX hardware — a compact, microwave-sized manufacturing unit designed to operate in low-Earth orbit — grows highly ordered crystalline forms of therapeutic proteins that reduce viscosity, enabling treatments normally given intravenously (including cancer therapies) to be reformulated as subcutaneous, self-injectable products. Co-founded by Dr Katie King and Dr Leonor Teles, BioOrbit raised the world's largest seed round for in-space manufacturing (~£9.8M / $13.2M) co-led by LocalGlobe and Breega with Seedcamp, Auxxo, Type One, 7percent and angels, and is supported by the UK Space Agency, ESA BIC and ESA BSGN. It was added to the API Evangelist network as a Seedcamp portfolio company; it publishes no public API or developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bioorbit.png
layout: provider
modified: '2026-07-18'
name: BioOrbit
nav: Providers
network: true
overview: BioOrbit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Biotechnology, Pharmaceuticals, and Manufacturing.
random_paper: 18
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
  coverage:
    artifact_dirs: 3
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bioorbit/bioorbit-2026-07-25T203054.png
security:
- kind: domain-security
  name: BioOrbit Domain Security
  slug: bioorbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bioorbit
tags:
- Company
- Space
- Biotechnology
- Pharmaceuticals
- Manufacturing
- Microgravity
- Deep Tech
- Life Sciences
website: https://www.bioorbit.space/
---
