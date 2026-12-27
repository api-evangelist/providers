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
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/medrobotics_stock/
coverage:
  checked: '2026-08-25'
  detail: Medrobotics Corporation filed Chapter 7 bankruptcy on 2022-01-24 and its plant and IP were auctioned off in June 2024; medrobotics.com is now a parked domain whose registry nameservers are NS1/NS2.PENDINGRENEWALDELETION.COM and which returns the same ~27KB parking shell with HTTP 200 for every path probed, including /docs, /api, /openapi.json and every /.well-known/ location.
  evidence:
  - status: 200
    url: https://medrobotics.com/
  - status: 200
    url: https://medrobotics.com/robots.txt
  - status: 200
    url: https://medrobotics.com/openapi.json
  - status: 200
    url: https://medrobotics.com/.well-known/api-catalog
  - status: 200
    url: https://medrobotics.com/.well-known/agent-card.json
  - status: 404
    url: https://registry.npmjs.org/medrobotics
  - status: 404
    url: https://pypi.org/pypi/medrobotics/json
  reason: defunct
  state: none
created: '2026-08-25'
description: 'Medrobotics Corporation was a Raynham, Massachusetts surgical robotics manufacturer, founded as CardioRobotics, that built the Flex Robotic System — an articulating, steerable robotic endoscope platform cleared by the FDA in 2015 and CE-marked for minimally invasive procedures in otolaryngology, colorectal surgery and gastroenterology, and deployed at roughly thirty hospitals worldwide. The company was a medical device manufacturer, not a software vendor: its product was an operating-room capital robot and its single-use accessories, and it never operated a developer program, a public API, an SDK or a developer portal. Medrobotics filed for Chapter 7 bankruptcy in the U.S. Bankruptcy Court for the District of Massachusetts on 2022-01-24 (case 1:22-bk-10077), following judgments in the Endobotics litigation, and in June 2024 the Chapter 7 trustee liquidated the entire 40,000-square-foot Raynham plant at auction — 23 complete Flex and Flex360 systems plus roughly 22 terabytes
  of technical specifications, customer lists and other intellectual property. The company is defunct. Its domain, medrobotics.com, is now a parked page served by a domain-parking network and its registry nameservers are NS1/NS2.PENDINGRENEWALDELETION.COM. This profile is retained as an honest zero: there is no API surface to catalog, and there never was one.'
layout: provider
modified: '2026-09-15'
name: Medrobotics
nav: Providers
network: true
overview: Medrobotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Surgical Robotics, Robotics, and Healthcare.
random_paper: 19
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
screenshot: https://apis.io/screenshots/medrobotics/medrobotics-2026-10-11T191142.png
slug: medrobotics
tags:
- Company
- Medical Devices
- Surgical Robotics
- Robotics
- Healthcare
- Medical Technology
- Defunct
---
