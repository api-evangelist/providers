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
coverage:
  checked: '2026-08-04'
  detail: Nutcracker Therapeutics was acquired by Medici Therapeutics in December 2025; nutcrackerx.com now answers with a shared HDMZ hosting placeholder behind a mismatched *.hdmz.com certificate, its former pages (/platform/, /crdmo-services/) return 404, and the sitemap.xml it still serves belongs to an unrelated tenant (store.repligen.com).
  evidence:
  - status: 200
    url: https://www.nutcrackerx.com/
  - status: 404
    url: https://www.nutcrackerx.com/platform/
  - status: 404
    url: https://www.nutcrackerx.com/.well-known/agent-card.json
  - status: 404
    url: https://www.nutcrackerx.com/openapi.json
  - status: 404
    url: https://www.nutcrackerx.com/llms.txt
  reason: defunct
  state: none
created: '2026-08-04'
description: Nutcracker Therapeutics was an RNA therapeutics company founded in 2018 and headquartered in Emeryville, California, operating as a contract research, development and manufacturing organization (CRDMO) for RNA-based medicines. Its ACORN platform compressed RNA drug manufacturing onto single-use microfluidic biochips, and its NMU-Symphony system targeted on-demand, individualized production of personalized RNA therapeutics. The company raised more than $200 million across Series A through C rounds led by ARCH Venture Partners and others. Its business was laboratory instrumentation and GMP biomanufacturing services, not software, and it never published a developer program, public API, SDK or machine-readable specification. In December 2025 the company was acquired by Medici Therapeutics, the oncology platform formed by ARCH Venture Partners and the Parker Institute for Cancer Immunotherapy. Its corporate site at nutcrackerx.com went dark shortly afterwards and now returns a shared
  hosting placeholder.
layout: provider
modified: '2026-08-04'
name: Nutcracker Therapeutics
nav: Providers
network: true
overview: Nutcracker Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, RNA, and Therapeutics.
random_paper: 16
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.65
  coverage:
    artifact_dirs: 0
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
    discoverability: 44.6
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
  previous_composite: 2.6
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
slug: nutcracker-therapeutics
tags:
- Company
- Biotechnology
- Life Sciences
- RNA
- Therapeutics
- Biomanufacturing
- Acquired
---
