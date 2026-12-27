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
coverage:
  checked: '2026-08-12'
  detail: Domio Inc. shut down in November 2020 and its former host staydomio.com was re-registered in September 2021 by an unrelated party, so every path now returns the same 114-byte GoDaddy parking-lander stub with HTTP 200 — including /openapi.json and every /.well-known/ path — and none of them is a document.
  evidence:
  - status: 200
    url: https://www.staydomio.com/
  - status: 200
    url: https://www.staydomio.com/openapi.json
  - status: 200
    url: https://www.staydomio.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/domio
  - status: 403
    url: https://forgeglobal.com/domio_stock/
  reason: defunct
  state: none
created: '2026-08-12'
description: Domio was a New York City hospitality and real-estate technology company that designed, leased, and operated branded "apart-hotels" — spacious, design-forward apartment-style accommodations aimed at group and extended-stay travelers. Founded in June 2016 by former Bank of America Merrill Lynch real-estate bankers Jay Roberts and Adrian Lam, the company used data analysis and machine learning to select buildings for its portfolio and distributed inventory through its own site and app alongside third-party channels such as Airbnb. It raised roughly $117M across five rounds, including a $12M Series A in 2018 from Tribeca Venture Partners and SoftBank Capital, a $50M joint-venture facility from Upper90, and a $100M Series B in December 2019 (half equity, half debt) led by GGV Capital with Eldridge Industries, 3L Capital, Cain International and Tenaya Capital. Airbnb suspended all of Domio's host accounts in August 2020, the co-founders resigned that September, and the company ceased
  operations in November 2020, selling its assets through an assignment for the benefit of creditors overseen by Sherwood Partners. Domio never published a developer program, public API, SDK, or machine-readable specification. Its former host staydomio.com was re-registered on 2021-09-19 by an unrelated party and now serves a GoDaddy parking lander, so it is deliberately not wired as a Website pointer. This profile is retained as a historical record; there is no API surface to enrich.
layout: provider
modified: '2026-08-12'
name: Domio
nav: Providers
network: true
overview: Domio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Travel, Hospitality, and Lodging.
random_paper: 16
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: domio
tags:
- Company
- Defunct
- Travel
- Hospitality
- Lodging
- Short-Term Rental
- Accommodation
- Real Estate
- Consumer
---
