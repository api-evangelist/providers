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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Superpedestrian
coverage:
  checked: '2026-08-29'
  detail: Superpedestrian shut down US operations on 2023-12-31 and sold its European business to SURF Beyond and then ZEUS Mobility; superpedestrian.com and link.city are now domain-parking landers that return HTTP 200 with the same '<script>window.location.href="/lander"</script>' shell for every path including /openapi.json and /.well-known/agent-card.json, api./developer./docs. subdomains no longer resolve in DNS, and the historical GBFS host mds.linkyour.city is gone.
  evidence:
  - status: 200
    url: https://superpedestrian.com/
  - status: 200
    url: https://superpedestrian.com/openapi.json
  - status: 200
    url: https://superpedestrian.com/.well-known/agent-card.json
  - status: 404
    url: https://www.superpedestrian.com/
  - status: 0
    url: https://api.superpedestrian.com/
  - status: 0
    url: https://mds.linkyour.city/gbfs/gbfs.json
  - status: 200
    url: https://link.city/
  reason: defunct
  state: none
created: '2026-08-29'
description: Superpedestrian was a Cambridge, Massachusetts micromobility company founded in December 2012 by MIT Senseable City Lab co-inventor Assaf Biderman. It built the Copenhagen Wheel electric bicycle retrofit (2017) and then the LINK shared e-scooter fleet (2020), whose differentiator was an onboard Vehicle Intelligence System running self-diagnostic safety checks on every ride. It raised roughly $185M (a $60M round in December 2020 and a $125M Series C in February 2022 with Citi Impact Fund and Sony Innovation Fund) and at its 2022 peak ran shared fleets in about 57 cities across eleven US states and seven European countries. Superpedestrian closed its US operations on 31 December 2023 and auctioned more than 20,000 scooters in January 2024; the European business was sold to Norway's SURF Beyond in February 2024 and subsequently folded into ZEUS Mobility. The company published no public developer program and no machine-readable API contract. Its only known machine-readable surface
  was per-city GBFS feeds served for host cities at mds.linkyour.city, which are offline. Both superpedestrian.com and link.city are now parked domains that answer HTTP 200 to every path with a domain-parking lander, and link.city is delegated to afternic.com nameservers and listed for sale.
layout: provider
modified: '2026-08-29'
name: Superpedestrian
nav: Providers
network: true
overview: Superpedestrian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Micromobility, Transportation, Mobility, and Electric Scooters.
random_paper: 30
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
slug: superpedestrian
tags:
- Company
- Micromobility
- Transportation
- Mobility
- Electric Scooters
- Shared Mobility
- Fleet Management
- IoT
- Defunct
---
