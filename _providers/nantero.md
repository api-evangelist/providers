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
  checked: '2026-08-26'
  detail: Nantero ceased operations in mid-to-late 2024 (assets partly to Micron, remainder auctioned) and nantero.com has since been re-registered by an unrelated party that answers HTTP 200 with the same 719,496-byte Thai gambling page for every path, so its /.well-known/ and /openapi.json 200s are a catch-all rather than any surface Nantero ever served.
  evidence:
  - status: 301
    url: https://nantero.com/
  - status: 200
    url: https://nantero.com/.well-known/agent-card.json
  - status: 0
    url: https://nanterotech.com/
  - status: 200
    url: http://web.archive.org/web/20240116172446/https://www.nantero.com/
  reason: defunct
  state: none
created: '2026-08-26'
description: 'Nantero, Inc. was a Woburn, Massachusetts nanotechnology company founded in 2001 by Greg Schmergel, Thomas Rueckes and Brent Segal to commercialize NRAM, a high-density non-volatile random-access memory that stores bits in the physical position of carbon nanotubes deposited on a conventional CMOS substrate. Its business was semiconductor intellectual-property licensing, not software: it raised more than $40 million through a Schlumberger-backed Series D in 2013 and a further ~$31.5 million Series E in 2015 from investors including Charles River Ventures and Draper Fisher Jurvetson, licensed NRAM to Fujitsu Semiconductor in 2016, granted Lockheed Martin an exclusive government-applications license in 2008, and collaborated with imec and Nano-C, but shipped its technology to foundry partners as process IP and test wafers rather than as any product a developer could call. Nantero ceased operations in mid-to-late 2024; its assets were partially acquired by Micron Technology and
  the remainder sold at auction. It never published a developer portal, API, SDK, or machine-readable specification of any kind, and the nantero.com domain has since been re-registered by an unrelated party. This profile is retained as a historical record; there is no API surface to enrich.'
layout: provider
modified: '2026-08-26'
name: Nantero
nav: Providers
network: true
overview: Nantero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Semiconductors, Memory, and Nanotechnology.
random_paper: 39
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
slug: nantero
tags:
- Company
- Defunct
- Semiconductors
- Memory
- Nanotechnology
- Hardware
- Intellectual Property
- Carbon Nanotubes
---
