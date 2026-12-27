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
  checked: '2026-08-23'
  detail: Intarcia Therapeutics wound down after the FDA's 2020 complete response letter and sold the Medici / ITCA 650 assets to i2o Therapeutics in 2023; intarcia.com and intarciatherapeutics.com are now an Atom.com domain-broker parking page that hard-404s every /.well-known/ and spec path, and api., developer., docs., portal., dev. and app. subdomains do not resolve at all.
  evidence:
  - status: 403
    url: https://intarcia.com/
  - status: 404
    url: https://intarcia.com/zzz-control-nonsense-xyz789
  - status: 404
    url: https://intarcia.com/openapi.json
  - status: 404
    url: https://intarcia.com/llms.txt
  - status: 404
    url: https://intarcia.com/.well-known/agent-card.json
  - status: 404
    url: https://intarciatherapeutics.com/.well-known/agent.json
  - status: 200
    url: https://api.github.com/orgs/intarcia
  - status: 403
    url: https://forgeglobal.com/intarcia-therapeutics_stock/
  reason: defunct
  state: none
created: '2026-08-23'
description: 'Intarcia Therapeutics, Inc. was a Boston-headquartered clinical-stage biopharmaceutical and drug-delivery company, founded in 1997 and once valued at roughly $5.5B, that developed the Medici Drug Delivery System — a matchstick-sized subdermal osmotic mini-pump engineered to stabilize therapeutic proteins and peptides at body temperature and release them continuously for months from a single placement. Its lead candidate, ITCA 650, delivered the GLP-1 receptor agonist exenatide for type 2 diabetes over three- to six-month intervals. The FDA issued complete response letters on the ITCA 650 new drug application in 2017 and again in 2020, after which the company ran out of capital, laid off staff, closed its Boston, Hayward (CA) and Durham (NC) sites and liquidated its manufacturing and laboratory equipment at auction. Its remaining assets — the Medici platform and ITCA 650 — were acquired by i2o Therapeutics in August 2023, and FDA published a final decision refusing to approve
  the ITCA 650 application on 2024-08-23. Intarcia was a drug-device developer rather than a software company: its corporate site carried only Medici System, Pipeline, Newsroom, About, Leadership and Careers sections and never published a developer program, public API, SDK, webhook surface or machine-readable specification of any kind. As of 2026-08-23 both intarcia.com and intarciatherapeutics.com resolve to an Atom.com domain-broker parking page that offers the names for sale and returns HTTP 404 on every path, and no developer-facing subdomain resolves. This profile is retained as a historical record; there is no API surface to enrich.'
layout: provider
modified: '2026-08-23'
name: Intarcia Therapeutics
nav: Providers
network: true
overview: Intarcia Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Biotechnology, Pharmaceuticals, and Drug Delivery.
random_paper: 25
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 1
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
slug: intarcia-therapeutics
tags:
- Company
- Defunct
- Biotechnology
- Pharmaceuticals
- Drug Delivery
- Medical Devices
- Diabetes
- Health
- Life Sciences
---
