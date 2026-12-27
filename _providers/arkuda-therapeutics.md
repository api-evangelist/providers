---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  title: Arkuda Therapeutics website (archived 2025-03-27)
  type: Archive
  url: https://web.archive.org/web/20250327032458/http://arkudatx.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arkudatx
- group: company
  title: Johnson & Johnson exercises option and acquires Arkuda portfolio (2025-01-09)
  type: Press
  url: https://www.prnewswire.com/news-releases/arkuda-therapeutics-announces-option-exercise-and-asset-purchase-302346524.html
- group: company
  title: Johnson & Johnson Innovation — option and asset purchase agreement
  type: Press
  url: https://jnjinnovation.com/news/press-releases/arkuda-therapeutics-announces-option-and-asset-purchase
- group: company
  title: Atlas Venture portfolio profile
  type: Investor
  url: https://atlasventure.com/company/arkuda-therapeutics/
coverage:
  checked: '2026-08-06'
  detail: Arkuda's portfolio was acquired by Johnson & Johnson on 2025-01-09 and independent operations ended; its former domain arkudatx.com now serves an Azerbaijani gambling SEO page canonicalized to sapporosushikingston.com, and arkudatherapeutics.com is a GoDaddy parking lander that soft-404s every path with byte-identical HTML.
  evidence:
  - status: 200
    url: https://arkudatx.com/
  - status: 200
    url: https://arkudatherapeutics.com/.well-known/agent-card.json
  - status: 404
    url: https://arkudatx.com/openapi.json
  - status: 200
    url: https://web.archive.org/web/20250327032458/http://arkudatx.com/
  reason: defunct
  state: none
created: '2026-08-06'
description: 'Arkuda Therapeutics, Inc. was a privately held, preclinical-stage biotechnology company based in Watertown, Massachusetts, founded in 2018 by Gerhard Koenig, Ph.D. and Duane Burnett to develop small-molecule enhancers of lysosomal function for neurodegenerative disease. Its lead biology targeted progranulin (GRN) and lysosomal dysfunction in frontotemporal dementia (FTD-GRN), Alzheimer''s disease and Parkinson''s disease. Arkuda closed a $44M Series A in November 2019 and a $64M Series B in February 2022, backed by Atlas Venture, Cormorant Asset Management, Pfizer Ventures, abrdn plc, Mission BioCapital and Eli Lilly and Company. On 27 February 2024 it entered an option and asset purchase agreement with Johnson & Johnson, and on 9 January 2025 Johnson & Johnson (through Janssen Pharmaceuticals) exercised that option and acquired the entire portfolio of lysosomal function enhancers. Independent operations concluded thereafter; founder and CEO Gerhard Koenig became CEO of Augustine
  Therapeutics in January 2025. Arkuda was a therapeutics developer, not a software company: it never operated a developer program, public API, SDK or machine-readable API contract, and both of its former domains have since lapsed.'
layout: provider
modified: '2026-08-06'
name: Arkuda Therapeutics
nav: Providers
network: true
overview: Arkuda Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Drug Discovery.
random_paper: 14
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.83
  coverage:
    artifact_dirs: 2
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arkuda-therapeutics/arkuda-therapeutics-2026-08-07T161724.png
slug: arkuda-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Drug Discovery
- Neurodegenerative Disease
- Therapeutics
- Acquired
---
