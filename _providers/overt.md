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
  href: https://artifacts.apis.io/overt/security/overt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overt-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.overt.bio/news
- group: company
  title: ''
  type: Website
  url: https://www.overt.bio/
created: '2026-07-17'
description: OverT Bio is a clinical-stage biotechnology company developing next-generation, programmed off-the-shelf (allogeneic) cell therapies and biologics for solid tumors. The company pairs AI-powered genome-scale genetic discovery with tumor-targeting receptor engineering and naturally tumor-homing gamma delta T cells, plus scalable manufacturing intended to reduce treatment time and cost. Its pipeline includes OVT-101, a CLDN6-targeted CAR-T for ovarian cancer (first-in-human anticipated H1 2027), and OVT-201, a non-MHC T cell engager for solid tumors. Based in New York City and backed by Wing Venture Capital. As a therapeutics company, OverT Bio publishes no public API, developer portal, SDKs, or machine-readable specifications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/overt.png
layout: provider
modified: '2026-10-06'
name: Overt
nav: Providers
network: true
overview: 'Overt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cell Therapy, Immunotherapy, and Oncology.


  Overt''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.84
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
    regions:
    - north-america
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/overt/overt-2026-08-07T191138.png
security:
- kind: domain-security
  name: Overt Domain Security
  slug: overt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: overt
tags:
- Company
- Biotechnology
- Cell Therapy
- Immunotherapy
- Oncology
- Life Sciences
- Drug Discovery
- Artificial Intelligence
website: https://www.overt.bio/
---
