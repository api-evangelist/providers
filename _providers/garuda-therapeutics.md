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
  title: Forge Global secondary-market listing
  type: SecondaryMarketListing
  url: https://forgeglobal.com/garuda-therapeutics_stock/
coverage:
  checked: '2026-08-16'
  detail: Garuda Therapeutics is a clinical-stage cell-therapy developer that never had a developer surface, and its domain garudatx.com has since left its control — it served Australian online-casino SEO spam in October 2025 and now returns a 114-byte stub redirecting to a GoDaddy parking lander, while garudatherapeutics.com 301s to a HugeDomains for-sale page.
  evidence:
  - status: 200
    url: https://garudatx.com/
  - status: 200
    url: https://garudatx.com/lander
  - status: 200
    url: https://garudatx.com/.well-known/agent-card.json
  - status: 200
    url: https://garudatx.com/openapi.json
  - status: 200
    url: https://garudatherapeutics.com/
  reason: defunct
  state: none
created: '2026-08-16'
description: 'Garuda Therapeutics was a clinical-stage biotechnology company founded in 2021 by Sean Morrison and David Scadden and headquartered in Massachusetts (Cambridge, later Natick), developing off-the-shelf, self-renewing, HLA-compatible, transgene-free hematopoietic (blood) stem cell therapies intended to remove the dependency on a matched donor or on patient cells in the treatment of hematologic malignancies, sickle cell disease, beta-thalassemia and bone marrow failure. It raised roughly $184M across a $72M Series A and a $50M Series A-1 closed in March 2025, backed by OrbiMed Advisors, Northpond Ventures, Cormorant Asset Management and Kyowa Kirin. It is a therapeutics developer, not a software company: it never published an API, SDK, developer portal or machine-readable specification, and its website garudatx.com no longer serves company content and now resolves to a GoDaddy parking lander.'
layout: provider
modified: '2026-09-15'
name: Garuda Therapeutics
nav: Providers
network: true
overview: Garuda Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Cell Therapy, and Stem Cells.
random_paper: 10
score:
  band: minimal
  composite: 0.0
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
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
screenshot: https://apis.io/screenshots/garuda-therapeutics/garuda-therapeutics-2026-10-11T185323.png
slug: garuda-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Cell Therapy
- Stem Cells
- Life Sciences
- Healthcare
- Defunct
---
